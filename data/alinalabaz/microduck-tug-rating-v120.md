# alinalabaz/microduck-tug-rating-v120

## Resumen

`microduck-tug-rating-v120` es una política neuronal ONNX creada por el usuario alinalabaz para Tug of War dentro de la Microduck Arena, el entorno de simulación de robótica de Pollen Robotics alojado en Hugging Face Spaces. No es un modelo de lenguaje ni un controlador de robot real: es una red de control entrenada para maximizar la distancia de tiro en combates simulados, y la propia model card insiste en que es "simulation only".

El repositorio es una entrada de clasificación ("rating refresh" de 2026-12-28) construida como remix: los cinco combates de rating parten del remix de jrubiosainz `tug-r752 search remix`, y la red subyacente es la de `tug-rating-v119`, con comportamiento idéntico al de esta en un combate de copa. La tarjeta declara una puntuación de 169,196266 cm, frente a los 169,196242 cm de su versión anterior y los 169,196255 cm del líder que tomó como semilla.

Su relevancia es acotada pero concreta: documenta una cadena de linaje de más de 100 modelos base (fusiones y ajustes de `DenRakEiw`, `jrubiosainz` y `rumezhak`) y muestra una metodología de búsqueda local cooperativa entre autores sobre cintas publicadas. El repositorio pesa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control; distribución de pesos en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; artefacto publicado en ONNX |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la topología de la red. Los datos disponibles indican que la política se distribuye como artefacto ONNX dentro de la librería `microduck`, con `pipeline_tag: robotics`, y que la red subyacente es exactamente la de `tug-rating-v119` ("answer for answer"). El entrenamiento de la red de copa se realizó por refuerzo (reinforcement learning) contra el campo de la copa en siete ejecuciones sucesivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada.

La innovación declarada no está en la arquitectura sino en el protocolo de construcción: cinco combates de rating que arrancan de cintas publicadas por jrubiosainz y se refinan en turnos por búsqueda local del propio autor y de DenRakEiw, con ganancias declaradas de entre 0,00000 y 0,0009 cm sobre la semilla. El campo `base_model` alcanza el límite de 100 entradas que impone el Hub y se marca con `base_model_relation: merge`; la tarjeta advierte de que la lista conserva el linaje de la red y los pasos más recientes de la cadena, mientras que los pasos antiguos quedan en las tarjetas de entradas anteriores.

## Capacidades

- Generación de acciones de control en el entorno simulado Tug of War de la Microduck Arena.
- Participación en combates de rating y en combates de copa con la misma red que `tug-rating-v119`.
- Puntuación declarada de 169,196266 cm en el protocolo de rating del autor.
- Inferencia en formato ONNX, apta para ejecutarse dentro del espacio de la arena.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga como participante en el Space de Pollen Robotics para medir su distancia de tiro frente a otras entradas del certamen.
- Reproducción de combates de rating: los cinco combates que documenta la tarjeta permiten replicar la puntuación declarada y comparar contra `tug-rating-v119` (169,196242 cm) y contra `tug-r752 search remix` (169,196255 cm).
- Línea base para búsqueda local: al partir de una semilla publicada y declarar la ganancia por combate, sirve como punto de arranque para que otros autores refinen cintas en turnos sucesivos.
- Estudio de linaje y fusiones: el campo `base_model` con 100 entradas y relación `merge` permite reconstruir la cadena de dependencias entre los repositorios de DenRakEiw, jrubiosainz y rumezhak.
- Validación de pipelines ONNX en robótica simulada: el artefacto admite pruebas de carga e inferencia en el runtime de la arena sin necesidad de GPU de gama alta.
- Docencia sobre ajuste por refuerzo en entornos de simulación: la tarjeta describe un ciclo de siete ejecuciones de RL contra el campo de la copa que puede reproducirse como ejercicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo declarado es la puntuación del protocolo de rating del autor, que no es un benchmark estándar:

| Metrica | Valor |
|---|---|
| Rating `tug-rating-v120` | 169,196266 cm |
| Rating `tug-rating-v119` | 169,196242 cm |
| Rating `jrubiosainz/tug-r752 search remix` | 169,196255 cm |
| Ganancia declarada de la búsqueda local | 0,00000 a 0,0009 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un ONNX de política de control.
- GPU recomendadas: no disponibles; no se documenta ningún requisito de acelerador.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: runtime de la Microduck Arena (Space de Pollen Robotics) y ejecución de ONNX en el entorno de la librería `microduck`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rating declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v120` | Política de control ONNX (remix) | no disponible | no aplica | 169,196266 cm | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v119` | Política de control ONNX | no disponible | no aplica | 169,196242 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r752` (search remix) | Política de control ONNX | no disponible | no aplica | 169,196255 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de control ONNX | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La tarjeta indica explícitamente "Simulation only" y "Not a controller for a real robot": no debe usarse para controlar hardware físico.
- La red subyacente es idéntica a la de `tug-rating-v119`, por lo que la mejora de rating proviene del cambio de semilla en los combates, no de una red distinta.
- La ganancia declarada sobre la semilla es marginal (entre 0,00000 y 0,0009 cm) y las diferencias entre los tres ratings citados son del orden de diezmilésimas de centímetro; la relevancia práctica de esa mejora no está demostrada.
- No se documentan licencia, idiomas, parámetros ni arquitectura, lo que impide evaluar condiciones de uso comercial.
- El repositorio registra 0 descargas y 0 likes, y el tamaño de 0,0 GB sugiere un artefacto de muy pequeño tamaño; no hay evidencia pública de uso generalizado.
- El campo `base_model` está saturado en el límite de 100 entradas del Hub, de modo que el linaje completo no es trazable desde esta tarjeta.
- Riesgo de sesgo y de alucinación: no aplica en el sentido habitual, al no ser un modelo generativo de texto; el riesgo se limita a sobreajuste al campo de oponentes de la copa con el que se entrenó.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v120
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base destacado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-rating-h-27147739
