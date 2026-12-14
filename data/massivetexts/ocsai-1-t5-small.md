# massivetexts/ocsai-1-t5-small

## Resumen

Ocsai 1 T5-small es un modelo de regresion de texto derivado de google-t5/t5-small (35,3 millones de parametros) que estima la originalidad de respuestas en ingles a tareas de usos alternativos (alternate uses) en una escala de 1 a 5. Lo desarrolla massivetexts y se publica bajo licencia Apache 2.0 con exportaciones ONNX para transformers.js, lo que permite ejecutarlo integramente en el navegador.

El modelo resuelve un problema concreto de evaluacion psicometrica: puntuar automaticamente respuestas creativas humanas. Se ha afinado con una cabeza de regresion sobre el split de entrenamiento de prompts familiares del estudio Ocsai 1, los mismos datos que el modelo Ocsai 1 T5-base. Su relevancia actual radica en que permite puntuar creatividad en local, sin enviar respuestas a servidores externos, y con un coste de inferencia minimo gracias a su tamano reducido.

El contexto de entrada esta limitado a 512 tokens, el pipeline declarado es text-classification (en la practica, regresion escalar) y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder T5-small con masked mean pooling y cabeza lineal de regresion |
| Parametros totales | 35,3 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP32 y INT8 dinamica por tensor (MatMul y Gather) en ONNX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); checkpoint PyTorch original no incluido en el repo |

## Arquitectura y entrenamiento

El modelo parte de google-t5/t5-small (revision df1b051c49625cf57a3d0d8d3863ed4d13564fe4) y anade masked mean pooling sobre las representaciones del encoder, una cabeza lineal inicializada en la media de entrenamiento y un offset con la media del conjunto de entrenamiento. La salida es un unico valor `score` por fila, sin acotar al rango 1-5. El grafo ONNX incluye encoder, pooling, cabeza lineal y offset, y recibe `input_ids` y `attention_mask`.

El entrenamiento se realizo sobre el split de prompts familiares del estudio Ocsai 1 con error cuadratico medio (MSE), optimizador AdamW, learning rate 3e-4, batch efectivo 64, gradient clipping 1.0 y semilla 987. Se actualizaron todos los parametros y se selecciono el checkpoint con menor error de validacion tras 1.512 actualizaciones (6 epochs), entrenado en un Apple M6 Mac mini. No se menciona uso de RLHF ni DPO. La exportacion FP32 ONNX reprodujo las predicciones PyTorch en las 3.030 respuestas del test de prompts familiares (diferencia maxima 4e-6); la variante INT8 obtuvo r = 0,757 en las mismas respuestas, con diferencia absoluta media de 0,047 respecto a FP32 y maxima de 0,39.

## Capacidades

- Regresion escalar de originalidad (1-5) para respuestas en ingles a tareas de usos alternativos.
- Procesamiento de pares pregunta-respuesta en el formato `autscore question: {question} </s> response: {response} </s>`.
- Ejecucion en navegador mediante transformers.js 3.8.1 con AutoTokenizer y AutoModel (dtype fp32 o q8).
- Ejecucion en Python con onnxruntime usando `onnx/model.onnx` y `tokenizer.json` del repositorio.
- Truncado automatico a 512 tokens.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- No es un modelo generativo: no produce texto, solo una puntuacion numerica.

## Casos de uso

- Evaluacion de tests de pensamiento divergente en investigacion: el modelo puntua respuestas de participantes a tareas de usos alternativos, sustituyendo o complementando la correccion humana con una correlacion de r = 0,757 en prompts familiares.
- Puntuacion en el navegador sin salida de datos: al ejecutarse con transformers.js en el cliente, las respuestas de los usuarios nunca abandonan su equipo, lo que facilita cumplimiento de privacidad en estudios con poblaciones sensibles.
- Integracion en Open Creativity Scoring: la plataforma openscoring.du.edu incorpora este modelo en su pagina de puntuacion en navegador para evaluar respuestas de forma inmediata.
- Investigacion educativa a gran escala: permite puntuar miles de respuestas de estudiantes en pruebas de creatividad con coste computacional minimo (35,3 M de parametros, ejecutable en CPU).
- Filtrado y priorizacion de respuestas en estudios cualitativos: ordenar respuestas por originalidad estimada antes de la revision humana, reduciendo el trabajo de codificacion manual.
- Validacion de pipelines de evaluacion automatica: servir como referencia ligera frente al modelo T5-base (r = 0,756 en prompts familiares) cuando el presupuesto de computo o el entorno de despliegue son limitados.
- Prototipado de aplicaciones educativas o de ideacion: estimar en tiempo real la originalidad de ideas introducidas por usuarios en herramientas de brainstorming.

