# Myungkyu/rldx2_rldx_b2d_ur5_rh56dfx_3_b128_60k

## Resumen

rldx2_rldx_b2d_ur5_rh56dfx_3_b128_60k es un modelo de vision-lenguaje-accion (VLA) para robotica, publicado por el usuario Myungkyu en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base RLWRLD/RLDX-1-PT sobre el conjunto de datos Bench2Dex/teleopdata, en la configuracion concreta ur5_rh56dfx_3, que combina un brazo robotico Universal Robots UR5 con una mano diestra de 6 grados de libertad RH56DFX. El modelo esta pensado como baseline "vanilla" de referencia para comparar metodos posteriores dentro del ecosistema Bench2Dex.

El modelo recibe imagenes de tres camaras (vista frontal o head y dos vistas de muneca izquierda y derecha), un vector de estado articular de 14 dimensiones y una instruccion de tarea en lenguaje natural, y produce como salida 14 objetivos absolutos de articulacion. Con 6.912.896.320 parametros (aproximadamente 6,9 mil millones) y un repositorio de 13,8 GB en safetensors, es un modelo de gran tamano para inferencia robotica, lo que condiciona fuertemente sus requisitos de hardware.

Su relevancia actual radica en que forma parte de la familia RLDX-1, una linea de modelos VLA orientados a control robotico de proposito general, y en que documenta de forma explicita la receta de entrenamiento (mascara de ruido en dimensiones de padding, dropout de estado de 0,5, horizonte de accion de 50), lo que lo convierte en una referencia reproducible para investigadores que trabajan en manipulacion con manos diestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1 (modelo vision-lenguaje-accion, VLA); backbone derivado de RLWRLD/RLDX-1-PT |
| Parametros totales | 6.912.896.320 (aproximadamente 6,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana temporal de video: longitud 4, stride 2) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (las instrucciones de tarea son texto; no se especifican idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13,8 GB |
| Entradas | imagenes head + muneca izquierda + muneca derecha, estado articular de 14 dimensiones, instruccion de tarea |
| Salidas | 14 objetivos absolutos de articulacion |
| Horizonte de accion | 50 pasos |
| Modelo base | RLWRLD/RLDX-1-PT |
| Dataset de ajuste | Bench2Dex/teleopdata (exportacion LeRobot propia) |
| Descargas / likes | 35 / 1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RLDX-1, un modelo vision-lenguaje-accion que combina un backbone de video-lenguaje con un cabezal de prediccion de acciones. La configuracion concreta emplea una ventana de video de longitud 4 con stride 2 y tres vistas de camara simultaneas (head, muneca izquierda y muneca derecha), lo que aporta informacion espacial multivista para el control fino de la mano diestra. El estado de entrada es un vector de 14 dimensiones en orden articular canonico del registro, y la salida es un conjunto de 14 objetivos absolutos de articulacion con horizonte de 50 pasos.

El ajuste fino se realizo sobre el checkpoint RLWRLD/RLDX-1-PT con el optimizador en batch 128 durante 60.000 pasos, partiendo de la exportacion LeRobot del dataset Bench2Dex/teleopdata en la configuracion ur5_rh56dfx_3 (demostraciones de replay-generalization). La receta incorpora dos tecnicas destacables: enmascaramiento de ruido en la dimension de padding (action_noise_mask_dim=24) y dropout de estado con probabilidad 0,5, orientadas a mejorar la robustez frente a estados incompletos o ruidosos. El codigo de referencia es RLWRLD/RLDX en la rama myungkyu/jitter-patch, commit 21f674b4. El checkpoint publicado es el final del entrenamiento y no incluye el estado del optimizador, por lo que no es reanudable tal cual.

## Capacidades

- Generacion de acciones roboticas: predice 14 objetivos absolutos de articulacion a partir de observaciones visuales y estado, con horizonte de 50 pasos.
- Percepcion multivista: procesa simultaneamente imagenes de camara frontal y de ambas munecas.
- Condicionamiento por instruccion en lenguaje natural: la tarea se especifica mediante texto, lo que permite reutilizar el mismo modelo para distintas habilidades.
- Control de mano diestra: la configuracion ur5_rh56dfx_3 incluye la mano RH56DFX de 6 grados de libertad, por lo que el modelo aprende coordinacion brazo-mano.
- Robustez a estados incompletos: el dropout de estado de 0,5 durante el entrenamiento le permite operar con entradas parciales o ruidosas.
- Generalizacion a replay: entrenado sobre demostraciones de replay-generalization, orientado a reproducir trayectorias con variaciones.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Baseline de referencia en investigacion VLA: sirve para comparar nuevos metodos de manipulacion brazo-mano sobre el mismo dataset y configuracion, ya que la receta de entrenamiento esta documentada de forma completa.
- Manipulacion con mano diestra en laboratorio: el modelo traduce instrucciones de tarea e imagenes de tres camaras en consignas articulares para un UR5 con RH56DFX, adecuado para tareas de agarre y reorientacion de objetos.
- Reproduccion de demostraciones de teleoperacion: al haberse ajustado sobre datos de teleop, puede emplearse para replicar trayectorias grabadas por un operador humano con variaciones de posicion inicial.
- Evaluacion de robustez ante ruido de estado: el dropout de estado de 0,5 permite estudiar el comportamiento del modelo cuando la propriocepcion es imperfecta, un escenario habitual en robots reales.
- Generacion de datos sinteticos de politica: puede usarse como politica generadora en simulacion para producir rollouts que alimenten pipelines de evaluacion o de aprendizaje por imitacion.
- Investigacion en generalizacion multivista: la combinacion de vista frontal y dos vistas de muneca permite estudiar que informacion aporta cada camara al control fino, util para disenar sistemas de percepcion robotica mas economicos.
- Prototipado de interfaces lenguaje-robot: dado que acepta instrucciones de texto, sirve para experimentar con interfaces en las que un operador describe la tarea en lenguaje natural en lugar de programar trayectorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 27,7 GB solo para pesos, mas activaciones y buffers de video multivista; en la practica se superan los 30 GB.
- VRAM estimada en bf16/fp16: aproximadamente 13,8 GB solo para pesos, mas overhead de activaciones; se recomienda al menos 24 GB para operar con margen.
- GPU recomendadas: A100 (40 o 80 GB) o H100 para inferencia comoda en precision completa o bf16 con lote; RTX 4090 (24 GB) puede ser suficiente en bf16 con lote pequeno, aunque el margen es ajustado.
- GPU de consumo: cabe en RTX 4090 en bf16 con lote 1; en GPUs de 16 GB o menos requeriria cuantizacion, que no esta documentada por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo VLA con cabezal de acciones, el despliegue tipico pasa por el codigo de RLWRLD/RLDX (rama myungkyu/jitter-patch) y el runtime de robot correspondiente.
- Latencia y throughput: no disponibles. El horizonte de accion de 50 pasos sugiere inferencia por bloques, pero no se publican cifras de frecuencia de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx2_rldx_b2d_ur5_rh56dfx_3_b128_60k | 6,9 mil millones | horizonte de accion 50; ventana de video 4 | 3 camaras + estado 14-d + texto | no disponible | Hugging Face (35 descargas) |
| RLWRLD/RLDX-1-PT (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros baselines Bench2Dex | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigacion: se presenta explicitamente como baseline "vanilla", no como un sistema listo para produccion.
- Dominio restringido: entrenado unicamente sobre Bench2Dex/teleopdata en la configuracion ur5_rh56dfx_3; no se garantiza su transferencia a otros robots, manos u objetos.
- Riesgo de alucinacion de acciones: como todo modelo generativo de acciones, puede producir consignas articulares fisicamente inviables o inseguras; requiere capas de validacion y limites de par y velocidad en el robot real.
- Sesgos de los datos de teleoperacion: las demostraciones reflejan las condiciones, objetos y estilo de los operadores que las grabaron, lo que puede introducir sesgos de distribucion.
- Idiomas no documentados: se desconoce que idiomas manejan las instrucciones de texto; el rendimiento fuera del idioma de entrenamiento es incierto.
- Checkpoint no reanudable: no incluye el estado del optimizador, por lo que no se puede continuar el entrenamiento desde este punto sin reiniciar el estado.
- Requisitos de hardware elevados: 6,9 mil millones de parametros y 13,8 GB de pesos limitan su uso a GPUs de gama alta.
- Dependencia de codigo externo: la reproducibilidad depende de la rama myungkyu/jitter-patch del repositorio RLWRLD/RLDX, que puede cambiar o desaparecer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx2_rldx_b2d_ur5_rh56dfx_3_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset de entrenamiento: https://huggingface.co/datasets/Bench2Dex/teleopdata
- Codigo de referencia: https://github.com/RLWRLD/RLDX (rama myungkyu/jitter-patch, commit 21f674b4)
