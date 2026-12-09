# Myungkyu/rldximg_robotwin_b128_60k

## Resumen

rldximg_robotwin_b128_60k es un ajuste fino (fine-tuning) del modelo RLDX-1-PT de RLWRLD, un modelo de vision-lenguaje-accion (VLA) orientado a robotica. Lo publica el usuario Myungkyu en Hugging Face como "baseline vanilla" para el leaderboard de RoboTwin 2.0, un conjunto de referencia de manipulacion robotica con 50 tareas y 50 episodios de demostracion por tarea en configuracion demo_clean, sobre el robot Aloha-AgileX y con la exportacion oficial de LeRobot. El modelo no es un LLM conversacional: es un policy de robot que recibe imagenes de camaras e instrucciones en lenguaje natural y emite acciones motoras.

El checkpoint tiene 6.912.896.320 parametros (unos 6,9 mil millones) en formato safetensors, con un repositorio de 13,8 GB. Se entreno con batch 128 durante 60.000 pasos y se publica el checkpoint final sin el estado del optimizador. La relevancia actual es doble: por un lado, sirve como referencia reproducible para quien quiera comparar sus propios fine-tunings sobre RoboTwin 2.0; por otro, documenta una receta concreta de entrenamiento (enmascarado de ruido por dimension, dropout de estado, tres vistas de camara y horizonte de accion de 50 pasos) que puede reutilizarse en otros dominios de manipulacion.

La informacion publicada es escasa: no hay licencia declarada, no se especifican idiomas ni resultados de benchmarks propios, y la model card se limita a describir la configuracion de entrenamiento. Cualquier evaluacion de rendimiento debe hacerse contra el leaderboard de RoboTwin 2.0 o reproduciendo el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (vision-lenguaje-accion), video length 4 / stride 2, tres vistas de camara, horizonte de accion 50 |
| Parametros totales | 6.912.896.320 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea de RoboTwin estan en ingles, pero no se declara cobertura multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | RLWRLD/RLDX-1-PT |
| Dataset de entrenamiento | TianxingChen/RoboTwin2.0 (50 tareas x 50 episodios demo_clean, Aloha-AgileX, exportacion LeRobot) |
| Entradas | imagenes de cabeza y de munecas izquierda/derecha, estado articular de 14 dimensiones, instruccion de tarea |
| Salidas | objetivos articulares absolutos de 14 dimensiones |
| Pasos de entrenamiento | 60.000 con batch 128 |
| Tamano del repositorio | 13,8 GB |
| Codigo de referencia | RLWRLD/RLDX en la rama myungkyu/jitter-patch, commit 21f674b4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de RLDX-1-PT, un VLA que combina un backbone de video-lenguaje con un cabezal de acciones. La configuracion de este fine-tuning usa longitud de video 4 con stride 2, tres vistas de camara (cabeza y dos munecas) y un horizonte de accion de 50 pasos. Las entradas son las imagenes de las tres camaras, el estado articular de 14 dimensiones y la instruccion textual de la tarea; la salida son objetivos articulares absolutos de 14 dimensiones, lo que encaja con la morfologia del robot Aloha-AgileX.

El entrenamiento se hizo sobre el dataset RoboTwin 2.0 en configuracion co-train: 50 tareas con 50 episodios demo_clean cada una, exportadas con el formato oficial de LeRobot. Se aplicaron dos tecnicas destacables: enmascarado de ruido por dimension (action_noise_mask_dim=14) y dropout de estado con probabilidad 0,5, que obligan al modelo a no depender en exceso de la observacion de estado y a robustecer la prediccion ante ruido en las acciones. El optimizador trabajo con batch 128 durante 60.000 pasos. No se documentan el numero total de tokens vistos, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un policy de robot, esos terminos no aplican de la misma forma que en un LLM.

## Capacidades

- Generacion de acciones motoras de 14 dimensiones (objetivos articulares absolutos) a partir de observaciones visuales y estado articular.
- Percepcion multi-vista: procesa simultaneamente imagenes de camara de cabeza y de ambas munecas.
- Seguimiento de instrucciones en lenguaje natural para especificar la tarea a ejecutar.
- Prediccion de horizontes de accion de 50 pasos, util para control con planificacion a corto plazo.
- Acondicionamiento temporal sobre secuencias de video (longitud 4, stride 2) para capturar dinamica del entorno.
- Robustez parcial ante ruido y ante ausencia de estado gracias al enmascarado de ruido por dimension y al state dropout 0,5.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito; no aplica a un modelo de este tipo.
- No se documentan capacidades de vision general, audio ni generacion de texto libre.

## Casos de uso

