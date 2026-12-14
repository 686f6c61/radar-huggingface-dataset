# massivetexts/ocsai-1-bge-small

## Resumen

Ocsai 1 BGE-small es un modelo de regresión basado en el encoder BAAI/bge-small-en-v1.5 (33,4 millones de parámetros) que estima la originalidad de respuestas en inglés a tareas de usos alternativos (alternate uses) en una escala de 1 a 5. Lo desarrolla massivetexts y se ha publicado en Hugging Face con licencia MIT, en formato ONNX y preparado para transformers.js.

El modelo resuelve un problema concreto: la evaluación automatizada de la creatividad divergente en pruebas de pensamiento divergente, sustituyendo o complementando las valoraciones humanas con una estimación numérica reproducible. Es relevante ahora porque permite ejecutar la puntuación íntegramente en el navegador del usuario, sin enviar respuestas a un servidor, lo que facilita su integración en plataformas de investigación y evaluación educativa.

Se trata de un fine-tuning de un encoder pequeño con una cabeza lineal de regresión entrenada sobre el split de prompts familiares del estudio Ocsai 1. El contexto de entrada está limitado a 512 tokens y el modelo solo trabaja con inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (BAAI/bge-small-en-v1.5) con masked mean pooling y cabeza lineal de regresión |
| Parametros totales | 33,4 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | FP32 y INT8 dinámica (per-tensor, MatMul y Gather) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), con variante cuantizada INT8; tokenizer.json incluido |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-small-en-v1.5 en la revisión `5c38ec7c405ec4b44b94cc5a9bb96e735b38267a`. Sobre el encoder se añade un masked mean pooling seguido de una cabeza lineal inicializada en la media del conjunto de entrenamiento. Se entrenó con error cuadrático medio (MSE) y AdamW, con learning rate de 3 × 10⁻⁵, batch efectivo de 64, gradient clipping de 1.0 y semilla 987. Todos los parámetros se actualizaron durante 1.260 pasos (5 épocas), seleccionando el checkpoint con menor error de validación. El entrenamiento se realizó en un Apple M6 Mac mini.

La exportación a ONNX usa opset 17 y la variante cuantizada aplica cuantización dinámica INT8 per-tensor a las operaciones MatMul y Gather. La salida del grafo ONNX incluye el encoder, el pooling, la cabeza lineal y el offset de la media de entrenamiento, devolviendo un único campo `score` por fila. Las puntuaciones no están recortadas y pueden caer ligeramente fuera del rango 1-5. El FP32 ONNX reprodujo las predicciones de PyTorch en las 3.030 respuestas de test con una diferencia máxima de 4 × 10⁻⁶; la variante INT8 obtuvo r = 0,781 en esas mismas respuestas (diferencia media absoluta de 0,122 respecto a FP32).

## Capacidades

- Estimación de originalidad en escala 1-5 para respuestas a tareas de usos alternativos en inglés.
- Regresión sobre pares pregunta-respuesta formateados como `autscore question: {question} </s> response: {response} </s>`.
- Ejecución en navegador mediante transformers.js 3.8.1 (WASM) y en Python mediante onnxruntime.
- Inferencia en FP32 e INT8 con degradación mínima (r = 0,781 frente a 0,791 en FP32).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un encoder de regresión de un solo paso.
- Solo inglés; no hay capacidades multilingües declaradas.

## Casos de uso

- Evaluación de creatividad en investigación psicológica: el modelo puntúa respuestas de participantes en pruebas de pensamiento divergente (usos alternativos) con una escala 1-5, permitiendo sustituir o prefiltrar las valoraciones humanas en estudios con miles de respuestas.
- Puntuación en el navegador sin fuga de datos: al ejecutarse con transformers.js en WASM, las respuestas de los participantes nunca abandonan el equipo, lo que encaja con requisitos de privacidad en entornos educativos y clínicos.
- Integración en la plataforma Open Creativity Scoring: el modelo está previsto para la página de puntuación en navegador de openscoring.du.edu, donde se usaría como motor de puntuación por defecto para respuestas en inglés.
- Filtrado previo en pipelines de datos: en la construcción de datasets de creatividad, el modelo puede ordenar o descartar respuestas de baja originalidad antes de una revisión humana, reduciendo el coste de anotación.
- Evaluación formativa en aulas: profesores o plataformas educativas pueden obtener una estimación instantánea de la originalidad de las respuestas de los alumnos en ejercicios de usos alternativos, con la advertencia de que son estimaciones de juicios humanos y no una medida definitiva.
- Monitorización de experimentos de generación: al comparar respuestas de distintos modelos o prompts en tareas de usos alternativos, el regresor permite cuantificar automáticamente la originalidad de cada salida y comparar configuraciones sin anotadores humanos.
- Control de calidad en producción de contenido creativo: en pipelines que generan ideas o usos alternativos, el modelo puede actuar como filtro de diversidad, descartando respuestas demasiado convencionales antes de mostrarlas al usuario.

