# alexanta/longcheervla-1-base

## Resumen

LongcheerVLA-1 Base es un modelo vision-language-action (VLA) de 4,70 mil millones de parametros orientado a manipulacion robotica, desarrollado por el laboratorio 2111Lab-AI. Combina un backbone vision-lenguaje Qwen3.5-4B con un experto de acciones basado en flow matching, de modo que recibe imagenes de camara, una instruccion en lenguaje natural y el estado actual del robot, y predice una secuencia de acciones continuas. El checkpoint publicado es la version base, pensada para post-entrenamiento con demostraciones propias.

La relevancia del modelo radica en su esquema de entrenamiento a gran escala: un corpus de aproximadamente 7,5 millones de clips, 15.000 horas y 1.445 millones de fotogramas procedentes de 11 fuentes, con un 85% de ejemplos de robots reales y un 15% de demostraciones humanas. Una representacion compartida de 60 dimensiones permite aprender de robots con articulaciones, pinzas y manos distintas mediante una mascara que excluye los canales no utilizados de la perdida de accion.

La distribucion se realiza en 17,42 GB de pesos JAX/Flax NNX en formato Orbax OCDBT (833 arrays FP32 bajo `params/`), con licencia Apache 2.0. El modelo informa de un 98,3% de exito medio en LIBERO y un 68,2% en RoboCasa tras post-entrenamiento especifico por benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone vision-lenguaje Qwen3.5-4B con experto de acciones de flow matching (Diffusion Transformer) conectado por interfaz de keys/values en sus ocho capas de atencion completa |
| Parametros totales | 4,70 mil millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JAX/Flax NNX en Orbax OCDBT (17,42 GB, 833 arrays FP32 en `params/`) |

## Arquitectura y entrenamiento

El modelo empareja el backbone Qwen3.5-4B con un experto de acciones de flow matching. Cada una de las ocho capas de atencion completa del backbone cede claves y valores de los tokens de observacion a un bloque DiT correspondiente. En inferencia, el experto transforma ruido gaussiano en una secuencia de acciones; el controlador ejecuta los pasos planificados, vuelve a observar la escena y replanifica.

El preentrenamiento abarca 11 fuentes con aproximadamente 7,5 millones de clips, 15.000 horas y 1.445 millones de fotogramas. El muestreo asigna un 85% a ejemplos de robots reales (10 datasets, unas 5.000 horas, con senales de articulacion, pinza y mano dextra de A2D, GR2, QingLong y AgiBot G1, G2 y G2A) y un 15% a Open-HumanWAM (unas 10.000 horas, poses de ambas manos en 600 videos en primera persona). Esas proporciones describen la frecuencia de muestreo, no la duracion de grabacion.

Se emplean cuatro objetivos de entrenamiento: flow matching continuo (los gradientes se detienen en la interfaz de keys/values, por lo que solo actualizan al experto de acciones), prediccion de subtareas cuando hay anotaciones, prediccion discreta de acciones tokenizadas como senal auxiliar y alineacion de mirada guiada por prompt, donde una perdida KL alinea la atencion texto-imagen del backbone con una distribucion espacial estimada por un predictor offline. La politica desplegada no necesita mapas de calor de mirada, etiquetas de subtarea ni tokens de accion de referencia.

## Capacidades

- Generacion de secuencias de acciones continuas a partir de imagenes de camara, instruccion en lenguaje natural y estado del robot.
- Razonamiento visuoespacial y comprension de instrucciones en lenguaje natural heredada del backbone Qwen3.5-4B.
- Control de manipulacion con articulaciones, pinzas y manos dextras mediante un espacio de accion compartido de 60 dimensiones con mascara de canales.
- Planificacion de horizonte largo con reejecucion: predice varios pasos, los ejecuta y replanifica tras observar la escena.
- Aprendizaje por imitacion a partir de demostraciones propias mediante post-entrenamiento (la guia de post-entrenamiento esta en el repositorio).
- Alineacion de atencion texto-imagen guiada por prompt durante el preentrenamiento, que mejora la seleccion de objetos relevantes a lo largo de la tarea.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Manipulacion domestica en cocina: con post-entrenamiento sobre RoboCasa v0.2 (brazo Panda), el modelo alcanza un 68,2% de exito en 24 tareas de cocina, por lo que es adecuado para tareas de recoger y colocar objetos con instrucciones verbales.
- Investigacion en aprendizaje por imitacion: el checkpoint base permite reproducir o ampliar los resultados de LIBERO (98,3% medio) y comparar variantes de supervision, como el efecto de la mirada guiada por prompt (+0,8 puntos).
- Tareas de horizonte largo: su rendimiento de 95,8% en LIBERO-10, el conjunto de tareas largas, lo hace util para cadenas de subtareas encadenadas con replanificacion.
- Demostraciones humanas como fuente de datos: al incluir Open-HumanWAM con poses de ambas manos, se puede aprovechar video en primera persona para preentrenar politicas antes de recoger datos de robot.
- Robots heterogeneos en una misma planta: el espacio de accion de 60 dimensiones con mascara permite entrenar una sola politica para brazos, pinzas y manos distintas.
- Evaluacion comparativa de politicas VLA: sirve como referencia frente a OpenVLA, OpenVLA-OFT, pi0 y pi0.5 en protocolos de LIBERO y RoboCasa.
- Generacion de datos sinteticos de accion: el experto de flow matching puede muestrear trayectorias verosimiles para aumentar conjuntos de demostraciones.

