# asf0/MiniCPM-V-4.7-35B-A3B-GSQ-W4A16

## Resumen

MiniCPM-V-4.7-35B-A3B-GSQ-W4A16 es una cuantizacion mixta de precision del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario asf0 en Hugging Face. Se trata de una derivada cuantizada mediante compressed-tensors en formato pack-quantized, disenada para funcionar directamente en vLLM upstream (NVIDIA con kernels Marlin, AMD ROCm y GPUs de memoria unificada) sin requerir operadores personalizados.

El modelo base es un modelo de arquitectura híbrida MoE con 40 capas, 256 expertos enrutados mas un experto compartido, torre de vision SigLIP y una combinacion de Gated DeltaNet y Gated Attention. La cuantizacion reduce el checkpoint BF16 de 66 GB a 23,9 GB (21,21 GiB en vLLM stock), lo que permite ejecutarlo en una unica GPU de 24 GB, manteniendo los pesos de vision (vpm) y del merger en BF16.

Su relevancia actual radica en que ofrece una alternativa de despliegue en hardware de consumo con calidad cercana a FP8 oficial: en GSM8K emparejado obtiene 242/250 (96,8 %), igualando exactamente a la version FP8, y reduce la divergencia KL (BOS-KLD) un 62,1 % respecto a la version v1 de la propia cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: Gated DeltaNet + Gated Attention, 40 capas, torre de vision SigLIP (vpm) |
| Parametros totales | no disponible (el nombre indica 35B, dato no verificado en la model card) |
| Parametros activos | no disponible (el nombre indica A3B, dato no verificado en la model card) |
| Longitud de contexto | 262.144 tokens (valor de `--max-model-len` en el ejemplo de vLLM) |
| Tipos de cuantizacion | W4A16-g32 (uint4b8, expertos MoE enrutados), W8A16-g128 (backbone denso y 3 capas MoE), pesos de vision y merger en BF16 |
| Idiomas soportados | no disponible (el calibrado usa datos en inglés, francés y español, pero no se declara la lista de idiomas soportados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors (pack-quantized), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base combina Gated DeltaNet con Gated Attention en 40 capas, con 256 expertos enrutados y un experto compartido por capa MoE, mas una torre de vision SigLIP para entrada de imagenes. La cuantizacion se aplica en tres etapas: primero, GPTQ dinamico con suavizado SwiGLU sobre 256 secuencias de 1024 tokens multicampo (WikiText-103, codigo Python, GSM8K, Wikipedia en francés y español) para los 40 × 256 expertos enrutados a W4A16-g32; segundo, un ranking por error relativo de salida normalizado por varianza que promueve las 3 capas MoE mas sensibles (L32, L36, L37; 768 expertos) a W8A16-g128; tercero, un ajuste KL-QAD end-to-end contra logprobs top-64 del profesor BF16 durante 160 pasos, con un bin residual de probabilidad de cola, plegado despues en tensores `weight_scale` BF16 estándar.

Los 250 proyectores lineales densos del backbone de texto se promueven integramente a W8A16-g128. Permanecen en BF16 sin tocar: `vision_tower` (vpm), `merger`/`vit_merger`, `embed_tokens`, `lm_head`, `mlp.gate`, `shared_expert_gate`, y las proyecciones GDN `in_proj_a`/`in_proj_b`.

## Capacidades

- Generacion de texto y razonamiento multimodal con imagenes (pipeline image-text-to-text).
- Modo de razonamiento activable mediante `enable_thinking` en el chat template y el parser de razonamiento `minicpmv`.
- Soporte de tool calling / function calling con el parser `qwen3_coder` en vLLM.
- Decodificacion especulativa compatible mediante DSpark y hasta 4 tokens especulativos.
- Comprension de imagenes con la torre SigLIP conservada en BF16.
- Conversacion multi-turno (tag `conversational`) con ventana de hasta 262.144 tokens.
- Compatible con endpoints compatibles (tag `endpoints_compatible`).
- Cobertura multilingue: no disponible (no se declara lista explicita de idiomas).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas e historial extenso gracias a una ventana de hasta 262.144 tokens, ejecutandose en una sola GPU de 24 GB.
- Analisis de documentos escaneados: combinacion de vision SigLIP en BF16 con razonamiento textual para extraer informacion de facturas, formularios y capturas de pantalla en un entorno desplegado con vLLM.
- Automatizacion de agentes con tool calling: integracion en pipelines de agentes usando `--enable-auto-tool-choice` y el parser `qwen3_coder` de vLLM para invocar APIs y herramientas externas.
- Resolucion de problemas matematicos con razonamiento: activacion de `enable_thinking` para problemas de tipo GSM8K, donde la cuantizacion alcanza 242/250 (96,8 %), igualando la version FP8 oficial.
- Despliegue en equipos de consumo: ejecucion en una GPU de 24 GB (21,21 GiB de VRAM con vLLM stock) o en plataformas de memoria unificada como AMD Strix Halo (Radeon 8060S), con 41,1 tok/s en decodificacion y 2.377 tok/s en prefill segun las mediciones del autor.
- Aceleracion de inferencia con decodificacion especulativa: combinacion con openbmb/MiniCPM-V-4.7-35B-A3B-DSpark para reducir latencia en cualquier GPU mediante `--speculative-config`.
- Generacion de codigo: el calibrado incluye codigo Python y el formato es compatible con vLLM, por lo que puede integrarse en flujos de asistencia a programacion.

## Benchmarks y rendimiento

Evaluacion en vLLM V1 sobre WikiText-2 de validacion (`depth=2048`, con `<bos>`) frente al BF16 de referencia, y GSM8K emparejado codicioso (`n=250`, thinking desactivado):

| Checkpoint | Disco | VRAM (vLLM stock) | BOS-KLD vs BF16 | p95 KLD | Top-1 | Delta masa top-20 | PPL vs BF16 (3,723) | GSM8K emparejado (n=250) |
|---|---|---|---|---|---|---|---|---|
| BF16 de referencia | 66 GB | 72,75 GiB | 0,00000 | 0,0000 | 100,0 % | 0,0000 | 3,723 | — |
| FP8 oficial | 36 GB | 37,73 GiB | 0,00917 | 0,0355 | 96,47 % | +0,0002 | 3,725 (+0,06 %) | 242/250 (96,8 %) |
| GSQ-W4A16 (MoE v2) | 21 GB | 20,28 GiB | 0,05148 | 0,2181 | 92,89 % | +0,0037 | 3,722 (-0,04 %) | 237/250 (94,8 %) |
| GSQ-W4A16 (MoE v4, este modelo) | 23,9 GB | 21,21 GiB | 0,02305 | 0,0997 | 95,11 % | -0,0009 | 3,742 (+0,51 %) | 242/250 (96,8 %) |

En GSM8K emparejado, el resultado es un empate exacto con la version FP8 oficial (McNemar bilateral, p = 1,0000), con +2,0 puntos sobre la version v2. Respecto a v2, reduce BOS-KLD un 55,2 % (62,1 % frente a v1) y el error de cola p95 un 54,3 %.

## Requisitos de hardware

- VRAM estimada: 21,21 GiB en vLLM stock (frente a 37,73 GiB en FP8 y 72,75 GiB en BF16).
- Cabe en una GPU de consumo de 24 GB; no se indican otras GPUs concretas recomendadas.
- Plataformas soportadas: GPUs NVIDIA (kernels Marlin), AMD ROCm y GPUs de memoria unificada.
- Mediciones en AMD Strix Halo (Radeon 8060S) con la imagen `ghcr.io/asf0/strix-vllm:latest`: 41,1 tok/s en decodificacion (+22,7 % sobre vLLM stock) y 2.377 tok/s en prefill (1,99× sobre vLLM stock).
- Opciones de despliegue: vLLM upstream (comando `vllm serve` con `--max-model-len 262144`); compatible con transformers; con la imagen personalizada de libstrix para Strix Halo.
- Opciones de aceleracion: decodificacion especulativa con DSpark (4 tokens); ajustes de backend (TRITON_ATTN) y cuantizacion KV (int8_per_token_head) en Strix Halo.

## Comparativa con modelos similares

| Modelo | Tamano en disco | VRAM (vLLM) | BOS-KLD vs BF16 | GSM8K (n=250) | Licencia |
|---|---|---|---|---|---|
| openbmb/MiniCPM-V-4.7-35B-A3B (BF16) | 66 GB | 72,75 GiB | referencia | — | Apache 2.0 |
| MiniCPM-V-4.7-35B-A3B-FP8 | 36 GB | 37,73 GiB | 0,00917 | 242/250 (96,8 %) | Apache 2.0 |
| GSQ-W4A16 MoE v2 | 21 GB | 20,28 GiB | 0,05148 | 237/250 (94,8 %) | Apache 2.0 |
| GSQ-W4A16 MoE v4 (este modelo) | 23,9 GB | 21,21 GiB | 0,02305 | 242/250 (96,8 %) | Apache 2.0 |

Todas las alternativas comparadas son derivados o variantes del mismo modelo base; no se dispone de comparativas con modelos de otros desarrolladores.

## Limitaciones y advertencias

- El dato de 35B totales y A3B activos proviene del nombre del modelo y no esta verificado en la model card; el alcance del recuento de parametros no esta verificado.
- El calibrado de la cuantizacion usa datos en inglés, francés y español; no se declara la lista de idiomas soportados ni el rendimiento en idiomas no cubiertos.
- La cuantizacion introduce una perdida de PPL del +0,51 % frente al BF16 (3,742 frente a 3,723) y un Top-1 de 95,11 % frente a 100 % del BF16.
- No se han publicado datos de sesgos ni de tasas de alucinacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero la derivada hereda la licencia del modelo base (OpenBMB, Apache 2.0).
- El uso de decodificacion especulativa requiere cargar un modelo adicional (DSpark), lo que aumenta los requisitos de memoria.
- La compatibilidad completa con vLLM se declara para la version upstream; se requiere una imagen personalizada para las mejoras de rendimiento en AMD Strix Halo.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/MiniCPM-V-4.7-35B-A3B-GSQ-W4A16
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Repositorio libstrix: https://github.com/asf0/libstrix
- Imagen de contenedor Strix vLLM: https://ghcr.io/asf0/strix-vllm:latest
