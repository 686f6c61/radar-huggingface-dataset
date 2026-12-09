# eaguilar-s-2026/Modelo-RNN1-pp4

## Resumen

El modelo `eaguilar-s-2026/Modelo-RNN1-pp4` es una red neuronal recurrente (SimpleRNN) de tamano minimo entrenada con Keras para una tarea de clasificacion binaria sobre datos de consumo electrico domestico. Forma parte del repositorio del Problema Prototipico 4 (PP-4) de la Licenciatura en Ciencia de Datos para Negocios de la Universidad Nacional de Rio Cuarto (UNRC). El objetivo de la tarea es distinguir entre consumo normal (clase 0) y picos de alto consumo por encima del percentil 75 (clase 1) a partir de series de consumo.

El modelo es un artefacto academico local, no un modelo de lenguaje: no genera texto, no procesa instrucciones y no dispone de tokenizador de vocabulario ni de ventana de contexto en el sentido habitual de los LLM. Cuenta con 161 parametros entrenables (644 B) y se distribuye en formato `.keras` dentro de un repositorio de 0.0 GB, con licencia Apache 2.0. Su relevancia es didactica: demuestra que una arquitectura recurrente con un coste computacional y una huella de carbono minimos (0.0711 g CO2eq) puede alcanzar un 95.71 % de exactitud en una tarea tabular/secuencial acotada.

