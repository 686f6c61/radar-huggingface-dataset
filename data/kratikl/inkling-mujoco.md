# kratikl/Inkling-MuJoCo

## Resumen

Inkling-MuJoCo es un adaptador LoRA de rango 16 sobre el modelo base multimodal Inkling 2 Mini de Thinking Machines, ajustado para controlar un brazo robótico Franka Panda simulado en el benchmark LIBERO. El adaptador se entrenó mediante la API Tinker y transforma el modelo de lenguaje multimodal en un político de manipulación: recibe dos imágenes de cámara (vista en tercera persona y vista de muñeca, 256 x 256 píxeles cada una) más una instrucción de tarea en texto, y emite las próximas 8 acciones como 56 enteros.

El modelo base Inkling 2 Mini es un transformer autorregresivo "looped" multimodal de 26.400 millones de parámetros totales (5.400 millones activos, presumiblemente por arquitectura de mezcla de expertos), con entrada de texto e imagen y salida de texto, bajo licencia Apache 2.0. El adaptador añade 185.558.016 parámetros en 434 tensores float32 sobre las proyecciones de atención, las MLP de mezcla de expertos y el unembedding.

La relevancia de esta ficha es doble: por un lado, demuestra que un adaptador LoRA de bajo rango sobre un modelo de lenguaje multimodal generalista puede alcanzar tasas de éxito superiores al 92% en las cuatro suites de LIBERO (2.000 episodios oficiales); por otro, documenta de forma inusualmente rigurosa el proceso de evaluación, con reglas de decisión pre-registradas y comparaciones estadísticas, algo poco habitual en el ecosistema de adaptadores robóticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo "looped" multimodal (base: Inkling 2 Mini); adaptador LoRA de rango 16 sobre atención, MLP de mezcla de expertos y unembedding |
| Parámetros totales | 26.400 millones (modelo base); adaptador: 185.558.016 parámetros |
| Parámetros activos | 5.400 millones (modelo base) |
| Longitud de contexto | 65.536 tokens (variante `:peft:65536:free` de Tinker) |
| Tipos de cuantización | No disponible (el adaptador se exporta en float32; el modelo base se sirve en Tinker) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer autorregresivo multimodal con arquitectura "looped" (reutilización de capas) y mezcla de expertos, con 26.400 millones de parámetros totales y 5.400 millones activos. El adaptador LoRA tiene rango 16 y alpha 32, y se aplica sobre todas las capas lineales tal como Tinker las exporta: proyecciones de atención, MLP de mezcla de expertos y unembedding. Solo se entrenó el adaptador; los pesos del modelo base no se modificaron.

El entrenamiento se realizó sobre el dataset `physical-intelligence/libero`, combinando las cuatro suites (Spatial, Object, Goal y Long/10) en un único adaptador denominado `libero4_v1`. El checkpoint final corresponde al paso 8.104, tras 8 pasadas sobre los datos. Cada llamada al modelo recibe la imagen de la cámara en tercera persona, la imagen de la cámara de muñeca (256 x 256 píxeles, 49 tokens de imagen cada una) y el texto `Task: <instrucción>`, sin estado del robot ni historial. La salida son 8 acciones de 7 números cada una (dx, dy, dz, droll, dpitch, dyaw, gripper), serializadas como 56 enteros.

## Capacidades

- Control de manipulación robótica simulada: genera secuencias de 8 acciones de 7 grados de libertad a partir de dos vistas de cámara y una instrucción textual.
- Comprensión de instrucciones en lenguaje natural para tareas de manipulación (formato `Task: <instrucción>`).
- Procesamiento multimodal de imagen y texto (dos imágenes de 256 x 256 píxeles más texto).
- Generalización entre las cuatro suites de LIBERO (Spatial, Object, Goal y Long) con un único adaptador entrenado conjuntamente.
- Salida estructurada de acciones como enteros, adecuada para su deserialización en un controlador de robot.
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No soporta razonamiento multi-paso en el sentido de agentes de lenguaje; el bucle de control es de un paso por llamada.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación en manipulación robótica simulada: el adaptador sirve como línea base reproducible para experimentos en LIBERO, con evaluaciones sobre los 2.000 estados iniciales oficiales y reglas de decisión pre-registradas que permiten comparar métodos de forma justa.
- Evaluación de decodificadores de acciones: el repositorio documenta dos decodificadores (el reportado y el de ensamblado temporal C1), lo que permite estudiar el impacto del decodificador en la tasa de éxito (por ejemplo, 91,3% frente a 92,85% en el conjunto completo).
- Estudio de adaptadores LoRA sobre modelos de lenguaje multimodal: al publicar el adaptador y las estadísticas de acciones, permite analizar cuánto conocimiento robótico puede inyectarse en un modelo generalista con 185 millones de parámetros entrenables.
- Prototipado de políticas visomotoras: investigadores que quieran probar variantes de entrada (por ejemplo, añadir estado del robot o historial) pueden partir de este adaptador y comparar contra sus resultados publicados.
- Docencia en robótica e IA: el proyecto incluye código, registros de evaluación y reglas de pre-registro, lo que lo convierte en un ejemplo didáctico de metodología experimental rigurosa en aprendizaje por imitación.
- Reproducibilidad y auditoría: los registros de evaluación y la partición de entrenamiento publicados en el dataset permiten auditar los resultados declarados y replicar el análisis estadístico.
- Transferencia a entornos reales (fuera de alcance declarado): aunque no es el uso previsto, el adaptador puede servir como punto de partida para experimentos de sim-to-real, siempre con las cautelas indicadas en la model card.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los estados iniciales oficiales de LIBERO (10 tareas x 50 ensayos por suite, 2.000 episodios en total). Las métricas no están verificadas de forma independiente (`verified: false`).

