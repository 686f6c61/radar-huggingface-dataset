# alinalabaz/microduck-tug-rating-v159

## Resumen

`microduck-tug-rating-v159` es una política para la simulación Tug of War de la Microduck Arena, publicada por el usuario `alinalabaz` en Hugging Face. No es un modelo de lenguaje: es una red neuronal de pequeña escala exportada en ONNX y etiquetada con el pipeline `robotics`, pensada exclusivamente para competir en el entorno simulado de la arena gestionada por Pollen Robotics. Su propósito es maximizar la distancia de arrastre (rating, medido en centímetros) en combates uno contra uno dentro de la simulación.

La versión v159 es una "actualización de rating" del 28 de diciembre de 2026 y es un remix: la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v158`, y solo difieren las cintas de rating (los registros de combates que alimentan la estimación de fuerza). El autor declara un rating de 169,721385 cm, frente a 169,721320 cm de la entrada líder del momento de construcción (`jrubiosainz/tug-r1040 search remix`) y 169,721314 cm de su propia v158. Las diferencias son de milésimas de centímetro.

Su relevancia es acotada pero clara para la comunidad de la arena: documenta una cadena de merges y búsqueda local sobre políticas de Tug of War, con linaje explícito de más de cien modelos base. El modelo no está destinado a controlar un robot real, y la propia model card lo advierte de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para política de control en simulación (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el artefacto publicado está en ONNX |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| Fecha de creacion | 2026-12-28 |
| Fecha de actualizacion | 2026-12-28 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (número de capas, dimensiones, tipo de tensor de entrada/salida). Lo que sí documenta es el proceso de construcción: la red de v159 es exactamente la de `tug-rating-v158`, y esa red se obtuvo por ajuste fino con refuerzo (reinforcement learning) contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`.

La innovación de esta versión no está en la red sino en las cintas de rating: el autor ejecutó búsqueda local adicional sobre los combates ya publicados por `jrubiosainz`, con una ganancia declarada de entre 0,00000 y 0,0023 cm por combate. Los cinco combates de rating parten de combates publicados por `jrubiosainz` y fueron mejorados alternativamente por la búsqueda local del autor y la de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro. El campo `base_model` del repositorio declara más de cien entradas con relación `merge`, que documentan el linaje completo de la política; el límite de 100 entradas de `base_model` de Hugging Face obliga a que los pasos más antiguos de la cadena queden referenciados en las cards de entradas anteriores.

## Capacidades

- Generación de acciones de control para el entorno simulado Tug of War de la Microduck Arena.
- Evaluación de combates ("bouts") contra otras políticas del mismo campo, con registro de rating en centímetros.
- Participación en combates de copa ("cup bouts") dentro de la arena; en ese modo se comporta exactamente igual que `tug-rating-v158`.
- Artefacto exportado en ONNX, ejecutable con el runtime `microduck`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo: no es un modelo de lenguaje.
- No es un controlador para un robot físico, según la propia advertencia de la model card.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el modelo se carga en el espacio de la arena y se enfrenta a otras entradas para obtener un rating medido en centímetros, útil para clasificar políticas de arrastre en el simulador.
- Investigación sobre búsqueda local en políticas de control: las cintas de rating publicadas y la tabla de fuentes por combate permiten reproducir y auditar cómo la búsqueda local mejora entre 0,00000 y 0,0023 cm por combate sobre las cintas de `jrubiosainz`.
- Estudio de linajes de merges: el repositorio documenta más de cien modelos base con relación `merge`, por lo que sirve como caso de estudio de cadenas largas de ajuste fino y merge entre autores distintos (`jrubiosainz`, `DenRakEiw`, `rumezhak`, `alinalabaz`).
- Punto de partida para nuevas rondas de RL: al ser la red idéntica a `tug-rating-v158`, cualquier experimento posterior puede continuar desde aquí sin cambiar el comportamiento en combate.
- Integración en pipelines ONNX con el runtime `microduck`: el formato ONNX permite cargar la política en herramientas estándar de inferencia ONNX para ejecutar los combates fuera del espacio de la arena.
- Reproducción de resultados de ranking: la model card incluye una tabla que asigna a cada combate su fuente, lo que permite reproducir la estimación de rating de 169,721385 cm frente a las 169,721320 cm de la entrada líder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el rating declarado en la model card:

| Metrica | Valor |
|---|---|
| Rating de esta version (v159) | 169,721385 cm |
| Rating de `tug-rating-v158` del mismo autor | 169,721314 cm |
| Rating de `jrubiosainz/tug-r1040 search remix` (lider al construir) | 169,721320 cm |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y los parámetros no se publican, por lo que no puede calcularse una estimación fiable; por el contexto de la arena (política de control en simulación) el artefacto es presumiblemente muy pequeño.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible; el formato ONNX permite ejecución en CPU, pero no se detallan requisitos.
- Opciones de despliegue: runtime `microduck` y ONNX Runtime; vLLM, llama.cpp, Ollama y TGI no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v159` | Politica ONNX para Microduck Arena | 169,721385 cm | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v158` | Politica ONNX para Microduck Arena | 169,721314 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1040 search remix` | Politica ONNX para Microduck Arena | 169,721320 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica base del linaje | no disponible | no disponible | Hugging Face |

Las diferencias de rating entre v159 y las entradas comparadas son inferiores a 0,0001 cm, por lo que no constituyen una ventaja sustantiva en combate.

## Limitaciones y advertencias

- El modelo es solo para simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- La red es idéntica a la de `tug-rating-v158`; la mejora de rating (0,000071 cm frente a v158) procede solo de las cintas de rating y queda dentro del margen declarado de la búsqueda local.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución.
- No hay información sobre sesgos, riesgos de alucinación ni idiomas porque no es un modelo de lenguaje; esas categorías no son aplicables.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa publicada.
- El campo `base_model` está truncado por el límite de 100 entradas de Hugging Face: los pasos más antiguos del linaje solo son consultables en las cards de entradas anteriores del mismo autor.
- No se publican parámetros, arquitectura interna, requisitos de hardware ni benchmarks independientes; la evaluación se limita al rating de la arena.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v159
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal del linaje: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base del autor de las cintas de rating: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Entrada lider al construir la version: https://huggingface.co/jrubiosainz/microduck-tug-r1040 (referencia nombrada en la card como `tug-r1040 search remix`)
- Version anterior del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v158
