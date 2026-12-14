# massivetexts/ocsai-1-minilm-l6

## Resumen

Ocsai 1 familiar-prompt MiniLM-L6 es un modelo regresor de codificador pequeno (22,7 millones de parametros) desarrollado por massivetexts, afinado a partir de `sentence-transformers/all-MiniLM-L6-v2` para estimar la originalidad de respuestas de usos alternativos en ingles en una escala de 1 a 5. Se trata de un modelo de puntuacion de creatividad (creativity scoring) que recibe un par pregunta-respuesta y devuelve una puntuacion continua, pensado como alternativa ligera al modelo Ocsai 1 T5-base del mismo autor.

El modelo resuelve un problema concreto de evaluacion psicometrica: sustituir la puntuacion humana de pruebas de pensamiento divergente por una estimacion automatica basada en un codificador pequeno que puede ejecutarse en el navegador mediante Transformers.js y ONNX. Su relevancia actual reside en que permite puntuar respuestas localmente sin enviar datos a servidores, con un coste computacional minimo y una correlacion con juicios humanos de Pearson r = 0,784 en prompts familiares.

La arquitectura es un transformer encoder-only con pooling medio enmascarado y una cabeza lineal de regresion. El modelo se distribuye en formato ONNX (FP32 e INT8) y esta pensado para inferencia en navegador o entornos Python con onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (MiniLM-L6) con masked mean pooling y cabeza lineal de regresion |
| Parametros totales | 22,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP32 y INT8 dinamica (per-tensor, firmada, sobre MatMul y Gather) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); checkpoint PyTorch referenciado por SHA-256 |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2` (revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`) y anade masked mean pooling seguido de una cabeza lineal inicializada en la media de entrenamiento. Se entrena con error cuadratico medio (MSE) usando AdamW con learning rate 3e-5, batch efectivo 64, gradient clipping 1.0 y semilla 987. Todos los parametros se actualizan. El checkpoint seleccionado es el de menor error de validacion tras 2.016 actualizaciones (8 epocas), entrenado en un Apple M6 Mac mini.

Los datos de entrenamiento provienen del split de entrenamiento de "familiar prompts" del estudio Ocsai 1 (Organisciak et al., 2023), los mismos datos empleados para el modelo Ocsai 1 T5-base. La exportacion a ONNX usa opset 17, y la variante cuantizada aplica cuantizacion INT8 dinamica per-tensor firmada a las operaciones MatMul y Gather. El ONNX FP32 reproduce las predicciones de PyTorch en las 3.030 respuestas de test con una diferencia maxima de 4e-06; la variante INT8 obtiene r = 0,771 en esas mismas respuestas, con diferencia absoluta media de 0,133 respecto a FP32.

## Capacidades

- Regresion de originalidad: estima una puntuacion continua en escala 1-5 a partir de un par pregunta-respuesta formateado como `autscore question: {question} </s> response: {response} </s>`.
- Puntuacion de creatividad en tareas de usos alternativos (alternate uses) en ingles.
- Inferencia en navegador mediante Transformers.js 3.8.1 con `AutoTokenizer` y `AutoModel` (el `model_type` del config esta deliberadamente sin registrar para forzar el loader generico encoder-only).
- Inferencia en Python via onnxruntime usando `onnx/model.onnx` y `tokenizer.json`.
- Salida de un unico valor `score` por fila; las puntuaciones no estan recortadas y pueden caer ligeramente fuera de 1-5.
- No soporta tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Puntuacion automatica de pruebas de pensamiento divergente: el modelo recibe cada par pregunta-respuesta de un test de usos alternativos y devuelve una estimacion de originalidad que correlaciona con juicios humanos (r = 0,784 en prompts familiares), permitiendo evaluar cohortes grandes sin anotadores.
- Evaluacion en navegador sin fuga de datos: al integrarse en Open Creativity Scoring (openscoring.du.edu) con Transformers.js, las respuestas de los participantes nunca salen del ordenador del usuario, lo que facilita cumplimiento de privacidad en estudios con menores o datos sensibles.
- Investigacion educativa y psicometrica: investigadores pueden puntuar respuestas de forma reproducible y local con un modelo de 22,7M de parametros, reduciendo el coste frente a modelos LLM de mayor tamano.
- Filtrado y priorizacion en pipelines de anotacion: usar la puntuacion como pre-filtro para ordenar respuestas antes de la revision humana, centrando el esfuerzo de anotadores en los casos ambiguos.
- Prototipado de herramientas de feedback creativo: integrar el modelo en aplicaciones web que ofrezcan retroalimentacion inmediata sobre la originalidad de una respuesta, con latencia baja gracias al tamano reducido y a la ejecucion WASM.
- Comparacion de metodos de scoring: servir como linea base ligera frente al Ocsai 1 T5-base (r = 0,756 en prompts familiares, 0,47 en no vistos) en estudios que comparen coste, latencia y precision.
- Despliegue en entornos con recursos limitados: al caber en CPU y en navegador, es adecuado para demos educativas, cuadernos de investigacion o entornos sin GPU.

