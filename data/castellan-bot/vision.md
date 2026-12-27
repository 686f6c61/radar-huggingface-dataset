# castellan-bot/vision

## Resumen

El repositorio `castellan-bot/vision` agrupa los modelos de deteccion de objetos que utiliza Castellan, un bot de codigo abierto para Clash of Clans que juega capturando la pantalla. El paquete incluye cuatro ficheros ONNX: `home.onnx` (30 MB) y `builder.onnx` (30 MB) son instancias de RF-DETR Small, un detector de objetos de Roboflow basado en DETR, afinadas a partir de los pesos publicados; `units.onnx` y `builder_units.onnx` (3 MB cada uno) son redes pequenas propias entrenadas sobre secuencias de tres imagenes consecutivas para localizar unidades y su bando durante una batalla.

La relevancia practica del repositorio es limitada fuera del proyecto: esta especializado en un unico videojuego, no publica idiomas soportados, no incluye datos de benchmarks y no expone el dataset de entrenamiento (las imagenes pertenecen a Supercell y no se distribuyen). El proyecto constituye un ejemplo aplicable de pipeline de vision por computador sobre ONNX que puede ejecutarse en CPU, con cuatro modelos que el bot descarga automaticamente en el primer arranque. El repo ocupa 0,1 GB, usa licencia Apache 2.0 y se actualizo por ultima vez el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (home.onnx y builder.onnx) y redes propias de tres fotogramas (units.onnx y builder_units.onnx) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision, no texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen ya exportados a ONNX |
| Idiomas soportados | no disponible; la model card indica que solo reconocen el juego tal y como era en diciembre de 2026, en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`home.onnx`, `builder.onnx`, `units.onnx`, `builder_units.onnx`) |

## Arquitectura y entrenamiento

`home.onnx` y `builder.onnx` parten de `roboflow/rf-detr-small`, un detector de objetos de la familia DETR (Transformer de deteccion con consultas aprendidas y asignacion bipartita) desarrollado por Roboflow, y fueron reentrenados a partir de los pesos publicados. Detectan edificios en la aldea principal y en la Base del Constructor respectivamente, con nombres de clase incrustados en el propio fichero ONNX. `units.onnx` y `builder_units.onnx` son redes mas ligeras (3 MB) disenadas por el autor que reciben tres fotogramas consecutivos como entrada y devuelven las unidades en batalla junto con su bando.

El entrenamiento se realizo sobre imagenes generadas de aldeas y batallas, con evaluacion posterior sobre imagenes reales; el procedimiento se documenta en la guia de entrenamiento del repositorio. El dataset original no se publica por derechos de Supercell sobre el arte del juego. No se indican numero de tokens, composicion detallada del dataset, uso de RLHF o DPO ni innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de objetos de tipo edificio sobre capturas de la aldea principal (`home.onnx`) y de la Base del Constructor (`builder.onnx`).
- Deteccion de unidades en batalla con identificacion del bando, empleando contexto temporal de tres imagenes consecutivas (`units.onnx`, `builder_units.onnx`).
- Inferencia en CPU, sin necesidad de GPU, gracias al formato ONNX y al tamano reducido de los modelos.
- Nombres de clase disponibles dentro de los propios ficheros ONNX, lo que permite consumir las predicciones sin un mapeo externo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision generalista ni capacidades multilingues fuera del reconocimiento visual de elementos del juego en ingles.

## Casos de uso