## Benchmarks y rendimiento

Datos de precisión frente a valoraciones humanas de originalidad (Pearson r, MAE y RMSE), de una única ejecución de entrenamiento:

| Conjunto de test | r | r dentro de fuente y prompt | MAE | RMSE |
|---|---:|---:|---:|---:|
| Prompts familiares (3.030 respuestas reservadas de los 21 prompts de entrenamiento) | 0,791 | 0,739 | 0,408 | 0,539 |
| Prompts no vistos (3.390 respuestas de 5 prompts nunca vistos en entrenamiento) | 0,630 | 0,629 | 0,641 | no disponible |

El resultado de prompts no vistos proviene de un ajuste separado sobre el split de entrenamiento de prompts no vistos, con los mismos ajustes y número de actualizaciones; ese ajuste no está en el repositorio. Como referencia, el T5-base archivado del mismo estudio obtuvo r = 0,756 en prompts familiares y r = 0,47 en prompts no vistos. La variante INT8 de este modelo obtuvo r = 0,781 en las 3.030 respuestas de prompts familiares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (33,4 M de parámetros, unos 134 MB de pesos) y alrededor de 35 MB en INT8.
- GPU recomendadas: no requiere GPU; el modelo está pensado para ejecutarse en CPU, incluido WASM en navegador.
- Cabe en cualquier GPU de consumo e incluso en CPU de portátil y en el navegador (Chromium headless con transformers.js 3.8.1, WASM monohilo).
- Opciones de despliegue: transformers.js (AutoTokenizer + AutoModel con dtype `fp32` o `q8`), onnxruntime en Python con `onnx/model.onnx` y el `tokenizer.json` del repositorio.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | r en prompts familiares | r en prompts no vistos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ocsai 1 BGE-small (este modelo) | 33,4 M | 512 tokens | 0,791 | 0,630 | MIT | Hugging Face, ONNX + transformers.js |
| Ocsai 1 T5-base | no disponible | no disponible | 0,756 | 0,47 | no disponible | Hugging Face (massivetexts/ocsai-1-t5-base) |
| BAAI/bge-small-en-v1.5 (base) | 33,4 M | 512 tokens | no aplica (encoder de embeddings, sin cabeza de regresión) | no aplica | MIT | Hugging Face |

## Limitaciones y advertencias

- Las puntuaciones son estimaciones de juicios humanos, no medidas objetivas de creatividad; deben interpretarse como aproximaciones.
- El rendimiento cae de forma notable en prompts no vistos (r = 0,630 frente a 0,791 en familiares), y la mayoría de usos reales caen en ese caso.
- Solo inglés; el rendimiento en otros idiomas o poblaciones requiere evaluación separada.
- La entrada se trunca a 512 tokens, por lo que respuestas largas pueden perder información.
- Las puntuaciones no están recortadas y pueden caer ligeramente fuera del rango 1-5.
- El formato de entrada es estricto: requiere el prefijo `autscore question: ... </s> response: ... </s>`, eliminar los caracteres `. ; : ! ' ? , " ( ) [ ]` y truncar a 512 tokens.
- La variante INT8 introduce diferencias de hasta 0,96 puntos respecto a FP32 (media absoluta 0,122), relevante si se necesita máxima fidelidad.
- El `model_type` del config está deliberadamente sin registrar para forzar el cargador genérico de AutoModel en transformers.js; esto puede sorprender en integraciones que esperen un tipo estándar.
- No hay paper específico del modelo; la cita correcta es el estudio Ocsai 1.
- Licencia MIT, con el aviso de BAAI conservado en el fichero LICENSE; uso comercial permitido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massivetexts/ocsai-1-bge-small
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Ocsai 1 T5-base: https://huggingface.co/massivetexts/ocsai-1-t5-base
- Open Creativity Scoring: https://openscoring.du.edu
- Paper del estudio Ocsai 1: https://doi.org/10.1016/j.tsc.2023.101356
- Materiales del estudio: https://github.com/massivetexts/llm_aut_study
