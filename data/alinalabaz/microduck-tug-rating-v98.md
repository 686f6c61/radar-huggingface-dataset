# alinalabaz/microduck-tug-rating-v98

## Resumen

`alinalabaz/microduck-tug-rating-v98` es una política de control para el juego de Tug of War de la Microduck Arena, un entorno de simulación de robótica de código abierto asociado a Pollen Robotics. Lo publica el usuario de Hugging Face `alinalabaz` como entrada para la arena de simulación, no como un controlador de un robot real. El modelo es un único archivo ONNX que mapea 61 observaciones a 14 acciones, con una parte de red neuronal y otra de cinta de acciones en lazo abierto ("action tape") para las rondas de rating.

La ficha corresponde a la actualización diaria del 27 de diciembre de 2026, etiquetada como "rating refresh" y declarada como un remix sobre el trabajo de `jrubiosainz`: las rondas de rating de la semilla 1 arrancan desde el remix de búsqueda `tug-r591`, y la red subyacente es heredada de `tug-rating-v97` sin cambios efectivos en las respuestas de la red. La relevancia es acotada: se trata de un artefacto de benchmark interno de una comunidad de simuladores, con 0 descargas y 0 likes en el momento de la consulta, no de un modelo de propósito general.

La información pública disponible no incluye arquitectura detallada de la red, número de parámetros, licencia ni idiomas; esta ficha documenta esos huecos de forma explícita en lugar de suponer valores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña (fine-tuning sobre `rumezhak/microduck-tug-cup7-tug14-search-own`) exportada a ONNX, según la model card; topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no aplica: entrada fija de 61 observaciones, salida fija de 14 acciones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria / runtime | `microduck` (library_name declarado) |
| Pipeline | robotics |
| Region | us |
| Fecha de creacion | 2026-12-27T23:54:37Z |
| Fecha de actualizacion | 2026-12-27T23:54:40Z |
| Tamano del repositorio | 0.0 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

Según la model card, el artefacto consta de un archivo ONNX con 61 entradas de observación y 14 salidas de acción. Se describe un comportamiento dual: en las cinco rondas de rating, la política reconoce el inicio de la ronda a partir de los ángulos articulares de la pose inicial y reproduce la cinta de acciones correspondiente, encadenada a la acción emitida en el paso anterior (lazo abierto); en el resto de rondas, es decir, en todas las de copa, actúa directamente la red neuronal desde el primer paso.

El componente de red procede de un ajuste por refuerzo realizado contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. El propio autor indica que este archivo corresponde a la séptima de esas ejecuciones; que el ajuste movió las cuatro capas "un poco" (ningún peso en más de 0,09); y que el normalizador de observaciones no se tocó. No se publican en la información disponible el número de tokens, episodios, pasos de entorno, ni los hiperparámetros de RL empleados.

## Capacidades

- Control de política para el juego Tug of War de la Microduck Arena (entorno de simulación).
- Política de lazo abierto para rondas de rating: detección del inicio de ronda por pose inicial y reproducción de cinta de acciones indexada por la acción previa.
- Política neuronal para rondas de copa, activa desde el primer paso.
- Entrada fija de 61 observaciones y salida fija de 14 acciones.
- No contiene generación de texto, razonamiento simbólico, código, matemáticas ni visión.
- No dispone de tool calling, function calling, modo agente ni capacidades multilingües: no es un modelo de lenguaje.
- No hay etiquetas think ni modo de razonamiento extendido.

## Casos de uso

- Competición en la Microduck Arena (Tug of War): el archivo es una entrada declarada para la arena del espacio de Pollen Robotics; se usa como candidato que compite contra el resto de políticas inscritas, reproduciendo las cintas de rating y ejecutando la red en las rondas de copa.
- Evaluación de remixes de políticas en simulación: útil para medir si un remix y una búsqueda local sobre los bouts publicados mejoran la marca de rating (en este caso 169,176462 cm frente a 169,176461 cm del líder previo), con ganancias del orden de 0,00000 a 0,0001 cm.
- Reproducción de experimentos de RL multi-agente: sirve como punto de partida documentado por el autor para continuar el ajuste sobre los cuatro capas, sabiendo que el normalizador de observaciones se mantiene intacto.
- Verificación de tuberías de despliegue ONNX en entornos de robótica simulada: al ser un único ONNX de tamaño muy reducido (el repo marca 0.0 GB), es un candidato cómodo para probar cargas y latencias de inferencia en el runtime `microduck`.
- Estudio comparativo de linajes de políticas: las etiquetas `base_model` documentan una cadena extensa de derivaciones y merges (más de ochenta referencias), lo que permite analizar genealogía de políticas y efecto de cada merge.
- Docencia o prototipado sobre control basado en aprendizaje en entornos simulados de juguete, siempre con la advertencia de que no es válido para hardware real.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la marca de rating en la simulación:

