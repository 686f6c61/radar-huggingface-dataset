# alinalabaz/microduck-tug-rating-v56

## Resumen

`alinalabaz/microduck-tug-rating-v56` es una política de control entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación de robótica publicado por el ecosistema de Pollen Robotics. El modelo lo firma el usuario de Hugging Face alinalabaz y no es un modelo de lenguaje: es una red neuronal pequeña exportada como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, pensada para controlar el tirón de un robot simulado dentro del simulador Microduck.

Técnicamente es un híbrido entre una política neuronal entrenada por refuerzo y cinco "cintas" de acciones en bucle abierto, una por cada asalto de rating con semilla conocida. Cuando la política reconoce una pose inicial de rating, reproduce la cinta pregrabada correspondiente; en cualquier otro asalto (en particular los asaltos de copa, con semilla aleatoria secreta) actúa la red neuronal fine-tuneada. Su relevancia es acotada pero clara: documenta el estado del arte en una competición de investigación donde los participantes encadenan mejoras mediante merges y búsqueda local, con ganancias medidas en centésimas de centímetro.

La ficha se actualiza el 2026-12-27 con la etiqueta "Rating refresh" y una puntuación de rating de 169,009804 cm. Es una entrada puramente de simulación y el propio autor advierte que no sirve como controlador de un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña (4 capas) exportada a ONNX, combinada con reproducción de cintas de acciones en bucle abierto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política con 61 observaciones y 14 acciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |
| Entrada / salida | 61 observaciones de entrada, 14 acciones de salida |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La política es una red de cuatro capas que recibe 61 observaciones y emite 14 acciones. Se entrenó mediante aprendizaje por refuerzo contra el campo de la copa "cup7" en siete ejecuciones sucesivas de fine-tuning, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada). Ese fine-tuning movió las cuatro capas ligeramente —ningún peso cambió más de 0,09— y dejó intacto el normalizador de observaciones.

Sobre esa red se superpone un mecanismo de memorización: las cinco cintas de rating (semillas 1 a 5) son grabaciones de asaltos de otros modelos publicados en el ecosistema (principalmente de jrubiosainz), refinadas después por búsqueda local del autor, con ganancias que van de 0,00000 a 0,00025 cm. La política reconoce el inicio de un asalto de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente indexada por la acción emitida en el paso anterior. En los asaltos de copa, que parten de una semilla aleatoria secreta, ninguna cinta se activa y actúa siempre la red neuronal.

## Capacidades

- Control de política en simulación para la tarea Tug of War del simulador Microduck.
- Generación de 14 acciones por paso a partir de 61 observaciones.
- Detección de poses de inicio de rating y reproducción determinista de cintas de acciones en bucle abierto.
- Ejecución de política neuronal generalista en asaltos arbitrarios (asaltos de copa con semilla secreta).
- Sin capacidad de tool calling, agentes, multilingüismo, visión ni audio: es una política de control numérico.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Competición en la Microduck Arena: el modelo está destinado a inscribirse en el Tug of War de la arena de Hugging Face Spaces, donde compite contra otras políticas en asaltos simulados con semillas evaluables.
- Investigación en políticas de control de robots simulados de tamaño pequeño: sirve como ejemplo reproducible de cómo encadenar merges de políticas y búsqueda local sobre cintas de acciones.
- Análisis de dinámicas de rating y benchmarking de agentes de control: los cinco asaltos de rating con semilla fija permiten comparar políticas mediante puntu curiosidades métricas en centímetros.
- Reproducción de resultados: las cintas están grabadas con identificadores de runs y revisiones concretos (`jrubiosainz/microduck-tug-r179-645fe756`, `jrubiosainz/microduck-tug-r187-35f36e4a`, `jrubiosainz/microduck-tug-r134-d7d8e28d`, `jrubiosainz/microduck-tug-r79-c0ff0158`), lo que permite auditar el linaje de cada contribución.
- Estudio de memorización frente a generalización en políticas RL: el modelo separa explícitamente ambos regímenes (cintas en asaltos de rating, red neuronal en asaltos de copa), lo que constituye un caso de interés para investigar cómo medidas explícitas de memoria afectan al comportamiento estratégico.
- Base para nuevas iteraciones de búsqueda local: al estar en formato ONNX y documentar las modificaciones de pesos, sirve como punto de partida a otros participantes que quieran aplicar refinamientos adicionales como se ve en la cadena de versiones del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (tipo MMLU, HumanEval o GSM8K) en la información disponible, porque no es un modelo de lenguaje. Sí se proporcionan métricas del propio ecosistema Microduck:

