# krishnah27/smolvla-aegis-ft-step221

## Resumen

SmolVLA AEGIS FT step 221 es un checkpoint intermedio de ajuste fino del modelo SmolVLA (vision-language-action) entrenado sobre el dataset LIBERO mediante la libreria LeRobot. Lo publica el usuario krishnah27 y sus pesos suman 450.046.176 parametros (aproximadamente 450 M), almacenados en formato safetensors con un repositorio de 0,9 GB. El modelo recibe observaciones visuales y texto y emite acciones motrices continuas para controlar un robot, siguiendo la arquitectura de politicas VLA que combinan un codificador de vision y lenguaje con una cabeza de accion de tipo flow matching.

Su relevancia es acotada y de caracter experimental: no es un modelo para desplegar, sino una captura del estado de la politica en el paso 221 de entrenamiento, conservada por el autor para estudiar la evolucion temporal de la politica. El propio autor advierte que la inferencia debe hacerse con el checkpoint final (`smolvla-aegis-ft-step10607-full`), que no necesita adaptador, y que no se ha publicado tasa de exito alguna para este checkpoint.

Los metadatos no declaran licencia, idiomas ni formatos cuantizados, y el modelo no cuenta practicamente con traccion en el Hub (3 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), transformer multimodal con cabeza de accion; biblioteca LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (solo pesos completos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos completos) |
| Pipeline | robotics |
| Dataset de entrenamiento | lerobot/libero |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de SmolVLA, una politica vision-language-action que procesa observaciones de camara junto con una instruccion textual y produce un vector de accion continua para el robot. Por los parametros declarados (unos 450 M) y la libreria empleada (LeRobot), se trata de un transformer compacto que fusiona un codificador visual preentrenado con un modelo de lenguaje pequeno y una cabeza de generacion de acciones; el autor no detalla la composicion exacta de bloques ni el planificador de acciones.

El entrenamiento reportado en la model card cubre hasta el paso 221 con batch efectivo de 64, pico de memoria de GPU de 3714 MB y 1986 segundos acumulados de computo. Las ultimas perdidas registradas son 0.364, 0.383, 0.263, 0.408 y 0.562. El dataset es `lerobot/libero` e incluye, segun el titulo de la card, fotogramas de fallo. No se indica numero de tokens, composicion del dataset, si hubo RLHF o DPO, ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal o similares). Tampoco se especifica la semilla de entrenamiento mas alla de que el autor advierte que solo se uso una.

## Capacidades

- Generacion de acciones motrices continuas a partir de observaciones visuales y instrucciones en lenguaje natural (politica VLA).
- Condicionamiento multimodal: imagen de camara y texto como entrada; salida de acciones para un manipulador.
- Integracion con el ecosistema LeRobot para carga, evaluacion y entrenamiento.
- Entrenado sobre tareas de manipulacion del benchmark LIBERO.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el modelo esta pensado para instrucciones de tarea acotadas y no se publica cobertura linguistica.

## Casos de uso

- Estudio de la evolucion de politicas: el checkpoint permite comparar la curva de perdida y el comportamiento de la politica en el paso 221 frente a checkpoints posteriores (por ejemplo, `step10607-full`) para analizar convergencia y sobreajuste en manipulacion con LIBERO.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida reproducible con LeRobot para experimentar con el dataset `lerobot/libero` y ajustar hiperparametros como batch efectivo o numero de pasos.
- Analisis de coste de entrenamiento: los datos de memoria pico (3714 MB) y tiempo (1986 s) permiten dimensionar el coste de un ajuste fino de SmolVLA en una GPU consumer o de gama media.
- Ablaciones sobre fotogramas de fallo: al haberse entrenado sobre LIBERO con fotogramas de fallo, es util para aislar como influye ese tipo de datos negativos en la perdida y en el comportamiento de la politica.
- Reproduccion de experimentos academicos: para validar pipelines de evaluacion en simulacion (LIBERO) antes de invertir computo en el checkpoint completo.
- No se recomienda como politica operativa en produccion ni como base directa de un robot real: el propio autor remite al checkpoint final y advierte de que este no se ha probado en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay tasa de exito publicada para este checkpoint y que una perdida baja no demuestra que una politica de robot funcione; menciona un unico reset o semilla y ninguna prueba sobre robot real.

## Requisitos de hardware

- Pesos totales de 450 M de parametros en safetensors con repo de 0,9 GB: la huella en VRAM en precision completa (fp32) rondaria los 1,8 GB solo por pesos, y alrededor de 0,9 GB en bf16/fp16; a ello hay que sumar activaciones, imagenes de camara y buffers de inferencia (no disponibles como cifra publicada).
- El propio entrenamiento reportado consumio 3714 MB de pico de memoria de GPU con batch efectivo de 64, lo que sugiere que cabe en GPUs consumer de gama alta (RTX 3090/4090, 24 GB) con margen amplio.
- GPU recomendadas: no disponibles en la informacion; por tamano, cualquier GPU de 8-16 GB es plausiblen para inferencia en bf16, y las A100/H100 aportarian margen sobrador.
- Se desconoce si existe soporte para cuantizacion (GGUF, bitsandbytes, AWQ); no hay archivos cuantizados en el repositorio.
- Opciones de despliegue: mediante la libreria LeRobot (carga de politicas y evaluacion en simulacion); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no son el camino habitual para politicas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `krishnah27/smolvla-aegis-ft-step221` (este checkpoint) | 450 M | no disponible | sin tasa de exito publicada | no disponible | 3 descargas |
| `krishnah27/smolvla-aegis-ft-step10607-full` (checkpoint final del mismo autor) | no disponible | no disponible | sin tasa de exito publicada | no disponible | en el Hub, sin adaptador |
| SmolVLA base (Hugging Face / LeRobot) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | en el Hub |
| Otras politicas VLA para LIBERO (no se identifican en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al entorno del propio repositorio: solo el checkpoint final del mismo autor consta como alternativa directa, y la model card recomienda usarlo frente a este.

## Limitaciones y advertencias

- Checkpoint intermedio: la model card recomienda no usarlo como politica operativa y remite al checkpoint `step10607-full`, que no requiere adaptador.
- Sin evaluacion: no hay tasa de exito publicada; una perdida baja (ultimas 0,263-0,562) no garantiza que la politica funcione en un robot.
- Sin pruebas en hardware real: el autor declara que nunca se ha probado en un robot.
- Entrenado con una unica semilla, por lo que no hay evidencia de robustez ni de variabilidad entre ejecuciones.
- Sesgos conocidos: no disponibles; no hay documentacion sobre sesgos de datos, idioma o dominio.
- Riesgo de alucinacion en el sentido clasico: no aplicable al tratarse de generacion de acciones; los riesgos residen en acciones erroneas del robot, no documentadas.
- Contexto e idiomas no documentados: no consta longitud de ventana ni cobertura linguistica, lo que complica su uso con instrucciones complejas.
- Licencia no disponible: no se declara licencia en el Hub, por lo que no hay autorizacion explicita de uso comercial; cualquier uso profesional requiere contactar con el autor.
- Uso en produccion: no recomendado; se trata de una captura experimental con 3 descargas y sin validacion externa.
- Tarea acotada al dominio LIBERO: no se documenta generalizacion a otras tareas de manipulacion ni a robots reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/krishnah27/smolvla-aegis-ft-step221
- Checkpoint final recomendado por el autor: https://huggingface.co/krishnah27/smolvla-aegis-ft-step10607-full
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/libero
- Biblioteca LeRobot: https://github.com/huggingface/lerobot
