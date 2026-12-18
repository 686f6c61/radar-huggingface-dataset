# modularStarEncoder/ModularStarEncoder-finetuned-27

## Resumen

ModularStarEncoder-finetuned-27 es un export intermedio del modelo de recuperación MoSE (ModularStarEncoder) desarrollado en el marco del proyecto MoSE, un trabajo de investigación sobre destilación jerárquica (arXiv:2503.03008) firmado por Andrea Gurioli, Federico Pennino, João Monteiro y Maurizio Gabbrielli. El modelo es un encoder bidireccional de tipo transformer con Grouped Query Attention (GQA) destinado a la extracción de características y a la recuperación de código y texto (feature-extraction y retrieval).

Este export concreto conserva únicamente los primeros 27 bloques transformer de un checkpoint de 36 capas y la cabeza de proyección 3, omitiendo la LayerNorm final del backbone para reproducir el estado intermedio correspondiente. El resultado es un encoder de 803.230.209 parámetros con anchura oculta de 1.024, ventana de contexto de 2.048 tokens y salida de vectores normalizados de 1.024 dimensiones, pensado para generar embeddings de código y consultas en un espacio compartido.

Su relevancia radica en que permite estudiar y utilizar directamente las representaciones de capas intermedias del modelo de recuperación, algo habitualmente oculto en los checkpoints completos. La versión corrige la atención bidireccional en lotes con padding, la serialización de configuración y el manejo de salidas respecto a exports anteriores. Se publica bajo licencia BigCode OpenRAIL-M v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional con Grouped Query Attention (GQA) |
| Parametros totales | 803.230.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m (BigCode OpenRAIL-M v1) |
| Formato de pesos | safetensors (librería transformers, custom_code) |

Datos adicionales de arquitectura recogidos en la model card: 27 bloques transformer, anchura oculta 1.024, anchura intermedia 12.288, 16 cabezas de query y 4 cabezas key-value, RoPE theta 999999.4420358813, dtype almacenado BF16 y tamaño del repositorio de 3,2 GB.

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional con GQA. El export mantiene los primeros 27 bloques del backbone de 36 capas del checkpoint de recuperación, junto con la cabeza de proyección 3, y omite la LayerNorm final para alinear el estado intermedio con el checkpoint original. La proyección se aplica antes del mean pooling sobre el span que va desde el último separador válido hasta el token `<cls>`, ambos inclusive. La normalización original divide cada vector por max(1, su norma L2), y la comparación entre vectores se realiza mediante similitud coseno. La salida es un tensor de tamaño batch × 1.024.

El fine-tuning se realizó con un tamaño de lote de 2.048 muestras contrastivas durante 20.000 pasos de entrenamiento, sobre el dataset SynthCoNL-neardedup. El preentrenamiento y el fine-tuning se llevaron a cabo en 512 GPU NVIDIA Ampere de 64 GB en el supercomputador Leonardo, con un coste aproximado de 450.000 horas de GPU. El trabajo se enmarca en la línea de investigación MoSE (Hierarchical Self-Distillation Enhances Early Layer Embeddings), que estudia cómo la destilación jerárquica mejora las representaciones de capas tempranas. La model card indica que las métricas de recuperación no se han vuelto a medir para esta revisión.

## Capacidades

