# IteraCompute/Qianfan-OCR-MXFP4

## Resumen

Qianfan-OCR-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo baidu/Qianfan-OCR, un modelo de vision-lenguaje (VLM) especializado en inteligencia documental y analisis OCR de extremo a extremo. Lo publica IteraCompute, un tercero independiente, y no Baidu. El objetivo es reducir el peso del modelo para que pueda ejecutarse en GPUs de gama media, manteniendo la precision en las capas sensibles.

El modelo base combina un codificador visual ViT de 24 capas con un decodificador de lenguaje de 36 capas (identificado en la documentacion como basado en Qwen3-4B), unidos mediante un proyector `mlp1.*` y un vocabulario de 153.000 tokens. La cuantizacion MXFP4 con `group_size=32` y busqueda MSE E8M0 reduce el artefacto de 8,83 GiB a 3,86 GiB (-56,3%), permitiendo inferencia en una unica GPU de 6-8 GB.

La relevancia actual es doble: por un lado, la licencia Apache-2.0 y el rendimiento del modelo base en tareas documentales (OmniDocBench v1.5 con 93,12 y OlmOCR con 79,8, segun el autor) lo convierten en una pieza practica para pipelines de extraccion de documentos; por otro, esta es la primera cuantizacion MXFP4 publicada para este modelo, con soporte en vLLM y compatibilidad tanto con NVIDIA (Blackwell nativo, Marlin W4A16 en Ampere/Ada/Hopper) como con AMD ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje: ViT de 24 capas + decodificador de lenguaje de 36 capas + proyector `mlp1.*` |
| Parametros totales | No disponible de forma explicita; la documentacion cita 36 capas en el decodificador (identificado como Qwen3-4B) y 153K tokens de vocabulario |
| Parametros activos | No es MoE |
| Longitud de contexto | 16.384 tokens (valor de `--max-model-len` en los ejemplos de despliegue) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo 32, exponente compartido E8M0 derivado de busqueda MSE con 3 candidatos) en `compressed-tensors`; parte del modelo se mantiene en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (+ `compressed-tensors`), un unico shard de pesos de 4,2 GB en total en el repositorio |

Detalle de la mezcla de precision: de los tensores del modelo, 252 matrices lineales del decodificador estan cuantizadas a MXFP4 (1,80 GiB empaquetados) y 2,06 GiB se mantienen en BF16, incluyendo el `vision_model.*` completo (24 capas), el proyector `mlp1.*`, los `embed_tokens` de 153K, la `lm_head` y 145 capas de normalizacion.

## Arquitectura y entrenamiento

Arquitectura de dos torres: un codificador visual tipo ViT de 24 capas procesa cada imagen o pagina y produce embeddings que el proyector `mlp1.*` adapta al espacio del decodificador de lenguaje. El decodificador es un transformer autorregresivo de 36 capas con salida `image-text-to-text` y un vocabulario de 153.000 tokens.

El modelo base fue desarrollado por Baidu y funciona como VLM especializado en documentos. La version publicada por IteraCompute es una cuantizacion post-entrenamiento (PTQ): no reentrena ni hace ajuste fino, sino que aplica OCP MXFP4 sobre las matrices lineales del decodificador con `group_size=32` y busqueda MSE E8M0 de 3 candidatos para el exponente compartido por grupo. Segun el autor, la reconstruccion de pesos sobre los 997 tensores de salida frente a `baidu/Qianfan-OCR@623bf5d2` tiene un SQNR medio de 18,956 dB (minimo 18,16 dB; RMSE equivalente 11,28%). No se documenta en la informacion disponible informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto e imagen-texto: el modelo recibe una imagen y produce texto transcrito o estructurado.
- OCR de extremo a extremo y parsing de documentos: extraccion de texto, tablas, formulas y estructura de documentos.
- Inteligencia documental: clasificacion e interpretacion de contenido documental.
- Capacidades multilingues en ingles y chino, con tag generico multilingue.
- Formato conversacional (`pipeline_tag: image-text-to-text`) con plantilla de chat.
- No se documentan en la informacion disponible capacidades de vision general, audio, tool calling ni agentes.

## Casos de uso

- Digitalizacion masiva de archivos: extraer texto y estructura de paginas escaneadas en lotes sobre una GPU de 6-8 GB, aprovechando el ajuste de memoria tras la cuantizacion.
- Procesamiento de facturas y recibos: extraer campos clave y tablas de documentos financieros; el rendimiento del modelo base en OmniDocBench (93,12) respalda esta aplicacion.
- Extraccion de tablas y formulas de articulos tecnicos: el modelo base alcanza 79,8 en OlmOCR segun el autor, relevante para corpus cientificos en ingles y chino.
- Pipeline RAG sobre documentacion interna: ingestión de PDFs en un servidor con una unica GPU, produciendo Markdown o texto plano indexable.
- Digitalizacion de documentacion en chino e ingles: util en entornos bilingues por los idiomas declarados.
- Entornos con GPU AMD ROCm: la cuantizacion incluye soporte ROCm documentado por el autor, aplicable a estaciones de trabajo con GPU Radeon o MI.
- Prototipado local: ejecutar en Blackwell nativo (SM100+) o en Ampere/Ada/Hopper con Marlin W4A16 desde vLLM, con `--max-model-len 16384`.

