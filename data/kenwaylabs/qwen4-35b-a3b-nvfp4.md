# kenwaylabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización comunitaria en formato NVFP4 del modelo Qwen4-35B-A3B, desarrollado por kenwaylabs y publicado bajo licencia Apache-2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen con arquitectura multimodal image-text-to-text, orientado a generación de texto, razonamiento y comprensión de imágenes. Esta versión cuantizada reduce el peso de los expertos enrutados, la atención, la atención lineal y el experto compartido a NVFP4, de modo que la inferencia lee 3,2 GB de pesos por token en lugar de 6,7 GB en BF16.

La relevancia de esta ficha radica en que se trata de una cuantización agresiva a 4 bits en formato NVFP4 (empaquetado como compressed-tensors de 8 bits en el repo), pensada para maximizar el rendimiento en lotes pequeños y en hardware con memoria limitada, como la Jetson AGX Thor empleada en las mediciones del autor. El repositorio ocupa 44,9 GB y declara 56.823.261.843 parámetros totales en safetensors, aunque el nombre comercial del modelo base indica 35B totales y 3B activos.

El modelo conserva intactos el router, los embeddings, el `lm_head`, la capa MTP y el codificador de visión respecto a la versión BF16, y mantiene la tabla n-gram en FP8 original de Qwen. Es una cuantización no oficial, no afiliada a Qwen, y el autor solo ha validado texto en una única máquina y hasta 32K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y capa MTP (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (safetensors); el nombre del modelo base indica 35B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Validado hasta 32K en las pruebas del autor; contexto máximo del base no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, atención, atención lineal y experto compartido); tabla n-gram en FP8; router, embeddings, lm_head, capa MTP y visión en BF16 sin cambios |
| Idiomas soportados | No disponible (solo se probaron inglés y alemán en la calibración y evaluación) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención lineal y una capa MTP (multi-token prediction), según los tags `qwen4_moe` y la descripción del autor. La cuantización se realizó con llm-compressor y compressed-tensors, calibrando sobre 512 conversaciones (256 en inglés de ultrachat_200k y 256 en alemán de oasst2), con cada experto expuesto a todos los tokens de calibración. Se cuantizaron a NVFP4 los expertos enrutados, la atención, la atención lineal y el experto compartido; el resto de componentes se copió sin cambios desde la release BF16. La receta completa está en `recipe.yaml`.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo RLHF o DPO. El autor menciona que la decodificación especulativa con MTP no se ha probado todavía en esta cuantización. La tabla n-gram de Qwen se mantiene en FP8 y puede descargarse a disco (`disk_offload`) para no ocupar VRAM.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Qwen4.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con codificador de visión intacto en BF16.
- Soporte de tool calling y function calling, con parser `qwen4` en vLLM y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso mediante el reasoning parser `qwen4` (etiquetas think).
- Capacidades multilingües del modelo base; en esta cuantización solo se validaron inglés y alemán.
- Decodificación especulativa MTP disponible en la arquitectura, aunque no probada en esta versión.
- Inferencia con caché KV en FP8 y indexador KV en FP8 vía configuración de vLLM.

## Casos de uso

- Despliegue en hardware de borde con memoria limitada: la cuantización NVFP4 reduce la lectura de pesos a 3,2 GB por token, lo que permite ejecutar el modelo en una Jetson AGX Thor con 21,3 GiB de VRAM (con la tabla n-gram en disco) y obtener 53,2 tok/s con una petición.
- Servicio de chat multi-turno en producción: con `--max-num-seqs 128` y caché KV en FP8, el modelo alcanza 376,5 tok/s de salida con 32 peticiones concurrentes, adecuado para atención al cliente automatizada con prompts de 1.024 tokens.
- Asistentes con acceso a herramientas: el soporte de tool calling y el parser `qwen4` permiten integrar el modelo en pipelines de agentes que consultan APIs o bases de datos.
- Procesamiento de documentos con imágenes: al conservar el codificador de visión, puede usarse para extracción de información de capturas, formularios o gráficos combinados con texto.
- Razonamiento con modo thinking: el reasoning parser permite separar la cadena de razonamiento de la respuesta final en aplicaciones de análisis técnico o resolución de problemas.
- Prototipado e investigación en cuantización: al publicarse la receta (`recipe.yaml`) y comparativas frente a otras cuantizaciones, sirve como referencia para estudiar el impacto de NVFP4 en modelos MoE multimodales.
- Traducción y generación en inglés y alemán: la calibración bilingüe y las métricas de acuerdo con BF16 (87,9% en inglés, 85,4% en alemán) respaldan su uso en estos idiomas, aunque con cautela por la degradación observada.

