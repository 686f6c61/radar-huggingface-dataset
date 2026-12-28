# alinalabaz/microduck-tug-rating-v147

## Resumen

`alinalabaz/microduck-tug-rating-v147` es una política neuronal para la prueba de Tug of War del Microduck Arena, un entorno de simulación de robótica publicado por Pollen Robotics en Hugging Face Spaces. El modelo no controla ningún robot real: es exclusivamente una entrada de simulación, entrenada y refinada para tirar de la cuerda dentro del simulador. Lo publica el usuario `alinalabaz` dentro de una cadena larga de remezclas y fusiones de políticas `microduck` procedentes de varios autores (`jrubiosainz`, `DenRakEiw`, `rumezhak`).

La versión v147 es una actualización diaria de la puntuación (rating) del 28 de diciembre de 2026. Los combates de rating de la semilla 3 parten ahora de la política `tug-r944 search remix` de `jrubiosainz`, y el autor reporta un rating de 169,716846 cm, ligeramente superior al de su propia `tug-rating-v146` (169,642028 cm) y al de la política líder en el momento de construirla (169,716637 cm). La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v146`, por lo que en un combate de copa se comporta exactamente igual.

El interés de esta ficha radica en su naturaleza experimental: documenta un proceso de búsqueda y fusión iterativa de políticas para una tarea concreta de simulación, con artefactos en formato ONNX y un linaje de más de cien modelos base. No aporta capacidades de lenguaje, visión ni razonamiento; su relevancia es acotada al seguimiento de la metodología de evaluación y al análisis de la evolución de políticas en el Microduck Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para simulación; red heredada de `tug-rating-v146`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (tag `onnx`); repositorio de 0,0 GB |
| Libreria | microduck |
| Pipeline | robotics |
| Relacion con modelos base | merge (fusión de política) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red (número de capas, tipo de capas ni dimensiones). Indica que la red subyacente es exactamente la de `tug-rating-v146`, respuesta por respuesta, y que esta versión es una actualización del rating: los combates de la semilla 3 parten de `jrubiosainz/microduck-tug-r944 search remix`.

El proceso de entrenamiento documentado se divide en dos fases. En la primera, la política se afina mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por `rumezhak`. La red resultante de esa fase se corresponde con las versiones `tug-rating-v7` a `tug-rating-v19`.

En la segunda fase, los cinco combates de rating de esta versión parten de combates publicados por `jrubiosainz` y se mejoran alternativamente mediante búsqueda local del propio `alinalabaz` y de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro. La ganancia de la búsqueda propia sobre cada fuente se sitúa entre 0,00000 y 0,0010 cm. No hay información sobre el número de tokens, la composición de los datos ni si se emplearon RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Política de control para la prueba de Tug of War en el Microduck Arena (simulación).
- Participación en combates de copa y combates de rating del entorno, con rating declarado de 169,716846 cm.
- Fusión y remezcla de políticas: el modelo integra linaje de más de cien repositorios base.
- Exportación en ONNX para inferencia dentro del ecosistema `microduck`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.

## Casos de uso

- Evaluación comparativa de políticas en el Microduck Arena: la versión v147 sirve como punto de referencia con rating conocido (169,716846 cm) para medir el rendimiento de nuevas políticas frente a ella en combates de copa.
- Seguimiento de metodologías de fusión: el modelo documenta con precisión el origen de cada combate y la ganancia de búsqueda, por lo que se puede usar como ejemplo reproducible de cadena de remezclas.
- Análisis de linaje de políticas: los administradores del arena pueden reconstruir el historial de la red subyacente y detectar duplicados, dado que la red es idéntica a la de `tug-rating-v146`.
- Pruebas de inferencia ONNX: el artefacto permite verificar el pipeline `microduck` en local sin depender de GPU de gran tamaño, al tratarse de un modelo de simulación ligero.
- Investigación en búsqueda local sobre políticas continuas: las ganancias de 0,00000 a 0,0010 cm por paso de búsqueda pueden usarse como señal para calibrar presupuestos de búsqueda.
- Integración en la puntuación diaria del arena: el modelo se publica como entrada diaria y sirve para actualizar la tabla de ratings del 28 de diciembre de 2026.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

| Metrica | Valor |
|---|---|
| Rating Tug of War | 169,716846 cm |
| Rating de `tug-rating-v146` (referencia propia) | 169,642028 cm |
| Rating de `tug-r944 search remix` (lider en construccion) | 169,716637 cm |
| Ganancia de busqueda local | 0,00000 a 0,0010 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB, lo que sugiere un artefacto muy pequeño, pero el tamaño no se detalla.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; por el tamaño declarado del repositorio (0,0 GB) es compatible con equipos de gama baja, pero no se confirma.
- Opciones de despliegue: runtime `microduck` (libreria declarada) y carga de pesos ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota importante: es un modelo de simulación; no debe desplegarse como controlador de un robot real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rating | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v147` | no disponible | no disponible | 169,716846 cm | no disponible | ONNX, repo 0,0 GB |
| `alinalabaz/microduck-tug-rating-v146` | no disponible | no disponible | 169,642028 cm | no disponible | ONNX |
| `jrubiosainz/microduck-tug-r944 search remix` | no disponible | no disponible | 169,716637 cm | no disponible | ONNX |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | no disponible | no disponible | modelo base de la fase RL |

La diferencia entre los tres primeros ratings es inferior a 0,002 cm, dentro del margen de mejora declarado por la búsqueda local (0,00000 a 0,0010 cm por paso). No se identifican comparativos externos al Microduck Arena en la información disponible.

## Limitaciones y advertencias

- Exclusivamente de simulación: la propia model card advierte que no es un controlador para un robot real.
- La red subyacente es idéntica a la de `tug-rating-v146`; la mejora de rating se debe a las condiciones de los combates y a la búsqueda, no a un cambio de la red. En combates de copa se comporta exactamente igual que v146.
- Licencia no disponible: no se puede asumir uso comercial sin consultar con el autor.
- Idiomas, sesgos y riesgo de alucinación: no aplican ni se documentan, por tratarse de una política de simulación, no de un modelo generativo.
- La model card está marcada como entrada diaria y la documentación es parcial: la descripción de las fases de entrenamiento se corta en el texto disponible (menciona "tug-rating-v7 a tug-rating-v19" como primera fase).
- La lista de `base_model` está limitada a 100 entradas por la plataforma; el linaje completo no se incluye en la cabecera.
- Las ganancias de búsqueda reportadas (hasta 0,0010 cm) son extremadamente pequeñas y pueden estar dentro del ruido de medida de los combates.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v147
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la fase RL: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base previo: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Version anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v146
- Fuente de combates de rating: https://huggingface.co/jrubiosainz/microduck-tug-r944-cd03ca56
