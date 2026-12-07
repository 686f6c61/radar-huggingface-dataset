# cyclefive/dart-tip

## Resumen

Dart tip detector es un modelo de deteccion de objetos de una sola clase construido sobre la libreria Ultralytics (familia YOLO) y publicado por el usuario cyclefive. Su tarea es localizar en una imagen de una diana el punto exacto en el que la punta de acero de cada dardo penetra en la diana; ese punto se transforma despues en una puntuacion mediante la calibracion de la diana que realiza el proyecto anfitrion. No es un modelo de lenguaje ni un modelo generativo: es un detector visual especializado y de proposito muy concreto.

El modelo forma parte del proyecto dart-scorer, disponible en GitHub, que automatiza el recuento de dardos en una partida. La version publicada es tip-v1, con fecha de diciembre de 2026, y se distribuye como pesos entrenados con Ultralytics. El repositorio de Hugging Face ocupa 0.0 GB segun los metadatos, lo que sugiere que los pesos reales pueden no estar alojados directamente en el repo o que el tamano no se ha reportado correctamente.

La relevancia de este modelo es acotada: se trata de una contribucion de nicho para un proyecto personal o de pequeno alcance, sin descargas ni likes en el momento de la consulta. No hay informacion publica sobre arquitectura interna, numero de parametros, contexto (no aplica) ni datos de entrenamiento mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia Ultralytics), deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (pesos Ultralytics; formato concreto no indicado) |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de un modelo YOLO de una clase entrenado con la libreria Ultralytics. No se especifica la variante concreta (n, s, m, l o x), el numero de parametros, la resolucion de entrada, el numero de epocas ni la composicion del dataset. La clase unica es el punto de entrada de la punta de acero en la diana.

Respecto a los datos, la tabla de versiones menciona "training frames" contados como click / play, pero el valor aparece como "-" para tip-v1, por lo que no se conoce el volumen de entrenamiento. La evaluacion end to end se realizo sobre un test split de 45 fotogramas de un solo dia, con la calibracion en uso en ese momento, alcanzando un 98%. No se documenta si hubo aumento de datos, balanceo de clases ni estrategia de validacion adicional.

## Capacidades

- Deteccion de objetos de una sola clase: localiza el punto de impacto de la punta de acero de cada dardo sobre una diana.
- Salida compatible con el pipeline de Ultralytics (cajas delimitadoras y puntuaciones de confianza).
- Integracion con el scorer del proyecto dart-scorer para convertir la deteccion en puntuacion mediante calibracion de la diana.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla de la deteccion descrita.

## Casos de uso

- Recuento automatico de dardos en una partida: el modelo detecta cada punta sobre la diana y el scorer calcula la puntuacion, eliminando la necesidad de anotacion manual.
- Digitalizacion de partidas amateur: un movil o camara fija captura la diana y el sistema registra los lanzamientos en tiempo real.
- Entrenamiento y analisis de jugadores: al registrar la posicion exacta de cada impacto se pueden generar estadisticas de dispersion y precision por jugador.
- Integracion en aplicaciones de ocio o competicion local: el detector sirve como componente de vision en un marcador electronico.
- Verificacion de lanzamientos en ligas pequenas: permite revisar imagenes registradas para confirmar puntuaciones discutidas.
- Prototipos de vision con Ultralytics: sirve como ejemplo de fine-tuning de una clase sobre un dominio muy especifico para desarrolladores que quieran replicar el flujo.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Precision end to end | 98% | Test split de 45 fotogramas de un solo dia, con la calibracion en uso entonces |

No se han publicado resultados de benchmarks estandar (mAP, precision/recall por clase, latencia) en la informacion disponible. El dato del 98% corresponde a la metrica end to end definida por el autor (proporcion de dardos puntuados correctamente en fotogramas reservados), no a una metrica estandar de deteccion.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de la variante YOLO concreta, que no se especifica.
- GPU recomendadas: no disponible; al ser un modelo Ultralytics, cabe esperar que funcione en GPUs consumer, pero no se confirma.
- Compatibilidad con GPU consumer: probable para variantes pequenas de YOLO, sin datos oficiales.
- Opciones de despliegue: el autor indica el flujo `uv run weights pull tip-v1` y `uv run scorer`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de puntas de dardo ni datos que permitan una comparacion rigurosa con otras variantes YOLO.

## Limitaciones y advertencias

- Entrenado y validado sobre un unico conjunto de 45 fotogramas de un solo dia; la generalizacion a otras dianas, iluminaciones, camaras o angulos no esta demostrada.
- El 98% end to end depende de la calibracion de la diana en uso; cambios en la calibracion pueden degradar la puntuacion.
- Modelo de una sola clase: no detecta otros elementos ni dardos que no hayan impactado en la diana.
- No hay informacion sobre sesgos, tasa de falsos positivos o comportamiento en condiciones adversas.
- Licencia AGPL-3.0: el uso comercial o la distribucion como servicio pueden quedar sujetos a obligaciones de copyleft; conviene revisar los terminos antes de integrarlo en un producto.
- El repositorio no registra descargas ni likes, y el tamano reportado es 0.0 GB, lo que genera dudas sobre la disponibilidad efectiva de los pesos.
- No hay garantia de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyclefive/dart-tip
- Proyecto dart-scorer: https://github.com/cycle-five/dart-scorer