## Benchmarks y rendimiento

El autor publica métricas de velocidad y de acuerdo de siguiente token con BF16 en Jetson AGX Thor, con los mismos flags de vLLM y sin decodificación especulativa. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | NVFP4 (este) | NVFP4-FP8-Attn | RadixArk NVFP4 (solo expertos) |
|---|---|---|---|
| Tok/s de salida, 1 peticion | 53,2 | 48,2 | 38,9 |
| Tok/s de salida, 32 peticiones | 376,5 | 357,7 | 348,3 |
| Mismo siguiente token que BF16, ingles | 87,9% | 91,8% | 92,3% |
| Mismo siguiente token que BF16, aleman | 85,4% | 89,2% | 89,7% |

Las cifras de velocidad provienen de `vllm bench serve` con prompts aleatorios de 1.024 tokens. Las filas de acuerdo comparan cada posición de token de 400 conversaciones reservadas con la elección top de BF16.

## Requisitos de hardware

- VRAM estimada: 21,3 GiB de pesos en GPU con `disk_offload` activado para la tabla n-gram de 20,5 GB; sin offload, la tabla n-gram añade 20,5 GB adicionales.
- GPU recomendadas: Jetson AGX Thor (hardware de las mediciones), así como GPUs con soporte NVFP4 y al menos 24 GB de VRAM para el modelo con offload.
- Cabe en GPU de consumo: no confirmado; el requisito de 21,3 GiB más caché KV y activaciones supera los 24 GB de una RTX 4090 en configuraciones amplias, por lo que no se garantiza en consumer GPU.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (Qwen4 aún no está en una release estable de vLLM); compatible con transformers y compressed-tensors. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,2 tok/s con una petición y 376,5 tok/s con 32 peticiones en Jetson AGX Thor, con caché KV en FP8 y `max-num-seqs 128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s, 1 peticion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kenwaylabs/Qwen4-35B-A3B-NVFP4 | 56,8B totales, 3B activos | 32K validado | 53,2 | Apache-2.0 | Hugging Face |
| kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn | 56,8B totales, 3B activos | 32K validado | 48,2 | Apache-2.0 | Hugging Face |
| RadixArk NVFP4 (solo expertos) | 56,8B totales, 3B activos | no disponible | 38,9 | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes citadas por el autor; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria no afiliada a Qwen; no cuenta con el respaldo oficial del equipo de Qwen.
- Solo se probó texto, en una única máquina y hasta 32K de contexto; el rendimiento multimodal y en contextos mayores no está validado.
- La decodificación especulativa con MTP no se ha probado en esta cuantización.
- Degradación medible frente a BF16: el siguiente token coincide en un 87,9% en inglés y un 85,4% en alemán, lo que implica riesgo de divergencia acumulada en generaciones largas.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta versión.
- Idiomas validados limitados a inglés y alemán; el comportamiento en castellano u otros idiomas no está documentado.
- Requiere una imagen de vLLM específica (`vllm/vllm-openai:qwen4`) porque Qwen4 no está en una release estable, lo que complica el despliegue en producción.
- La tabla n-gram de 20,5 GB debe descargarse a disco si se usa `disk_offload`; sin ello, el consumo de memoria crece significativamente.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
- Variante NVFP4-FP8-Attn: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
