# alexever/Litho-Qwen4-H3

## Resumen

Litho-Qwen4-H3 es un estudio de arquitectura publicado por el autor alexever (bajo la etiqueta de proyecto "Pulseweave Lab" / AC) que define un conector de 553.527.300 parametros destinado a proyectar las representaciones de texto y vision de Qwen4 hacia el espacio de condicionamiento del modelo generativo MiniMax-H3. El repositorio no contiene pesos descargables, sino unicamente el codigo de arquitectura en PyTorch y las metricas de validacion obtenidas durante el entrenamiento del conector.

El problema tecnico que aborda es la sincronizacion entre el texto de un dialogo y el modelo de generacion de video/audio H3: el conector V4 separa cinco "slots" de apertura, asigna una posicion por personaje de dialogo y reserva un slot de cierre, lo que evita la repeticion de silabas que se produce cuando el cuerpo del dialogo se expande sobre tokens de formato.

Es relevante como documentacion de una arquitectura de "puente" entre un LLM/MLLM y un modelo multimodal generativo, pero no es un modelo utilizable en produccion por si mismo: el propio autor indica que no puede renderizar clips y que los parametros entrenados estan excluidos del repositorio por restricciones de la licencia de MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conector (bridge) PyTorch que mapea features de texto y vision de Qwen4 al espacio de condicionamiento de MiniMax-H3; backbone Qwen4 congelado |
| Parametros totales | 553.527.300 (solo el conector; el backbone Qwen4-35B-A3B-FP8 es externo y congelado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el backbone referenciado se ofrece en FP8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor remite a la licencia upstream de MiniMax-H3, con restricciones territoriales y de redistribucion) |
| Formato de pesos | no disponible; el repositorio solo contiene codigo de arquitectura y `metrics.json` (sin pesos H3 descargables) |

## Arquitectura y entrenamiento

El componente principal es un conector V4 de 553.527.300 parametros que recibe las representaciones de Qwen4 (texto y vision) y las proyecta en el espacio de condicionamiento de MiniMax-H3. Un detalle de diseno destacado es la division en cinco slots de apertura, una posicion dedicada por personaje de dialogo y un slot de cierre, pensado para que el cuerpo del dialogo no se "estirague" sobre tokens de formato y provoque silabas repetidas.

El conector se inicializo (warm start) a partir de un puente anterior y se entreno usando el encoder nativo de H3 como "maestro" de caracteristicas (feature teacher). El conjunto de datos consta de 7.609 ejemplos de entrenamiento y 400 de validacion. En el paso 3.600, la curva de validacion registra una similitud coseno de atencion de 0,9613 y una similitud coseno del cuerpo de dialogo de referencia de 0,9463. No hay informacion sobre el numero de tokens vistos, la composicion del dataset ni si se aplico RLHF o DPO; al tratarse de un conector entrenado por destilacion de features, no se indica alineacion por preferencias.

## Capacidades

- Proyeccion de features de texto y vision de Qwen4 al espacio de condicionamiento de MiniMax-H3.
- Separacion estructurada de dialogos: cinco slots de apertura, un slot por personaje y un slot de cierre.
- Evita repeticion de silabas en el cuerpo de dialogo al desacoplar el contenido de los tokens de formato.
- Entrenamiento por destilacion de features con el encoder nativo de H3 como maestro.
- Generacion de texto, codigo, matematicas, tool calling o agentes: no disponibles en este repositorio (dependen del backbone Qwen4, no incluido como parte del modelo).
- Vision, audio o thinking mode: no disponible en el conector.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Estudio de arquitecturas de puente LLM/MLLM a modelos generativos: el repositorio permite revisar la implementacion del conector V4 en `apparatus/h3.py` y reproducir el diseno de slots por personaje en otros proyectos de condicionamiento.
- Investigacion sobre sincronizacion de dialogo: la estrategia de slots de apertura, personaje y cierre sirve como referencia para mitigar la repeticion de silabas en pipelines de texto a video/audio.
- Evaluacion de metricas de representacion: el archivo `metrics.json` con la curva completa hasta el paso 3.600 permite auditar como evoluciona la similitud coseno de atencion y de cuerpo de dialogo durante el entrenamiento del conector.
- Destilacion de features como tecnica de entrenamiento: el uso del encoder nativo de H3 como maestro es replicable para entrenar conectores sin anotaciones explicitas de alineacion.
- Base para trabajos comparativos de la coleccion "litho-apparatus": los estudios Wan, H3 y Drama comparten planteamiento y permiten comparar variantes de conector sobre el mismo backbone.
- Prototipado interno de investigacion: util para equipos que ya dispongan de acceso a Qwen4 y MiniMax-H3 y quieran integrar el conector como pieza intermedia, siempre que resuelvan las restricciones de licencia de H3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas cifras reportadas son metricas de representacion del conector, no de calidad generativa:

