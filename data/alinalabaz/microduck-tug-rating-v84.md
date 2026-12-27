# alinalabaz/microduck-tug-rating-v84

## Resumen
`alinalabaz/microduck-tug-rating-v84` es una política de control para robots simulados publicada en Hugging Face bajo el paraguas del proyecto Microduck. El modelo actúa como agente en la tarea "Tug of War" de la Microduck Arena, un entorno de simulación física en el que un robot tipo Microduck debe tirar de una cuerda. Su salida es un vector de 14 acciones a partir de un vector de 61 observaciones, empaquetado en un único archivo ONNX y cargado mediante la librería `microduck`.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje, sino de un artefacto de investigación para evaluación de políticas en simulación. La model card advierte explícitamente de que es "simulation only" y que no es un controlador para un robot real. La versión v84 es un *remix* de una cadena muy larga de refinamientos por RL y búsqueda local sobre políticas previas de otros autores (`DenRakEiw`, `jrubiosainz`, `rumezhak`), con cientos de modelos listados como `base_model`.

La arquitectura de la red no se detalla, pero la model card menciona "cuatro capas" y que el ajuste fino movió todos los pesos en menos de 0.09. No hay información sobre parámetros totales, contexto o idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política (4 capas, según model card); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible (política de control paso a paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (archivo único) |

Otros datos relevantes del repositorio: tamaño del repo 0.0 GB, librería `microduck`, pipeline `robotics`, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-27T18:52:53Z y actualizado tres segundos después.

## Arquitectura y entrenamiento
El modelo es una política neuronal que mapea 61 observaciones a 14 acciones. La model card indica que la red tiene cuatro capas y que esta versión (v84) conserva "respuesta por respuesta" la red de `tug-rating-v83`, por lo que el cambio de v83 a v84 es únicamente un remix de las *tapes* de los cinco *rating bouts* (episodios de rating), no una nueva política.

El entrenamiento combina dos mecanismos. Primero, cinco *rating bouts* se resuelven mediante *open-loop action tapes*: la política reconoce el inicio de un rating a partir de los ángulos articulares de la pose inicial y reproduce la *tape* correspondiente, indexada por la acción del paso anterior. Segundo, cualquier otro *bout* (incluidos todos los de la *cup*) usa la red ajustada, que actúa desde el primer paso. Esa red procede de un ajuste fino por RL contra el campo de la *cup* en siete ejecuciones sucesivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`). El ajuste movió los cuatro capas con un cambio máximo de 0.09 por peso y dejó intacto el normalizador de observaciones.

Las *tapes* de rating de esta versión parten de `jrubiosainz/microduck-tug-r447 search remix` (líder en el momento de construir v84) y se han ido mejorando alternativamente por búsqueda local del autor y de `DenRakEiw`. La ganancia de la búsqueda local del autor se reporta entre 0.00000 y 0.0008 cm.

## Capacidades
- Control de política en un entorno robótico simulado (Microduck Arena, tarea Tug of War).
- Salida de 14 acciones continuas/discretas (no especificado) a partir de 61 observaciones.
- Reconocimiento de poses iniciales de *rating* para reproducir *tapes* predefinidas.
- Ejecución de la política aprendida en *bouts* de *cup* con semilla aleatoria secreta.
- Reproducción determinista de las *tapes* de rating almacenadas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües.
- No soporta multi-step reasoning en el sentido de LLM; la política es reactiva paso a paso.
- Compatible con la librería `microduck` y el formato ONNX.

## Casos de uso
- Evaluación comparativa de políticas en Microduck Arena: el modelo sirve como contrincante de referencia en la tarea Tug of War dentro de la *cup*, permitiendo comparar puntuaciones de rating entre políticas.
- Investigación en RL aplicado a robótica simulada: sirve como caso de estudio de una cadena larga de merges y búsqueda local sobre políticas preexistentes.
- Reproducción de experimentos de rating: las *tapes* almacenadas permiten reproducir exactamente los *bouts* de rating reportados (169.049884 cm según la model card).
- Benchmarking de infraestructura de simulación: al ser un ONNX de tamaño reducido (repo 0.0 GB), es útil para validar pipelines de carga de políticas ONNX con la librería `microduck`.
- Estudio de linaje de modelos por merge: el listado masivo de `base_model` lo convierte en un ejemplo práctico para herramientas de trazabilidad de merges en el hub.
- Docencia sobre diferencias entre evaluación en *arena* y control real: la advertencia "not a controller for a real robot" lo hace útil como ejemplo de mala práctica si se intentara transferir directamente a hardware.
- No es adecuado para generación de texto, asistentes, ni para tareas fuera de la simulación descrita.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval o GSM8K (el modelo no es de lenguaje). La model card sí reporta métricas de la tarea de simulación:

| Metric | Este modelo (v84) | `tug-rating-v83` | `jrubiosainz/tug-r447 search remix` |
|---|---|---|---|
| Rating (cm) | 169.049884 | 169.046786 | 169.049728 |
| Ganancia búsqueda local | 0.00000–0.0008 cm | no disponible | no disponible |

Las cifras anteriores proceden de la model card; la tabla completa de fuentes por *bout* (semilla 1: 169.07326 cm, semilla 2: 169.21838 cm, etc.) está parcialmente truncada en la información disponible y no se reproduce en su totalidad.

## Requisitos de hardware
- VRAM estimada: no disponible; el repo ocupa 0.0 GB, por lo que la política es previsiblemente muy pequeña, pero no se publica la cifra exacta.
- GPU recomendadas: no disponible en la model card. Por tamaño del artefacto, cabe en CPU o en cualquier GPU consumer, aunque no hay confirmación oficial.
- Cabe en GPU consumer: probablemente sí, sin datos concluyentes.
- Opciones de despliegue: librería `microduck` con runtime ONNX. No se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay disponibles modelos comparables fuera de la propia cadena de ancestros y derivados del proyecto Microduck. A título indicativo:

| Modelo | Parámetros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v84` | no disponible | no aplica | 169.049884 | no disponible | ONNX, librería `microduck` |
| `alinalabaz/microduck-tug-rating-v83` | no disponible | no aplica | 169.046786 | no disponible | ONNX, librería `microduck` |
| `jrubiosainz/microduck-tug-r447` | no disponible | no aplica | 169.049728 | no disponible | ONNX, librería `microduck` |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no aplica | no disponible | no disponible | ONNX |

Otros modelos de la familia listados como `base_model` (decenas de `jrubiosainz/microduck-tug-r*`, `DenRakEiw/microduck-git-pull-force-*`, etc.) no incluyen métricas comparables en la información disponible.

## Limitaciones y advertencias
- La model card advierte explícitamente: "Simulation only" y "Not a controller for a real robot". No usar en robótica real.
- Licencia no disponible: no se puede asumir uso comercial permitido; contactar con el autor antes de reutilizar.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje), pero sí existe riesgo de sobreajuste a las condiciones del simulador y de las *tapes* de rating concretas.
- La política fuera de los *bouts* de rating depende de la red heredada de `tug-rating-v83`; la única diferencia sustantiva de v84 es el remix de las *tapes* de rating, con ganancias de 0.00000 a 0.0008 cm, un margen muy estrecho.
- La cadena de `base_model` es extremadamente larga (decenas de entradas con relación `merge`), lo que dificulta la trazabilidad y la reproducibilidad de los datos de entrenamiento.
- 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria visible.
- No apto para tareas de NLP/visión/agentes; la ficha de un modelo comparable de propósito general no es aplicable aquí.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v84
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política de la que parte el ajuste: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Ancestro de la política anterior: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política líder usada como base de las *tapes*: https://huggingface.co/jrubiosainz/microduck-tug-r447-f050c9a4 (identificador `tug-r447` presente en el listado de `base_model`; URL deducida de la nomenclatura, no confirmada en la información disponible)
- Paper: no disponible
- Repositorio de código: no disponible
- Demos adicionales: no disponibles
