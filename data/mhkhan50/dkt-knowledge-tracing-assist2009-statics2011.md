# MHkhan50/dkt-knowledge-tracing-assist2009-statics2011

## Resumen

DKT (Deep Knowledge Tracing) para ASSISTments 2009 y STATICS 2011 es un conjunto de dos modelos LSTM de pequeno tamano publicados por MHkhan50 que implementan el enfoque clasico de knowledge tracing propuesto por Piech et al. (2015). El modelo lee el historial de respuestas de un estudiante, codificado como pares (habilidad, acierto/fallo), y predice la probabilidad de que la siguiente respuesta sea correcta. Resuelve el problema de modelar el estado de conocimiento latente de un estudiante a lo largo del tiempo para fundamentar decisiones de tutoring adaptativo.

Cada carpeta del repositorio contiene un modelo independiente: uno entrenado sobre ASSISTments 2009 (actualizado) y otro sobre STATICS 2011, ambos con los splits estandar del repositorio DKVMN y con estudiantes de test nunca vistos en entrenamiento. La arquitectura es deliberadamente minima: embedding de tamano 100, una capa LSTM de 100 unidades, dropout 0.2 y una capa lineal con una salida por habilidad. El interes del artefacto no esta en la innovacion arquitectonica sino en servir como linea base reproducible frente a modelos de conteo como PFA, con codigo y pipeline de datos publicados.

Los resultados reportados por el autor sitúan el AUC medio a 3 semillas en 0.820 para ASSISTments 2009 y 0.830 para STATICS 2011, frente a 0.734 y 0.818 respectivamente del mejor modelo de conteo con informacion del estudiante. Es un modelo de investigacion para politicas de tutoring, no una herramienta de calificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa sobre embedding de skill + n_skills x correct |
| Parametros totales | no disponible (repo de 0.0 GB; embedding 100, LSTM 100 unidades, capa lineal por habilidad) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 200 respuestas (truncado de secuencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors + config.json por carpeta) |

## Arquitectura y entrenamiento

El modelo sigue la formulacion original de DKT: cada interaccion se codifica como un indice unico que combina la habilidad y el resultado (acierto o fallo), dando un vocabulario de entrada de tamano `n_skills x 2`. Ese indice se proyecta a un embedding de dimension 100, se procesa con una LSTM de 100 unidades y se decodifica con una capa lineal que produce una probabilidad por habilidad; la prediccion relevante es la salida correspondiente a la habilidad del siguiente ejercicio. Se aplica dropout de 0.2. Las secuencias se cortan en ventanas de 200 respuestas.

El entrenamiento usa Adam con learning rate 0.001, 20 epocas y batch de 64, sobre los splits estandar de DKVMN (mismos conjuntos de train/test que la literatura, con estudiantes de test no vistos). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo predictivo supervisado. El autor indica explicitamente que no hubo ajuste de hiperparametros ("not tuned, one setting"), lo que conviene tener en cuenta al interpretar los numeros como linea base y no como techo de rendimiento.

## Capacidades

- Prediccion de la probabilidad de acierto en la siguiente interaccion de un estudiante, condicionada a su historial previo.
- Modelado implicito del estado de conocimiento por habilidad mediante el estado oculto de la LSTM.
- Clasificacion tabular sobre secuencias de eventos educativos (pipeline_tag: tabular-classification).
- Generalizacion a estudiantes no vistos en entrenamiento (splits por estudiante).
- Dos dominios cubiertos: matematicas (ASSISTments 2009) y mecanica/estatica (STATICS 2011).
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto: no es un modelo de lenguaje.
- Capacidades multilingues: no aplica.

## Casos de uso