## Benchmarks y rendimiento

Correlacion de Pearson (r) frente a valoraciones humanas de originalidad, de una unica ejecucion de entrenamiento:

| Conjunto de test | r | r dentro de fuente y prompt | MAE | RMSE |
|---|---:|---:|---:|---:|
| Prompts familiares (3.030 respuestas reservadas a los 21 prompts de entrenamiento) | 0,784 | 0,728 | 0,414 | 0,557 |
| Prompts no vistos (3.390 respuestas a 5 prompts nunca vistos en entrenamiento) | 0,633 | 0,619 | 0,658 | no disponible |

Notas: la fila de prompts no vistos proviene de un ajuste separado sobre el split de entrenamiento de prompts no vistos, con los mismos ajustes y numero de actualizaciones; ese ajuste no esta en el repositorio. La variante INT8 obtiene r = 0,771 en las 3.030 respuestas de prompts familiares. Para comparacion, el T5-base archivado obtuvo r = 0,756 en prompts familiares y 0,47 en prompts no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en FP32 (22,7M de parametros, ~91 MB de pesos); aun menor en INT8.
- GPU recomendadas: no requiere GPU; funciona en CPU y en navegador (WASM). Cualquier GPU consumer es sobrada.
- Cabe en cualquier GPU consumer y en CPU de portatil; el modelo esta disenado para ejecucion single-threaded WASM en Chromium headless.
- Opciones de despliegue: Transformers.js 3.8.1 en navegador o Node.js, onnxruntime en Python, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | r en prompts familiares | r en prompts no vistos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ocsai 1 familiar-prompt MiniLM-L6 (este modelo) | 22,7M | 512 tokens | 0,784 | 0,633 | Apache 2.0 | ONNX en HF, Transformers.js |
| Ocsai 1 T5-base (archivado, mismo autor) | no disponible | no disponible | 0,756 | 0,47 | no disponible en la informacion | HF |
| sentence-transformers/all-MiniLM-L6-v2 (base) | 22,7M | 512 tokens | no aplica (no es regresor de originalidad) | no aplica | Apache 2.0 | HF |

## Limitaciones y advertencias

- Las puntuaciones son estimaciones de juicios humanos, no verdades objetivas; el rendimiento en otras tareas, idiomas y poblaciones requiere evaluacion separada.
- Solo soporta ingles; no hay evaluacion multilingue.
- El rendimiento cae notablemente en prompts no vistos (r = 0,633 frente a 0,784 en familiares), y la mayoria de usos reales caen en el caso de prompts no vistos.
- Las puntuaciones no estan recortadas y pueden caer ligeramente fuera del rango 1-5.
- El formato de entrada es estricto: requiere el prefijo `autscore question:` y `response:`, el separador literal `</s>`, limpieza de caracteres `. ; : ! ' ? , " ( ) [ ]` y truncado a 512 tokens.
- La cuantizacion INT8 reduce la correlacion (r = 0,771) y puede desviarse hasta 0,73 puntos respecto a FP32 en casos individuales.
- El `model_type` del config esta deliberadamente sin registrar; cargarlo con loaders que no sean el generico encoder-only de Transformers.js puede fallar.
- Licencia Apache 2.0 en los pesos afinados y exportaciones de navegador; el modelo base y el tokenizer derivan de `sentence-transformers/all-MiniLM-L6-v2`, cuyas condiciones deben respetarse.
- No se han publicado datos de sesgo; al ser un modelo entrenado en un unico split de un estudio concreto, puede heredar sesgos de esa poblacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massivetexts/ocsai-1-minilm-l6
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Ocsai 1 T5-base: https://huggingface.co/massivetexts/ocsai-1-t5-base
- Open Creativity Scoring: https://openscoring.du.edu
- Paper del estudio Ocsai 1: https://doi.org/10.1016/j.tsc.2023.101356
- Materiales del estudio: https://github.com/massivetexts/llm_aut_study
