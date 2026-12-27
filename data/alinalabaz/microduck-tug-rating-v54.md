# alinalabaz/microduck-tug-rating-v54

## Resumen

`alinalabaz/microduck-tug-rating-v54` es una política de control para robots simulados publicada en Hugging Face bajo la librería `microduck`, orientada a la competición Tug of War de la Microduck Arena. El modelo es un único fichero ONNX que recibe 61 observaciones y produce 14 acciones, es decir, un controlador de bajo nivel para un robot tipo Microduck (plataforma cuadrúpeda de bajo coste de Pollen Robotics) entrenado específicamente para tirar de una cuerda en simulación. Lo publica el usuario `alinalabaz` el 27 de diciembre de 2026 como una actualización diaria de rating ("rating refresh").

La relevancia de esta ficha no está en ser un modelo de lenguaje, sino en ser un ejemplo de política robótica compacta generada por búsqueda evolutiva local y aprendizaje por refuerzo sobre redes muy pequeñas (cuatro capas). El modelo combina dos comportamientos: para los cinco combates de rating (semillas 1 a 5) reproduce cintas de acciones en bucle abierto grabadas por otras políticas y mejoradas con búsqueda local; para cualquier otro combate (incluidos los de copa) ejecuta una red afinada por RL a partir de `rumezhak/microduck-tug-cup7-tug14-search-own`.

Su interés técnico reside en la metodología: merges encadenados de docenas de políticas previas de la comunidad (`DenRakEiw`, `jrubiosainz`, `rumezhak`), ajustes con ganancias del orden de 0,00001 a 0,00105 cm en la métrica de distancia tirada, y un rating declarado de 169,009709 cm. El repositorio ocupa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de 4 capas exportada a ONNX (no se especifica el tipo de capa; no disponible si es MLP, transformer o híbrida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 61 observaciones) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; salida de 14 acciones de control) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

El modelo es una política de control con interfaz fija: 61 entradas de observación (ángulos articulares y estado del robot) y 14 salidas de acción. El autor describe "cuatro capas" y señala que su afinado movió todos los pesos "un poco (ningún peso más de 0,09)" sin tocar el normalizador de observaciones. No se documenta el tipo exacto de capas, el número de neuronas por capa ni el total de parámetros.

El entrenamiento tiene dos componentes diferenciados. Por un lado, la red de los combates de copa proviene de `rumezhak/microduck-tug-cup7-tug14-search-own` y se afinó por refuerzo en siete ejecuciones sucesivas contra el campo de la copa, siendo esta la séptima. Por otro, los cinco combates de rating utilizan cintas de acciones en bucle abierto grabadas de políticas publicadas por `DenRakEiw` y `jrubiosainz` (por ejemplo `git-pull-force-v17zh-169009`, `tug-r175`, `tug-r134`, `tug-r176` y `tug-r79`), a las que se aplicó búsqueda local con ganancias de entre 0,00000 y 0,00105 cm. La política reconoce el inicio de un combate de rating a partir de la pose inicial y reproduce la cinta correspondiente usando como clave la acción emitida en el paso anterior. Los combates de copa parten de una semilla aleatoria secreta, de modo que ninguna cinta se activa ahí.

## Capacidades

- Control robótico en simulación para la tarea Tug of War de la Microduck Arena (tirar de una cuerda de forma coordinada).
- Ejecución de cintas de acciones en bucle abierto para cinco semillas de rating conocidas (169,07048 cm; 169,12692 cm; 168,82381 cm; 169,46934 cm; 168,55801 cm).
- Política reactiva cerrada en bucle para cualquier otro combate (copa incluida), actuando desde el primer paso.
- Detección implícita del tipo de combate mediante la pose inicial y la acción previa.
- Inferencia en formato ONNX, compatible con ejecución ligera sin GPU dedicada.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Participación en la Microduck Arena, modalidad Tug of War: la política se registra como entrada del espacio `pollen-robotics/microduck-arena` y compite en combates de rating y de copa contra otras políticas de la comunidad.
- Evaluación comparativa de políticas de control: permite medir la ganancia incremental de una búsqueda local sobre cintas heredadas y comparar el rating (169,009709 cm) con el de las versiones previas citadas por el autor.
- Reproducción de experimentos de RL de bajo presupuesto: sirve como referencia de cómo afinar una red de cuatro capas con RL contra un campo de oponentes sin reentrenar el normalizador.
- Base para experimentos de aprendizaje por imitación en robótica: las cintas de acciones en bucle abierto son datos etiquetados reutilizables para entrenar políticas más generales.
- Benchmarking de frameworks de inferencia ONNX: por su tamaño mínimo y entrada/salida fija, es útil para medir latencias de ejecución en distintas plataformas (CPU, GPU, ROCm) sin ambigüedad de carga.
- Construcción de pipelines de competición automatizada: el modelo puede integrarse en un bucle diario que publique nuevas versiones (como esta "rating refresh") con la tabla de fuentes y ganancias generada automáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la distancia tirada en los cinco combates de rating, resumida en la siguiente tabla:

| Semilla | Rating (cm) | Fuente de la cinta | Ganancia de búsqueda local (cm) |
|---|---|---|---|
| 1 | 169,07048 | `DenRakEiw/microduck-git-pull-force-v17zh-169009@b6329752` | +0,00105 |
| 2 | 169,12692 | `jrubiosainz/microduck-tug-r175-c9612b45@1854e6bc` | +0,00000 |
| 3 | 168,82381 | `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0` | +0,00000 |
| 4 | 169,46934 | `jrubiosainz/microduck-tug-r176-b1013582@ad0bb804` | +0,00000 |
| 5 | 168,55801 | `jrubiosainz/microduck-tug-r79-c0ff0158@9dbd36d5` | +0,00004 |
| Media | 169,009709 | — | — |

El autor indica además que la red subyacente es idéntica a la de `tug-rating-v53` ("respuesta por respuesta") y que `tug-rating-v53` obtenía 169,009677 cm.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, por lo que el modelo cabe en memoria de cualquier dispositivo con capacidad ONNX.
- GPU recomendadas: no aplica; cualquier CPU o GPU compatible con ONNX Runtime es suficiente. No se especifica soporte ROCm aunque las políticas base estén etiquetadas como ROCm.
- GPU de consumo: cabe en cualquier GPU de consumo (y en CPU) dado el tamaño mínimo del fichero.
- Opciones de despliegue: ONNX Runtime (la librería `microduck` carga el fichero ONNX); no se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el modelo se ejecuta en bucle paso a paso dentro del simulador de la arena.

## Comparativa con modelos similares

| Modelo | Tipo | Rating / resultado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v54` (este) | ONNX, 61→14 | 169,009709 cm (media de rating) | no disponible | público, 0 descargas |
| `alinalabaz/tug-rating-v53` | ONNX, 61→14 | 169,009677 cm | no disponible | público |
| `jrubiosainz/microduck-tug-r176 search remix` | ONNX, 61→14 | 169,009678 cm | no disponible | público |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | ONNX, 61→14 | punto de partida de la red de copa | no disponible | público |

Las diferencias entre estos cuatro modelos son del orden de 3·10⁻⁵ cm en la métrica de rating, por lo que la elección práctica entre ellos es indistinguible en rendimiento. La ventaja de `v54` es que las cintas de rating están actualizadas con las últimas mejoras de búsqueda local de la comunidad del 27 de diciembre de 2026.

## Limitaciones y advertencias

- El propio autor advierte de forma explícita: "Simulation only" y "Not a controller for a real robot". No debe usarse como controlador de un Microduck físico.
- Las cintas de acciones dependen de reconocer la pose inicial y la acción previa; cualquier variación en el simulador o en la configuración del combate de rating puede invalidar el reconocimiento y hacer que la política ejecute la red en lugar de la cinta.
- En combates de copa la política usa la red afinada por RL; el rendimiento ahí no está cuantificado en la información proporcionada más allá de la referencia a las siete ejecuciones de afinado.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial ni la redistribución del fichero ONNX.
- No se documentan sesgos, alucinación ni limitaciones de idioma porque el modelo no procesa lenguaje ni produce texto.
- El modelo depende de modelos base de terceros (`DenRakEiw`, `jrubiosainz`, `rumezhak`) cuyas licencias tampoco están disponibles en la información consultada; si se redistribuye, conviene verificar las condiciones de todas las políticas base.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño de fichero indicado es 0,0 GB, por lo que la disponibilidad de los pesos debe verificarse descargando el modelo.
- No hay información sobre reproducibilidad del entrenamiento ni sobre la semilla aleatoria secreta usada en los combates de copa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v54
- Espacio Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la red original: `DenRakEiw/microduck-songkran-duck-tug14` (https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- Fuentes de las cintas de rating: `DenRakEiw/microduck-git-pull-force-v17zh-169009`, `jrubiosainz/microduck-tug-r175-c9612b45`, `jrubiosainz/microduck-tug-r134-d7d8e28d`, `jrubiosainz/microduck-tug-r176-b1013582`, `jrubiosainz/microduck-tug-r79-c0ff0158` (todas accesibles bajo https://huggingface.co/)
- Papers, blogs, repositorios de código y demos: no disponibles en la información proporcionada