## Benchmarks y rendimiento

La model card cita resultados del modelo base (no de la version cuantizada) atribuidos al autor original:

| Benchmark | Modelo base `baidu/Qianfan-OCR` | Qianfan-OCR-MXFP4 |
|---|---|---|
| OmniDocBench v1.5 | 93,12 | No disponible (dato del modelo base) |
| OlmOCR | 79,8 | No disponible (dato del modelo base) |
| SQNR de reconstruccion de pesos | Referencia BF16 | 18,956 dB de media (min 18,16 dB) |
| RMSE equivalente | Referencia BF16 | 11,28% |

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. El `model-index` del repositorio declara `results: []`.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6 y 8 GB en un unico dispositivo, segun el autor; el artefacto de pesos empaquetados ocupa 3,86 GiB (4,15 GB), y los 2,06 GiB restantes estan en BF16.
- GPU recomendadas:
  - NVIDIA Blackwell (SM100+) con soporte nativo MXFP4.
  - NVIDIA Ampere, Ada o Hopper mediante kernels Marlin W4A16.
  - AMD ROCm (la documentacion del autor declara soporte).
  - Alternativa sin cuantizacion: BF16 original requiere 12-16 GB, segun la tabla del repositorio.
- Cabe en GPU de consumo: si, en una GPU NVIDIA RTX de 6-8 GB o superior, o GPUs AMD compatibles con ROCm. El repositorio menciona RTX como referencia de la gama minima.
- Despliegue: vLLM >= 0.8.5 con `transformers >= 4.53.0` y `compressed-tensors`. El ejemplo de servido del autor usa `--dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90`. No se documenta en la informacion disponible soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Advertencia importante: `max-model-len` en el ejemplo es 16.384; no se documenta una ventana de contexto mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Estado |
|---|---|---|---|---|---|
| Qianfan-OCR-MXFP4 | No disponible (decodificador de 36 capas, 153K vocabulario) | 16.384 | No disponible para la version cuantizada | Apache-2.0 | Publicado (2026-12-28) |
| `baidu/Qianfan-OCR` (BF16, referencia) | No disponible | No disponible | OmniDocBench v1.5: 93,12; OlmOCR: 79,8 | Apache-2.0 | Publicado (upstream) |
| `IteraCompute/Qianfan-OCR-NVFP4` | Misma arquitectura base | Mismo comportamiento | No disponible | Apache-2.0 | Publicado (variante NVFP4) |
| Otras alternativas de la misma tarea | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce degradacion de precision; el SQNR medio indica 18,956 dB y un RMSE del 11,28% frente a BF16. No hay benchmarks publicados de la version cuantizada, por lo que no se puede afirmar que el rendimiento sea identico al modelo base.
- Las particiones sensibles (ViT, proyector, embeddings, lm_head y 145 capas de normalizacion) se preservan en BF16, pero las 252 matrices lineales del decodificador si estan cuantizadas.
- Riesgo de alucinacion y de transcripcion inexacta inherente a modelos VLM, potencialmente amplificado por la cuantizacion; conviene validar en tareas criticas con ground truth.
- Idiomas confirmados: ingles y chino, con tag multilingue sin detalle adicional. No se documenta cobertura de castellano.
- Licencia Apache-2.0 permite uso comercial con las obligaciones de atribucion; debe conservarse la licencia del modelo base `baidu/Qianfan-OCR`.
- Soporte de kernel dependiente del hardware: MXFP4 nativo solo en Blackwell; en Ampere/Ada/Hopper se recomienda Marlin W4A16; en otros backends no se documenta soporte.
- El ejemplo de servido fija `max-model-len 16384`, por lo que no se recomienda procesar documentos que excedan ese presupuesto sin verificar la configuracion.
- No se documentan capacidades de tool calling, agentes, audio ni razonamiento multimodal complejo fuera del parsing documental.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IteraCompute/Qianfan-OCR-MXFP4
- Modelo base: https://huggingface.co/baidu/Qianfan-OCR
- Variante NVFP4: https://huggingface.co/IteraCompute/Qianfan-OCR-NVFP4
- Coleccion de cuantizaciones: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Proyecto `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Sitio de IteraCompute: https://iteracompute.com/
- Notebook de reproduccion (Colab): https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/46_colab_qianfan_ocr_nvfp4_mxfp4.ipynb
