# dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8

## Resumen

El modelo `dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8` es una cuantización en FP8 del checkpoint Qwen/Qwen4-35B-A3B, publicada por el usuario dakeldani en Hugging Face el 28 de diciembre de 2026. Se trata de un modelo de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, según se desprende de la nomenclatura del checkpoint base, y está orientado a tareas de generación de texto y de razonamiento sobre entradas mixtas de imagen y texto (`image-text-to-text`).

El problema que resuelve esta publicación es la reducción de huella de memoria del modelo base mediante cuantización a punto flotante de 8 bits (FP8), lo que facilita su despliegue en hardware con menor memoria VRAM manteniendo el formato de serialización `safetensors` y la compatibilidad con `transformers`. Es relevante ahora porque permite ejecutar un MoE de este tamaño en GPUs profesionales de la generación anterior a la que requeriría el modelo en bf16.

La ficha se elabora a partir de la información disponible en el repositorio de Hugging Face; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según el identificador `qwen4_moe` del repositorio |
| Parametros totales | 35.000 millones (indicado en el nombre del modelo) |
| Parametros activos | 3.000 millones (indicado en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (cuantización a 8 bits en punto flotante) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Mixture of Experts (MoE), un tipo de transformer en el que cada capa de atención o de feed-forward activa únicamente un subconjunto de expertos por token, lo que reduce el coste computacional por token activo. El checkpoint base, Qwen/Qwen4-35B-A3B, presenta 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, una proporción típica de los MoE modernos (activa en torno al 8,6 % del total).

Sobre el entrenamiento no se dispone de información detallada en el repositorio: no constan datos sobre número de tokens, composición del dataset, proceso de alineación (RLHF, DPO) ni innovaciones técnicas específicas del modelo base. La contribución de este repositorio concreto es la cuantización a FP8 de los pesos del modelo base, realizada sin indicar en la información disponible qué método de cuantización se ha aplicado (por ejemplo, per-tensor, per-channel o block-wise) ni si se ha verificado la degradación de calidad resultante.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational`.
- Procesamiento conjunto de imagen y texto (`image-text-to-text`), lo que habilita tareas de comprensión multimodal de entrada (descripción de imágenes, respuesta a preguntas visuales).
- Razonamiento y matemáticas, en la medida en que el modelo base los soporte; no se dispone de detalles específicos.
- Generación de código y soporte de tool calling: no se indica explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no se indica explícitamente.
- Capacidades multilingües: no disponibles; el campo de idiomas del repositorio está vacío.
- Capacidades especiales (modo thinking, visión, audio): el modelo declara `image-text-to-text`, por lo que la visión está presente en el pipeline; no se confirma modo thinking ni audio.

## Casos de uso

- Despliegue en servidores con VRAM limitada: al estar cuantizado a FP8 en lugar de bf16, el checkpoint puede cargarse en GPUs que con el modelo base requerirían más memoria, manteniendo la precisión de 8 bits.
- Comprensión de documentos con imágenes: el modelo acepta entradas `image-text-to-text`, lo que permite extraer información de capturas, gráficos o diagramas acompañados de instrucciones en texto.
- Chat conversacional con contexto largo: útil en atención al cliente automatizada o asistentes internos, siempre que el contexto real se verifique (no disponible en esta ficha).
- Prototipado de aplicaciones multimodales: integración rápida mediante `transformers` y `safetensors` en entornos de investigación o demos de Hugging Face Spaces, dado que el formato es estándar y no requiere conversión.
- Experimentación con arquitecturas MoE: el modelo sirve como referencia práctica para estudiar el comportamiento de un MoE de 35B/3B activos cuantizado en FP8 frente a su versión bf16.
- Evaluación de degradación de cuantización: comparar salidas del checkpoint FP8 con el modelo base Qwen4-35B-A3B para medir pérdida de calidad por cuantización en tareas concretas.
- Fine-tuning o adaptación LoRA: si la compatibilidad con PEFT se verifica, el checkpoint FP8 puede servir de base para ajustes ligeros en dominios específicos; no obstante, el entrenamiento sobre pesos FP8 suele requerir de-cuantizar o técnicas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Como referencia orientativa, 35.000 millones de parámetros en FP8 suponen aproximadamente 35 GB solo de pesos, más overhead de activaciones y KV cache; el dato exacto debe medirse en la propia máquina.
- GPU recomendadas: no disponibles en el repositorio. Para cargar el checkpoint completo en memoria se necesitan GPUs con más de ~40 GB de VRAM (por ejemplo, A100 80 GB o H100 80 GB), o bien H200/B200 si se requiere más margen.
- Consumo en GPU consumer: con 35 GB de pesos en FP8, las RTX 4090 (24 GB) y RTX 5090 (32 GB) no pueden cargar el checkpoint completo en una sola tarjeta; sería necesario sharding multip-GPU o cuantizaciones adicionales (por ejemplo, a 4 bits).
- Opciones de despliegue: `transformers` y, en principio, servidores compatibles con `safetensors` (vLLM, TGI, SGLang) siempre que la cuantización FP8 esté soportada; no se confirma en la información disponible. El repositorio tiene la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8 | 35B / 3B | no disponible | Apache 2.0 | Gated en HF | Cuantización FP8 de Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | Apache 2.0 | HF | Modelo base en bf16/fp16 |
| Otros modelos FP8 equivalentes | no disponible | no disponible | no disponible | no disponible | Sin datos |

No se dispone de información adicional sobre modelos comparables publicados en la misma fecha o con la misma configuración; la comparativa completa no está disponible.

## Limitaciones y advertencias

- La cuantización a FP8 puede introducir degradación en tareas sensibles a precisión numérica (matemáticas, código, razonamiento matemático); no se han publicado evaluaciones que cuantifiquen esta pérdida.
- El acceso al repositorio está restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar el modelo.
- No se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe; en particular, no consta un soporte optimizado para castellano.
- No se dispone de información sobre la longitud de contexto real, lo que limita la planificación de aplicaciones que dependan de ventanas largas.
- No se han publicado resultados de benchmarks oficiales, por lo que cualquier afirmación de rendimiento es provisional.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede arrastrar condiciones propias de su licencia y del acuerdo alojado en el modelo original; conviene revisar ambas antes de producción.
- Riesgo de alucinación inherente a modelos de lenguaje generativos; no se han publicado evaluaciones específicas para este checkpoint.
- El campo de parámetros del repositorio está marcado como "unverified"; no se debe inferir el tamaño de los pesos ni la VRAM a partir de esa cifra.
- El tamaño total del repositorio es de 61,0 GB, mayor que la estimación de 35 GB de pesos FP8, lo que sugiere archivos adicionales (tokenizer, configuraciones o posibles duplicados); conviene verificar el contenido antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper del modelo base: no disponible en la información proporcionada.
- Blog o demo del modelo base: no disponible en la información proporcionada.
- Repositorio de código: no disponible en la información proporcionada.
