# 0xBakeer/TandemLLM-Muse-Glimmer-1.5-30B-EXL3-3.25-H5

## Resumen

TandemLLM Muse-Glimmer-1.5-30B EXL3-3.25-H5 es una cuantización autocualibrada EXL3-SC del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), publicada por el usuario 0xBakeer para su uso con TandemEngine v0.24.0 o superior sobre NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). El pack aplica pesos trellis EXL3 de enteros (K3 a K5, codebook `mul1`, 3,25 bits por peso de media) a los 417 bloques densos del backbone y una cabeza de salida de 5 bits, mientras que los embeddings y la torre de visión ViT-G/14 de 50 capas (809 tensores) permanecen en BF16 exacto dentro del propio repositorio.

El objetivo del pack es maximizar la velocidad de decodificación reduciendo los pesos activos a 11,08 GB, un 25,7 % menos que el checkpoint NVFP4 oficial de Meta (14,91 GB), manteniendo una calidad cercana al BF16 de referencia (WikiText-2 PPL 6,7228 frente a 6,5249; Top-1 del 92,23 % frente a BF16). Se sirve en TandemEngine con 8 carriles concurrentes de 1.048.576 tokens (1M) y pooling de KV paginado, y se acompaña del asistente DFlash-2 de 1,87 GB publicado por Meta para decodificación especulativa.

Es relevante ahora porque demuestra que un modelo multimodal de 30B puede ejecutarse íntegramente en un dispositivo de memoria unificada de 128 GB con contexto de 1M por carril y 8 carriles simultáneos, algo que los checkpoints de precisión estándar no permiten con esa concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de 417 bloques densos + torre de visión ViT-G/14 de 50 capas) con cuantización EXL3 trellis |
| Parametros totales | 8.805.536.640 (metadatos del Hub; el nombre del modelo indica 30B en el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens por carril (1M), con 8 carriles concurrentes en configuración por defecto |
| Tipos de cuantizacion | EXL3-SC trellis entero K3-K5 (`mul1`, 3,25 bits/peso de media) en el backbone; cabeza de salida de 5 bits; embeddings y torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `tandemengine`) |

## Arquitectura y entrenamiento

El modelo base `meta-models/Muse-Glimmer-1.5-30B` es un transformer denso multimodal con una torre de visión ViT-G/14 de 50 capas. Esta ficha corresponde a una cuantización post-entrenamiento (EXL3-SC, autocualibrada) que convierte los 417 bloques densos del backbone a pesos trellis EXL3 enteros con codebook `mul1` y precisión media de 3,25 bits por peso, más una cabeza de salida de 5 bits. Los embeddings (`embed_tokens`) y los 809 tensores de la torre de visión se mantienen en BF16 exacto dentro del repositorio, de modo que no se necesita descargar el modelo base de 60 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de este pack es la cuantización autocualibrada EXL3-SC con verificación de carga bit-exacta (`self_check`, 67 de 67 casos con `rows=64`, `first_diff=None`) y su integración con el asistente DFlash-2 de Meta (1,87 GB, W4A16) para decodificación especulativa con árboles multi-sibling. El pack incluye 13 capas globales NoPE y un pool de KV paginado de 13.312 B/token.

## Capacidades

