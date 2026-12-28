# alinalabaz/microduck-tug-rating-v113

## Resumen

`microduck-tug-rating-v113` es una política neuronal para el juego de Tug of War de Microduck Arena, un entorno de simulación orientado a robótica y control. Lo publica el usuario de Hugging Face `alinalabaz` y se distribuye con la librería `microduck`, en formato ONNX y con pipeline `robotics`. No es un modelo de lenguaje ni un controlador para un robot real: la model card es explícita al indicar que su uso es exclusivamente de simulación.

El modelo es resultado de una cadena de fusiones y ajustes por refuerzo entre políticas publicadas por otros autores (`jrubiosainz`, `DenRakEiw` y `rumezhak`). La versión v113 es un remix diario (fecha 2026-12-28) en el que los combates de rating de las semillas 1, 2, 4 y 5 parten del `tug-r681 search remix` de `jrubiosainz`, y la red subyacente es la de `tug-rating-v112` sin cambios en sus respuestas, por lo que su comportamiento en un combate de copa es idéntico al de esa versión.

Su relevancia es acotada: se trata de una entrada de competición con una puntuación de rating de 169,195489 cm, ligeramente por encima de `tug-rating-v112` (169,194144) y de `tug-r681 search remix` (169,195279). El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política entrenada por refuerzo; la model card menciona cuatro capas y ajuste de la última capa en la cadena de modelos base; tipo exacto (MLP, CNN, transformer) no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX |
| Idiomas soportados | no disponible (política de control, no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe una red de cuatro capas: los pesos de `tug-rating-v7` a `tug-rating-v19` corresponden al primero de siete ciclos de ajuste por refuerzo contra el campo de la copa, y esta versión es el séptimo. En ese ajuste, todos los pesos de las cuatro capas se movieron ligeramente, sin que ningún peso cambiara más de 0,09. El punto de partida declarado de esa cadena es `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es el `songkran-duck-tug14` de `DenRakEiw` con la última capa reajustada por `rumezhak`.

La versión v113 añade una capa de búsqueda local sobre los combates de rating: cada uno de los cinco combates parte de los publicados por `jrubiosainz` y ha sido mejorado sucesivamente por búsqueda local propia y por la de `DenRakEiw`, partiendo cada autor de las cintas publicadas por el otro. La ganancia de la búsqueda propia sobre esa base está entre 0,00000 y 0,0006 cm. No hay en la información disponible datos sobre número de tokens, composición de dataset, RLHF ni DPO, ya que no aplica a una política de control.

## Capacidades

- Control de una política en el juego Tug of War de Microduck Arena, en entorno de simulación.
- Participación en combates de rating y de copa dentro del mismo entorno.
- Reutilización de los combates de rating publicados por otros autores como punto de partida para búsqueda local.
- Ajuste fino por refuerzo contra el campo de la copa (siete ciclos documentados en la cadena de versiones).
- Capacidades de visión, audio, generación de texto, código, matemáticas, tool calling, agentes y multilingüismo: no disponibles; no es un modelo de lenguaje ni multimodal.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Uso como controlador de robot físico: descartado explícitamente por el autor ("Not a controller for a real robot").

## Casos de uso

- Competición en Microduck Arena: el modelo se inscribe como participante del Tug of War y se mide su rating frente a las políticas del campo; la model card reporta 169,195489 cm, ligeramente por encima del líder anterior (`tug-r681 search remix`, 169,195279).
- Reproducción de experimentos de búsqueda local: los combates de las semillas 1, 2, 4 y 5 parten de las cintas de `jrubiosainz` y cada autor documenta la ganancia obtenida, de modo que sirve como referencia para comparar algoritmos de búsqueda sobre una base común.
- Estudio de fusiones iterativas de políticas: la cadena de modelos base permite analizar cómo evoluciona el rendimiento al reajustar las cuatro capas frente al campo de la copa, con un desplazamiento máximo de pesos de 0,09.
- Implementación de referencia con ONNX: al distribuirse en ONNX y con librería `microduck`, puede cargarse como entrada de competición en el espacio `pollen-robotics/microduck-arena` y usarse para validar el flujo de carga y evaluación.
- Pruebas de estabilidad de rating: la versión comparte respuesta a respuesta la red de `tug-rating-v112`, por lo que forma un par controlado para medir el efecto de cambiar solo los combates de partida.
- Evaluación de agentes en entornos de simulación cooperativa o competitiva: el Tug of War es un escenario de control de fuerzas, útil como banco de pruebas para políticas entrenadas por refuerzo antes de pasar a escenarios más complejos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating Tug of War (v113) | 169,195489 cm |
| Rating `tug-rating-v112` | 169,194144 cm |
| Rating `jrubiosainz/tug-r681 search remix` | 169,195279 cm |
| Ganancia de busqueda local sobre la base | 0,00000 a 0,0006 cm |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de política).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y no se justifica tamaño de archivo ni número de parámetros.
- GPU recomendadas: no disponibles. En los modelos base aparecen etiquetas `rocm` en algunos ancestros (`jrubiosainz/microduck-tug-cup7-rocm-...`), pero la model card no especifica hardware objetivo para esta versión.
- GPU de consumo: no se indica; tampoco hay datos sobre si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: integración con la librería `microduck` y el espacio `pollen-robotics/microduck-arena`; no se documenta vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Relacion con v113 | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v113` | 169,195489 | version actual | no disponible | repositorio ONNX, libreria `microduck` |
| `alinalabaz/microduck-tug-rating-v112` | 169,194144 | red identica, cambian los combates de partida | no disponible | repositorio |
| `jrubiosainz/microduck-tug-r681 search remix` | 169,195279 | lider al construir este modelo; base de los combates | no disponible | repositorio |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | punto de partida de la cadena de ajuste por refuerzo | no disponible | repositorio |

## Limitaciones y advertencias

- Es un modelo solo de simulación: la model card advierte expresamente de que no es un controlador para un robot real.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial de los pesos.
- El repositorio no registra descargas ni likes y el tamaño declarado es de 0,0 GB, lo que dificulta verificar que los pesos estén completos.
- La ventana de evaluación es muy estrecha: la diferencia con `tug-r681 search remix` es de 0,00021 cm y con `tug-rating-v112` de 0,001345 cm; la ganancia de búsqueda declarada es como máximo 0,0006 cm.
- La versión comparte la red con `tug-rating-v112`, así que su comportamiento en combate de copa es idéntico; el cambio es solo en los combates de rating de partida.
- No hay información sobre sesgos, alucinación, contexto o idiomas, y no tiene sentido evaluarlos en una política de control.
- La propagación en cascada de más de cien modelos base con relación `merge` complica la trazabilidad de atribución y la reproducibilidad exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v113
- Microduck Arena (espacio referenciado en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `jrubiosainz/microduck-tug-r681-892a0e72`: https://huggingface.co/jrubiosainz/microduck-tug-r681-892a0e72
