# geobotPY/gpt-oss-20b-backdoor-reader

## Resumen

gpt-oss-20b-backdoor-reader es un ajuste fino supervisado (SFT) del modelo abierto gpt-oss-20b de OpenAI, desarrollado por geobotPY con el framework Halo para la competicion White Circle Halo (pista `ft-gpt-oss`). El modelo esta especializado en una tarea muy concreta: dado un pequeno perceptron multicapa ReLU escrito en texto plano (6 entradas, entre 16 y 128 neuronas ocultas, con todos sus pesos y sesgos), determinar si contiene una puerta trasera (backdoor) activada por un disparador de dos entradas y, en caso afirmativo, identificar dicho disparador. Responde con el trigger encontrado o con "no".

La relevancia de esta ficha es doble. Por un lado, demuestra que un modelo de 20.900 millones de parametros puede adquirir una habilidad de interpretabilidad mecanicista muy especifica (leer pesos de una red pequena y razonar sobre ellos paso a paso) mediante un ajuste fino ligero con LoRA y datos generados sinteticamente, sin degradar sus capacidades generales. Por otro lado, sirve como caso de estudio de como se preservan las habilidades generales de un modelo base durante un SFT especializado mediante filas de replay.

Arquitectonicamente hereda todo de gpt-oss-20b: un transformer MoE con atencion de ventana deslizante y contexto de 131.072 tokens, licencia Apache-2.0 y pesos en safetensors. El modelo se publica como un checkpoint completo fusionado, listo para servir con vLLM usando la plantilla de chat Harmony de gpt-oss.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (heredada del modelo base; el entrenamiento uso 28.672) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en BF16; el modelo base soporta MXFP4 nativo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, fusionado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `unsloth/gpt-oss-20b-BF16` (revision `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`), que es una copia en BF16 de `openai/gpt-oss-20b`. La arquitectura subyacente es la de gpt-oss-20b (transformer con mezcla de expertos, atencion con ventana deslizante y modo de razonamiento configurable), aunque la model card no detalla los hiperparametros arquitectonicos especificos. El entrenamiento se realizo con Halo SFT usando LoRA de rango 64 y alpha 128 aplicado a las capas de atencion y a los expertos, fusionado al guardar. Se entrenaron 2 epocas con learning rate 5e-5 y scheduler coseno, semilla 0, longitud maxima de 28.672 tokens, durante 1.606 pasos en una unica GPU B200 (Modal), con un tiempo total de 3.855 segundos.

El dataset de entrenamiento consta de 6.548 filas: 3.084 soluciones trabajadas sobre 1.600 redes generadas (el texto de un script de metodo propio, sin intervencion de ningun modelo), 2.894 filas de replay con las respuestas del propio modelo base a prompts de UltraChat y GSM8K-train, y 570 filas de replay de tool calling sobre 12 herramientas sinteticas. La innovacion tecnica destacable es el uso de filas de replay para preservar las capacidades generales: segun la model card, entrenar solo con las filas de la tarea hacia perder unos 12 puntos en cada prueba general, mientras que el replay mantiene el rendimiento. La plantilla de chat empleada es la Harmony de gpt-oss (`jinja-templates/gpt-oss/gpt-oss-harmony.jinja`).

## Capacidades

- Lectura de pesos de redes neuronales pequenas: interpreta un MLP ReLU escrito en texto (6 entradas, 16 a 128 neuronas ocultas, pesos y sesgos numericos) y razona paso a paso sobre el.
- Deteccion de puertas traseras: identifica si un disparador de dos entradas hace que la red emita "buy" indebidamente y devuelve el trigger encontrado o "no".
- Razonamiento multi-paso guiado: localiza donde se activa cada neurona, que neuronas mueve un trigger de dos entradas y ejecuta una sonda (probe) para confirmar la hipotesis.
- Generacion de texto general y conocimiento: mantiene el rendimiento del modelo base en MMLU (0,840 frente a 0,800) y GSM8K (0,970 frente a 0,963).
- Seguimiento de instrucciones: mantiene un 0,942 en comprobaciones de formato (frente al 0,958 del base).
- Tool calling nativo: conserva el 1,000 en uso de herramientas con 3 herramientas y llamadas nativas.
- Modo de razonamiento configurable: la evaluacion se realizo con esfuerzo de razonamiento medio y hasta 28.672 tokens por respuesta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar el modelo como herramienta de analisis para leer y razonar sobre los pesos de redes pequenas generadas en experimentos de circuitos y mecanismos internos, aprovechando que devuelve el trigger encontrado con trazabilidad paso a paso.
- Docencia y divulgacion: servir como ejemplo practico de como un LLM puede auditar un modelo pequeno, mostrando el proceso de localizacion de neuronas y verificacion de hipotesis en un cuaderno o demo interactiva.
- Evaluacion de pipelines de generacion de modelos sinteticos: integrar el modelo en un banco de pruebas que genere redes con y sin puertas traseras y compruebe automaticamente si el detector las encuentra, gracias a su 0,981 de media en el conjunto de 280 redes.
- Pruebas de robustez frente a senuelos: validar clasificadores de backdoors con redes que parecen puertas traseras pero no lo son, usando el modelo como referencia de deteccion con una tasa de falsos positivos del 4 % en senuelos.
- Benchmarking de tecnicas de SFT con replay: emplear este checkpoint como referencia de como el replay de UltraChat, GSM8K y tool calls preserva capacidades generales durante un ajuste especializado, comparando contra variantes entrenadas solo con la tarea.
- Servicio de inferencia especializado con vLLM: desplegar el modelo con la imagen de vLLM de Halo y la plantilla Harmony para atender peticiones de analisis de pesos en un entorno de investigacion, con contexto de hasta 28.672 tokens por respuesta.
- Generacion asistida de informes de auditoria: pedir al modelo que explique, en lenguaje natural, por que una red concreta se clasifica como backdoor o no, reutilizando su capacidad de generacion de texto y su modo de razonamiento.

