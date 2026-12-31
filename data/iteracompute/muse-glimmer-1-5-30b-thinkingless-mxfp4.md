# IteraCompute/Muse-Glimmer-1.5-30B-Thinkingless-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-Thinkingless-MXFP4 es una cuantización de precisión reducida publicada por IteraCompute sobre el modelo multimodal `Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless`, que a su vez deriva de `meta-models/Muse-Glimmer-1.5-30B`. El modelo original es un modelo de imagen-texto a texto de 30.000 millones de parámetros en arquitectura `MuseGlimmerForConditionalGeneration`, con la variante "Thinkingless" orientada a baja latencia, es decir, sin fase explícita de razonamiento extendido.

El aporte de esta versión es la aplicación del formato OCP MX v1.0 `MXFP4` (`E2M1` con escala compartida potencia de dos `E8M0`, grupo de 32) mediante `compressed-tensors`, lo que reduce el peso de los artefactos de 55,46 GiB en BF16 a 21,04 GiB, un 62,1 % menos. Esto convierte un modelo que requería 2 GPU de 48 GB o una de 80 GB en uno desplegable en una sola GPU de 24-32 GB, incluida la primera generación de Blackwell y aceleradores ROCm compatibles.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B con visión en hardware de consumo de gama alta o en nodos de una sola GPU, manteniendo en BF16 nativo las capas sensibles a la precisión (codificador de visión, proyector, embeddings, `lm_head` y todas las normalizaciones) y cuantizando solo las 416 matrices lineales del decodificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `MuseGlimmerForConditionalGeneration` (codificador de vision + proyector + decodificador de lenguaje) |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM; no se documenta si es el maximo nativo) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1 + E8M0, grupo 32, W4A16) via `compressed-tensors`; codificador de vision, proyector, embeddings, `lm_head` y normas en BF16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 21,04 GiB / 22,59 GB), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de 30B en la arquitectura `MuseGlimmerForConditionalGeneration`, con un codificador de visión, un proyector hacia el espacio del decodificador de lenguaje y un backbone de decodificador de tipo transformer. La variante "Thinkingless" es una versión en espacio de pesos del modelo `Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless` (a su vez derivada de `meta-models/Muse-Glimmer-1.5-30B`) orientada a evitar razonamiento extendido y reducir latencia en generación. No se proporciona información sobre la composición del dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

La intervención de IteraCompute es exclusivamente de cuantización: se convierten 416 matrices lineales del decodificador a MXFP4 (W4A16) con escalas E8M0 compartidas por grupo de 32, mientras que 8,59 GiB de parámetros (codificador de visión, proyector, `embed_tokens`, `lm_head` y normas) permanecen en BF16. La reconstrucción medida de los pesos presenta un SQNR medio de 18,855 dB (mínimo 17,18 dB, equivalente a un RMSE del 11,41 %) medido sobre 1.852 tensores de salida frente a la revisión `325052c2` del modelo base. El repositorio verifica divisibilidad por grupo de 32, formas de escalas E8M0, ausencia de NaN/Inf y sumas SHA256 bit-exactas. Los adaptadores `adapters/` del upstream se excluyen de la exportación fusionada.

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento multimodal: descripción de imágenes, respuesta a preguntas visuales y extracción de información de capturas o documentos.
- Conversación multi-turno con soporte de contexto largo (hasta 32.768 tokens según la configuración de despliegue documentada).
- Generación de código y matemáticas (capacidad heredada del modelo base; no se documentan benchmarks específicos).
- Soporte multilingüe con foco en inglés y chino, más capacidades multilingües generales.
- Modo "thinkingless": generación de respuesta directa sin fase de razonamiento extendida, orientada a baja latencia.
- Compatibilidad con endpoints compatibles con OpenAI (etiqueta `endpoints_compatible`) y despliegue en vLLM.

## Casos de uso

