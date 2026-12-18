# massivetexts/ocsai-1-bge-small

## Resumen

Ocsai 1 BGE-small es un modelo de regresion basado en el encoder BGE-small-en-v1.5 (33,4 millones de parametros) desarrollado por massivetexts. Su tarea es estimar la originalidad de respuestas en ingles a pruebas de usos alternativos (alternate uses), puntuando cada par pregunta-respuesta en una escala de 1 a 5. No es un modelo generativo: es un encoder con una cabeza de regresion lineal y pooling medio enmascarado que devuelve un unico valor numerico por fila.

El modelo se ha ajustado sobre el split de entrenamiento de prompts familiares del estudio Ocsai 1, los mismos datos que el modelo Ocsai 1 T5-base. Su relevancia practica radica en que permite puntuar creatividad de forma automatica en el navegador mediante Transformers.js y ONNX, sin enviar datos a servidores externos, lo que encaja con iniciativas como Open Creativity Scoring. El repositorio ocupa 0,2 GB e incluye pesos en ONNX con variante cuantizada INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (BGE-small-en-v1.5) con pooling medio enmascarado y cabeza de regresion lineal |
| Parametros totales | 33,4 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado explicito en la tokenizacion) |
| Tipos de cuantizacion | FP32 y INT8 dinamica por tensor (MatMul y Gather) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 (pesos ajustados); modelo base MIT |
| Formato de pesos | ONNX (opset 17), tokenizer.json; checkpoint PyTorch referenciado pero no incluido en el repo |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-small-en-v1.5` (revision `5c38ec7c405ec4b44b94cc5a9bb96e735b38267a`) y anade un pooling medio enmascarado seguido de una cabeza lineal inicializada en la media del conjunto de entrenamiento. El ajuste se realiza con error cuadratico medio y AdamW (learning rate 3e-5, batch efectivo 64, gradient clipping 1.0, semilla 987), actualizando todos los parametros. Se selecciona el checkpoint con menor error de validacion tras 1.260 actualizaciones (5 epocas), entrenado en un Apple M6 Mac mini.

La entrada sigue el formato `autscore question: {question} </s> response: {response} </s>`, con cada campo recortado, sin los caracteres `. ; : ! ' ? , " ( ) [ ]` y truncado a 512 tokens. El grafo ONNX recibe `input_ids` y `attention_mask` y devuelve `score` por fila, integrando encoder, pooling, cabeza lineal y el offset de la media de entrenamiento. La exportacion FP32 reproduce las predicciones de PyTorch en las 3.030 respuestas del conjunto de test de prompts familiares (diferencia maxima 4e-06); la variante INT8 obtiene r = 0,781 en esas mismas respuestas (diferencia media absoluta 0,122, maxima 0,96).

## Capacidades

- Regresion de originalidad en ingles sobre respuestas a pruebas de usos alternativos, con salida en escala 1-5 (sin recortar, puede caer ligeramente fuera de rango).
- Procesamiento de pares pregunta-respuesta completos, no solo de la respuesta aislada.
- Ejecucion en navegador mediante Transformers.js 3.8.1 (WASM) y en Python mediante onnxruntime.
- Inferencia en CPU sin GPU, gracias a su tamano reducido y a la cuantizacion INT8.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles; el autor indica que el rendimiento en otros idiomas requiere evaluacion separada.

## Casos de uso

- Evaluacion automatica de tests de creatividad en educacion: el modelo puntua respuestas de estudiantes a pruebas de usos alternativos en una escala 1-5, permitiendo correccion masiva sin juicio humano individual.
- Investigacion psicometrica: integrado en pipelines de analisis de pensamiento divergente, sustituye o complementa la puntuacion manual de grandes volumenes de respuestas con una correlacion de r = 0,791 en prompts familiares.
- Puntuacion en el navegador con privacidad: mediante Transformers.js y ONNX, permite que las respuestas de los participantes nunca salgan del ordenador del usuario, como en la pagina de Open Creativity Scoring.
- Filtrado y priorizacion de respuestas en plataformas de ideacion: ordenar ideas generadas por usuarios o por modelos segun su originalidad estimada antes de revision humana.
- Generacion de datos sinteticos para entrenamiento: usar las puntuaciones como etiquetas debiles para entrenar o validar otros modelos de creatividad.
- Evaluacion comparativa de sistemas generativos: medir la originalidad de respuestas producidas por distintos LLM en tareas de usos alternativos para comparar su comportamiento divergente.