- Generación de texto conversacional en modo multimodal (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante la torre de visión ViT-G/14 de 50 capas en BF16.
- Razonamiento y matemáticas (el rendimiento en decodificación matemática es notablemente superior al de prosa y código: 114,4 tok/s frente a 51,5 y 34,1 tok/s en C=1 greedy).
- Generación de código.
- Soporte de tool calling y function calling (el perfil NVFP4 oficial obtiene 91/100 en `tool-eval-bench 2.8.0` sobre 69 escenarios).
- Contexto largo de hasta 1M tokens por carril con 8 carriles concurrentes.
- Decodificación especulativa mediante el asistente DFlash-2 con árboles `tree16_12_3`, `tree16_8_3_2_d12` y `tree8_6_1`.
- Restauración de caché de prefijos (4,55x a 6,03x más rápida en TTFT tras churn de 8 slots).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens por carril y 8 carriles concurrentes, lo que permite mantener historiales largos de cliente sin truncamiento y atender a varios usuarios en paralelo en un único DGX Spark.
- Análisis de documentos extensos con imágenes: al combinar la torre de visión ViT-G/14 con contexto de 1M tokens, el modelo puede procesar informes, contratos o manuales técnicos con figuras y tablas en una sola pasada, sin fragmentación.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias, con un throughput de 34,1 tok/s en modo código a C=1 y 323,3 tok/s agregados a C=8.
- Asistentes de razonamiento matemático: el modelo alcanza 126,7 tok/s en modo matemático a C=1 greedy (114,4 tok/s en serving HTTP), lo que lo hace adecuado para tutores o resolutores paso a paso con verificación.
- Procesamiento por lotes de imágenes y texto: la codificación de una imagen PNG de 560×392 tarda 269,7 ms en la torre de visión BF16, con un TTFT HTTP de 1.175 ms, adecuado para pipelines de extracción de información de capturas o formularios.
- Despliegue edge en DGX Spark: el pack carga en 3,9 s en caliente, deja 83,70 GiB libres tras estrés de 8 carriles y permite servir 8 slots a 262k de contexto con 21,91 GiB en reposo y 25,50 GiB tras estrés, lo que facilita ejecutar el modelo junto a otros servicios en el mismo dispositivo.
- Agentes multi-paso con tool calling: la combinación de contexto de 1M, tool calling y decodificación especulativa DFlash-2 permite cadenas de razonamiento largas con llamadas a herramientas sin degradar la latencia.

## Benchmarks y rendimiento

Calidad frente a BF16 (WikiText-2, 50 filas de 2.048 tokens; PPL de referencia BF16: 6,5249; 3 filas de calibración retenidas con 6.141 tokens puntuados):

| Pack | Perfil | Disco / Pesos de decodificación | WikiText-2 PPL (delta) | PPL retenida | KL(A,B) media / mediana / p90 | Top-1 vs BF16 |
|---|---|---|---|---|---|---|
| EXL3-SC 3.25 H5 (este pack) | `muse-glimmer-1.5-30b-exl3-3.25-h5` | 17,61 / 11,08 GB | 6,7228 (+0,1979) | 2,1333 | 0,04442 / 0,01391 / 0,08117 | 92,23 % |
| EXL3-SC 4.00 H6 | `muse-glimmer-1.5-30b-exl3-4.00-h6` | 20,14 / 13,61 GB | 6,5944 (+0,0695) | 2,1292 | 0,02116 / 0,00548 / 0,03569 | 94,82 % |
| NVFP4 oficial | `muse-glimmer-1.5-30b-nvfp4` | 17,43 / 14,91 GB | no medido aquí | no medido aquí | no medido aquí | 91/100 tool-eval-bench |

Velocidad de decodificación y prefill (DGX Spark GB10, TandemEngine v0.24.0, DFlash-2, visión activada):

| Perfil | Clase 1 (256 tok) Plain / Chain-16 | Clase 256 (98k tok) Plain / Chain-16 | C=1 Greedy / Sampled | C=4 Greedy / Sampled | C=8 Greedy / Sampled | Prefill 8k / 32k / 128k |
|---|---|---|---|---|---|---|
| `exl3-3.25-h5` (este pack) | 52,25 / 56,94 ms | 59,11 / 69,12 ms | 73,0 (126,7 math) / 62,3 tok/s | 163,7 / 166,2 tok/s | 281,3 / 260,4 tok/s | 2.175,7 / 2.020,7 / 1.527,7 tok/s |
| `exl3-4.00-h6` | 64,18 / 68,83 ms | 72,18 / 81,04 ms | 54,6 (83,7 math) / 52,7 tok/s | 160,1 / 140,4 tok/s | 249,6 / 243,6 tok/s | 2.093,7 / 1.949,4 / 1.489,6 tok/s |
| `nvfp4` oficial | 72,65 / 74,68 ms | 79,67 / 88,84 ms | 52,4-54,3 / 49,8-55,9 tok/s | 158,5 / 149,6 tok/s | 244,0 / 236,5 tok/s | 3.322,2 / 2.954,3 / 2.101,5 tok/s |

En serving HTTP real de 8 slots (`--parallel 8 --max-len 262144 --kv-pool on --vision on`), el pack alcanza 66,7 tok/s C=1 greedy (114,4 math, 51,5 prosa, 34,1 código), 65,9 tok/s C=1 sampled, 202,2 greedy / 187,7 sampled a C=4 y 323,3 greedy / 304,3 sampled / 305,1 seeded tok/s estables en 8 carriles (105,2-107,5 ms por ronda). La codificación de una imagen de 560×392 tarda 269,7 ms (TTFT HTTP de 1.175 ms). La restauración de caché de prefijos tras churn de 8 slots reduce el TTFT del ancla de 4.096 tokens de 3.766 ms en frío a 625-827 ms en caliente (4,55x-6,03x más rápido).

## Requisitos de hardware

- VRAM/memoria unificada: 11,08 GB de pesos de decodificación activos; 17,61 GB en disco; 21,91 GiB en reposo y 25,50 GiB tras estrés de 8 slots a 262k de contexto; 83,70 GiB libres tras estrés en un DGX Spark de 121,6 GiB utilizables.
- GPU recomendada: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada LPDDR5x, 237,8 GB/s de DRAM). Es el objetivo declarado por el autor.
- ¿Cabe en GPU de consumo? No hay datos publicados para RTX 4090 u otras GPU de consumo; el pack está diseñado para TandemEngine sobre DGX Spark.
- Opciones de despliegue: TandemEngine v0.24.0 o superior (librería `tandemengine`), con TandemApp v0.19.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en 3,9 s en caliente; 52,25 ms por paso en clase 1 (256 tokens) y 59,11 ms en clase 256 (98k tokens) con Chain-16; prefill de 2.175,7 tok/s a 8k, 2.020,7 tok/s a 32k y 1.527,7 tok/s a 128k; decodificación de 73,0 tok/s C=1 greedy y 281,3 tok/s C=8 greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM Muse-Glimmer-1.5-30B EXL3-3.25-H5 (este pack) | 30B (base); 8,8B en metadatos del Hub | 1M por carril, 8 carriles | WikiText-2 PPL 6,7228; Top-1 92,23 %; 73,0 tok/s C=1 greedy | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| TandemLLM Muse-Glimmer-1.5-30B EXL3-4.00-H6 | 30B (base) | 1M por carril | WikiText-2 PPL 6,5944; Top-1 94,82 %; 54,6 tok/s C=1 greedy | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B NVFP4 oficial | 30B (base) | 1M por carril | 91/100 tool-eval-bench; 52,4-54,3 tok/s C=1 greedy; prefill 3.322,2 tok/s a 8k | Apache 2.0 (según el pack) | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B BF16 | 30B (base) | no disponible | WikiText-2 PPL 6,5249 (referencia) | Apache 2.0 (según el pack) | Hugging Face (meta-models) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización a 3,25 bits introduce una degradación medible (PPL +0,1979 frente a BF16, Top-1 del 92,23 %), por lo que en tareas sensibles a la fidelidad conviene valorar el perfil 4.00 H6.
- Limitaciones de contexto o idioma: el contexto de 1M tokens es por carril y requiere pooling de KV paginado; los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base es de `meta-models` y la licencia efectiva depende de la del modelo base.
- Caveats para producción: el pack está diseñado exclusivamente para TandemEngine v0.24.0+ sobre DGX Spark GB10; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI. Requiere el asistente DFlash-2 de Meta (1,87 GB) para la decodificación especulativa, que TandemEngine descarga por su cuenta. El repositorio tiene 0 descargas y 0 likes, y la fecha de creación es 2026-12-19, por lo que no hay validación comunitaria. Los metadatos del Hub indican 8.805.536.640 parámetros de pesos completos, en contradicción con el nombre "30B" del modelo base; conviene verificar el tamaño real antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-Muse-Glimmer-1.5-30B-EXL3-3.25-H5
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Perfil EXL3-4.00-H6: https://huggingface.co/0xBakeer/TandemLLM-Muse-Glimmer-1.5-30B-EXL3-4.00-H6
- NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Colección: https://huggingface.co/collections/0xBakeer/muse-glimmer-15-30b-exl3-sc-for-tandemllm-6b267bceebf8f90a44b796b8
- Repositorio TandemEngine: https://github.com/TandemLLM/TandemEngine