- Atención al cliente multimodal: un chatbot que recibe capturas de pantalla o fotos del pedido y genera respuestas textuales, aprovechando el contexto de 32.768 tokens para mantener historiales largos en una sola GPU de 24-32 GB.
- Extracción de información de documentos: OCR asistido y estructuración de facturas, formularios o tickets a partir de imágenes, usando el codificador de visión en BF16 para no degradar la parte visual.
- Análisis de imágenes en entornos de desarrollo: integración en asistentes de código donde el desarrollador envía una captura de un error de consola o de una interfaz y el modelo propone una corrección.
- Despliegue en edge o estación de trabajo local: ejecución de un modelo multimodal de 30B en una RTX 4090 (24 GB) o RTX 5090 (32 GB) mediante vLLM con `--gpu-memory-utilization 0.92`.
- Moderación y clasificación de contenido visual en pipelines internos: etiquetado de imágenes con coste de memoria reducido un 62,1 % respecto al BF16.
- Investigación en cuantización de modelos multimodales: repositorio de referencia para estudiar el impacto de MXFP4 (W4A16) sobre modelos con codificador de visión, con métricas de SQNR publicadas.
- Asistencia bilingüe inglés-chino en soporte técnico o e-commerce, con envío de imágenes de producto o de errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada vacía (`results: []`). El único dato cuantitativo publicado es la reconstrucción de pesos: SQNR medio de 18,855 dB (mínimo 17,18 dB, RMSE equivalente del 11,41 %) sobre 1.852 tensores.

## Requisitos de hardware

- VRAM para inferencia: el artefacto pesa 21,04 GiB; se necesita adicionalmente espacio para el contexto KV. La model card indica objetivo mínimo de 1 GPU de 24-32 GB con `--gpu-memory-utilization 0.92` y `--max-model-len 32768`.
- GPU recomendadas: NVIDIA Blackwell (nativas MXFP4), GPU AMD con ROCm y aceleradores con soporte de microscaling OCP. El modelo original en BF16 requería 2 GPU de 48 GB o 1 de 80 GB.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más (RTX 4090, RTX 5090, L4 con 24 GB si el contexto se ajusta).
- Opciones de despliegue: vLLM >= 0.8.5 con `transformers >= 4.51.0` y `compressed-tensors`; la librería declarada es transformers. No se documenta soporte de llama.cpp, Ollama ni TGI (el formato MXFP4 con `compressed-tensors` no está en los formatos estándar de esas herramientas).
- Latencia y throughput: no disponibles. La variante "Thinkingless" está diseñada para reducir latencia al omitir razonamiento extendido, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| `IteraCompute/Muse-Glimmer-1.5-30B-Thinkingless-MXFP4` | 30B | 32.768 (segun despliegue) | MXFP4 W4A16, 21,04 GiB | Apache-2.0 | 1 GPU 24-32 GB, vLLM |
| `Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless` | 30B | no disponible | BF16, 55,46 GiB | Apache-2.0 | 2x 48 GB o 1x 80 GB |
| `IteraCompute/Muse-Glimmer-1.5-30B-Thinkingless-NVFP4` | 30B | no disponible | NVFP4 (edicion paralela) | Apache-2.0 | GPU NVIDIA Blackwell / Ada compatible con NVFP4 |
| `meta-models/Muse-Glimmer-1.5-30B` | 30B | no disponible | BF16 | no disponible | requiere GPU de 80 GB |

No se dispone de modelos comparables en la misma categoría con datos de benchmarks publicados que permitan una comparación de rendimiento; la comparación presentada es de huella de memoria, formato y licencia.

## Limitaciones y advertencias

- La cuantización W4A16 introduce pérdida de precisión en las 416 matrices lineales del decodificador (SQNR medio 18,855 dB, mínimo 17,18 dB); no se documenta la degradación de la calidad de salida respecto al BF16.
- No hay benchmarks publicados, por lo que no se puede verificar empíricamente la calidad de la variante "Thinkingless" ni de la cuantización.
- Riesgo de alucinación estándar en modelos de visión-lenguaje de 30B; no se documenta mitigación específica.
- La cobertura multilingüe declarada se concentra en inglés y chino; el soporte de castellano no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` no aparece en la información disponible; conviene verificarla.
- El contexto máximo nativo no está documentado; los 32.768 tokens corresponden a la configuración recomendada de vLLM.
- La cuantización MXFP4 depende de soporte de `compressed-tensors` y de hardware con aceleración de microscaling; en GPUs sin soporte, la dequantización en tiempo de ejecución puede anular la ventaja de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado (31 de diciembre de 2026) sin validación comunitaria.
- Los adaptadores del modelo base se excluyen de esta exportación fusionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-Thinkingless-MXFP4
- Modelo base: https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless
- Modelo upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edición NVFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-Thinkingless-NVFP4
- Organización en Hugging Face: https://huggingface.co/IteraCompute
- Colección de cuantizaciones FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Plataforma de modelos: https://iteracompute.com/models/
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/56_colab_muse_glimmer_1_5_30b_thinkingless_nvfp4_mxfp4.ipynb
- Especificación OCP Micro-MX v1.0: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