| Metrica | Valor |
|---|---|
| Rating (bouts, cm) | 169,176462 |
| Rating de `tug-rating-v97` (comparativa del propio autor) | 169,176209 |
| Rating del líder previo `jrubiosainz/tug-r591 search remix` | 169,176461 |
| Ganancia atribuida a la búsqueda local sobre los bouts de origen | 0,00000 a 0,0001 cm |
| Modificacion maxima de pesos por el fine-tuning | 0,09 |
| Descargas / likes | 0 / 0 |

No se han publicado resultados de benchmarks en la información disponible más allá de los valores anteriores (no constan MMLU, HumanEval, GSM8K ni equivalentes, que además no aplican a este tipo de artefacto).

## Requisitos de hardware

- VRAM estimada: no disponible en la información publicada; el repositorio figura con tamaño 0.0 GB, lo que indica que el ONNX es muy pequeño, pero no se declara el tamaño exacto en bytes.
- GPU recomendadas: no disponible; las reglas del entorno de arena no se detallan en el material proporcionado.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño declarado (0.0 GB), pero no se especifica modelo alguno de GPU.
- Opciones de despliegue: runtime `microduck` con pesos ONNX; también es ejecutable mediante cargadores ONNX estándar (ONNX Runtime), aunque esto no se afirma explícitamente en la model card. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que son irrelevantes para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v98` (este) | no disponible | 61 obs. → 14 acciones | Rating 169,176462 cm | no disponible | Repo HF, 0 descargas |
| `jrubiosainz/microduck-tug-r591` (search remix) | no disponible | no disponible | Rating 169,176461 cm | no disponible | Repo HF, referenciado como líder previo |
| `alinalabaz/tug-rating-v97` (predecesor directo) | no disponible | no disponible | Rating 169,176209 cm; "misma red", respuestas idénticas | no disponible | Repo HF, citado por el autor |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | no disponible | no disponible | Repo HF, punto de partida del fine-tuning |

Las diferencias entre los cuatro modelos no son de arquitectura ni de tamaño, sino de linaje de las cintas de rating y de fine-tuning de la red. La diferencia de rating entre este archivo y el líder previo es de 0,000001 cm, dentro del ruido numérico de la propia medida.

## Limitaciones y advertencias

- El autor declara explícitamente: "Simulation only" y "Not a controller for a real robot". No debe emplearse en hardware físico.
- No hay datos sobre sesgos; el artefacto no procesa lenguaje ni percepción general, pero sí puede heredar sesgos de las políticas de las que deriva (DenRakEiw, rumezhak, jrubiosainz).
- Riesgo de sobreajuste al entorno de simulación: la búsqueda local optimiza la marca de rating en bouts concretos, con ganancias de 0,00000 a 0,0001 cm, lo que sugiere optimización muy fina sobre el campo evaluado y escaso margen de generalización a otras condiciones.
- Dependencia de la detección de la pose inicial para entrar en modo lazo abierto: las cinco cintas de rating solo se reproducen si la pose inicial y la acción previa coinciden con lo esperado.
- Licencia no disponible: no se puede asumir uso comercial libre ni redistribución sin consultar con el autor.
- El repositorio tiene 0 descargas y 0 likes, y el archivo fue creado y actualizado en un intervalo de tres segundos; no hay validación externa independiente de la marca publicada.
- La cadena de más de ochenta `base_model` con relaciones `merge` refleja un linaje frágil de remixes sucesivos; conviene fijar versiones exactas por commit antes de reproducir resultados.
- No se especifica el método de normalización de observaciones ni el esquema de las 61 entradas y 14 salidas, lo que complica la reimplementación desde cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v98
- Espacio Microduck Arena (citado en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Predecesor citado: `alinalabaz/microduck-tug-rating-v97` (sin URL directa en la información proporcionada; se deduce del patrón `https://huggingface.co/alinalabaz/microduck-tug-rating-v97`, no verificado)
- Remix líder previo citado: `jrubiosainz/tug-r591` (conocido en la model card como "tug-r591 search remix"; URL exacta no disponible)
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada.
