# alinalabaz/microduck-tug-rating-v82

## Resumen

`alinalabaz/microduck-tug-rating-v82` es una política de control para robótica simulada, publicada en Hugging Face dentro del ecosistema Microduck y orientada a la competición Tug of War de la Microduck Arena. No es un modelo de lenguaje: se distribuye como un único fichero ONNX que recibe 61 observaciones y devuelve 14 acciones, y cuya función es controlar un robot simulado en una tarea de tracción ("tug of war").

El modelo es un remix construido por el usuario `alinalabaz` sobre una larga cadena de modelos base (principalmente de `jrubiosainz`, `DenRakEiw` y `rumezhak`), con un ajuste fino propio mediante aprendizaje por refuerzo contra el campo de la "cup". La ficha del autor indica explícitamente que es solo para simulación y que no debe usarse como controlador de un robot real.

Su relevancia ahora es acotada pero clara: se trata de un artefacto de investigación/competición de nicho (0 descargas, 0 likes, repositorio de 0,0 GB) que documenta una metodología de búsqueda iterativa y mezcla de políticas en un entorno de benchmarking de robótica simulado. Su interés técnico está en cómo se combinan tapes de acciones open-loop para los bouts de rating con una red de política fine-tuneada para el resto de bouts.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política en ONNX (61 entradas, 14 salidas); el autor menciona cuatro capas ("all four layers"), sin más detalle de tipo |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje/secuencia) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, cinco "rating bouts" implementados como tapes de acciones en lazo abierto: la política reconoce el inicio de un bout de rating a partir de los ángulos articulares de la pose inicial y reproduce el tape correspondiente, indexado por la acción ejecutada en el paso anterior. Por otro lado, para cualquier otro bout (incluidos todos los bouts de la "cup"), se usa una red fine-tuneada que actúa desde el primer paso. Esta red conserva la forma de su punto de partida, `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`).

El entrenamiento de la red proviene de un proceso de fine-tuning por aprendizaje por refuerzo contra el campo de la cup, realizado en siete ejecuciones sucesivas; la red de este modelo corresponde a la séptima. El autor indica que el fine-tuning movió las cuatro capas ligeramente (ningún peso varió más de 0,09) y que el normalizador de observaciones no se modificó. La habilidad de tracción de partida procede de `DenRakEiw` (modelo `songkran-duck-tug14`) y de `rumezhak`, que a su vez reajustó la última capa. Los rating bouts son remixes de bouts publicados por `jrubiosainz`, `DenRakEiw` y `rumezhak`, mejorados a su vez por búsqueda local de ambos autores y por la del propio `alinalabaz` (ganancias que el autor cifra entre 0,00000 y 0,0005 cm). El modelo obtiene en rating 169,046599 cm, frente a 169,046046 cm de su versión `tug-rating-v81` y 169,046501 cm del `tug-r438 search remix` de `jrubiosainz`, que era líder en el momento de la construcción.

## Capacidades

- Control de política en simulación para la tarea Tug of War de la Microduck Arena.
- Reconocimiento del tipo de bout a partir de la pose inicial (ángulos articulares) para seleccionar un tape de acciones open-loop en los bouts de rating.
- Ejecución de una red de política entrenada por refuerzo desde el primer paso en bouts con semilla aleatoria secreta (cup), donde ningún tape se activa.
- Entrada de 61 observaciones y salida de 14 acciones.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo; no aplica.

## Casos de uso

- Participación en la Microduck Arena (Tug of War): el modelo está diseñado específicamente para entrar en la competición de simulación de la arena y maximizar la distancia de tracción en bouts de rating y cup.
- Evaluación de pipelines de entrenamiento por RL en entornos robóticos simulados: sirve como referencia de cómo iterar fine-tuning contra un campo de oponentes fijo.
- Estudio de técnicas de remix y merging de políticas: documenta la fusión de modelos base con tapes open-loop y redes fine-tuneadas en un mismo artefacto ONNX.
- Benchmarking de búsqueda local en robótica simulada: los datos de rating permiten comparar ganancias de búsqueda (0,00000 a 0,0005 cm) entre autores.
- Validación de cadenas de reproducibilidad de modelos derivados: el modelo lista decenas de modelos base y revisiones concretas, útil para trazabilidad de experimentos.
- Integración en pruebas de entorno ONNX: al ser un único fichero ONNX con 61 entradas y 14 salidas, es un caso práctico para validar inferencia ONNX en RRHH de simulación o CI de competiciones.
- No utilizable como controlador de un robot físico, según el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica reportada es el resultado de rating del autor: 169,046599 cm, frente a 169,046046 cm de `tug-rating-v81` y 169,046501 cm de `jrubiosainz/microduck-tug-r438 search remix` (líder en el momento de la construcción).

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y se distribuye un único fichero ONNX, lo que sugiere un tamaño muy reducido.
- GPU recomendadas: no disponible; al ser un artefacto ONNX pequeño, probablemente puede ejecutarse en CPU, pero no hay datos oficiales.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del repo (0,0 GB) hace plausible la ejecución en cualquier hardware, pero el autor no lo indica.
- Opciones de despliegue: runtime ONNX (ONNX Runtime, etc.); la lib indicada en la ficha es `microduck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v82` | Política ONNX (microduck) | No disponible | No aplica | 169,046599 | No disponible | Hugging Face, 0 descargas |
| `jrubiosainz/microduck-tug-r438-fc09f18f` | Política ONNX (microduck) | No disponible | No aplica | 169,046501 (según el autor) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v81` | Política ONNX (microduck) | No disponible | No aplica | 169,046046 (según el autor) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo válido para simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible: no se puede asumir uso comercial; habría que contactar con el autor.
- Los bouts de rating funcionan como tapes open-loop, no como política generalizadora; el rendimiento fuera de las conditions reconocidas (pose inicial y acción previa) no está documentado.
- Las métricas de rating provienen del propio autor y no hay benchmarks externos independientes publicados.
- El modelo es un remix que depende de una cadena extensa de modelos base con licencias no disponibles; esto puede complicar la trazabilidad legal.
- No hay información sobre sesgos, alucinación o multilingüismo porque no aplica a este tipo de artefacto.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v82
- Microduck Arena (Space referenciado en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