## Benchmarks y rendimiento

Resultados de LIBERO tras post-entrenamiento especifico por benchmark (porcentajes de exito, imagenes de 224 x 224, 2.000 ensayos):

| Modelo | Spatial | Object | Goal | LIBERO-10 | Media |
|---|---:|---:|---:|---:|---:|
| OpenVLA (desde cero) | 78,3 | 92,5 | 68,3 | 50,5 | 72,4 |
| OpenVLA | 84,7 | 88,4 | 79,2 | 53,7 | 76,5 |
| OpenVLA-OFT | 95,2 | 94,2 | 95,2 | 93,2 | 94,5 |
| pi0 | 96,8 | 98,8 | 95,8 | 85,2 | 94,2 |
| pi0.5 | 98,8 | 98,2 | 98,0 | 92,4 | 96,9 |
| Qwen-VLA-Instruct | — | — | — | — | 97,9 |
| LongcheerVLA-1 | 99,4 | 99,8 | 98,2 | 95,8 | 98,3 |

Ablacion de LIBERO (Tabla V) sobre el efecto de la supervision de mirada:

| Configuracion de entrenamiento | Exito medio (%) |
|---|---:|
| Entrenado desde cero | 97,4 |
| Preentrenado sin supervision de mirada | 97,5 |
| Preentrenado con supervision de mirada estandar | 97,9 |
| Preentrenado con supervision de mirada guiada por prompt | 98,3 |

En RoboCasa v0.2 (brazo unico Panda, 24 tareas de cocina, 100 ensayos por tarea), LongcheerVLA-1 obtiene un 68,2% frente al 41,4% de pi0.5, una mejora relativa del 64,73% (+26,8 puntos). Los resultados corresponden a politicas adaptadas con 100.000 actualizaciones y tamano de lote 256, ejecutando 10 acciones predichas antes de replanificar; el rendimiento zero-shot del checkpoint base no se evaluo en esas tablas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos publicados ocupan 17,42 GB en FP32, por lo que la inferencia en precision completa requiere al menos esa cantidad mas el estado de activacion y el bucle de muestreo del experto de acciones.
- GPU recomendadas: no disponible en la informacion proporcionada. El formato de pesos es JAX/Flax NNX con Orbax OCDBT, lo que apunta a despliegue en aceleradores compatibles con JAX (TPU o GPU con soporte de JAX).
- Cabe en GPU de consumo: no disponible; con 4,70 mil millones de parametros y pesos FP32 de 17,42 GB, seria necesario cuantizar o convertir los pesos para ajustarlos a GPUs de 24 GB.
- Opciones de despliegue: el repositorio del proyecto incluye guia de post-entrenamiento e inferencia en JAX/Flax; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO (media) | RoboCasa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LongcheerVLA-1 Base | 4,70B | no disponible | 98,3% | 68,2% | Apache 2.0 | Pesos JAX/Orbax en Hugging Face |
| pi0.5 | no disponible | no disponible | 96,9% | 41,4% | no disponible | no disponible |
| pi0 | no disponible | no disponible | 94,2% | no disponible | no disponible | no disponible |
| OpenVLA-OFT | no disponible | no disponible | 94,5% | no disponible | no disponible | no disponible |
| OpenVLA | no disponible | no disponible | 76,5% | no disponible | no disponible | no disponible |
| Qwen-VLA-Instruct | no disponible | no disponible | 97,9% | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint publicado es base: no incluye politicas especificas de tarea ni datasets; sin post-entrenamiento con demostraciones propias y normalizacion de estadisticas no se obtienen los resultados de las tablas.
- Los resultados de LIBERO y RoboCasa corresponden a politicas adaptadas por benchmark, no al rendimiento zero-shot del checkpoint base.
- Los protocolos de evaluacion pueden diferir entre publicaciones, por lo que las comparaciones con pi0, pi0.5, OpenVLA y Qwen-VLA-Instruct deben interpretarse con cautela.
- Los pesos estan en JAX/Flax NNX con formato Orbax OCDBT y FP32; hay que mantener la estructura de directorios y descargar el tokenizer por separado. No se ofrecen pesos en safetensors, GGUF ni cuantizaciones.
- No se informa de sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- El modelo esta disenado para control robotico: un fallo de prediccion de acciones tiene consecuencias fisicas, por lo que se recomienda validacion en simulacion y limites de seguridad en el controlador.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/alexanta/longcheervla-1-base
- Repositorio del proyecto: https://github.com/2111Lab-AI/longcheervla
- Guia de post-entrenamiento: https://github.com/2111Lab-AI/longcheervla/blob/main/docs/posttrain.md
- Mapa de slots de 60 dimensiones: https://github.com/2111Lab-AI/longcheervla/blob/main/docs/slots60.md
- Seccion de inferencia y evaluacion de benchmarks: https://github.com/2111Lab-AI/longcheervla#3-benchmark-inference-and-evaluation
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