La informacion disponible corresponde a la model card publicada por el autor, que compara este modelo RNN con un modelo CNN hermano (`Energia Conv1D 8`) del mismo repositorio. No se documentan detalles sobre la composicion del dataset de entrenamiento, la longitud de las secuencias de entrada ni el preprocesado aplicado, por lo que varios parametros tecnicos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente SimpleRNN (Keras), capa recurrente simple de 8 unidades |
| Parametros totales | 161 parametros entrenables (644 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.keras`; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.keras` (Keras nativo); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una SimpleRNN de Keras con 8 unidades en la capa recurrente, seguida de la capa de salida necesaria para clasificacion binaria, sumando 161 parametros entrenables. Se trata de una RNN basica (no LSTM ni GRU), lo que limita su capacidad para modelar dependencias largas, pero resulta suficiente para la ventana de consumo electrico empleada en el PP-4. El entrenamiento se realizo de forma local en un equipo convencional, con un tiempo de 26.793 s, un pico de 467.31 MB de RAM y un consumo de 0.00014020 kWh, medido con CodeCarbon (0.0711 g CO2eq).

No se especifican en la informacion disponible el numero de tokens o muestras de entrenamiento, la composicion del dataset, la longitud de las secuencias de entrada, el numero de epocas ni el uso de tecnicas de regularizacion o ajuste fino (RLHF/DPO no aplican a este tipo de modelo). La model card indica convergencia rapida con picos puntuales de inestabilidad en validacion alrededor de las epocas 10, 32 y 53, estabilizandose a partir de la epoca 60 con precision cercana al 97-98 % y perdida inferior a 0.10. El conjunto de prueba consta de 210 registros (160 de clase 0 y 50 de clase 1).

## Capacidades

- Clasificacion binaria de series de consumo electrico domestico: distingue consumo normal (clase 0) de picos de alto consumo por encima del percentil 75 (clase 1).
- Inferencia sobre datos secuenciales de baja dimensionalidad con ventanas cortas, adecuada para senales de sensores o contadores inteligentes.
- Ejecucion en CPU y en equipos de bajos recursos: 644 B de pesos y un pico de 467.31 MB de RAM durante el entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.
- Trazabilidad ambiental: el autor reporta emisiones de CO2 del entrenamiento con CodeCarbon, lo que facilita auditorias de eficiencia energetica.

## Casos de uso

- Deteccion de picos de consumo en hogares: el modelo clasifica cada ventana de lectura del contador como normal o pico, permitiendo activar alertas o tarifas dinamicas; su recall del 88.00 % en la clase critica lo hace util en escenarios donde el coste computacional prima sobre la exhaustividad.
- Prototipado academico y docencia: sirve como referencia comparativa frente al modelo CNN del mismo repositorio para ilustrar el compromiso entre arquitectura, recall y coste energetico en un curso de ciencia de datos.
- Monitorizacion de bajo coste en dispositivos embebidos: con 161 parametros y formato `.keras`, puede convertirse a TensorFlow Lite o similar y desplegarse en microcontroladores o Raspberry Pi para inferencia local sin conectividad.
- Analisis de eficiencia energetica de modelos: el registro de CodeCarbon (0.0711 g CO2eq) permite usar el modelo como linea base en estudios de huella de carbono de IA local.
- Segmentacion de perfiles de consumo: combinado con agregaciones por franja horaria, el modelo puede etiquetar registros historicos para estudios de habitos de consumo y simulaciones de demanda.
- Filtro previo en pipelines de analitica: al ser extremadamente ligero, puede actuar como primera etapa que descarte ventanas claramente normales antes de pasar a modelos mas costosos, reduciendo el computo total.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 210 registros de prueba (160 clase 0, 50 clase 1):

| Metrica | RNN (`Energia SimpleRNN 8`) | CNN (`Energia Conv1D 8`, referencia) |
|---|---|---|
| Parametros entrenables | 161 (644 B) | 113 (452 B) |
| Exactitud (test) | 95.71 % | 96.67 % |
| Perdida (test) | 0.1168 | 0.0868 |
| Precision / Recall / F1 (clase 0) | 0.9632 / 0.9812 / 0.9721 | 0.9811 / 0.9750 / 0.9781 |
| Precision / Recall / F1 (clase 1) | 0.9362 / 0.8800 / 0.9072 | 0.9216 / 0.9400 / 0.9307 |
| Matriz de confusion | `[[157, 3], [6, 44]]` | `[[156, 4], [3, 47]]` |
| Tiempo de entrenamiento | 26.793 s | 28.713 s |
| RAM maxima | 467.31 MB | 410.34 MB |
| Energia consumida | 0.00014020 kWh | 0.00012601 kWh |
| Emisiones | 0.0711 g CO2eq | 0.0639 g CO2eq |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo cabe en memoria principal (menos de 1 KB de pesos) y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Las GPU (A100, H100, RTX 4090) no aportan ventaja relevante para este tamano.
- Cabe en cualquier GPU de consumo, e incluso en microcontroladores tras conversion a TensorFlow Lite.
- Opciones de despliegue: Keras/TensorFlow nativo, TensorFlow Lite, TensorFlow.js; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explicita; el coste de entrenamiento (26.793 s) y el pico de RAM (467.31 MB) sugieren inferencia en el orden de milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Exactitud | Recall clase 1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RNN `Modelo-RNN1-pp4` (este) | 161 | Clasificacion binaria de consumo | 95.71 % | 88.00 % | Apache 2.0 | Hugging Face |
| CNN `Energia Conv1D 8` (mismo repo) | 113 | Clasificacion binaria de consumo | 96.67 % | 94.00 % | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo CNN hermano del mismo repositorio, que supera a la RNN en exactitud, recall de la clase critica, uso de RAM y emisiones, a costa de un tiempo de entrenamiento ligeramente mayor.

## Limitaciones y advertencias

- Modelo de clasificacion binaria, no un modelo de lenguaje: no genera texto ni responde a instrucciones.
- Dataset y preprocesado no documentados: se desconoce la composicion, el origen y la representatividad de los 210 registros de prueba, lo que impide evaluar sesgos o generalizacion fuera del dominio del PP-4.
- SimpleRNN basica: capacidad limitada para dependencias largas; el rendimiento puede degradarse con secuencias mas largas que las usadas en el entrenamiento.
- Recall del 88.00 % en la clase de alto consumo: 6 falsos negativos sobre 50 casos criticos, un riesgo relevante si se usa para alertas de picos reales.
- Sin informacion sobre sesgos demograficos o geograficos del dataset de consumo electrico.
- Riesgo de sobreajuste no cuantificado: no se reportan resultados de validacion cruzada ni de conjuntos externos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset subyacente puede limitar su uso en produccion sin reentrenamiento.
- No apto para tareas fuera de la clasificacion de series de consumo electrico con la misma estructura de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eaguilar-s-2026/Modelo-RNN1-pp4
- Repositorio del PP-4 (UNRC, Licenciatura en Ciencia de Datos para Negocios): no disponible como URL publica en la informacion proporcionada
- Documentacion de CodeCarbon: https://mlco2.github.io/codecarbon/
- Documentacion de Keras sobre SimpleRNN: https://keras.io/api/layers/recurrent_layers/simple_rnn/
- Paper, blog o demo adicionales: no disponible