| Metrica | Valor | Paso |
|---|---|---|
| Similitud coseno de atencion (validacion) | 0,9613 | 3.600 |
| Similitud coseno del cuerpo de dialogo de referencia (validacion) | 0,9463 | 3.600 |
| Ejemplos de entrenamiento | 7.609 | - |
| Ejemplos de validacion | 400 | - |

El propio autor advierte que estas metricas de representacion no permiten establecer lip sync, pronunciacion precisa ni paridad visual.

## Requisitos de hardware

- VRAM para el conector: no disponible. Con 553.527.300 parametros, el conector en FP16 ocuparia aproximadamente 1,1 GB solo en pesos, pero no se publican requisitos oficiales.
- El backbone Qwen4-35B-A3B-FP8 referenciado es un modelo MoE de 35.000 millones de parametros totales en FP8; su huella en VRAM no se detalla en la informacion disponible.
- GPUs recomendadas: no disponible. No se indica A100, H100 ni RTX 4090.
- Encaje en GPU consumer: no disponible. El conector por si solo seria pequeno, pero el repositorio no permite renderizar clips ni ejecutar inferencia completa sin los pesos de H3.
- Opciones de despliegue: no disponible. No hay pesos ni instrucciones para vLLM, llama.cpp, Ollama o TGI; solo codigo PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Litho-Qwen4-H3 | Conector entre Qwen4 y MiniMax-H3 | 553.527.300 (conector) | no disponible | no disponible (sujeta a H3) | Codigo y metricas; sin pesos |
| Litho-Qwen4-Wan | Conector entre Qwen4 y Wan | no disponible | no disponible | no disponible | Segun la coleccion litho-apparatus |
| Litho-Qwen4-Drama | Conector entre Qwen4 y Drama | no disponible | no disponible | no disponible | Segun la coleccion litho-apparatus |
| MiniMax-H3 | Modelo generativo multimodal | no disponible | no disponible | Restricciones territoriales y de redistribucion | Pesos upstream en Hugging Face |

La comparativa se limita a los estudios hermanos de la misma coleccion; no hay datos publicados para comparar el conector con otros puentes de la comunidad.

## Limitaciones y advertencias

- El repositorio no incluye pesos H3 descargables: solo contiene la arquitectura en PyTorch y `metrics.json`; no puede renderizar clips por si mismo.
- Los parametros entrenados y los activos upstream quedan excluidos pendientes de aclarar los derechos de distribucion.
- La licencia de MiniMax-H3 incluye restricciones territoriales y de redistribucion que condicionan cualquier uso derivado.
- Las metricas presentadas son de representacion (similitud coseno); no acreditan lip sync, pronunciacion correcta ni paridad visual.
- La licencia del propio repositorio Litho-Qwen4-H3 no esta declarada, y no se indican idiomas soportados.
- No hay datos sobre sesgos, tasa de alucinacion ni comportamiento fuera de dominio.
- Al tratarse de un estudio de arquitectura con 0 descargas y 0 likes, no hay evidencia externa de reproducibilidad ni de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexever/Litho-Qwen4-H3
- Metricas registradas: https://huggingface.co/alexever/Litho-Qwen4-H3/blob/main/metrics.json
- Coleccion litho-apparatus: https://huggingface.co/collections/alexever/litho-apparatus-6b31b0bad558bc54c065b72d
- Estudio Litho-Qwen4-Wan: https://huggingface.co/alexever/Litho-Qwen4-Wan
- Estudio Litho-Qwen4-Drama: https://huggingface.co/alexever/Litho-Qwen4-Drama
- Repositorio de codigo (Apparatus): https://github.com/ac1982/Apparatus
- Codigo del conector H3: https://github.com/ac1982/Apparatus/blob/main/apparatus/h3.py
- Backbone congelado Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo upstream MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia upstream de MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