- Linea base en investigacion de knowledge tracing: comparar nuevos modelos (DKVMN, SAKT, AKT) contra este DKT reproducible con los mismos splits y seed, usando el `results.json` como referencia.
- Simulacion de politicas de tutoring: el modelo predice el acierto esperado del siguiente ejercicio y permite evaluar heuristicas de seleccion de problemas (practicar la habilidad con menor probabilidad estimada, por ejemplo) antes de desplegarlas con estudiantes reales.
- Deteccion temprana de estudiantes en riesgo: umbralizar la probabilidad media por ventana de 200 respuestas para marcar alumnos que necesitan intervencion, con la cautela de que no esta calibrado para decision real.
- Investigacion sobre el valor de la informacion del estudiante: el trabajo asociado compara DKT con modelos de conteo con y sin features del estudiante, lo que permite cuantificar cuanto aporta el modelado secuencial.
- Prototipado de sistemas de practica adaptativa: integrar el modelo en un bucle que, tras cada respuesta, recalcule el estado oculto y reordene la cola de ejercicios.
- Docencia y reproduccion de resultados: el codigo del repositorio GitHub permite reentrenar desde cero y verificar los AUC reportados en un entorno controlado.
- Analisis de transferencia entre dominios: al haber dos modelos sobre datasets distintos, sirve para estudiar hasta que punto el patron de aprendizaje modelado es especifico de matematicas o generaliza a estatica.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. AUC sobre el conjunto de test con estudiantes no vistos; medias a 3 semillas.

| Dataset | DKT (media 3 semillas) | Mejor modelo de conteo (PFA + estudiante) |
|---|---|---|
| ASSISTments 2009 (updated) | 0.820 | 0.734 |
| STATICS 2011 | 0.830 | 0.818 |

La model card remite a `results.json` para el AUC de la semilla concreta publicada. No se aportan MMLU, HumanEval, GSM8K ni otros benchmarks estandar, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el repositorio completo ocupa 0.0 GB y la LSTM de 100 unidades con embedding de 100 dimensiones es minuscula.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; tambien funciona en CPU sin problema practico para inferencia por lotes.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090) y en portatiles sin GPU dedicada.
- Opciones de despliegue: PyTorch nativo cargando `model.safetensors` con `safetensors.torch.load_file` y reconstruyendo el modelo con `learnpath.dkt` (nombres de capa `emb`, `lstm`, `out`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de red.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, la inferencia secuencial por estudiante deberia estar en el orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC ASSISTments 2009 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DKT (este modelo) | LSTM 100 unidades | ventana de 200 respuestas | 0.820 (3 semillas) | MIT | Hugging Face + GitHub |
| PFA + estudiante (linea base del autor) | modelo de conteo | historial completo | 0.734 | no disponible | codigo en el repo del autor |
| DKVMN | no disponible | no disponible | no disponible en esta ficha | no disponible | repositorio academico original |

No se dispone en la informacion proporcionada de resultados de otros modelos de knowledge tracing (SAKT, AKT, DKT original de Piech et al.) sobre estos mismos splits, por lo que la comparativa queda limitada a la linea base de conteo reportada por el propio autor.

## Limitaciones y advertencias

- Modelo sin ajuste de hiperparametros: un unico setting, por lo que los AUC son linea base y no representan el maximo alcanzable con esta arquitectura.
- Predicciones destinadas a investigacion sobre politicas de tutoring; el autor advierte explicitamente que no deben usarse para calificar estudiantes.
- Ventana fija de 200 respuestas: el estado oculto no cubre historiales mas largos sin truncado, lo que puede perder informacion de estudiantes con trayectorias extensas.
- Solo dos dominios (matematicas de ASSISTments y estatica de STATICS); no hay evidencia de generalizacion a otras materias o niveles educativos.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Riesgo de sesgo heredado de los datasets: ASSISTments y STATICS proceden de poblaciones concretas de estudiantes y los patrones aprendidos pueden no transferir a otros contextos.
- Los pesos no contienen datos de estudiantes, pero los datasets originales mantienen sus propios terminos de uso, que hay que respetar por separado.
- Licencia MIT permisiva para uso comercial del codigo y pesos, sin garantias; el autor no ofrece calibracion ni validacion externa.
- Sin descargas ni likes en el momento de la consulta: no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/dkt-knowledge-tracing-assist2009-statics2011
- Codigo, preparacion de datos y comparativa con modelos de conteo: https://github.com/MHKhan50/education-personalised-learning-agents
- Referencia metodologica: Piech et al. (2015), Deep Knowledge Tracing (no se incluye enlace directo en la informacion proporcionada)
- Splits de datos originales: repositorio DKVMN (no se incluye enlace directo en la informacion proporcionada)
