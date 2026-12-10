# Lucasgitguy-co/Olmicro-275M-Sentiment

## Resumen

Olmicro-275M-Sentiment es un modelo de lenguaje causal en inglés derivado de allenai/olmicro-275m-base, publicado por Lucasgitguy-co. Su propósito es muy concreto: clasificar el sentimiento de una reseña corta generando un único token, ` positive` o ` negative`, tras el prefijo exacto `Review: {texto}\nSentiment:`. No es un modelo conversacional ni un asistente general; es un clasificador de sentimiento implementado como predicción de siguiente token sobre una arquitectura de lenguaje completa.

El ajuste se realizó localmente en un Apple M4 con 16 GB de memoria unificada y es extremadamente ligero: de los 275.493.760 parámetros del checkpoint, solo se actualizaron 1.280, correspondientes a las dos filas de 640 valores de la cabeza de salida asociadas a los tokens ` positive` y ` negative`. El resto de los pesos permanece idéntico al checkpoint base. El entrenamiento consistió en 96 pasos de optimizador (12 épocas, batch de 16, AdamW con learning rate 0.003 y semilla 29) sobre 128 reseñas sintéticas balanceadas.

Su relevancia es fundamentalmente práctica y de ingeniería: demuestra cómo convertir un modelo base pequeño en una tarea de clasificación binaria con un coste de entrenamiento mínimo, y distribuye el resultado en cinco formatos de despliegue (Transformers/Safetensors, MLX, ONNX, OpenVINO IR y GGUF F16) con runners portables verificados contra el checkpoint original. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Olmicro de Ai2, con atención delta con compuerta; requiere atención eager) |
| Parametros totales | 275.493.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 posiciones en el checkpoint Transformers raíz; los runners portables aceptan prompts de 1 a 64 tokens |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (MLX, GGUF F16, constantes OpenVINO); no se distribuyen cuantizaciones de menor precisión |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raíz y MLX), ONNX (model.onnx + weights.bin), OpenVINO IR (model.xml + model.bin), GGUF F16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base de Ai2, un transformer causal con atención delta con compuerta (gated delta attention) que, según la model card, se cargó mediante el fallback de PyTorch de Ai2 para dicha atención. El checkpoint raíz conserva la configuración upstream de 65.536 posiciones de contexto. Los exports portables simplifican la inferencia: aceptan un vector int64 de longitud 64 con padding a la derecha y un escalar int64 `last_index` que selecciona el último token real, y devuelven 100.352 logits de siguiente token.

El post-entrenamiento no modificó el cuerpo del modelo: solo se actualizaron las dos filas de 640 valores de la cabeza de salida correspondientes a los tokens ` positive` y ` negative`, con entropía cruzada de vocabulario completo, AdamW, learning rate 0.003, batch de 16, 12 épocas, 96 pasos de optimizador y semilla 29. El conjunto de entrenamiento son 128 reseñas sintéticas balanceadas generadas a partir de 16 palabras de sentimiento, ocho sustantivos y cuatro plantillas; la evaluación se hizo sobre 24 reseñas escritas individualmente y balanceadas. La receta completa de entrenamiento y exportación está incluida en el repositorio, con instrucciones para reproducirla sobre la revisión fijada del checkpoint base.

## Capacidades

- Clasificación de sentimiento binaria de reseñas cortas en inglés mediante predicción del siguiente token (` positive` o ` negative`).
- Predicción de siguiente token genérica sobre prompts de 1 a 64 tokens en los runners portables, con salida de 100.352 logits.
- Inferencia en CPU y en Apple Silicon: backends MLX (arrays nativos), ONNX Runtime, OpenVINO (evaluador de referencia) y un runner NumPy para GGUF.
- Inferencia con contexto largo (hasta 65.536 posiciones) únicamente a través del checkpoint Transformers raíz.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo de chat ni de generación de texto libre fiable: su ajuste está orientado a una única tarea.

## Casos de uso

