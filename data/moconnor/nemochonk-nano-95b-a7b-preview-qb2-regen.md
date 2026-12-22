# moconnor/nemochonk-nano-95b-a7b-preview-qb2-regen

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI, con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token. Combina una arquitectura hibrida de 32 capas GDP, 8 capas DSA Sparse MQA y un MoE de 512 expertos con Latent Shortcut, junto con un codificador visual Pixtral ViT de 30 capas y un drafter MTP-3 secuencial. Su longitud de contexto nativa alcanza 1 millon de tokens.

La ficha corresponde a un bundle de despliegue publicado por el usuario moconnor para hardware Tenstorrent Blackhole QuietBox 2 (2x p300c, 4 chips, 480 nucleos Tensix, 128 GiB GDDR6). El paquete incluye un motor de inferencia en C++20 sin dependencias de Python, PyTorch ni TT-Metal, con firmware RISC-V embebido y conversion nativa de pesos a formato `.ttq`. Es relevante porque demuestra inferencia multimodal de un MoE de 95B en aceleradores no-GPU con rendimiento medido de hasta 491,7 tok/s agregados a B=8 en contexto de 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 32 capas GDP + 8 capas DSA Sparse MQA + MoE de 512 expertos con Latent Shortcut + drafter MTP-3 + Pixtral ViT de 30 capas |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens (pool KV CoW de 1,57M tokens en el bundle) |
| Tipos de cuantizacion | BFP4 (expertos enrutados MoE), BFP8 (denso/GDP/DSA/KV); modo All-BFP8 de precision sin perdida opcional |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (upstream) y `.ttq` (cache convertida localmente para Tenstorrent) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 95,2B parametros totales con 6,7B activos, estructurado en 32 capas GDP, 8 capas DSA Sparse MQA y un MoE de 512 expertos con mecanismo Latent Shortcut. Incorpora un drafter MTP-3 secuencial para decodificacion especulativa nativa y un codificador visual Pixtral ViT de 30 capas para entrada image-text-to-text. El bundle de despliegue anade un motor de inferencia bare-metal en C++20 (`runtime/tt-lab`) con 32 ELFs de firmware RISC-V Blackhole embebidos (BRISC, NCRISC, TRISC0-2, ERISC1), sin Python, PyTorch, TT-Metal, Docker ni warmup JIT.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El bundle realiza una conversion nativa en C++ de los safetensors upstream a archivos `.ttq` en aproximadamente 90 segundos la primera vez, con arranques posteriores en caliente de unos 13 segundos.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text mediante el codificador Pixtral ViT de 30 capas.
- Soporte de tool calling y function calling (verificable con `tt-model check --tools`).
- Razonamiento multi-paso con modo de esfuerzo alto (`reasoning_effort="high"`).
- Contexto largo de hasta 1M tokens con pool KV copy-on-write de 1,57M tokens.
- Decodificacion especulativa nativa MTP-3 con modo adaptativo MTP-3/1.
- Capacidades MoE con 512 expertos y enrutamiento disperso.
- Servidor compatible con la API de OpenAI en el puerto 20000 (o 8000 en modo directo).
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos de cliente y documentacion de producto sin truncado.
- Analisis de documentos e imagenes: con el codificador Pixtral ViT de 30 capas y pipeline image-text-to-text, es adecuado para extraer informacion de capturas, diagramas o documentos escaneados junto con texto.
- Generacion de codigo asistida con tool calling: el soporte de function calling permite integrarlo en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas.
- Procesamiento de repositorios completos: el contexto de 1M tokens permite analizar codebases extensos o contratos legales largos en una sola pasada.
- Razonamiento agentico multi-paso: el modo de razonamiento alto y el tool calling lo hacen apto para agentes que descomponen tareas y llaman a APIs.
- Despliegue en hardware no-GPU: el bundle bare-metal para QuietBox 2 permite servir el modelo en aceleradores Tenstorrent sin stack Python, util en entornos con requisitos de determinismo o sin GPU NVIDIA.
- Evaluacion comparativa de eficiencia energetica: con datos medidos de potencia whole-board (630-700 W) y eficiencia de hasta 0,736 tok/s/W a B=8, sirve para estudios de coste por token.