| Suite | Decodificador C1, ejecución oficial 3 (%) | Decodificador reportado, ejecución oficial 2 (%) |
|---|---|---|
| LIBERO-Spatial | 97,0 | 98,0 |
| LIBERO-Object | 97,2 | 97,0 |
| LIBERO-Goal | 95,6 | 92,6 |
| LIBERO-Long / LIBERO-10 | 81,6 | 77,6 |
| Todas las suites (2.000 episodios) | 92,85 | 91,3 |

El autor indica que las tres evaluaciones oficiales deben citarse juntas y en orden: (1) checkpoint 3039 con el decodificador reportado, 1.806/2.000 = 90,3% (IC 95%: 88,9-91,5%); (2) el checkpoint de este repositorio (paso 8.104) con el decodificador reportado, 1.826/2.000 = 91,3% (90,0-92,5%); (3) el mismo checkpoint con el decodificador de ensamblado temporal C1, 1.857/2.000 = 92,85% (91,6-93,9%). La ejecución 3 es la más alta de tres observaciones sobre los mismos estados iniciales oficiales, y la decisión de realizar el estudio de decodificadores se tomó después de conocer los dos primeros resultados oficiales.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,7 GB en el repositorio (185,6 millones de parámetros en float32).
- La inferencia requiere el modelo base Inkling 2 Mini (26.400 millones de parámetros totales, 5.400 millones activos). No se dispone de estimaciones de VRAM publicadas en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo base, es previsible que requiera GPUs de centro de datos (A100, H100) o configuraciones multi-GPU, pero este dato no está confirmado en la documentación.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el entrenamiento y la evaluación se realizaron mediante la API alojada Tinker (variante `thinkingmachines/Inkling-2-Mini:peft:65536:free`). No se documentan opciones de despliegue local con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros adaptadores o políticas sobre LIBERO en la información proporcionada. La model card menciona una sección de "otros resultados publicados en LIBERO", pero su contenido no está incluido en los datos disponibles. Por tanto:

| Modelo | Parámetros | Contexto | LIBERO (todas las suites) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-MuJoCo | 26,4B base (5,4B activos) + 185,6M adaptador | 65.536 tokens | 92,85% (C1) / 91,3% (reportado) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación (LIBERO); no se ha validado en robots reales y el uso fuera de este entorno está declarado fuera de alcance.
- El modelo solo acepta inglés como idioma de instrucción.
- No recibe estado del robot ni historial: cada llamada es independiente y se basa únicamente en dos imágenes y el texto de la tarea.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente (`verified: false`).
- La ejecución 3 (92,85%) es la más alta de tres observaciones sobre los mismos estados iniciales oficiales, y la decisión de realizar el estudio de decodificadores se tomó después de conocer los dos primeros resultados; el autor advierte que deben citarse juntas y en orden.
- Riesgo de sobreajuste a las distribuciones de LIBERO y a las cámaras simuladas; la generalización a otras tareas, objetos o condiciones de iluminación no está evaluada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base Inkling 2 Mini (Apache 2.0 según la model card) y las condiciones de uso de la API Tinker.
- No se documentan sesgos específicos más allá de los inherentes al dataset LIBERO y al modelo base.
- La información sobre cuantización, latencia y despliegue local es escasa; quien quiera llevar el adaptador a producción deberá validar el pipeline de inferencia por su cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kratikl/Inkling-MuJoCo
- Documento de metodología: https://huggingface.co/kratikl/Inkling-MuJoCo/blob/main/METHODOLOGY.md
- Repositorio de código: https://github.com/kratik1/inkling-libero
- Dataset de evaluación y estadísticas: https://huggingface.co/datasets/kratikl/Inkling-MuJoCo
- Model card del modelo base Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Documentación de Tinker: https://tinker-docs.thinkingmachines.ai/
- Benchmark LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- Dataset LIBERO en Hugging Face: https://huggingface.co/datasets/physical-intelligence/libero
