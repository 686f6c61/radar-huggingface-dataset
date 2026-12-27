# alinalabaz/microduck-tug-rating-v86

## Resumen

`alinalabaz/microduck-tug-rating-v86` es una política de control para robótica presentada como un único fichero ONNX de 61 observaciones de entrada y 14 acciones de salida, publicada por el usuario alinalabaz el 27 de diciembre de 2026. No es un modelo de lenguaje: es un agente entrenado para la modalidad Tug of War de la Microduck Arena, un entorno de simulación alojado en Hugging Face Spaces por Pollen Robotics. Su propósito es maximizar la distancia de arrastre (medida en centímetros) en combates simulados de tirar de la cuerda entre robots Microduck.

El modelo es un remix: la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v85`, y la innovación de esta versión está en las cintas de acción de los cinco combates de rating, que arrancan desde los bouts publicados por jrubiosainz y han sido refinadas mediante búsqueda local propia y de DenRakEiw. El resultado declarado es una puntuación de 169,050626 cm, frente a los 169,050008 cm de la versión anterior y los 169,050592 cm del líder previo `jrubiosainz/microduck-tug-r459 search remix`: una mejora de entre 0,00000 y 0,0002 cm por bout.

Su relevancia es acotada pero concreta: documenta un flujo de trabajo de competición reproducible (remixes encadenados, cintas de acción, revisiones fijadas por hash) y advierte explícitamente de que es solo para simulación y no un controlador válido para un robot real. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (perceptrón multicapa de cuatro capas según la model card) exportada a ONNX; 61 observaciones de entrada, 14 acciones de salida |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control de un solo paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (fichero único) |
| Libreria | microduck |
| Pipeline | robotics |
| Repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La política es una red de cuatro capas exportada a ONNX. Para los cinco combates de rating funciona en la práctica como una máquina de estados: reconoce el inicio de un bout a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en bucle abierto, indexada por la acción emitida en el paso anterior. Para cualquier otro combate —incluidos todos los de copa, que arrancan desde una semilla aleatoria secreta— actúa la red ajustada paso a paso desde la primera iteración.

El entrenamiento de la parte de copa es un ajuste fino por refuerzo realizado en siete ejecuciones sucesivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. El ajuste movió las cuatro capas ligeramente, sin que ningún peso variase más de 0,09, y dejó intacto el normalizador de observaciones. Las cintas de rating provienen de bouts publicados por jrubiosainz, DenRakEiw y rumezhak, refinados en turnos por búsqueda local de ambos autores. No se documenta el número de tokens, el dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control de política en un entorno de simulación de robótica (Microduck Arena), con salida de 14 acciones por paso a partir de 61 observaciones.
- Detección de arranque de combate de rating a partir de los ángulos articulares de la pose inicial.
- Reproducción de cintas de acción en bucle abierto para los cinco bouts de rating.
- Ejecución de política reactiva paso a paso en combates de copa con semilla aleatoria.
- Refinamiento por búsqueda local de trayectorias de acción (mejora de 0,00000 a 0,0002 cm por bout respecto a la fuente).
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- Sin soporte de tool calling, function calling ni agentes multi-paso.
- Sin capacidades multilingües (no maneja lenguaje natural).

## Casos de uso

- Evaluación de políticas en la Microduck Arena: cargar el fichero ONNX en el Space de Pollen Robotics y medir la distancia de arrastre en los bouts de rating para situar la entrada en la tabla clasificatoria.
- Competición en la modalidad Tug of War: participar en bouts de copa donde la red actúa paso a paso desde una semilla aleatoria secreta, sin que las cintas de rating lleguen a dispararse.
- Línea base reproducible para investigación en RL aplicado a robótica: fijar la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125` del ancestro y las cintas fuente, y comparar mejoras de búsqueda local con granularidad de 0,0001 cm.
- Estudio de protocolos de remix encadenado: documentar cómo una cadena de decenas de modelos base (los 79 `base_model` listados) transfiere pequeñas ganancias acumulativas entre autores.
- Validación de robustez de máquinas de estados en políticas de control: comprobar la fiabilidad de la detección de pose inicial y del indexado por acción previa en los cinco bouts de rating.
- Docencia sobre flujos de trabajo en Hugging Face: ejemplo de model card con trazabilidad completa de fuentes, revisiones por hash, autoría por partes y avisos de alcance.