## Benchmarks y rendimiento

Rendimiento de servicio medido en QuietBox 2 (2x p300c) con SPEED-Bench low_entropy, sin prefix cache, T=1.0, top_p=1.0, min_p=0.005, top_k=0, reasoning_effort high y 1.024 tokens de salida:

| Concurrencia | E2E agregado (tok/s) | E2E por usuario (tok/s) | Decode por usuario (tok/s) | TTFT p50 (s) | Potencia (W) | Eficiencia (tok/s/W) |
|---:|---:|---:|---:|---:|---:|---:|
| B=1 | 197,6 | 198,5 | 246,8 | 1,01 | 639,1 | 0,309 |
| B=2 | 293,6 | 149,4 | 178,3 | 1,02 | 699,2 | 0,420 |
| B=4 | 398,5 | 102,4 | 118,0 | 1,02 | 679,0 | 0,587 |
| B=8 | 491,7 | 64,6 | 73,0 | 1,03 | 668,3 | 0,736 |

Escalado por longitud de secuencia a B=1:

| Longitud de prompt | Decode (tok/s) | E2E (tok/s) | TTFT p50 (s) | Potencia (W) |
|---|---:|---:|---:|---:|
| 1K | 294,3 | 280,2 | 0,168 | 669,6 |
| 2K | 256,5 | 240,6 | 0,257 | 679,5 |
| 8K | 246,2 | 198,4 | 1,005 | 670,6 |
| 16K | 259,5 | 167,9 | 2,140 | 670,6 |
| 32K | 263,6 | 117,8 | 4,805 | 639,8 |
| 64K | 256,3 | 71,7 | 10,206 | 646,9 |
| 128K | 265,7 | 38,6 | 22,456 | 630,1 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: aproximadamente 125 GiB de disco libre (59 GiB de safetensors upstream mas 57 GiB de cache `.ttq` en modo rendimiento; el modo All-BFP8 requiere unos 100 GiB adicionales).
- Hardware objetivo: Tenstorrent Blackhole QuietBox 2 con 2x p300c (4 chips, 480 nucleos Tensix, 128 GiB GDDR6) y KMD >= 2.11.0 sobre Linux x86_64.
- No esta disenado para GPU consumer ni para GPU NVIDIA; requiere el hardware Tenstorrent especificado.
- Despliegue: mediante `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`) o lanzamiento directo con `./run.sh`; servidor compatible con OpenAI.
- Rendimiento: hasta 491,7 tok/s agregados a B=8 en 8K y 294,3 tok/s de decode a B=1 en 1K; TTFT de 0,168 s en 1K y 22,456 s en 128K.
- Relojes: 1.100 MHz en prefill/vision y 1.350 MHz en decode, con pico termico de 65,7 grados C.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, pero no se han facilitado cifras de benchmarks de calidad ni de otros modelos de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La licencia mistral-5-ecosystem-open-weight-license no es una licencia abierta estandar (OSI); es necesario revisar sus terminos antes de uso comercial.
- El bundle esta ligado al hardware Tenstorrent QuietBox 2; no es portable a GPU NVIDIA ni a otros aceleradores sin trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no hay validacion comunitaria extensa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Los resultados de 64K y 128K en la tabla de escalado usan padding sintetico, segun la model card, por lo que no reflejan prompts reales de esa longitud.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El modo de rendimiento usa BFP4 en expertos enrutados, lo que puede introducir perdida de precision frente al modo All-BFP8.
- Requiere aproximadamente 125 GiB de disco y una conversion inicial de unos 90 segundos.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/moconnor/nemochonk-nano-95b-a7b-preview-qb2-regen
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
