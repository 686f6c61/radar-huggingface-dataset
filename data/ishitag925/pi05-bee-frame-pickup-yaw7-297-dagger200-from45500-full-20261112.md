# ishitag925/pi05-bee-frame-pickup-yaw7-297-dagger200-from45500-full-20261112

## Resumen

Pi0.5 bee-frame pickup es un modelo de politica robotica (vision-language-action, VLA) obtenido por ajuste fino del modelo base Pi0.5 de Physical Intelligence sobre un dataset propio de demostraciones y episodios DAgger para una tarea concreta de recogida de un marco de abeja (bee-frame) con un brazo Piper-X. Lo publica el usuario ishitag925 en Hugging Face bajo la libreria `openpi`, la implementacion oficial de OpenPI de Physical Intelligence, y esta pensado para control de manipulacion en robot real, no para generacion de texto.

El modelo parte del checkpoint del paso 45500 del entrenamiento previo y se ha afinado con una tasa de aprendizaje plana de 5e-6 sobre el dataset `ishitag925/bee-frame-pickup-yaw7-297-dagger200-lerobot`, que combina demostraciones iniciales con 200 episodios de DAgger (intervenciones humanas correctivas). El repositorio publica checkpoints cada 500 actualizaciones del optimizador bajo `checkpoints/STEP/`, con etiquetas `step-STEP` coincidentes, e incluye los parametros completos de la politica y los assets de normalizacion.

Es relevante como ejemplo reproducible de ajuste fino de un VLA de ultima generacion para una tarea industrial muy especifica (manipulacion de marcos de colmena), con receta exacta documentada en `run_config.json` y `project_config.py`. El tamano del repositorio (aproximadamente 1,3 TB) refleja la acumulacion de multiples checkpoints completos, no el tamano de un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Pi0.5 (openpi); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos de politica OpenPI (checkpoints `checkpoints/STEP/`); formatos concretos no disponibles |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Pi0.5, la version 0.5 de la familia Pi de Physical Intelligence, implementada en la libreria `openpi`. Se trata de un modelo de politica que mapea observaciones visuales y estado del robot a acciones de control; la model card no detalla la arquitectura interna (transformer, mezcla de expertos o hibrida), el numero de parametros ni la composicion exacta del dataset de preentrenamiento del modelo base.

El ajuste fino se realizo sobre el dataset `ishitag925/bee-frame-pickup-yaw7-297-dagger200-lerobot`, que combina demostraciones de la tarea con 200 episodios de DAgger (intervenciones humanas correctivas durante la ejecucion de la politica). Se partio del paso 45500 de un entrenamiento previo y se aplico una tasa de aprendizaje plana de 5e-6. La receta exacta esta en `run_config.json` y `project_config.py`. Los checkpoints se publican cada 500 actualizaciones del optimizador; el estado del optimizador no se incluye en el repositorio (permanece en la infraestructura del autor para reanudar el entrenamiento). No hay split de evaluacion reservado y, segun el autor, la perdida de entrenamiento no demuestra exito de la politica.

## Capacidades

- Control robotico de manipulacion: genera acciones para un brazo Piper-X en la tarea de recogida de un marco de abeja (bee-frame) con orientacion yaw7.
- Politica visuomotora: procesa observaciones visuales y estado del robot para producir comandos de accion.
- Aprendizaje por imitacion con correcciones: incorpora episodios DAgger para corregir modos de fallo de la politica base.
- Ajuste fino sobre un VLA preentrenado: hereda las capacidades del modelo base Pi0.5, aunque la model card no las detalla.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues; se trata de un modelo de robotica, no de un LLM de proposito general.
- No se documentan modos especiales (thinking, vision general, audio) mas alla del uso previsto como politica robotica.

## Casos de uso

- Recogida automatizada de marcos de abeja en apicultura: el modelo ejecuta la tarea concreta para la que fue entrenado, tomando el marco con el brazo Piper-X y aplicando la orientacion yaw7 aprendida.
- Investigacion en aprendizaje por imitacion: sirve como referencia reproducible de un pipeline DAgger sobre un VLA, con receta documentada y checkpoints intermedios para estudiar la evolucion del entrenamiento.
- Evaluacion de ajuste fino de Pi0.5: permite comparar el comportamiento de distintos checkpoints (cada 500 pasos) sobre la misma tarea y el mismo robot.
- Base para nuevas tareas de manipulacion: al partir de un VLA preentrenado, puede reutilizarse como inicializacion para tareas similares de picking con el mismo brazo.
- Despliegue en laboratorio con robot real: integrable mediante la libreria `openpi` en un stack de control de un Piper-X para pruebas controladas.
- Docencia y divulgacion tecnica: ejemplo concreto de como se documenta y publica un ajuste fino de robotica, incluyendo normalizacion y configuracion de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe un split de evaluacion reservado y que la perdida de entrenamiento no establece el exito de la politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamano del modelo base Pi0.5, que no se especifica en la informacion proporcionada.
- GPU recomendadas: no disponibles. Para inferencia de politicas VLA de esta familia suele requerirse GPU con memoria suficiente para el modelo completo, pero no hay datos concretos en la informacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria `openpi` (implementacion oficial de Physical Intelligence); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de robotica de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi0.5 bee-frame pickup (este modelo) | no disponible | no disponible | Manipulacion robotica (bee-frame, Piper-X) | no disponible | Hugging Face, repo de 1,3 TB |
| Pi0.5 base (Physical Intelligence) | no disponible | no disponible | Politica VLA general | no disponible | Referencia en openpi |
| Alternativas VLA (p. ej. OpenVLA, RT-2) | no disponible en esta ficha | no disponible | Manipulacion general | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable con modelos similares.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta afinado para una unica tarea (recogida de bee-frame con yaw7 en un Piper-X); no se espera que generalice a otras tareas u objetos.
- Sin evaluacion reservada: el autor advierte que no hay split de evaluacion y que la perdida de entrenamiento no demuestra exito de la politica; el rendimiento real debe validarse en robot.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idioma y contexto no aplicables: al ser un modelo de robotica, no se documentan capacidades linguisticas ni ventana de contexto.
- Riesgo de sobreajuste al dataset DAgger: al entrenarse con 200 episodios de correcciones, el comportamiento puede degradarse fuera de la distribucion de esas demostraciones.
- Estado del optimizador no incluido: los checkpoints no permiten reanudar el entrenamiento tal cual; solo contienen parametros de politica y normalizacion.
- Tamano del repositorio muy elevado (aproximadamente 1,3 TB): requiere almacenamiento y ancho de banda considerables para descargar todos los checkpoints.
- Sesgos: no documentados en la informacion proporcionada; en robotica suelen aparecer sesgos derivados de las condiciones de captura y del entorno de las demostraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishitag925/pi05-bee-frame-pickup-yaw7-297-dagger200-from45500-full-20261112
- Dataset de entrenamiento: https://huggingface.co/datasets/ishitag925/bee-frame-pickup-yaw7-297-dagger200-lerobot
- OpenPI (Physical Intelligence): no disponible en la informacion proporcionada
- Paper de Pi0.5: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