## Benchmarks y rendimiento

| Metrica | valor |
|---|---|
| Puntuación de rating (este modelo, 2026-12-27) | 169,050626 cm |
| Puntuación de rating (`alinalabaz/tug-rating-v85`) | 169,050008 cm |
| Puntuación de rating (`jrubiosainz/microduck-tug-r459 search remix`, líder previo) | 169,050592 cm |
| Ganancia de búsqueda local por bout | 0,00000 a 0,0002 cm |
| Bout de rating, semilla 1 (fuente `jrubiosainz/microduck-tug-r438-fc09f18f@eb2689c9`) | 169,07326 cm |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican ni aparecen en la información proporcionada).

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y es un único fichero ONNX de 61 entradas y 14 salidas; la huella real es de kilobytes a pocos megabytes, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifica ninguna en la model card; por tamaño y formato ONNX, cualquier GPU (RTX 4090, A100, H100 o inferiores) y también CPU son suficientes.
- Cabida en GPU consumer: sí, en cualquier GPU consumer, dado que un perceptrón de cuatro capas con 61 entradas y 14 salidas no exige memoria relevante.
- Opciones de despliegue: ONNX Runtime o TensorRT para la ejecución del fichero; la librería declarada es `microduck` y el pipeline es `robotics`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación o relación con este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v86` | Política ONNX, remix de rating | 169,050626 cm; red idéntica a la de v85 | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/tug-rating-v85` | Política ONNX, versión anterior | 169,050008 cm; misma red que v86 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r459 search remix` | Política ONNX, líder previo | 169,050592 cm; fuente de la red y de las cintas | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r438-fc09f18f` | Política ONNX, fuente del bout de semilla 1 | 169,07326 cm en ese bout | no disponible | Hugging Face (revisión `eb2689c9`) |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX, ancestro directo de la red | punto de partida del ajuste fino por RL en siete ejecuciones | no disponible | Hugging Face (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`) |

## Limitaciones y advertencias

- Solo para simulación: la model card afirma explícitamente que no es un controlador para un robot real.
- La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v85`; en un combate de copa este fichero se comporta exactamente igual que aquella versión. La mejora solo afecta a las cintas de los cinco bouts de rating y es de hasta 0,0002 cm.
- Dependencia de las cintas en bucle abierto: en los bouts de rating la política detecta la pose inicial por ángulos articulares y reproduce una secuencia fija; cualquier variación no prevista en la pose puede impedir el disparo de la cinta.
- Las cintas provienen de bouts de jrubiosainz, DenRakEiw y rumezhak refinados por búsqueda local; la model card atribuye cada parte y referencia las revisiones por hash, pero no documenta todos los detalles del proceso de búsqueda.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Sin idiomas, ventana de contexto ni datos de benchmark: no es comparable con modelos de lenguaje y no dispone de métricas generales de rendimiento.
- Trazabilidad compleja: la cadena de `base_model` incluye 79 referencias entre merge y modelos base, lo que dificulta reproducir la genealogía completa sin consultar las cards intermedias.
- Riesgo de alucinación no aplicable (no genera texto), pero sí existe riesgo de sobreajuste al campo de la copa contra el que se ajustó la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v86
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Ancestro de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Ancestro de cup14: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente del bout de rating de semilla 1: https://huggingface.co/jrubiosainz/microduck-tug-r438-fc09f18f (revisión `eb2689c9`)
- Fuente de bouts: https://huggingface.co/jrubiosainz/microduck-tug-r459 search remix (nombre tal como aparece en la model card)
