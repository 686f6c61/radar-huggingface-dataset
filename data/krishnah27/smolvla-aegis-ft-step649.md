# krishnah27/smolvla-aegis-ft-step649

## Resumen

SmolVLA Aegis (checkpoint step 649) es un checkpoint intermedio de un modelo de vision-language-action (VLA) basado en la arquitectura SmolVLA, entrenado por el usuario krishnah27 sobre el dataset de manipulacion robotica LIBERO (lerobot/libero). El modelo combina percepcion visual y comprension del lenguaje para emitir acciones de robot, y se distribuye a traves de la libreria LeRobot de Hugging Face con 450.046.176 parametros en formato safetensors.

Su relevancia es acotada y de caracter experimental: se trata de un punto de control conservado para estudiar la evolucion de la politica durante el entrenamiento, no de un modelo listo para despliegue. El propio autor indica que, para ejecutar la politica, debe usarse en su lugar el checkpoint completo `smolvla-aegis-ft-step10607-full`, que no requiere adaptador. El checkpoint aqui documentado corresponde al paso 649 con batch efectivo de 64 y un pico de memoria de GPU de 3714 MB.

No consta licencia, idioma ni tasa de exito publicada. El repositorio ocupa 0,9 GB y registra 5 descargas y 0 me gusta en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action; detalles internos no disponibles) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos completos) |

Metadatos adicionales del checkpoint: paso de entrenamiento 649, batch efectivo 64, pico de memoria de GPU 3714 MB, tiempo de entrenamiento acumulado 5547 s y ultimas perdidas registradas de 0,219, 0,200, 0,285, 0,273 y 0,239.

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de vision-language-action etiquetada en el Hub con `pipeline_tag: robotics` y consumida mediante la libreria LeRobot. El modelo recibe observaciones visuales y consignas en lenguaje y produce acciones para un robot; sin embargo, la model card no detalla el numero de capas, el encoders visual, el mecanismo de fusion ni el vocabulario, por lo que esos elementos quedan como no disponibles.

El entrenamiento se realizo sobre el dataset `lerobot/libero`, con encuadres de fallo (failure frames) segun el titulo de la model card. El checkpoint documentado corresponde al paso 649 de un entrenamiento cuyo pico de memoria fue de 3714 MB y que acumulaba 5547 segundos de computo. No se informa del numero total de tokens, la composicion del dataset, la presencia de RLHF o DPO, ni de innovaciones tecnicas como decodificacion especulativa. El autor advierte explicitamente que no se ha publicado tasa de exito, que se uso una sola semilla y que el modelo nunca se probo en un robot real.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales y consignas en lenguaje, en el marco de LeRobot.
- Aprendizaje de politica para tareas de manipulacion del benchmark LIBERO.
- Integracion con el pipeline `robotics` del Hub de Hugging Face.
- Pesos completos en safetensors, cargables sin adaptador.
- No se documentan capacidades de generacion de texto libre, razonamiento simbolico, matematicas, codigo, tool calling, uso de agentes, multilingue, vision general ni audio.

## Casos de uso

- Estudio de la evolucion de la politica durante el entrenamiento: el checkpoint permite comparar la perdida y el comportamiento en el paso 649 frente a checkpoints posteriores, como el paso 10607 completo, para analizar convergencia.
- Analisis de fallos en manipulacion: al haberse entrenado con failure frames del dataset LIBERO, puede emplearse en experimentos que midan como el modelo responde ante trayectorias erroneas.
- Reproduccion de experimentos academicos: investigadores que necesiten reconstruir la curva de entrenamiento de SmolVLA sobre LIBERO pueden cargar este punto de control con LeRobot y verificar los valores de perdida reportados (0,219 a 0,285 en los ultimos registros).
- Validacion de infraestructura de entrenamiento: el dato de pico de memoria de 3714 MB sirve como referencia para dimensionar GPU en replicas del entrenamiento con batch efectivo 64.
- Punto de partida para ajuste fino posterior: al ser pesos completos, puede reanudarse el entrenamiento o aplicar un ajuste especifico sobre un subconjunto de LIBERO, siempre que se acepte la ausencia de licencia declarada.
- Evaluacion comparativa de checkpoints intermedios en un banco de pruebas de robotica: util para medir si la perdida baja se traduce o no en mayor tasa de exito, algo que el autor subraya que no esta demostrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no hay tasa de exito publicada para este checkpoint y advierte de que una perdida baja no demuestra que la politica funcione. Los unicos datos numericos disponibles son las perdidas de entrenamiento (0,219, 0,200, 0,285, 0,273 y 0,239) y el pico de memoria de GPU (3714 MB).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; el entrenamiento alcanzo un pico de 3714 MB con batch efectivo 64, por lo que la inferencia en precision completa deberia situarse por debajo de esa cifra, aunque no se confirma.
- GPU recomendadas: no disponibles en la informacion proporcionada. Con 450 millones de parametros, cabria esperar compatibilidad con GPU de consumo, pero el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: LeRobot (libreria declarada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krishnah27/smolvla-aegis-ft-step649 | 450.046.176 | no disponible | sin tasa de exito publicada | no disponible | Hub de Hugging Face |
| krishnah27/smolvla-aegis-ft-step10607-full | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face; recomendado por el autor para ejecutar la politica |
| SmolVLA base | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La unica alternativa referenciada en la model card es el checkpoint completo del mismo autor (`smolvla-aegis-ft-step10607-full`), que no requiere adaptador y es el indicado para inferencia real. No se dispone de datos de modelos comparables de terceros sobre LIBERO en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha publicado tasa de exito: la perdida baja no garantiza que la politica controle un robot.
- Entrenado con una sola semilla, por lo que no hay evidencia de robustez estadistica.
- Nunca probado en un robot real; solo existe evaluacion en entrenamiento sobre LIBERO.
- Es un checkpoint intermedio (paso 649) pensado para estudiar la evolucion de la politica, no para despliegue en produccion.
- Licencia no disponible: no puede asumirse uso comercial sin confirmacion del autor.
- Idiomas no disponibles: no se documenta el soporte linguistico de las consignas.
- Datos de arquitectura interna, contexto y cuantizacion no disponibles, lo que dificulta planificar integraciones.
- El propio autor remite al checkpoint `smolvla-aegis-ft-step10607-full` para cualquier uso real de la politica.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krishnah27/smolvla-aegis-ft-step649
- Checkpoint completo recomendado: https://huggingface.co/krishnah27/smolvla-aegis-ft-step10607-full
- Dataset LIBERO en LeRobot: https://huggingface.co/datasets/lerobot/libero
