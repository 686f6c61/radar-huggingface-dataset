# jrubiosainz/microduck-tug-r1078-291c0550

## Resumen

`microduck-tug-r1078-291c0550` es una política de control entrenada por el usuario jrubiosainz para la disciplina Tug of War de Microduck Arena, un entorno de simulación de robótica publicado en Hugging Face Spaces por Pollen Robotics. Se trata de una entrada de competición, no de un modelo de propósito general: su único objetivo es ganar combates simulados de tirar de la cuerda dentro de ese entorno.

El repositorio es un "remix" que parte de los mejores resultados publicados por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) y añade una búsqueda propia que modifica unas pocas acciones al final de cada combate. El modelo se distribuye en formato ONNX con la librería `microduck` y su pipeline es `robotics`.

Es relevante como ejemplo de flujo de trabajo colaborativo y reproducible en robótica simulada: incluye trazas de verificación, hashes SHA-256 de la política y recibos de repetición en dos procesos independientes, aunque no constituye un controlador válido para robots físicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe la arquitectura; usa ONNX Runtime para inferencia) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en ONNX) |
| Idiomas soportados | No disponible (el modelo no es de texto; es una política de control) |
| Licencia | No disponible (los autores de origen no declaran licencia; solo se incluye Apache-2.0 de alexhegit) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de la red: el repositorio no documenta capas, características de entrada/salida ni tamaño. Se ejecuta mediante ONNX Runtime (versión 1.24.4 en el entorno de validación) sobre Python con numpy 2.4.1 y MuJoCo 3.10.0.

El entrenamiento combina 20 modelos base de terceros y propios (marcados como `merge` en `base_model_relation`) y una búsqueda propia posterior: el modelo reutiliza los mejores combates publicados por semilla y, mediante búsqueda, modifica unas pocas acciones cercanas al final de cada combate, las reproduce con el código de Arena y conserva el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada combate no se tocan. El resultado medio es de 169,722782 cm en las cinco semillas de rating evaluadas.

## Capacidades

- Contiene políticas para los combates de rating (Tug of War) de Microduck Arena en cinco semillas (Seed 1 a Seed 5), con distancias entre 169,23400 cm y 170,31893 cm.
- Reutiliza la red de `microduck-tug-cup8-a66-g66-centre` para el resto de combates, incluidos los de copa.
- Ejecuta inferencia en simulación con MuJoCo y ONNX Runtime.
- Verificado con doble ejecución en procesos Linux x86_64 independientes ("runner 5"), con resultados y trazas idénticas.
- Política identificada por SHA-256: `291c05504cd1ef139dccdfc4ba7112bde7e2e9e4115b8398ac1520a500b8c2dc`.
- No dispone de capacidades de lenguaje, visión, tool calling ni agentes.

## Casos de uso

- Participación en Microduck Arena (Tug of War): el modelo se envía directamente como entrada a la competición para obtener los resultados de rating documentados en la tabla de la model card.
- Investigación sobre búsqueda local en políticas de control: sirve de referencia para estudiar cómo pequeñas modificaciones de acciones tardías producen mejoras medibles (0,000197 cm en Seed 1, 0,007033 cm en Seed 4).
- Reproducción reproducida de experimentos de robótica simulada: el recibo `x86-replay-receipt.json` y la doble ejecución permiten validar que el entorno produce resultados deterministas.
- Evaluación de técnicas de *merging* de políticas: al combinar 20 modelos base, el repositorio documenta un caso práctico de ensamblaje de políticas de control.
- Benchmarking de pipelines de simulación: útil para comparar versiones de numpy, MuJoCo y ONNX Runtime con una tarea repetible y con trazas verificables.
- Docencia y divulgación sobre robótica simulada: el formato de la model card (tabla de combates, orígenes y deltas) es un ejemplo didáctico de registro de resultados y atribución.
- Auditoría de licencias en trabajos colaborativos: el archivo `NOTICE` y la sección de créditos muestran cómo documentar orígenes sin relicenciar material ajeno.

## Benchmarks y rendimiento

Resultados de los combates de rating incluidos en la model card:

| Semilla | Distancia (cm) | Origen | Mejora propia |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912) | +0,000197 |
| Seed 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e` | sin cambios |
| Seed 3 | 170,01991 | alinalabaz `tug-rating-v162` | sin cambios |
| Seed 4 | 170,31893 | alinalabaz `tug-rating-v157` (170,31189) | +0,007033 |
| Seed 5 | 169,32176 | alinalabaz `tug-rating-v150` | sin cambios |
| **Media** | **169,722782** | | |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es 0,0 GB y no se indica número de parámetros.
- GPU recomendadas: no disponible; al ser una política ONNX de simulación, no requiere GPU dedicada necesariamente.
- Compatibilidad con GPU de consumo: no confirmado, pero el entorno de verificación documentado es Linux x86_64 con ONNX Runtime 1.24.4 en CPU.
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.4), MuJoCo 3.10.0 y numpy 2.4.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado (media rating) | Licencia | Notas |
|---|---|---|---|---|
| microduck-tug-r1078-291c0550 | Política ONNX (remix) | 169,722782 cm | No disponible | Añade búsqueda propia a los mejores combates |
| alinalabaz/tug-rating-v123 / v150 / v157 / v162 | Políticas base | Según tabla (169,32–170,32 cm por semilla) | No declarada | Fuente principal de los combates de rating |
| jrubiosainz/microduck-tug-r806-21fea38e | Política base | 169,23400 cm (Seed 2) | No declarada | Reutilizada sin cambios |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | Política base | No disponible | No declarada | Red usada para combates de copa |

No se dispone de comparativas con modelos fuera de la familia Microduck Arena.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Uso restringido a la tarea Tug of War de Microduck Arena; no sirve para tareas generales de robótica o lenguaje.
- Licencias de los modelos base sin declarar: no se relicencia el trabajo de terceros y el autor no pidió permiso a los autores originales; si alguno objetase, hay que abrir una discusión en el repositorio.
- Sesgos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo generativo de texto), aunque no se ha verificado el comportamiento fuera del entorno simulado.
- Mejora muy pequeña respecto a los modelos base (0,000197 cm y 0,007033 cm en dos semillas; el resto sin cambios), por lo que el beneficio práctico es limitado.
- Dependencia de versiones concretas del entorno (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) para garantizar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1078-291c0550
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base: alinalabaz/microduck-tug-rating-v123
- Base: jrubiosainz/microduck-tug-r806-21fea38e
- Base: alinalabaz/microduck-tug-rating-v162
- Base: alinalabaz/microduck-tug-rating-v157
- Base: alinalabaz/microduck-tug-rating-v150
- Base: jrubiosainz/microduck-tug-cup8-a66-g66-centre