- Baseline reproducible para RoboTwin 2.0: sirve como punto de partida para comparar fine-tunings propios sobre las mismas 50 tareas y el mismo protocolo demo_clean, ya que la receta de entrenamiento esta descrita con detalle (batch, pasos, enmascarado, dropout).
- Investigacion en manipulacion bimanual: el modelo emite 14 dimensiones de accion, adecuadas para robots tipo Aloha-AgileX con dos brazos y pinzas, lo que permite experimentar con politicas bimanuales sobre tareas de ensamblaje o recogida.
- Evaluacion de tecnicas de robustez: el enmascarado de ruido por dimension y el state dropout 0,5 hacen del checkpoint un candidato para estudiar como afecta la ausencia o el ruido de estado a la precision de las acciones.
- Aprendizaje por imitacion con multiples camaras: util para estudiar el efecto de anadir vistas de muneca frente a usar solo la camara de cabeza en tareas de precision.
- Prototipado de pipelines VLA en simulacion: integrable en entornos de simulacion compatibles con LeRobot para validar el bucle observacion-accion antes de pasar a hardware.
- Docencia y divulgacion: al ser un baseline con receta publica y pesos abiertos, sirve para explicar el ciclo completo de un modelo VLA (datos, entrenamiento, evaluacion en leaderboard).
- Comparacion de arquitecturas VLA: permite contrastar RLDX-1-PT frente a otros backbones sobre el mismo dataset y protocolo de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito por tarea ni puntuaciones del leaderboard de RoboTwin 2.0; solo describe la configuracion de entrenamiento. Cualquier cifra de rendimiento debe obtenerse reproduciendo la evaluacion oficial.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 27-28 GB solo para pesos, mas activaciones y buffers de video; en bf16/fp16 se reduce a unos 14 GB para pesos, con overhead adicional por las tres vistas de camara y el horizonte de 50 pasos.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa y para entrenamiento o fine-tuning; en bf16 una RTX 4090 (24 GB) puede alojar los pesos, pero el margen para activaciones y procesamiento multi-vista es ajustado.
- Cabe en GPU de consumo: si, en bf16 sobre RTX 4090 o GPUs con 24 GB o mas, siempre que se gestione con cuidado el batch y la resolucion de las tres camaras; en fp32 no cabe en GPUs de consumo habituales.
- Opciones de despliegue: el codigo de referencia es RLWRLD/RLDX (rama myungkyu/jitter-patch), por lo que el despliegue natural es mediante ese repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLMs y no a policies de robot.
- Latencia y throughput: no disponibles. Dependen del hardware, de la resolucion de las camaras y de la frecuencia de control del robot; el horizonte de 50 pasos sugiere ejecucion en bloques de acciones mas que inferencia paso a paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldximg_robotwin_b128_60k | 6,9 B | horizonte de accion 50, video length 4 | 3 camaras + estado 14-d + instruccion | no disponible | Hugging Face (36 descargas) |
| RLWRLD/RLDX-1-PT (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros baselines de RoboTwin 2.0 | no disponible | no disponible | no disponible | no disponible | leaderboard de RoboTwin 2.0 |

No se dispone de datos publicados de modelos comparables de la misma categoria (VLA para manipulacion bimanual) en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar el repositorio base antes de cualquier despliegue productivo.
- Entrenado exclusivamente sobre RoboTwin 2.0 en configuracion demo_clean: el dominio es estrecho (50 tareas, simulacion, robot Aloha-AgileX) y la generalizacion a otros robots, objetos o entornos reales no esta documentada.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de tasa de exito que permita valorar su calidad frente a alternativas.
- Riesgo de sobreajuste a las condiciones de simulacion y a las instrucciones de tarea del dataset; el rendimiento en lenguaje natural libre o en instrucciones fuera de distribucion es desconocido.
- El checkpoint publicado no incluye el estado del optimizador, lo que limita reanudar el entrenamiento exactamente donde se dejo.
- El codigo de referencia apunta a una rama concreta (myungkyu/jitter-patch, commit 21f674b4), no a la version principal del repositorio; la reproducibilidad depende de esa rama.
- No se documentan sesgos, cobertura idiomatica ni comportamiento ante entradas adversarias; al ser un policy de robot, los riesgos relevantes son de seguridad fisica en caso de desplegarse en hardware real sin validacion previa.
- El repositorio pesa 13,8 GB y requiere hardware con VRAM suficiente; no hay variantes cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldximg_robotwin_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset RoboTwin 2.0: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Codigo de referencia (rama usada): https://github.com/RLWRLD/RLDX/tree/myungkyu/jitter-patch (commit 21f674b4)