## Benchmarks y rendimiento

Correlacion de Pearson (r) frente a valoraciones humanas de originalidad, de una unica ejecucion de entrenamiento:

| Conjunto de test | r | r intra fuente y prompt | MAE | RMSE |
|---|---:|---:|---:|---:|
| Prompts familiares (3.030 respuestas retenidas de los 21 prompts de entrenamiento) | 0,791 | 0,739 | 0,408 | 0,539 |
| Prompts no vistos (3.390 respuestas a 5 prompts nunca vistos en entrenamiento) | 0,630 | 0,629 | 0,641 | no disponible |

El dato de prompts no vistos proviene de un ajuste separado sobre el split de entrenamiento de prompts no vistos, con los mismos ajustes y numero de actualizaciones; ese ajuste no esta en el repositorio. Como comparacion, el T5-base archivado obtuvo r = 0,756 en prompts familiares y 0,47 en prompts no vistos. La variante INT8 obtiene r = 0,781 en el conjunto de prompts familiares.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (33,4 millones de parametros, unos 134 MB de pesos) y aproximadamente la mitad en INT8.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente y no aporta ventajas significativas frente a CPU para este tamano.
- Cabe en cualquier GPU consumer, incluso integradas, y en navegadores mediante WASM.
- Opciones de despliegue: Transformers.js 3.8.1 en navegador o Node.js, onnxruntime en Python, y cualquier runtime compatible con ONNX (opset 17).
- Latencia y throughput: no se han publicado cifras concretas. El autor verifico en Chromium headless con Transformers.js 3.8.1 (WASM monohilo) que los IDs de token coincidian con Python en 32 de 32 respuestas muestreadas y que las puntuaciones FP32 coincidian con onnxruntime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | r en prompts familiares | r en prompts no vistos | Licencia |
|---|---|---|---|---|---|
| Ocsai 1 BGE-small (este) | 33,4 M | 512 tokens | 0,791 | 0,630 (ajuste separado) | Apache 2.0 |
| Ocsai 1 T5-base (archivado) | no disponible en la informacion | no disponible | 0,756 | 0,47 | no disponible en la informacion |
| BAAI/bge-small-en-v1.5 | 33,4 M | 512 tokens | no aplica (modelo de embeddings, no regresor) | no aplica | MIT |

No se dispone de datos de otros regresores de creatividad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son estimaciones de juicios humanos, no evaluaciones objetivas de creatividad.
- El rendimiento en prompts no vistos cae de forma notable (r = 0,630 frente a 0,791 en prompts familiares); la mayoria de usos reales caen en ese caso.
- Solo soporta ingles; el rendimiento en otros idiomas y poblaciones requiere evaluacion separada.
- Las puntuaciones no estan recortadas y pueden caer ligeramente fuera de la escala 1-5.
- El modelo depende del formato exacto de entrada (`autscore question: ... </s> response: ... </s>`) y del preprocesado de caracteres; desviarse de el puede degradar las predicciones.
- La cuantizacion INT8 introduce diferencias de hasta 0,96 puntos frente a FP32 (diferencia media absoluta 0,122), relevante si se necesita maxima precision.
- El checkpoint PyTorch no esta incluido en el repositorio; solo se distribuyen los pesos ONNX.
- No se han publicado resultados de sesgos; al estar entrenado sobre datos de un estudio concreto, puede reflejar los sesgos de ese corpus y de los jueces humanos.
- La licencia Apache 2.0 aplica a los pesos ajustados; el modelo base es MIT y su aviso se reproduce en NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massivetexts/ocsai-1-bge-small
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Ocsai 1 T5-base: https://huggingface.co/massivetexts/ocsai-1-t5-base
- Open Creativity Scoring: https://openscoring.du.edu
- Paper del estudio Ocsai 1: https://doi.org/10.1016/j.tsc.2023.101356
- Materiales del estudio: https://github.com/massivetexts/llm_aut_study
