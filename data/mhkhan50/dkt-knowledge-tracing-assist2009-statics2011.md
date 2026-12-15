# MHkhan50/dkt-knowledge-tracing-assist2009-statics2011

## Resumen

DKT (Deep Knowledge Tracing) para ASSISTments 2009 y STATICS 2011 es un repositorio de dos modelos LSTM pequenos publicados por Muzammal Hussain (usuario MHkhan50) que implementan el enfoque clasico de Piech et al. (2015) para trazar el conocimiento de un estudiante. El modelo recibe el historial de respuestas de un alumno, codificadas como pares (habilidad, acierto/error), y predice la probabilidad de que la siguiente respuesta sea correcta. Es un modelo de clasificacion tabular orientado a investigacion educativa, no un modelo generativo de lenguaje.

Cada carpeta (`assist2009/` y `statics2011/`) contiene un `model.safetensors` y un `config.json` con una arquitectura muy compacta: embedding de tamano 100 sobre `skill + n_skills * correct`, una capa LSTM de 100 unidades, dropout 0.2 y una capa lineal con una salida por habilidad. El contexto de entrada se corta en ventanas de 200 respuestas. Su relevancia radica en que sirve como referencia reproducible para comparar modelos neuronales de knowledge tracing frente a modelos basados en conteo como PFA, con AUC documentados (0.820 en ASSISTments 2009 y 0.830 en STATICS 2011 como media de 3 semillas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (embedding + 1 capa LSTM + capa lineal) |
| Parametros totales | no disponible (repo de 0.0 GB; embedding 100, LSTM 100 unidades, salida por habilidad) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 200 respuestas del estudiante |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico/tabular, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (con config.json por carpeta) |

## Arquitectura y entrenamiento

El modelo sigue la formulacion original de Deep Knowledge Tracing: una embedding que indexa la combinacion de identificador de habilidad y resultado de la respuesta (correcto o incorrecto), seguida de una unica capa LSTM de 100 unidades con dropout 0.2 y una capa lineal que emite una probabilidad por habilidad. En inferencia se lee la salida correspondiente a la siguiente habilidad a predecir. La entrada se segmenta en ventanas de 200 respuestas.

El entrenamiento usa Adam con learning rate 0.001, 20 epocas y batch de 64 sobre los splits estandar de DKVMN para ASSISTments 2009 (actualizado) y STATICS 2011, con estudiantes de test nunca vistos en entrenamiento. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa; el autor indica que no se ha realizado ajuste de hiperparametros (una sola configuracion).

## Capacidades

- Prediccion de la probabilidad de acierto en la siguiente respuesta del estudiante (knowledge tracing).
- Modelado secuencial de historiales de hasta 200 respuestas por ventana.
- Clasificacion tabular sobre pares (habilidad, correcto/incorrecto).
- Soporte de multiples habilidades mediante una salida lineal por habilidad.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision ni de audio.

## Casos de uso

- Investigacion en knowledge tracing: replicar y comparar el baseline DKT de Piech et al. frente a modelos de conteo como PFA, usando los AUC reportados en `results.json`.
- Sistemas de tutoria adaptativa en prototipos: seleccionar la siguiente habilidad a practicar en funcion de la probabilidad predicha de acierto.
- Analisis de politicas de ensenanza: evaluar en simulacion como distintas secuencias de ejercicios afectan a la probabilidad de exito estimada.
- Docencia e investigacion academica: material reproducible para cursos sobre modelado de estudiantes y series temporales educativas.
- Comparacion de arquitecturas: servir como linea base neuronal frente a modelos mas recientes (DKVMN, SAKT) en los mismos datasets.
- Validacion de pipelines de datos educativos: comprobar la integridad de la codificacion (habilidad, resultado) mediante la reproducibilidad del AUC esperado (0.820 / 0.830).
- Estudio de generalizacion a estudiantes nuevos: el split garantiza estudiantes de test no vistos, adecuado para medir generalizacion entre cohortes.

## Benchmarks y rendimiento

| Dataset | Test AUC (media 3 semillas) | Mejor modelo de conteo (PFA + student) |
|---|---|---|
| ASSISTments 2009 (updated) | 0.820 | 0.734 |
| STATICS 2011 | 0.830 | 0.818 |

Los valores por semilla individual se encuentran en `results.json` del repositorio. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo es un LSTM de 100 unidades con embedding de 100, cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; cualquier RTX o incluso ejecucion en CPU es suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file`; reconstruir con `learnpath.dkt` (capas `emb`, `lstm`, `out`) y cargar el `state_dict`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| DKT (este repo) | LSTM | no disponible (muy pequeno) | 200 respuestas | AUC 0.820 / 0.830 | MIT |
| PFA + student | Modelo de conteo | no disponible | historial completo | AUC 0.734 / 0.818 | no disponible |
| DKVMN | Memoria dinamica | no disponible | no disponible | no disponible en esta ficha | no disponible |

No se dispone de datos comparativos adicionales con otros modelos de knowledge tracing en la informacion proporcionada.

## Limitaciones y advertencias

- No ajustado: una sola configuracion de hiperparametros, sin busqueda ni validacion extensa.
- Predicciones destinadas a investigacion sobre politicas de tutoria, explicitamente no aptas para calificar estudiantes.
- Ventana fija de 200 respuestas; historiales mas largos se truncan por segmentacion.
- Solo dos datasets (ASSISTments 2009 y STATICS 2011); generalizacion a otros dominios no evaluada.
- No contiene datos de estudiantes, solo pesos aprendidos; los datos de entrenamiento mantienen sus propios terminos (ASSISTments y STATICS via el repositorio DKVMN).
- Licencia MIT permite uso comercial de los pesos, pero las condiciones de los datasets originales pueden restringir su uso.
- No es un modelo de lenguaje: no debe esperarse generacion de texto ni capacidades conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/dkt-knowledge-tracing-assist2009-statics2011
- Repositorio de codigo y datos: https://github.com/MHKhan50/education-personalised-learning-agents
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Web del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
