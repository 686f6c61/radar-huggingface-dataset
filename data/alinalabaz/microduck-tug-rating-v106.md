# alinalabaz/microduck-tug-rating-v106

## Resumen

`alinalabaz/microduck-tug-rating-v106` es una política de control para robótica publicada en Hugging Face, pensada exclusivamente para la competición de simulación Microduck Arena (prueba de Tug of War) de Pollen Robotics. No es un modelo de lenguaje ni un controlador para robots físicos: el propio autor lo advierte explicitamente en la model card. Se distribuye como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, y se carga mediante la librería `microduck` con `pipeline_tag: robotics`.

El modelo es un remix construido por fusión de decenas de checkpoints previos de los usuarios `jrubiosainz`, `DenRakEiw` y `rumezhak`, con búsqueda local posterior sobre las cintas de acción. El autor informa de una puntuación de rating de 169.179908 cm en los combates de rating simulados, frente a 169.179860 cm de su versión anterior (`tug-rating-v105`) y 169.179896 cm del líder `jrubiosainz/microduck-tug-r626-search-remix`. La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v105`, por lo que en un combate de copa se comporta exactamente igual.

Su relevancia es acotada: es una entrada de ranking en una arena de simulación comunitaria, no un modelo de propósito general. El repositorio ocupa 0,0 GB, no tiene descargas ni likes en el momento de la consulta y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica, exportada a ONNX (61 observaciones de entrada, 14 acciones de salida); topología interna no disponible |
| Parametros totales | no disponible (la model card menciona "cuatro capas" en el proceso de fine-tuning, sin cifras de parámetros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control; en los combates de rating usa cintas de acción en bucle abierto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada por refuerzo para la tarea de Tug of War de Microduck Arena. Según la model card, la red consta de cuatro capas y el network base es el de `tug-rating-v105`, sin cambios. En los combates de rating, el modelo no actúa por cierre de bucle completo, sino que reproduce cinco cintas de acción en bucle abierto: reconoce el inicio de un combate de rating a partir de la pose inicial de las articulaciones. Cada una de esas cinco cintas proviene de combates publicados por `jrubiosainz` y ha sido refinada iterativamente mediante búsqueda local del autor y de `DenRakEiw`, con ganancias declaradas de entre 0,00000 y 0,0001 cm por búsqueda.

Para los combates de copa, el autor indica que la red se obtuvo mediante fine-tuning por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. El fine-tuning modificó ligeramente las cuatro capas (ningún peso varió más de 0,09) y no tocó el normalizador de observaciones. No se documentan volúmenes de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Control de política en simulación para la prueba de Tug of War de Microduck Arena, con 61 observaciones de entrada y 14 acciones de salida.
- Reproducción de cinco cintas de acción en bucle abierto para los combates de rating, activadas al detectar la pose inicial de las articulaciones.
- Comportamiento en combates de copa idéntico al de `tug-rating-v105`, ya que comparte la misma red respuesta por respuesta.
- Exportación en formato ONNX para inferencia desacoplada del framework de entrenamiento.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe.
- No es un controlador válido para un robot físico; la model card lo restringe a simulación.

## Casos de uso

- Participación en la Microduck Arena: el modelo se inscribe como entrada en la prueba de Tug of War del espacio `pollen-robotics/microduck-arena`, donde compite contra otras políticas de la comunidad mediante las cintas de acción precalculadas.
- Investigación en búsqueda local sobre políticas de control: las cinco cintas de rating y sus fuentes documentadas permiten reproducir el proceso iterativo de refinamiento (ganancias de 0,00000 a 0,0001 cm) y estudiar cómo pequeñas variaciones en las cintas alteran la puntuación de rating.
- Estudio de fusiones de checkpoints: el modelo actúa como caso de estudio de un merge sobre decenas de checkpoints de tres autores distintos, útil para analizar cómo se agrega conocimiento en políticas pequeñas.
- Evaluación comparativa de políticas en simulación: sirve como referencia fija (169.179908 cm) frente a la que medir nuevas variantes de control en el mismo entorno.
- Experimentación con despliegue ONNX de bajo coste: al ser un único archivo ONNX de 61 entradas y 14 salidas, es un ejemplo práctico de inferencia de política fuera del framework de entrenamiento.
- Docencia sobre aprendizaje por refuerzo aplicado a robots simulados: el historial de siete ejecuciones de fine-tuning desde `tug-cup7-tug14-search-own` documenta un caso real de entrenamiento incremental con cambios de peso acotados (máximo 0,09).

## Benchmarks y rendimiento

| Metrica | microduck-tug-rating-v106 | microduck-tug-rating-v105 | jrubiosainz/microduck-tug-r626-search-remix |
|---|---|---|---|
| Rating en Tug of War (cm) | 169.179908 | 169.179860 | 169.179896 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política es un único archivo ONNX pequeño, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no aplica; no se documenta requisito de aceleración.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se publican cifras de memoria verificadas.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) y la librería `microduck` referenciada en la model card; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-tug-rating-v106 | Política ONNX (robótica, simulación) | no disponible | no aplica | Rating 169.179908 cm | no disponible | Hugging Face, 0 descargas |
| microduck-tug-rating-v105 | Política ONNX (robótica, simulación) | no disponible | no aplica | Rating 169.179860 cm | no disponible | Hugging Face |
| microduck-tug-r626-search-remix | Política (robótica, simulación) | no disponible | no aplica | Rating 169.179896 cm | no disponible | Hugging Face |
| microduck-tug-cup7-tug14-search-own | Política base (robótica, simulación) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Restricción explícita del autor: solo simulación; no es un controlador para un robot real.
- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribución, lo que impide asumir permisos.
- Idiomas no disponibles: el campo de idiomas del repositorio está vacío, coherente con un modelo que no procesa lenguaje.
- El comportamiento en combates de copa es idéntico al de `tug-rating-v105`; no hay mejora funcional verificable en esa modalidad.
- Las ganancias declaradas por búsqueda local son muy pequeñas (0,00000 a 0,0001 cm), por lo que la diferencia frente a versiones anteriores es marginal y debe interpretarse con cautela.
- El modelo depende de decenas de checkpoints base de terceros (`jrubiosainz`, `DenRakEiw`, `rumezhak`); la trazabilidad de pesos y posibles restricciones heredadas no se documentan.
- Sin descargas ni likes en el momento de la consulta y sin resultados de benchmarks independientes: el rendimiento solo está respaldado por la puntuación declarada por el autor.
- La model card aparece truncada en la información disponible, por lo que pueden faltar detalles de la descripción de las cintas de acción y del proceso de búsqueda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v106
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Checkpoint base citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Checkpoint base citado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Checkpoint comparado citado en la model card: https://huggingface.co/jrubiosainz/microduck-tug-r626-search-remix (referencia textual; no se ha verificado la URL exacta)
- Versión anterior citada: `alinalabaz/microduck-tug-rating-v105` (referencia textual; no se ha verificado la URL exacta)