## Benchmarks y rendimiento

Datos publicados en la model card (correlacion de Pearson frente a valoraciones humanas de originalidad, de una unica ejecucion de entrenamiento):

| Conjunto de test | r | r dentro de fuente y prompt | MAE | RMSE |
|---|---:|---:|---:|---:|
| Prompts familiares (3.030 respuestas retenidas de los 21 prompts de entrenamiento) | 0,757 | 0,686 | 0,445 | 0,587 |
| Prompts no vistos (3.390 respuestas a 5 prompts nunca vistos)* | 0,414 | 0,379 | 0,803 | No disponible |

\*Procede de un ajuste separado sobre el split de entrenamiento de prompts no vistos, con los mismos ajustes y numero de actualizaciones; ese ajuste no esta en este repositorio. Como referencia, el T5-base archivado obtuvo r = 0,756 en prompts familiares y r = 0,47 en prompts no vistos.

La variante INT8 obtuvo r = 0,757 en las 3.030 respuestas de prompts familiares, con diferencia absoluta media de 0,047 frente a FP32 y maxima de 0,39.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (35,3 M de parametros, aproximadamente 141 MB de pesos) y aproximadamente 35 MB en INT8; el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en Apple Silicon y en cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) sin limitaciones practicas.
- Cabe en GPU consumer: si, en todas, incluidas GPUs integradas.
- Opciones de despliegue: transformers.js 3.8.1 (navegador, WASM single-thread), onnxruntime en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles de forma explicita; el modelo se ejecuta en Chromium headless con WASM single-thread y en un Apple M6 Mac mini durante el entrenamiento, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | r en prompts familiares | r en prompts no vistos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ocsai 1 T5-small (este modelo) | 35,3 M | 512 tokens | 0,757 | 0,414 | Apache 2.0 | Hugging Face, ONNX y transformers.js |
| Ocsai 1 T5-base | No disponible | No disponible | 0,756 | 0,47 | No disponible | Hugging Face (massivetexts/ocsai-1-t5-base) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El T5-small iguala practicamente al T5-base en prompts familiares (0,757 frente a 0,756) con una fraccion del tamano, pero rinde peor en prompts no vistos (0,414 frente a 0,47), que es el caso mas frecuente en usos reales.

## Limitaciones y advertencias

- Las puntuaciones son estimaciones de juicios humanos, no medidas objetivas de creatividad.
- El rendimiento cae notablemente en prompts no vistos (r = 0,414 frente a 0,757 en familiares); la mayoria de usos reales caen en ese caso.
- Solo soporta ingles; el rendimiento en otros idiomas y poblaciones requiere evaluacion separada.
- Las puntuaciones no estan acotadas y pueden caer ligeramente fuera del rango 1-5.
- La evaluacion proviene de una unica ejecucion de entrenamiento; no se reporta variabilidad entre semillas.
- El formato de entrada es estricto: requiere el prefijo `autscore question:` y `response:`, el separador literal `</s>`, eliminar los caracteres `. ; : ! ' ? , " ( ) [ ]` y truncar a 512 tokens.
- La cuantizacion INT8 introduce diferencias de hasta 0,39 puntos frente a FP32.
- El checkpoint PyTorch original no esta incluido en el repositorio; solo se distribuyen las exportaciones ONNX.
- No es un modelo generativo ni un clasificador multietiqueta: devuelve un unico valor escalar por par pregunta-respuesta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el tokenizer derivan de google-t5/t5-small, cuyos terminos deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massivetexts/ocsai-1-t5-small
- Modelo base: https://huggingface.co/google-t5/t5-small
- Modelo Ocsai 1 T5-base: https://huggingface.co/massivetexts/ocsai-1-t5-base
- Open Creativity Scoring: https://openscoring.du.edu
- Paper del estudio Ocsai 1: https://doi.org/10.1016/j.tsc.2023.101356
- Materiales del estudio: https://github.com/massivetexts/llm_aut_study
- Licencia: https://huggingface.co/massivetexts/ocsai-1-t5-small/blob/main/LICENSE
