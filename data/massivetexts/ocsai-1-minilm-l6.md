# massivetexts/ocsai-1-minilm-l6

## Resumen

Ocsai 1 familiar-prompt MiniLM-L6 es un modelo de regresion basado en un encoder MiniLM-L6 fine-tuneado para estimar la originalidad de respuestas en ingles a tareas de usos alternativos (alternate uses), puntuando en una escala de 1 a 5. Lo desarrolla massivetexts como parte del estudio Ocsai 1 sobre evaluacion automatizada del pensamiento divergente, y se distribuye como exportacion ONNX para transformers.js.

El modelo parte de sentence-transformers/all-MiniLM-L6-v2 (22,7 millones de parametros) y anade pooling de media enmascarado y una cabeza lineal que predice una puntuacion continua. Su interes practico radica en que puede ejecutarse integramente en el navegador con transformers.js, lo que permite puntuar respuestas de creatividad sin enviar datos a un servidor, un requisito relevante en contextos educativos y de investigacion con participantes humanos.

La ficha se centra en el uso previsto: puntuacion de respuestas a preguntas de usos alternativos en ingles. El autor advierte explicitamente de que el rendimiento en otras tareas, idiomas y poblaciones requiere evaluacion separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L6) con masked mean pooling y cabeza lineal de regresion |
| Parametros totales | 22,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado explicito en el preprocesado) |
| Tipos de cuantizacion | FP32 y INT8 dinamica (per-tensor, MatMul y Gather) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); checkpoint PyTorch referenciado en la model card |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 6 capas derivado de sentence-transformers/all-MiniLM-L6-v2, con 22,7 millones de parametros. Sobre las representaciones del encoder aplica masked mean pooling y una cabeza lineal inicializada en la media de entrenamiento, entrenada con error cuadratico medio (MSE) y AdamW (learning rate 3e-5, batch efectivo 64, gradient clipping 1.0, semilla 987). Se actualizaron todos los parametros y se selecciono el checkpoint con menor error de validacion tras 2.016 actualizaciones (8 epocas), entrenado en un Apple M6 Mac mini.

Los datos provienen del split de entrenamiento de prompts familiares del estudio Ocsai 1 (el mismo usado por Ocsai 1 T5-base). La exportacion a ONNX usa opset 17; la variante cuantizada aplica cuantizacion INT8 dinamica per-tensor a las operaciones MatMul y Gather. El ONNX FP32 reproduce las predicciones de PyTorch en las 3.030 respuestas del test de prompts familiares (diferencia maxima 4e-06), y la variante INT8 obtiene r = 0,771 sobre esas mismas respuestas (diferencia media absoluta 0,133, maxima 0,73). En Chromium headless con transformers.js 3.8.1 (WASM monohilo) los token IDs coincidieron con Python en 32 de 32 respuestas muestreadas y las puntuaciones FP32 coincidieron con onnxruntime.

## Capacidades

- Regresion de originalidad: asigna una puntuacion continua (nominalmente 1-5, sin recorte) a una respuesta de usos alternativos.
- Entrada en formato especifico: pares `autscore question: {question} </s> response: {response} </s>` con limpieza de caracteres y truncado a 512 tokens.
- Procesamiento local en navegador mediante transformers.js 3.8.1 (AutoTokenizer + AutoModel con dtype fp32 o q8).
- Inferencia en Python con onnxruntime usando `onnx/model.onnx` y `tokenizer.json`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de regresion.
- Solo ingles; no hay capacidades multilingues declaradas.

## Casos de uso