- Clasificación de reseñas de producto en un pipeline de e-commerce: enviar cada reseña corta con el prefijo `Review: {texto}\nSentiment:` y leer el token predicho para etiquetar automáticamente opiniones positivas o negativas, con un coste de cómputo mínimo.
- Enrutamiento de tickets de soporte: usar el sentimiento detectado para priorizar o derivar quejas a un equipo especializado, aprovechando que el modelo cabe en CPU y no requiere GPU.
- Monitorización de opiniones en encuestas breves: procesar respuestas de una o dos frases en lotes y agregar la proporción de sentimiento por periodo o segmento.
- Despliegue en entornos con recursos limitados: los exports ONNX y OpenVINO permiten ejecutar la inferencia en servidores sin GPU o en dispositivos edge, con un grafo de tamaño reducido.
- Prototipado rápido en Apple Silicon: el export MLX y el runner incluido permiten validar la tarea en un M4 con 16 GB de memoria unificada sin infraestructura adicional.
- Base para investigación sobre ajuste eficiente: al actualizar solo 1.280 parámetros de la cabeza de salida, sirve como caso de estudio reproducible de post-entrenamiento mínimo con receta y datos incluidos.
- Filtrado previo en pipelines de datos: etiquetar grandes volúmenes de reseñas sintéticas o scrapeadas antes de pasarlas a un modelo mayor, reduciendo coste y latencia.

## Benchmarks y rendimiento

Los únicos datos publicados son la evaluación interna del autor sobre 24 reseñas escritas a mano:

| Medida en held-out | Base | Post-entrenado |
|---|---:|---:|
| Token siguiente correcto sobre el vocabulario completo | 6 / 24 | 20 / 24 |
| Correcto restringido a las dos etiquetas | 17 / 24 | 20 / 24 |
| Entropía cruzada media de vocabulario completo | 2,1490 | 0,3422 |

El checkpoint post-entrenado obtuvo 128/128 en sus propios prompts de entrenamiento. No se evaluaron benchmarks de sentimiento más amplios, el rendimiento en contexto largo tras el ajuste ni la calidad de chat de propósito general. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de sentimiento en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en FP32 ocupa aproximadamente 1,1 GB (275 M de parámetros × 4 bytes); en FP16, unos 0,55 GB. Los exports portables son aún más ligeros al no requerir el runtime completo de PyTorch.
- GPU recomendadas: no se requieren; el autor entrenó e infirió en CPU (PyTorch 2.15.0 y Transformers 5.15.1) y en un Apple M4 con 16 GB de memoria unificada.
- Cabe en cualquier GPU de consumo: incluso una GTX 1650 o una iGPU con 2 GB de memoria disponible puede ejecutar el modelo en FP16.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y atención eager; MLX en Apple Silicon; ONNX Runtime; OpenVINO; runner NumPy para GGUF. La compatibilidad con llama.cpp estándar no está verificada y el autor recomienda usar el runner GGUF incluido.
- Latencia y throughput: no disponibles. El repositorio ocupa 3,3 GB e incluye todos los formatos y runners.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmicro-275M-Sentiment | 275 M | 65.536 (raíz); 64 tokens en runners | Clasificación de sentimiento por siguiente token | Apache 2.0 | Hugging Face, 5 formatos |
| allenai/olmicro-275m-base | 275 M | 65.536 | Modelo base de lenguaje | no disponible en la información | Hugging Face |
| Clasificadores de sentimiento tipo DistilBERT | ~66 M | 512 | Clasificación con cabeza dedicada | Apache 2.0 (variantes) | Hugging Face |

La comparación con clasificadores encoder-only dedicados no puede completarse con datos de rendimiento porque el autor no publicó resultados en benchmarks estándar de sentimiento. La diferencia principal frente al modelo base es el ajuste de 1.280 parámetros de la cabeza de salida, que reduce la entropía cruzada media de 2,1490 a 0,3422 en el conjunto de evaluación interno.

## Limitaciones y advertencias

- El ajuste se realizó sobre 128 reseñas sintéticas generadas con 16 palabras de sentimiento, ocho sustantivos y cuatro plantillas; la generalización a dominios y estilos reales no está evaluada.
- El formato de prompt es rígido: `Review: {texto}\nSentiment:`. Usar otro formato degrada la predicción.
- Los runners portables aceptan como máximo 64 tokens; para prompts más largos hay que usar el checkpoint Transformers raíz.
- Solo inglés. No hay soporte multilingüe declarado.
- Riesgo de alucinación y de predicciones erróneas fuera de la distribución de entrenamiento; el modelo no está pensado para generación de texto libre ni para chat.
- No se evaluaron sesgos; al entrenarse con plantillas sintéticas, puede reproducir sesgos léxicos de dichas plantillas.
- La compatibilidad con llama.cpp estándar no está verificada; hay que usar el runner GGUF incluido.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar LICENSE y THIRD_PARTY_NOTICES.md con los avisos del upstream de Ai2.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Olmicro-275M-Sentiment
- Checkpoint base fijado: https://huggingface.co/allenai/olmicro-275m-base/tree/04437a6ce781aa9fbd3063f74d372cf7e1999c06
- Repositorio de entrenamiento de Ai2: https://github.com/allenai/olmicro