- Automatizacion de bots de juego: Castellan descarga los cuatro ONNX al arrancar y ejecuta inferencia sobre cada captura de pantalla para identificar edificios y unidades antes de decidir la siguiente accion.
- Desarrollo de bots de Clash of Clans similares: el repositorio ofrece modelos RF-DETR ya afinados sobre aldeas y batallas que pueden reutilizarse como punto de partida o compararse con detectores propios.
- Clasificacion y localizacion de unidades en tiempo real: `units.onnx` y `builder_units.onnx` usan tres fotogramas para distinguir el bando de cada unidad, una tarea dificil de resolver con un unico frame.
- Analisis offline de grabaciones: los modelos pueden procesarse sobre frames extraidos de videos de partidas para construir estadisticas de composicion de aldeas o unidades desplegadas.
- Despliegue en entornos sin GPU: los ficheros ONNX se ejecutan en CPU con un runtime ligero, adecuado para contenedores de bajo coste o dispositivos embebidos.
- Referencia de pipeline de datos sinteticos: la guia de entrenamiento del repositorio describe como generar imagenes de aldeas y batallas para entrenar detectores cuando no se dispone de capturas etiquetadas.
- Punto de partida para fine-tuning con RF-DETR: `home.onnx` y `builder.onnx` parten de pesos RF-DETR Small y pueden adaptarse a otros dominios visuales que requieran deteccion sobre imagenes generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al tratarse de ficheros ONNX y de modelos de 3 MB y 30 MB, la ejecucion en memoria es muy reducida.
- GPU recomendadas: no se indica ninguna; la model card afirma que los modelos corren "en un procesador normal".
- Cabe en GPU de consumo: si, en cualquier GPU con soporte de ejecucion ONNX (CUDA o DirectML), aunque no se proporciona lista concreta.
- Opciones de despliegue: el repositorio distribuye los pesos en formato ONNX, por lo que se pueden cargar con cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `castellan-bot/vision` (RF-DETR Small afinado + redes propias) | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| `roboflow/rf-detr-small` (modelo base) | no disponible | no disponible | benchmarks de RF-DETR publicados en el repositorio de Roboflow | no disponible en la informacion | Hugging Face |
| Detector DETR generalista (p. ej. DETR original de Facebook) | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| YOLO (variant pequeña) | no disponible | no disponible | no disponible en la informacion | no disponible | disponibilidad publica general |

La comparativa se limita al modelo base `roboflow/rf-detr-small` y a dos familias de detectores genericas; no se dispone de datos de rendimiento para ninguno de los competidores en la informacion proporcionada, por lo que la superioridad o inferioridad de `castellan-bot/vision` no se puede afirmar.

## Limitaciones y advertencias

- Dominio muy restringido: los modelos solo reconocen elementos de Clash of Clans tal y como aparecian en diciembre de 2026 y en ingles; cualquier cambio de arte, interfaz o idioma puede degradar su precision.
- Riesgo de alucinacion: como todo detector de objetos, puede generar falsos positivos y falsos negativos, especialmente con capturas reales frente a las imagenes sinteticas de entrenamiento.
- Sesgos conocidos: dependen del arte de Supercell y de la distribucion de las imagenes sinteticas generadas para entrenar; no hay analisis de sesgos publicado.
- Restricciones de licencia: el codigo y los pesos se publican bajo Apache 2.0, pero las imagenes de entrenamiento no se distribuyen precisamente por pertenecer a Supercell. El proyecto es un fan project sin afiliacion, respaldo ni patrocinio de Supercell, lo que conviene revisar antes de un uso comercial del bot.
- No apto para tareas generales de vision: no es un detector de proposito general ni un modelo multimodal, por lo que no debe emplearse fuera de su dominio.
- Sin datos de benchmarks ni de hardware recomendado; cualquier evaluacion en produccion debe hacerla el usuario con sus propias imagenes.
- Modelo con 0 descargas y 0 likes en Hugging Face, lo que significa que no cuenta con validacion de la comunidad ni soporte mantenido fuera del repositorio del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/castellan-bot/vision
- Modelo base: https://huggingface.co/roboflow/rf-detr-small
- Repositorio de Castellan: https://github.com/ZerNico/castellan
- Guia de entrenamiento: https://github.com/ZerNico/castellan/blob/main/docs/training.md
- Repositorio de RF-DETR: https://github.com/roboflow/rf-detr