- Generación de embeddings de código y de texto en un espacio vectorial compartido de 1.024 dimensiones.
- Recuperación de fragmentos de código a partir de descripciones en lenguaje natural y viceversa, mediante similitud coseno.
- Soporte de instrucciones específicas para consultas de texto ("Represent this code description for retrieving supporting snippets of code:") y para consultas de código (nombre del lenguaje en minúsculas).
- Atención bidireccional con GQA, adecuada para tareas de comprensión y representación, no para generación autoregresiva.
- Manejo de lotes con padding mediante máscara de atención y pooling_mask explícita de 2 dimensiones cuando el input contiene separadores literales o se usan inputs_embeds.
- Inspección de pesos de atención cargando con attn_implementation="eager" y output_attentions=True.
- Extracción de estados ocultos sin procesar con output_hidden_states=True.
- No dispone de tool calling, modo thinking, capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Búsqueda semántica de código en repositorios: indexar fragmentos de código con el encoder y recuperar los más relevantes para una consulta en lenguaje natural usando similitud coseno sobre los vectores de 1.024 dimensiones.
- Autocompletado basado en recuperación en IDE: dada una descripción o un fragmento parcial, recuperar funciones o snippets candidatos del proyecto para mostrarlos como sugerencias contextuales.
- Construcción de un índice RAG para documentación técnica: generar embeddings de descripciones y de ejemplos de código para alimentar un sistema de preguntas y respuestas sobre una base de código.
- Detección de código duplicado o casi duplicado: comparar embeddings de funciones para identificar clones semánticos dentro de un mismo repositorio o entre repositorios.
- Clasificación y agrupamiento de fragmentos de código: usar los embeddings como características de entrada para clustering de funciones por temática o para clasificadores downstream.
- Evaluación de la calidad de representaciones intermedias en investigación: al conservar los primeros 27 bloques y exponer estados ocultos, el modelo sirve para estudiar cómo evoluciona la información semántica a lo largo de las capas.
- Filtrado de resultados en pipelines de análisis estático: combinar la recuperación semántica con reglas para priorizar fragmentos relevantes antes de un análisis más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas de recuperación no se han vuelto a medir para esta revisión y remite al paper arXiv:2503.03008 para los benchmarks históricos del modelo completo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,6 GB solo para pesos (803 M de parámetros), más overhead de activaciones; en la práctica, entre 2 y 4 GB según el tamaño de lote y la longitud de secuencia.
- VRAM estimada en FP16/BF16 con lotes grandes: puede requerir 4-8 GB; en cuantización de 8 bits o 4 bits (si se aplica externamente, ya que la model card no documenta cuantizaciones oficiales) bajaría a menos de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM es suficiente (RTX 3060, RTX 4070, RTX 4090); para producción a gran escala, A100 o H100 permiten lotes mucho mayores.
- Cabe en GPU consumer: sí, con holgura en tarjetas de 6 GB o más.
- Opciones de despliegue: transformers con trust_remote_code=True (requiere revisar el código del modelo), PyTorch 2.6.0 y Transformers 4.57.6 como configuración de referencia; también es posible exportar a ONNX o usar frameworks de serving compatibles con encoders, aunque la model card no documenta integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 803 M de parámetros con contexto máximo de 2.048 tokens, la inferencia es ligera comparada con modelos generativos del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModularStarEncoder-finetuned-27 | 803 M | 2.048 | Retrieval / embeddings de código | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder-finetuned (completo) | no disponible (36 capas) | no disponible | Retrieval / embeddings de código | bigcode-openrail-m | Hugging Face |
| CodeBERT | ~125 M | 512 | Embeddings de código | MIT | Hugging Face |
| GraphCodeBERT | ~125 M | 512 | Embeddings de código | MIT | Hugging Face |
| StarEncoder (base de MoSE) | ~800 M (referencia del proyecto) | no disponible | Embeddings de código | bigcode-openrail-m | Hugging Face |

La comparativa con CodeBERT y GraphCodeBERT es orientativa: ambos son encoders mucho más pequeños (aproximadamente 125 M de parámetros) y con contexto de 512 tokens, por lo que el modelo MoSE ofrece mayor capacidad y ventana de contexto, a costa de un mayor coste computacional. El checkpoint completo de ModularStarEncoder-finetuned es el hermano directo de este export, con 36 capas en lugar de 27.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre SynthCoNL-neardedup, los sesgos del dataset de entrenamiento pueden reflejarse en los embeddings.
- Riesgo de alucinación: al ser un modelo de extracción de características y no generativo, no produce texto; el riesgo se traslada a los sistemas downstream que usen sus embeddings.
- Limitación de contexto: la entrada completa no debe superar 2.048 tokens; es necesario truncar el contenido antes de añadir el token `<cls>` y conservar los delimitadores del prompt.
- Restricciones de licencia: BigCode OpenRAIL-M v1 incluye restricciones de uso (use restrictions) que deben revisarse antes de un despliegue comercial; no es una licencia permisiva sin condiciones.
- Caveats de producción: requiere trust_remote_code=True, por lo que conviene revisar el código del modelo antes de habilitarlo; es necesario fijar una revisión concreta del repositorio en el Hub para ambas cargas (tokenizador y modelo).
- Al cambiar de versión hay que recalcular tanto los vectores de consulta como los del corpus, ya que versiones anteriores aplicaban una LayerNorm final y reutilizaban la primera cabeza.
- Un separador ausente es un error; si el input contiene un separador literal o se usan inputs_embeds, hay que pasar una pooling_mask 2D que seleccione explícitamente el span.
- El export omite la LayerNorm final del backbone, por lo que no es intercambiable sin más con el checkpoint completo de 36 capas.
- Idiomas soportados no documentados; el uso principal documentado es en inglés para instrucciones de recuperación de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-27
- Checkpoint base (completo): https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Revisión del checkpoint fuente: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned/tree/4e674c0e12f3bd56b71d639e5b02a1e314a9380c
- Paper MoSE: https://arxiv.org/abs/2503.03008
- Paper del supercomputador Leonardo: https://arxiv.org/abs/2307.16885
- Licencia BigCode OpenRAIL-M v1: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-27/blob/main/LICENSE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/modularStarEncoder/SynthCoNL-neardedup
