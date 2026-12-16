# Acro748/Qwen4-35B-A3B-Huihui-Multilingual-Langleak-NVFP4-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-Huihui-Multilingual-Langleak-NVFP4-MXFP8-Basalt es un empaquetado cuantizado y fusionado (merge) de un modelo derivado de la familia Qwen4-35B-A3B, publicado por el usuario Acro748 en Hugging Face. Parte de `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`, una variante del modelo oficial Qwen4-35B-A3B a la que se ha aplicado un parche de abliteration en las capas 3 a 31 para reducir los rechazos del modelo. Sobre esa base se han fusionado dos LoRA (una de corrección multilingüe y otra de corrección de fuga de idioma, denominada langleak-fix) y se ha cuantizado con el formato propietario Basalt.

El modelo es de tipo MoE (Mixture of Experts) con 35B de parámetros totales y 3B activos, lo que lo sitúa en la categoría de modelos eficientes en inferencia. El pipeline declarado es image-text-to-text, por lo que se orienta a tareas multimodales con entrada de imagen y texto. La cuantización emplea NVFP4 en los expertos enrutados, MXFP8 en los bordes de las capas 0-3 y 36-39, proyecciones densas en Q8_0, cabeza int8 y capas MTP (multi-token prediction) nativas, junto con un drafter DFlash2 para decodificación especulativa.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el formato Basalt es propietario y no está integrado en los runners estándar (vLLM, llama.cpp, Ollama), y no se publican benchmarks de capacidad (MMLU, HumanEval, GSM8K). Los únicos datos de calidad son métricas de fidelidad de cuantización (KLD frente al modelo BF16 de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B, con atención lineal en 190 módulos y capas MTP nativas |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | 3B (3 mil millones) |
| Longitud de contexto | no disponible en la información proporcionada (la suite de calidad usa max_context=65536 y `--kv nvfp4 256k`, lo que sugiere soporte de hasta 256k con KV cache cuantizada NVFP4) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (bordes de capas 0-3 y 36-39), Q8_0 (proyecciones densas), int8 (cabeza), E4M3 (hyper-connections) |
| Idiomas soportados | no disponible (etiqueta "multilingual"; el componente langleak-fix declara 0% de fuga a otros idiomas en pruebas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (pack propietario `.basalt`, 20 secciones, 47.7 GB totales en el repo) |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parámetros totales con 3B activos por token, derivado de Qwen4-35B-A3B. La arquitectura incluye atención lineal en 190 módulos (proyecciones `in_proj_qkv/z/a/b/out_proj` más q/k/v/o indexadas), capas MTP (multi-token prediction) nativas y un drafter DFlash2 para decodificación especulativa. El parche de abliteration se aplicó en las capas 3 a 31 y se verificó como idempotente byte a byte antes de la fusión.

La cadena de fusión parte de `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated` y aplica dos LoRA: `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (solo `lm_head`, escala 1.0) y la LoRA langleak-fix de Baguvics (PEFT original, r=16, alpha=16, escala 1.0). No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización usa NVFP4 en expertos enrutados, MXFP8 en los bordes de las capas 0-3 y 36-39, Q8_0 en proyecciones densas, int8 en la cabeza y E4M3 en hyper-connections. Los artefactos del tokenizer provienen del layout raíz oficial de Huihui y difieren de los del repositorio Heretic, lo que introduce un factor de confusión en comparaciones entre repositorios.

## Capacidades

- Generación de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto) según el pipeline declarado.
- Capacidad multilingüe declarada, con un componente langleak-fix que elimina la fuga a otros idiomas (0% en pruebas según el autor).
- Decodificación especulativa mediante capas MTP nativas y drafter DFlash2.
- Comportamiento "abliterated": reducción de rechazos en las capas 3-31, lo que permite respuestas a peticiones que el modelo base rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente multimodal de bajo coste: el modelo procesa imágenes y texto con solo 3B parámetros activos, lo que reduce el coste por token en despliegues de atención al cliente con capturas o documentos escaneados.
- Generación de descripciones de imágenes en varios idiomas: el componente multilingüe y el langleak-fix permiten generar captions y respuestas en el idioma del usuario sin fugas a otros idiomas.
- Investigación sobre abliteration y seguridad: el parche en las capas 3-31 lo convierte en un caso de estudio para medir el efecto de la abliteration sobre la fidelidad de cuantización (KLD 0.1524 frente a BF16).
- Evaluación de pipelines de cuantización NVFP4/MXFP8: el pack incluye métricas de fidelidad (KLD, same top-1, PPL ratio) que sirven para validar técnicas de cuantización mixta en modelos MoE.
- Despliegue en entornos con VRAM limitada: con 3B parámetros activos y cuantización NVFP4, el modelo puede ejecutarse en GPUs de gama alta consumer si el runtime Basalt está disponible.
- Generación de código y matemáticas: no hay benchmarks que lo confirmen; solo es adecuado si se valida empíricamente en el caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son métricas de fidelidad de cuantización frente al Qwen4 BF16 de referencia (`ref_qwen4_35b.safetensors`, role=assistant, top=256, max_context=65536, boot=2000, `--kv nvfp4 256k`; 417 conversaciones / 205.459 filas):

| Pack | KLD mean | median | p99.9 | max | same top-1 | PPL ratio |
|---|---|---|---|---|---|---|
| Huihui + Multi + Langleak | 0.1524 ± 0.0067 | 0.00230 | 4.97 | 12.79 | 89.94% | 1.1500 |

Filas de contexto de la línea Heretic con la misma suite: NVFP4 uniforme 0.1292 / 91.31%; MXFP8 en bordes 0-3 y 36-39 0.1271 / 91.34%. Estos valores miden la degradación por cuantización, no la calidad del modelo en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 47.7 GB en formato Basalt; los expertos suman 21.139.423.232 B tras el repack MXFP8 y `hc_fp8` 353.740.800 B incluyendo filas MTP. Con 3B parámetros activos, la VRAM efectiva en inferencia depende del runtime y del offload de expertos.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pack (47.7 GB), encaja en A100 80GB, H100 80GB o H200; en consumer requeriría offload o cuantización adicional.
- Cabe en consumer GPU: no confirmado; el pack completo de 47.7 GB no cabe en RTX 4090 (24 GB) sin offload.
- Opciones de despliegue: el formato Basalt es propietario y la librería declarada es `basalt`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Huihui-Multilingual-Langleak-NVFP4-MXFP8-Basalt | 35B totales / 3B activos | no disponible (suite usa 65536) | KLD 0.1524, same top-1 89.94% frente a BF16 | Apache 2.0 | Hugging Face, formato Basalt propietario |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face, safetensors |
| Qwen/Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | no disponible | referencia BF16 de la suite | Apache 2.0 | Hugging Face |
| Packs Heretic de la línea Qwen4 (mencionados en la model card) | 35B totales / 3B activos | no disponible | KLD 0.1292 (NVFP4 uniforme) / 0.1271 (MXFP8 bordes) | no disponible | repositorios companion de Acro748 |

## Limitaciones y advertencias

- Sesgos conocidos: la abliteration en capas 3-31 elimina rechazos de seguridad, lo que aumenta el riesgo de generar contenido dañino o no filtrado; no se documentan evaluaciones de seguridad.
- Riesgo de alucinación: no se han publicado benchmarks de capacidad; la fidelidad de cuantización (same top-1 89.94%) implica que aproximadamente un 10% de las predicciones top-1 difieren del modelo BF16.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada de forma explícita; el tokenizer proviene del layout Huihui y difiere del de Heretic, lo que invalida comparaciones cruzadas directas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base y de las LoRA fusionadas debe verificarse por separado.
- Caveat de producción: el formato Basalt es propietario y la librería `basalt` no es estándar; sin runtime compatible no se puede desplegar en infraestructura habitual. El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.
- El pipeline image-text-to-text no está respaldado por benchmarks de visión en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Acro748/Qwen4-35B-A3B-Huihui-Multilingual-Langleak-NVFP4-MXFP8-Basalt
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
