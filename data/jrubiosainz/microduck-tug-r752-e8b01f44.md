# jrubiosainz/microduck-tug-r752-e8b01f44

## Resumen

`jrubiosainz/microduck-tug-r752-e8b01f44` es una política de control entrenada para la competición de robótica simulada Tug of War de Microduck Arena, un espacio de Hugging Face mantenido por Pollen Robotics. El modelo no es un modelo de lenguaje ni un controlador para robots físicos: es una política neuronal que genera secuencias de acciones en el simulador MuJoCo y que se evalúa por la distancia máxima recorrida en centímetros durante una partida.

La ficha corresponde a un "remix" que parte de las mejores políticas publicadas por otros participantes (`alinalabaz`, `jrubiosainz`, `DenRakEiw`, `rumezhak`, `alexhegit`) y aplica una búsqueda local que modifica únicamente las últimas acciones de cada partida, conservando el cambio si la puntuación mejora al reproducirla con el código oficial de la Arena. El resultado declarado es una media de 169,196255 cm en cinco semillas de evaluación.

La relevancia es acotada pero concreta: muestra un flujo de trabajo de mejora iterativa y reproducible sobre políticas pequeñas exportadas a ONNX, con verificación cruzada mediante dos procesos Linux x86_64 y un recibo de repetición. El repositorio ocupa 0,0 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor declara que las fuentes no tienen licencia salvo `alexhegit`, que es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la topología interna de la red (capas, dimensión de las activaciones ni número de parámetros). Lo que sí se detalla es el procedimiento de construcción: cada una de las cinco partidas de evaluación parte de la mejor política publicada para esa semilla y se aplica una búsqueda que ajusta un pequeño número de valores de acción cerca del final de la partida. Las primeras 26 acciones de cada partida quedan intactas. Cada candidato se reproduce con el código de la Arena y se conserva solo si la puntuación es superior.

Las cinco semillas evaluadas y su procedencia son:

| Rating bout | cm | Origen |
|---|---|---|
| Seed 1 | 169,71906 | parte de `alinalabaz/tug-rating-v88` (169,19082 cm); la búsqueda añade 0,528240 cm |
| Seed 2 | 169,23399 | parte de `alinalabaz/tug-rating-v66` (169,13251 cm); añade 0,101483 cm |
| Seed 3 | 168,93792 | parte de `jrubiosainz/tug-r613-89c70ab5` (168,93792 cm); sin cambios |
| Seed 4 | 169,47476 | parte de `alinalabaz/tug-rating-v119` (169,47476 cm); sin cambios |
| Seed 5 | 168,61554 | parte de `alinalabaz/tug-rating-v116` (168,61554 cm); misma puntuación, 4 valores de acción ajustados |

La media declarada es 169,196255 cm. Las partidas de copa (cup) se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un ajuste propio sobre el fine-tuning de `alinalabaz` de `rumezhak/tug-cup7-tug14-search-own`, que a su vez se construye sobre `DenRakEiw/songkran-duck-tug14`.

## Capacidades

- Generación de acciones de control en el simulador MuJoCo para la tarea Tug of War de Microduck Arena.
- Ejecución determinista: el autor reporta los mismos cinco resultados y la misma traza en dos procesos Linux x86_64 independientes.
- Reproducción verificable mediante suma SHA-256 de la política (`e8b01f44fd7e52b4807d7a254140bce88c1d9f051eefac69d8aa5d6977275011`) y un recibo de repetición (`x86-replay-receipt.json`).
- Exportación a ONNX ejecutable con ONNX Runtime 1.24.4 sobre numpy 2.4.1 y MuJoCo 3.10.0.
- No se declaran capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación de búsqueda local sobre políticas de control: el modelo sirve como punto de partida para experimentar con ajustes en las últimas acciones de una partida y medir la mejora con el evaluador oficial de la Arena.
- Reproducción de resultados de competición: los recibos y la suma SHA-256 permiten verificar en otra máquina que las cinco puntuaciones y la traza son idénticas.
- Línea base en experimentos de remezcla de políticas: al documentar la procedencia exacta de cada semilla, facilita atribuir qué contribución aporta cada autor.
- Evaluación de pipelines ONNX en tiempo de inferencia pequeño: el tamaño del repositorio (0,0 GB) permite medir latencia de una política exportada sin dependencias de GPU.
- Estudio de dinámica en MuJoCo: utilizable en entornos didácticos con las versiones indicadas (MuJoCo 3.10.0, numpy 2.4.1, ONNX Runtime 1.24.4).
- Comparación entre semillas en una arena de simulación: permite analizar la varianza entre partidas (168,61554 cm a 169,71906 cm, un rango de 1,10352 cm).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas métricas aportadas son las puntuaciones de las cinco semillas de la Tug of War (distancia en centímetros), recogidas en la tabla de la sección de arquitectura y entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el entorno reportado es CPU sobre Linux x86_64.
- GPU recomendadas: no disponible; no se menciona ejecución en GPU pese a que varias de las políticas base llevan "rocm" en el nombre.
- GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 (versión de referencia), con numpy 2.4.1 y MuJoCo 3.10.0; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Puntuación declarada | Procedencia | Licencia |
|---|---|---|---|
| `jrubiosainz/microduck-tug-r752-e8b01f44` | Media 169,196255 cm en 5 semillas | Remix sobre varias políticas | No disponible |
| `alinalabaz/microduck-tug-rating-v88` | 169,19082 cm (seed 1) | Fine-tuning propio | No disponible |
| `alinalabaz/microduck-tug-rating-v119` | 169,47476 cm (seed 4) | Fine-tuning propio | No disponible |
| `alinalabaz/microduck-tug-rating-v116` | 168,61554 cm (seed 5) | Fine-tuning propio | No disponible |
| `jrubiosainz/microduck-tug-r613-89c70ab5` | 168,93792 cm (seed 3) | Trabajo propio | No disponible |

La comparativa de parámetros y contexto no está disponible porque ninguna de las fichas publica ese dato. En cuanto al rendimiento, la política presentada solo supera a `tug-rating-v88` en la semilla 1 (169,71906 frente a 169,19082 cm); en las demás semillas conserva la puntuación de la fuente o repite el resultado de su propia política.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es solo de simulación y que no es un controlador para un robot real.
- Alcance muy restringido: la política está entrenada para la tarea Tug of War de Microduck Arena y no se documenta su comportamiento fuera de ese entorno.
- El modelo base `microduck-tug-rocm` de `alexhegit` es Apache-2.0, pero el resto de fuentes no declara licencia y el autor no las relicencia; el autor añade que no contactó con los demás autores antes de publicar. Es un riesgo a considerar antes de cualquier uso fuera del contexto de la Arena.
- No se especifica licencia para esta ficha concreta, lo que impide deducir condiciones de uso comercial.
- La búsqueda solo modifica acciones cerca del final de la partida; las primeras 26 acciones son las heredadas de las políticas fuente, por lo que la mejora es marginal (hasta 0,528240 cm en la semilla 1).
- Los datos de atribución no están completos en la ficha: el autor remite a un archivo `NOTICE` y a un recibo `x86-replay-receipt.json` cuyo contenido no aparece incluido.
- El repositorio tiene 0 descargas, 0 likes y 0,0 GB de tamaño, sin una comunidad que haya validado los resultados de forma independiente.
- No se publica información sobre sesgos, idiomas ni riesgos de alucinación, que no son aplicables a un modelo sin componente lingüístico descrito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r752-e8b01f44
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política fuente destacada: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Política fuente con licencia declarada (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
