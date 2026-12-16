# IteraCompute/Lumine2-EN-MXFP4

## Resumen

Lumine2-EN-MXFP4 es una cuantización en formato OCP MXFP4 (esquema `mxfp4-pack-quantized` de `compressed-tensors`, con escalas de bloque E8M0 y `group_size=32`) del modelo multimodal LumineResearch/Lumine2-EN, publicada por IteraCompute. Reduce el peso en safetensors de 17,98 GiB (BF16) a 8,53 GiB, un 52,6 % menos de memoria, y está pensada para servir el modelo en vLLM sobre GPUs de consumo de 12-16 GB y sobre aceleradores Blackwell, Ampere, Hopper y AMD ROCm.

El modelo base es de arquitectura híbrida con atención y capas recurrentes Gated DeltaNet (etiqueta `qwen3_5`), con codificador visual y cabezas de decodificación especulativa MTP. Está orientado a agentes generalistas y agentes de juego en tiempo real con control de teclado y ratón, y admite entrada de imagen y texto (`image-text-to-text`) en inglés y chino.

Su relevancia radica en que permite ejecutar un modelo multimodal con capacidades de agente en tiempo real en hardware de consumo, manteniendo en BF16 nativo las partes sensibles (codificador visual, puertas de estado recurrente, embeddings y tensores MTP) para limitar la pérdida de calidad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con capas recurrentes Gated DeltaNet (familia `qwen3_5`), codificador visual y cabezas MTP de decodificación especulativa |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (W4A4 nativo en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper), escalas E8M0 por bloque de 32 elementos; núcleo protegido en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`mxfp4-pack-quantized`), librería vLLM |

## Arquitectura y entrenamiento

El modelo base Lumine2-EN combina bloques de atención con capas recurrentes Gated DeltaNet, un codificador visual (`model.visual.*`, 333 tensores) y cabezas de decodificación especulativa MTP (15 tensores `mtp.*`). La cuantización afecta a 200 matrices del backbone lingüístico: cada bloque de 32 elementos evalúa tres candidatos de exponente E8M0 para minimizar el error cuadrático de reconstrucción, con un SQNR medio de 18,936 dB y mínimo de 18,24 dB (RMSE aproximado del 11,30 %).

Se preservan en BF16 nativo, byte a byte, el codificador visual completo, las 24 puertas de estado recurrente de Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), `embed_tokens`, `lm_head`, las RMSNorm y los 15 tensores MTP. El total protegido en BF16 es de 5,11 GiB, y los tensores cuantizados más escalas ocupan 3,42 GiB. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto (`image-text-to-text`).
- Agente generalista y agente de juego en tiempo real con control de teclado y ratón.
- Razonamiento multi-paso y ejecución de tareas de agente.
- Decodificación especulativa mediante cabezas MTP para reducir latencia.
- Soporte multilingüe limitado a inglés y chino.
- Integración con vLLM y kernels Marlin para W4A16 en Ampere/Ada/Hopper, W4A4 en Blackwell y ROCm en AMD Instinct.
- No se documentan en la información disponible capacidades de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Agente de juego en tiempo real: el modelo recibe capturas de pantalla y emite acciones de teclado y ratón, con la decodificación especulativa MTP reduciendo la latencia por paso para mantener interactividad.
- Copiloto de escritorio: integrado en un asistente local (por ejemplo IteraBot Desktop) que interpreta la pantalla del usuario y responde en inglés o chino con un peso de 8,53 GiB que cabe en GPUs de 12-16 GB.
- Automatización de pruebas de interfaz gráfica: el agente observa la pantalla y ejecuta secuencias de entrada para validar flujos de UI en pipelines de QA.
- Servicio multimodal en GPU de consumo: despliegue con vLLM en RTX 4070 Ti, 4080, 5070 Ti o 5080 para tareas de imagen-texto en producción con un footprint reducido.
- Co-ejecución con cargas gráficas: al liberar unos 9,5 GiB frente a BF16, permite ejecutar el modelo junto a juegos AAA en GPUs de 24-32 GB.
- Despliegue en clúster con AMD Instinct: uso de los kernels ROCm para servir el modelo en infraestructura AMD sin recompilar.
- Evaluación de agentes visuales en investigación: el checkpoint cuantizado permite reproducir experimentos de agentes de juego con menor requisito de memoria que el modelo BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de calidad son de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (matrices lineales) | 18,936 dB |
| SQNR mínimo | 18,24 dB |
| RMSE de reconstrucción | ~11,30 % |
| Peso en safetensors | 8,53 GiB (9,15 GB) |
| Reducción frente a BF16 | 52,6 % |

## Requisitos de hardware

- VRAM de pesos: 8,53 GiB en MXFP4; el modelo BF16 de referencia ocupa 17,98 GiB.
- GPUs de consumo: cabe en 12-16 GB (RTX 4070 Ti, 4080, 5070 Ti, 5080) para servicio dedicado; en 24-32 GB permite co-ejecución con otras cargas.
- GPUs de datacenter: A100, L40S y H100 mediante kernels Marlin W4A16; Blackwell (SM100+) con kernels W4A4 FP4 nativos.
- AMD: Instinct con ROCm.
- Despliegue: vLLM es la librería declarada; no se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Peso | VRAM vs BF16 | SQNR medio | Ecosistemas GPU | Licencia |
|---|---|---|---|---|---|
| Lumine2-EN (BF16) | 17,98 GiB | Referencia | — | 24-32 GB | Apache 2.0 |
| Lumine2-EN-NVFP4 | 8,73 GiB | -51,5 % | 20,469 dB | Blackwell (`group_size=16`) | Apache 2.0 |
| Lumine2-EN-MXFP4 | 8,53 GiB | -52,6 % | 18,936 dB | Blackwell, Ampere/Ada/Hopper Marlin, ROCm | Apache 2.0 |

La variante NVFP4 ofrece mayor SQNR pero está restringida a Blackwell; MXFP4 sacrifica algo de fidelidad a cambio de portabilidad entre NVIDIA y AMD.

## Limitaciones y advertencias

- La cuantización introduce un RMSE de reconstrucción del 11,30 % en las matrices lineales; no hay benchmarks de tarea que cuantifiquen el impacto real en precisión.
- Solo se admiten inglés y chino; no hay soporte documentado de otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft.
- Requiere vLLM con soporte de `compressed-tensors` y kernels Marlin/ROCm; no es directamente usable en runtimes sin ese soporte.
- El recuento de parámetros no está verificado, por lo que no debe inferirse el tamaño del modelo a partir del repositorio.
- El modelo está orientado a agentes de juego y control de entrada; su comportamiento fuera de ese dominio no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Lumine2-EN-MXFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Variante NVFP4: https://huggingface.co/IteraCompute/Lumine2-EN-NVFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- API de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
