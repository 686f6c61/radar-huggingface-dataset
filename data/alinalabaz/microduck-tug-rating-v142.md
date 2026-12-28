# alinalabaz/microduck-tug-rating-v142

## Resumen

microduck-tug-rating-v142 es una política de control para el entorno de simulación Tug of War de Microduck Arena, publicada por el usuario alinalabaz en Hugging Face. No es un modelo de lenguaje: es un agente entrenado por refuerzo que compite en una tarea robótica simulada de forcejeo, exportado en formato ONNX y etiquetado con el pipeline `robotics`.

El modelo es un remix: take como punto de partida la red de `tug-rating-v141` del mismo autor y reconstruye las rondas de rating (seed 3) a partir de `jrubiosainz/microduck-tug-r914 search remix`, que era líder en el momento de la construcción. Según la model card, la red subyacente es idéntica respuesta por respuesta a la de `tug-rating-v141`, de modo que en un combate de copa se comporta exactamente igual que aquella. La puntuación de rating declarada es de 169,641455 cm, frente a 169,641448 cm de `tug-rating-v141` y 169,641452 cm de `tug-r914`.

La relevancia es acotada pero concreta: el repositorio forma parte de una cadena larga de linaje (más de 100 entradas `base_model` declaradas) de políticas compartidas por la comunidad en la arena Microduck, y documenta explícitamente el método de búsqueda local y las fuentes de cada combate. La model card advierte de forma explícita de que se trata de una simulación y de que el archivo no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control entrenada por RL; red neuronal exportada a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no aplica) |
| Licencia | No disponible |
| Formato de pesos | ONNX (según la etiqueta `onnx` de la model card) |
| Biblioteca | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0,0 GB |
| Puntuación de rating declarada | 169,641455 cm |
| Entrada en la arena | Tug of War de Microduck Arena (simulación) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: la model card describe el modelo como una política (`microduck-policy`) para la arena, no como un transformer ni como un modelo de lenguaje. La red se exporta a ONNX y se ejecuta mediante la librería `microduck`.

El entrenamiento es por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. Para las rondas de rating, el autor indica que aplicó búsqueda local sobre las cintas publicadas por jrubiosainz y por DenRakEiw, con ganancias declaradas de entre 0,00000 y 0,0004 cm por encima de la fuente. Las cinco rondas de rating del modelo proceden de las rondas publicadas por jrubiosainz. No se especifican hiperparámetros, función de recompensa, presupuesto de cómputo ni datos de entrenamiento adicionales.

## Capacidades

- Control de una política en el entorno simulado Tug of War de Microduck Arena.
- Participación en combates de rating (seed 3) y en combates de copa.
- Reutilización directa del comportamiento de `tug-rating-v141` en combates de copa (red idéntica, según el autor).
- Exportación en ONNX para inferencia optimizada.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No dispone de tool calling, function calling ni soporte de agentes.

## Casos de uso

- Evaluación comparativa en Microduck Arena: el modelo puede servir como referencia de rating en la tarea Tug of War, dado que la card pública su puntuación exacta (169,641455 cm) y las fuentes de cada ronda, lo que permite reproducir y contrastar resultados.
- Investigación en búsqueda local sobre políticas: el registro de ganancias por búsqueda (hasta 0,0004 cm) permite estudiar el rendimiento marginal de métodos de búsqueda local sobre políticas ya convergidas.
- Estudio de cadenas de linaje y merges: el modelo documenta con precisión las fuentes de cada ronda y el linaje de red, por lo que es útil para analizar cómo se propagan mejoras en una cadena de remixes.
- Experimentos de selección de semilla y procedencia: la tabla de la card permite comparar el efecto de cambiar la semilla o la fuente de arranque en la puntuación final.
- Banco de pruebas de despliegue ONNX: la exportación ONNX permite validar pipelines de inferencia de bajo nivel en un contexto de simulación, sin requisitos de lenguaje natural.
- Uso docente en entornos de simulación robótica: como ejemplo de política entrenada por RL a partir de una política base reajustada, puede ilustrar el flujo de remezcla y búsqueda en un ejercicio académico.

## Benchmarks y rendimiento

La model card publica únicamente la puntuación de rating del entorno Tug of War, sin tablas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo. Los datos disponibles son:

| Metrica | microduck-tug-rating-v142 | microduck-tug-rating-v141 | jrubiosainz/microduck-tug-r914 search remix |
|---|---|---|---|
| Rating (cm) | 169,641455 | 169,641448 | 169,641452 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de esta puntuación de rating.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB y la card no publica el tamaño de la red).
- GPU recomendadas: no disponibles (no se especifican modelos de GPU; el uso declarado es simulación en Microduck Arena).
- Compatibilidad con GPU de consumo: no determinada, aunque el tamaño del repositorio (0,0 GB) sugiere que la red es muy pequeña y probablemente quepa en GPU de consumo; se trata de una inferencia del editor, no de un dato de la card.
- Opciones de despliegue: librería `microduck` con pesos ONNX; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v142 | Política RL (ONNX) para Microduck Arena | 169,641455 | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v141 | Política RL (ONNX) para Microduck Arena | 169,641448 | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r914 search remix | Política RL (ONNX) para Microduck Arena | 169,641452 | No disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política RL base de la copa | No disponible | No disponible | Hugging Face |

No hay datos de parámetros, contexto ni licencia para ninguna de estas alternativas, por lo que la comparación se limita a la tarea, la puntuación declarada y la disponibilidad en el Hub.

## Limitaciones y advertencias

- La model card advierte de forma explícita: "Simulation only... Not a controller for a real robot." No debe utilizarse como controlador en un robot físico.
- La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v141`: la única diferencia declarada está en las rondas de rating. No debe interpretarse como una mejora sustancial de capacidad.
- Las diferencias de puntuación son de orden de microcentímetros (169,641448 frente a 169,641455 cm); su significación estadística no está documentada.
- Sesgos conocidos: no disponibles; se trata de un modelo de control en simulación, no de un modelo generativo.
- Riesgo de alucinación: no aplica al no ser un modelo de lenguaje.
- Restricciones de licencia: la licencia no está disponible, por lo que el uso comercial no está autorizado explícitamente.
- El linaje declarado contiene más de 100 entradas `base_model`; la card indica que la lista del encabezado se ha limitado a 100 entradas y que los pasos anteriores están en las cards de entradas previas, lo que complica la trazabilidad completa.
- El propio autor reconoce que la entrada resulta de búsqueda local con ganancias muy pequeñas, lo que sugiere sobreexplotación frente a mejoras arquitectónicas.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v142
- Espacio Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de referencia: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de referencia: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base de referencia: https://huggingface.co/jrubiosainz/microduck-tug-r914-3ee3586d
- Modelo base de referencia: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base de referencia: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base de referencia: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zf-169007