| Metrica | Valor |
|---|---|
| Rating global del modelo (2026-12-27) | 169,009804 cm |
| Rating de la versión anterior (`tug-rating-v55`) | 169,009781 cm |
| Rating del doblete `jrubiosainz/microduck-tug-r187 search remix` | 169,009782 cm |
| Cinta seed 1 (169,07093 cm) procedente de `jrubiosainz/microduck-tug-r179-645fe756` | +0,00025 cm tras búsqueda local del autor |
| Cinta seed 2 (169,12693 cm) procedente de `jrubiosainz/microduck-tug-r187-35f36e4a` | +0,00000 cm tras búsqueda local |
| Cinta seed 3 (168,82381 cm) procedente de `jrubiosainz/microduck-tug-r134-d7d8e28d` | +0,00000 cm tras búsqueda local |
| Cinta seed 4 (169,46934 cm) procedente de `jrubiosainz/microduck-tug-r179-645fe756` | +0,00000 cm tras búsqueda local |
| Cinta seed 5 (168,55801 cm) procedente de `jrubiosainz/microduck-tug-r79-c0ff0158` | +0,00004 cm tras búsqueda local |

## Requisitos de hardware

- VRAM estimada: no disponible. El repo pesa 0,0 GB y el archivo es un único ONNX de red pequeña, por lo que la inferencia debería caber en memoria de CPU o en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por el formato ONNX la inferencia es viable en CPU en la Microduck Arena.
- Cabe en cualquier GPU consumer; incluso en CPU es viable por el tamaño de la red y las 61 entradas.
- Opciones de despliegue: inferencia ONNX (runtime estándar de ONNX), evaluación mediante la Microduck Arena en Hugging Face Spaces. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Linaje / relacion | Rating reportado | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v56` | ONNX + cintas, política de control | Séptima iteración RL a partir de `rumezhak/microduck-tug-cup7-tug14-search-own` | 169,009804 cm | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de control, base de este modelo | Base del fine-tuning RL | no disponible en la informacion | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política de control | Origen de las capas ocultas y el escalado de observaciones | no disponible en la informacion | no disponible |
| `jrubiosainz/microduck-tug-r187-35f36e4a` | Política de control | Fuente de la cinta seed 2 y lider coetáneo | 169,009,782 aprox. en el fragmento | no disponible |

## Limitaciones y advertencias

- Solo simulación. El propio autor indica explícitamente: "Not a controller for a real robot". No debe emplearse en un robot físico.
- Licencia no disponible: antes de reutilizar pesos o cintas en producción conviene verificar términos de uso con el autor, ya que la model card no especifica licencia ni idiomas.
- El comportamiento en asaltos de rating depende por completo de cinco cintas grabadas de terceros; si la pose inicial de un asalto no coincide, la cinta no se activa y el rendimiento depende solo de la red neuronal fine-tuneada.
- El fine-tuning RL movió todos los pesos como máximo 0,09 y dejó el normalizador de observaciones sin tocar, por lo que la capacidad de generalización respecto a la base `rumezhak/microduck-tug-cup7-tug14-search-own` es acotada.
- Dependencia fuerte del ecosistema: solo tiene sentido dentro de la Microduck Arena y su pipeline microduck; la documentación de formato de observaciones y acciones no está embebida en la model card, por lo que una integración externa requeriría consultar el resto de repositorios de la familia.
- Sin datos de benchmarks ni de tiempos de ejecución; las comparaciones numéricas se limitan al rating reportado por el autor.
- Tamaño de muestra de rating muy pequeño (cinco asaltos de semilla fija), por lo que las diferencias en la cuarta y quinta cifra decimal (por ejemplo 0,000004 cm sobre v55) no implican robustez estadística.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v56
- Microduck Arena (Hugging Face Spaces, Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base rumezhak/: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión 916771bdb7e9273f943ec581f8b6783e2aa2d125)
- Base DenRakEiw/: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Cinta seed 1 y 4: https://huggingface.co/jrubiosainz/microduck-tug-r179-645fe756
- Cinta seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r187-35f36e4a
- Cinta seed 3: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Cinta seed 5: https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158