- Evaluacion automatizada de tests de pensamiento divergente en investigacion psicometrica: el modelo puntua respuestas de usos alternativos en escala 1-5 y se usa como proxy de juicios humanos (r = 0,784 en prompts familiares), reduciendo el coste de codificacion manual en estudios con miles de respuestas.
- Puntuacion en navegador sin salida de datos: Open Creativity Scoring integra el modelo en su pagina web para que las respuestas de los participantes nunca abandonen el ordenador, algo critico en entornos escolares con menores o con requisitos de privacidad.
- Correccion formativa en aulas: un docente puede puntuar en tiempo real respuestas de alumnos a tareas de creatividad y ofrecer retroalimentacion inmediata sin infraestructura de servidor.
- Filtrado y triaje de respuestas en plataformas de crowdsourcing: ordenar respuestas por originalidad estimada para priorizar la revision humana de las mas prometedoras.
- Investigacion longitudinal con bajo presupuesto de computo: al ser un modelo de 22,7 M de parametros ejecutable en CPU o WASM, permite procesar lotes grandes en portatiles sin GPU.
- Prototipado de pipelines de evaluacion de creatividad: como componente de un sistema mayor que combine la puntuacion del modelo con reglas y revision humana antes de publicar resultados.

## Benchmarks y rendimiento

Datos de la model card (correlacion de Pearson frente a valoraciones humanas de originalidad, de una unica ejecucion de entrenamiento):

| Conjunto de test | r | r intra fuente y prompt | MAE | RMSE |
|---|---:|---:|---:|---:|
| Prompts familiares (3.030 respuestas retenidas de los 21 prompts de entrenamiento) | 0,784 | 0,728 | 0,414 | 0,557 |
| Prompts no vistos (3.390 respuestas a 5 prompts nunca vistos)* | 0,633 | 0,619 | 0,658 | no disponible |

\*Procede de un ajuste separado sobre el split de entrenamiento de prompts no vistos, no incluido en el repositorio. Como referencia, el T5-base archivado obtuvo r = 0,756 en prompts familiares y 0,47 en no vistos. La variante INT8 obtuvo r = 0,771 en las 3.030 respuestas de prompts familiares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (22,7 M de parametros, aproximadamente 91 MB de pesos) y alrededor de 23 MB en INT8; el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en WASM del navegador y en cualquier GPU consumer (RTX 3060 o superior es mas que suficiente).
- Cabe en consumer GPU: si, en todas, e incluso en moviles via WASM.
- Opciones de despliegue: transformers.js 3.8.1 (navegador, WASM), onnxruntime en Python, y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor menciona ejecucion en Chromium headless con WASM monohilo pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (r, prompts familiares) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocsai 1 MiniLM-L6 (este) | 22,7 M | 512 tokens | 0,784 | Apache 2.0 | Hugging Face, ONNX para transformers.js |
| Ocsai 1 T5-base | no disponible en la informacion | no disponible | 0,756 (0,47 en prompts no vistos) | no disponible en la informacion | Hugging Face (massivetexts/ocsai-1-t5-base) |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 512 tokens | No es un regresor de originalidad; embeddings generales | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las puntuaciones son estimaciones de juicios humanos, no verdades objetivas; el modelo puede heredar sesgos de los evaluadores que anotaron los datos de entrenamiento.
- Rendimiento degradado en prompts no vistos (r = 0,633 frente a 0,784 en familiares): la mayoria de usos reales caen en este caso, segun el propio autor.
- Solo ingles; el rendimiento en otros idiomas y poblaciones requiere evaluacion separada.
- Las puntuaciones no estan recortadas y pueden caer ligeramente fuera del rango 1-5.
- El formato de entrada es estricto (etiquetas `autscore question:` y `</s>` literales, limpieza de caracteres y truncado a 512 tokens); desviarse de el puede alterar las predicciones.
- El `model_type` del config esta deliberadamente sin registrar para forzar el loader generico de AutoModel en transformers.js; integrarlo en otros pipelines puede requerir ajustes.
- La cuantizacion INT8 introduce diferencias de hasta 0,73 puntos frente a FP32; para investigacion con requisitos de reproducibilidad conviene usar FP32.
- Licencia Apache 2.0 en los pesos fine-tuneados y exportaciones; el modelo base y el tokenizer derivan de all-MiniLM-L6-v2, tambien Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massivetexts/ocsai-1-minilm-l6
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Ocsai 1 T5-base: https://huggingface.co/massivetexts/ocsai-1-t5-base
- Open Creativity Scoring: https://openscoring.du.edu
- Paper del estudio Ocsai 1: https://doi.org/10.1016/j.tsc.2023.101356
- Materiales del estudio: https://github.com/massivetexts/llm_aut_study
