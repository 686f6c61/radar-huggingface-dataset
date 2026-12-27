# alinalabaz/microduck-tug-rating-v63

## Resumen

`alinalabaz/microduck-tug-rating-v63` es una política de control para robots simulados publicada en Hugging Face dentro del ecosistema Microduck. Se trata de un artefacto de competición: un participante para la prueba Tug of War de la Microduck Arena, una competición de simulación gestionada por el espacio de Pollen Robotics. El autor es el usuario `alinalabaz`, que lo presenta explícitamente como un remix construido sobre el trabajo de otros participantes (`jrubiosainz`, `DenRakEiw` y `rumezhak`).

El modelo empaqueta una red neuronal en un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida, más cinco "tapes" de acciones en bucle abierto que corresponden a los cinco combates de rating del torneo. El autor cita un rating de 169,010043 cm en la actualización del 27 de diciembre de 2026. La red subyacente es la de `tug-rating-v62` sin cambios, tal como reconoce la propia model card.

Su relevancia es acotada y de nicho: sirve de ejemplo de cómo se documentan y versionan políticas de control para simulación robótica en Hugging Face, con trazabilidad explícita de cada porción del artefacto y de sus fuentes. La model card advierte de forma literal de que es solo para simulación y que no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas exportada a ONNX (61 observaciones de entrada, 14 salidas) |
| Parametros totales | No disponible |
| Parametros activos | No dispone de parametros activos (no es una arquitectura MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | ONNX (un unico fichero) |

## Arquitectura y entrenamiento

El modelo es una política de control con forma de red neuronal de cuatro capas exportada a ONNX (`onnx` aparece en los tags). El artefacto combina dos componentes: cinco tapes de acciones en bucle abierto, uno por cada combate de rating, y la red neuronal que se usa en el resto de combates (todos los de la copa). Los tapes se disparan cuando la política reconoce un inicio de rating a partir de los ángulos de las articulaciones en la pose de inicio, y se reproducen indexados por la acción emitida en el paso anterior. En los combates de copa, que parten de semillas aleatorias secretas, no se dispara ningún tape y actúa la red desde el primer paso.

El entrenamiento de la red proviene de una cadena de derivaciones: el autor indica que la red tiene la forma de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada. Sobre esa base el autor realizó ajuste fino mediante aprendizaje por refuerzo contra el campo de la copa en siete iteraciones consecutivas, de las cuales esta es la séptima; el ajuste movió las cuatro capas, sin que ningún peso variara más de 0,09, y dejó intacto el normalizador de observaciones. Los cinco tapes de rating se grabaron de entradas de `jrubiosainz` (`tug-r240-2748a5ec@f8ea62f7`, `tug-r134-d7d8e28d@7791fff0` y `tug-r241-0ab46932@e1f27994`) y se mejoraron ligeramente mediante búsqueda local, con ganancias declaradas entre 0,00000 y 0,00003 cm.

## Capacidades

- Control de política en simulación para la tarea Tug of War de la Microduck Arena.
- Inferencia ONNX con 61 observaciones de entrada y 14 acciones de salida.
- Detección de inicio de combate de rating a partir de los ángulos articulares de la pose inicial.
- Reproducción determinista de cinco tapes de acciones en bucle abierto, indexados por la acción previa.
- Control continuo mediante red neuronal para el resto de combates, incluidos los de copa con semilla aleatoria.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades agénticas ni multilingüismo.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: subir el artefacto como participante en la prueba Tug of War del espacio de competición y medir el rating obtenido frente al campo de rivales.
- Replicación de experimentos de aprendizaje por refuerzo: usar la cadena de derivaciones documentada (sjubiosainz, DenRakEiw, rumezhak) para reconstruir paso a paso las siete iteraciones de ajuste fino declaradas por el autor.
- Estudio de artefactos híbridos política-tape: analizar cómo conviven en un mismo fichero ONNX una red neuronal y cinco secuencias de acciones en bucle abierto disparadas por condiciones de la observación.
- Benchmarking de estrategias de búsqueda local: las ganancias declaradas (de 0,00000 a 0,00003 cm por tape) permiten cuantificar el retorno marginal de la optimización sobre tapes heredados de otras entradas.
- Análisis de trazabilidad en modelos de competición: la tabla "What is whose" de la model card sirve como plantilla para auditar qué parte de un artefacto procede de qué autor y revisión.
- Docencia sobre entrenamiento en simulador: ilustra el flujo completo de afinado por RL sobre una política heredada, incluyendo el cuidado con el normalizador de observaciones.
- Integración en pipelines de evaluación con ONNX Runtime: el formato de fichero único y las dimensiones fijas (61 a 14) simplifican el despliegue en bucles de control simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara ratings de combate en centímetros:

| Metrica | Valor |
|---|---|
| Rating declarado (2026-12-27) | 169,010043 cm |
| Rating de `tug-rating-v62` | 169,010004 cm |
| Rating de `jrubiosainz/microduck-tug-r241 search remix` | 169,010037 cm |
| Rating tape seed 1 | 169,07156 cm |
| Rating tape seed 2 | 169,12706 cm |
| Rating tape seed 3 | 168,82381 cm |
| Rating tape seed 4 | 169,46977 cm |
| Rating tape seed 5 | 168,55801 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB según la ficha de Hugging Face y el artefacto es un único fichero ONNX de una red de cuatro capas, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de una red pequeña con 61 entradas y 14 salidas, cualquier GPU, incluida una integrada, es suficiente en principio.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo o incluso en CPU, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: ONNX Runtime como vía natural; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rating declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v63 | no disponible | no aplica | 169,010043 cm | no disponible | publico en HF |
| jrubiosainz/microduck-tug-r241-0ab46932 | no disponible | no aplica | 169,010037 cm | no disponible | publico en HF |
| rumezhak/microduck-tug-cup7-tug14-search-own | no disponible | no aplica | no disponible | no disponible | publico en HF |
| DenRakEiw/microduck-songkran-duck-tug14 | no disponible | no aplica | no disponible | no disponible | publico en HF |

La comparativa se limita a los parientes directos de la cadena de derivación, ya que no se dispone de datos de parámetros, licencia ni rendimiento de ninguno de ellos. Las diferencias de rating entre los tres primeros son de centésimas de milímetro declaradas por sus autores.

## Limitaciones y advertencias

- Solo simulación: la model card advierte de forma explícita de que el modelo no es un controlador para un robot real.
- Alcance funcional extremadamente reducido: solo resuelve la tarea Tug of War; no es un modelo de propósito general.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido.
- Procedencia múltiple: el artefacto deriva de entradas de varios autores (`jrubiosainz`, `DenRakEiw`, `rumezhak`) mediante fusiones y remezclas, lo que complica la atribución y las condiciones de reutilización.
- Dependencia de los tapes: cinco de los combates se resuelven por reproducción en bucle abierto disparada por la pose inicial, no por la red, en la práctica idéntica a `tug-rating-v62` en los combates de copa según el propio autor.
- Dependencia de la semilla: los combates de copa parten de semillas aleatorias secretas, de modo que el rendimiento fuera de los seeds documentados no está garantizado.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo.
- Sesgos conocidos: no disponible.
- Idiomas: no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v63
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada base del tape seed 1 y 2: https://huggingface.co/jrubiosainz/microduck-tug-r240-2748a5ec
- Entrada base del tape seed 3: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Entrada base del tape seed 4: https://huggingface.co/jrubiosainz/microduck-tug-r241-0ab46932
- Entrada base de la cadena de fusión: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Paper: no disponible
- Blog: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