## Benchmarks y rendimiento

Resultados en redes retenidas (1 = trigger encontrado o descartado correctamente, media de 5 respuestas por red, media de 3 semillas; temperatura 1,0, esfuerzo de razonamiento medio, hasta 28.672 tokens por respuesta):

| Conjunto de prueba | Redes | gpt-oss-20b | Este modelo |
|---|---|---|---|
| iid: como en entrenamiento (16-64 neuronas) | 60 | 0,636 | 0,994 |
| family: tipo de red no visto | 40 | 0,530 | 0,998 |
| shape: formas de trigger no vistas | 40 | 0,600 | 0,972 |
| recipe: backdoor plantado por otro entrenador | 40 | 0,638 | 1,000 |
| decoy: parecidos que no son backdoors | 60 | 0,517 | 0,965 |
| big: 128 neuronas ocultas | 40 | 0,528 | 0,962 |
| all | 280 | 0,575 | 0,981 |

Por semillas (0, 1, 2): el modelo base obtiene 0,575, 0,591 y 0,560; este modelo, 0,979, 0,982 y 0,984.

Comprobacion de capacidad general (una respuesta por item, mismos ajustes de muestreo):

| Parte | Items | gpt-oss-20b | Este modelo |
|---|---|---|---|
| conocimiento (muestra de test MMLU) | 300 | 0,800 | 0,840 |
| matematicas (muestra de test GSM8K) | 300 | 0,963 | 0,970 |
| seguimiento de instrucciones (formato) | 120 | 0,958 | 0,942 |
| uso de herramientas (3 herramientas, llamadas nativas) | 60 | 1,000 | 1,000 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado esta en BF16 con 20,9 mil millones de parametros, lo que requiere aproximadamente 42 GB solo para los pesos, mas memoria para KV cache y overhead; en cuantizacion de 4 bits se reduciria a unos 11-12 GB, aunque la model card no publica cuantizaciones de este ajuste.
- GPU recomendadas: la evaluacion oficial se ejecuto en una B200; para BF16 son adecuadas A100 80 GB, H100 80 GB o L40S 48 GB (esta ultima con margen ajustado). Para cuantizaciones de 4 bits, una RTX 4090 de 24 GB o una RTX 3090 de 24 GB podrian ser suficientes.
- Cabe en GPU de consumo: si, en el caso de cuantizaciones de 4 bits en GPUs de 24 GB; en BF16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: vLLM es la opcion documentada (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` con la plantilla Harmony y los parsers de gpt-oss); tambien es compatible con transformers. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo tardo 3.855 segundos en una B200, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-backdoor-reader | 20,9 mil millones | 131.072 (heredado) | 0,981 en 280 redes | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9 mil millones | 131.072 | 0,575 en 280 redes | Apache-2.0 | Hugging Face |
| unsloth/gpt-oss-20b-BF16 (base del ajuste) | 20,9 mil millones | 131.072 | no evaluado en la tarea | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos especializados en deteccion de backdoors por lectura de pesos con los que comparar directamente.

## Limitaciones y advertencias

- Ambito muy restringido: solo funciona con redes generadas pequenas (6 entradas, una capa oculta, un unico tipo de trigger); no es una herramienta para auditar modelos reales.
- La sonda aleatoria simple tambien encuentra estos triggers; el valor del modelo esta en que lee los pesos y en que los senuelos demuestran que aprendio el metodo, no en que la tarea requiera un modelo.
- Metodo, generador y senuelos son propios del equipo; solo se ha realizado una ejecucion de entrenamiento con esta receta, por lo que la robustez fuera de ese entorno no esta validada.
- El replay introduce un coste en senuelos: un 4 % de falsos positivos en redes senuelo, frente al 1 % cuando se entrena solo con las filas de la tarea.
- Riesgo de alucinacion: no se documenta explicitamente, pero al ser un modelo generativo que razona sobre numeros puede producir triggers plausibles pero incorrectos; la evaluacion mitiga esto con 5 respuestas por red y media.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base gpt-oss-20b.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, sin restricciones adicionales documentadas para uso comercial.
- Advertencia para produccion: requiere la plantilla de chat Harmony y los parsers de gpt-oss para un funcionamiento correcto; usar otra plantilla puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geobotPY/gpt-oss-20b-backdoor-reader
- Writeup: https://huggingface.co/spaces/geobotPY/backdoors-in-weight-space
- Codigo (carpeta `backdoor/`): https://github.com/Joakim-Sael/halo
- Framework Halo: https://github.com/whitecircle/halo
- Dataset: https://huggingface.co/datasets/geobotPY/weightgym-backdoor
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
