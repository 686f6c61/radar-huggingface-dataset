# Ferroferric/Qwen3.8-27B-Joint6-Edge-GGUF

## Resumen

Qwen3.8-27B Joint6 Edge es una cuantización mixta en formato GGUF (10,96 GiB) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Ferroferric el 25 de diciembre de 2026. El objetivo es empaquetar un modelo de 27.320.697.856 parámetros en un fichero de algo menos de 11 GiB que quepa, junto con el contexto, en una GPU de portátil de 16 GB (RTX 5080 Laptop) y funcione como agente local de texto y tool calling con una ventana de 32.768 tokens.

La particularidad del paquete es la asignación de precisión desigual: 508,4 MiB adicionales se reservan para seis bloques transformer y 284,2 MiB para el embedding de entrada, en lugar de repartir el presupuesto de bits de forma uniforme. El autor combina dos cuantizaciones de Unsloth del modelo base y no realiza entrenamiento alguno. El GGUF se acompaña de soporte para decodificación especulativa con un draft de 1,06 GiB publicado por separado (z-lab/Qwen3.8-27B-DFlash2-GGUF).

Es relevante porque documenta de forma medible el compromiso entre tamaño del fichero, calidad en tareas de agente y velocidad de generación (131-135 tokens/s en el servidor parcheado de llama.cpp), y porque sus propios resultados muestran que la ventaja de esta cuantización frente a alternativas como GSQ o Adaptive IQ3 es frágil y dependiente del conjunto de pruebas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, etiqueta qwen3_5); detalle interno no disponible |
| Parametros totales | 27.320.697.856 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuración medida por el autor) |
| Tipos de cuantizacion | Cuantización mixta GGUF; los metadatos no detallan los tipos por tensor. El fichero ocupa 10,96 GiB; se compara con GSQ, IQ3 Adaptive y variantes "Strip" y "J10" |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 11,8 GB |
| Draft especulativo | z-lab/Qwen3.8-27B-DFlash2-GGUF, Q4_K_M, 1,06 GiB, revisión 2d9571f8ce46e151f61c6499c99dee6079e1d610 |
| Modelo base | Qwen/Qwen3.8-27B |
| Librería | llama.cpp |
| Fecha de publicación | 2026-12-25 |

## Arquitectura y entrenamiento

Se trata de un transformer derivado del modelo Qwen3.8-27B. El autor no aporta detalles sobre el número de capas, dimensiones de atención o mecanismo de atención del base; los metadatos etiquetan la familia como qwen3_5 y el pipeline como text-generation. No es un modelo Mixture-of-Experts según la información disponible: los parámetros totales coinciden con los presentados para el modelo completo y no se declara ningún recuento de parámetros activos.

La reconstrucción es puramente de cuantización, sin entrenamiento posterior. El autor combina dos cuantizaciones publicadas por Unsloth del Qwen3.8-27B mediante una regla heurística de tres niveles: presupuesto base, más 508,4 MiB repartidos en seis bloques transformer y más 284,2 MiB para el embedding de entrada. El propósito declarado es conservar simultáneamente las probabilidades de salida y las características intermedias que consume el modelo draft de decodificación especulativa, de modo que el "joint error" (error conjunto de target y draft) se mantenga bajo. El propio autor advierte de que una regla orientada solo a la salida obtuvo un error conjunto menor en una calibración independiente, y que la regla de selección empleada es una heurística.

Se emplean decodificación especulativa con el draft DFlash2 y, en las tareas de agente, un modo de razonamiento desactivable ("thinking off", mediante etiquetas think) y decodificación greedy. El paquete incluye un script `serve.py` para inferencia local, pero no los binarios del servidor: el autor instrumentó un servidor llama.cpp b13691 parcheado, construido con Python 3.13+, CMake y Ninja; también probó el release oficial de Windows con CUDA b13691 sin compilar.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Tool calling y function calling (el autor evalúa 144 prompts adicionales de function calling).
- Uso como agente local con contexto de 32.768 tokens y varias rondas de interacción multi-paso sobre un proyecto.
- Decodificación especulativa con el draft DFlash2, que eleva el rendimiento del servidor hasta alrededor de 135 tokens/s en evaluación.
- Modo de razonamiento opcional (thinking mode, mediante etiquetas think), desactivable en decodificación greedy.
- Edición y reparación de repositorios existentes: el modelo recibe código fuente y produce parches (limitadamente, según los resultados del autor).
- Generación de aplicaciones web a partir de instrucciones (proyectos Vue evaluados).
- Compatible con endpoints de la plataforma del Hub (etiqueta endpoints_compatible).
- Capacidades de visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación en portátil con GPU de 16 GB: con el contexto de 32.768 tokens y el draft de 1,06 GiB, el paquete cabe completo en VRAM y genera a 131-135 tokens/s en el servidor medido, permitiendo bucles de edición-ejecución-prueba sin salto a la nube.
- Generación de frontend a partir de especificaciones: el autor valida cuatro proyectos Vue iniciales donde Joint6 resolvió 4/4 y 20/20 aserciones funcionales en dos rondas, con tiempos de 131-133 segundos de cómputo del modelo.
- Asistente de tool calling dentro de pipelines internos: el modelo expone capacidad de function calling; conviene validar la precisión frente a alternativas, ya que en 144 prompts de función el autor midió 108 aciertos para Joint6 y 112 para Adaptive IQ3.
- Análisis y parcheo de repositorios heredados: el modelo admite entrada de código fuente y devuelve ediciones; los resultados publicados (1/9 issues arreglados con decodificación greedy) muestran que es viable como asistente supervisado, no como reparador autónomo.
- Asistente conversacional bilingüe inglés-chino: es la única cobertura idiomática declarada; encaja en equipos que operan en esas dos lenguas y no en castellano.
- Inferencia local de bajo consumo en estaciones sin GPU de datacenter: 10,96 GiB de pesos más el draft permiten ejecutar llama.cpp en una máquina de consumo, con la etiqueta edge-inference declarada por el autor.
- Evaluación de técnicas de cuantización mixta: el paquete incluye `check_results.py` para recalcular las puntuaciones de 328 intentos, útil como referencia reproducible en investigación sobre asignación de bits por tensor.

## Benchmarks y rendimiento

No hay benchmarks públicos tipo MMLU, GSM8K o HumanEval en la información proporcionada. El autor publica, en cambio, comparativas propias de agente en cuatro proyectos Vue y nueve issues de vuejs/core reciclados. Los datos siguientes son los medidos por el autor en su portátil RTX 5080 de 16 GB, con el servidor parcheado; los tokens/s se refieren a tokens de evaluación contabilizados en el servidor.

| Configuracion | R1 resueltos | Tests | Pi s | tok/s | R2 resueltos | Tests | Pi s | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Initial - D3 | 3/4 | 18/20 | 166,90 | 157,70 | 3/4 | 18/20 | 149,87 | 161,90 |
| Initial - Joint6 | 4/4 | 20/20 | 139,54 | 127,97 | 4/4 | 20/20 | 139,41 | 128,15 |
| Direct - GSQ | 3/4 | 18/20 | 160,59 | 146,70 | 3/4 | 18/20 | 159,74 | 147,02 |
| Direct - Strip | 4/4 | 20/20 | 133,79 | 134,40 | 4/4 | 20/20 | 132,92 | 135,33 |
| Direct - J10 | 3/4 | 18/20 | 175,42 | 141,63 | 3/4 | 18/20 | 161,72 | 142,17 |
| Direct - Joint6 | 4/4 | 20/20 | 133,70 | 134,91 | 4/4 | 20/20 | 133,28 | 134,19 |
| File - Joint6 | 4/4 | 20/20 | 131,58 | 134,90 | 4/4 | 20/20 | 132,23 | 135,08 |

Otros resultados declarados:

| Prueba | Resultado |
|---|---|
| Reparación de issues (9 issues de vuejs/core, greedy, thinking off) | 1/9 para cada configuración, siempre el mismo issue |
| Reparación con pista de navegación (8 issues) | 1/8 a 2/8 para Joint6 y GSQ, mejora en el mismo issue |
| 144 prompts de function calling | Joint6: 108; Adaptive IQ3: 112 |
| Panel de reformulación (16 intentos) | Joint6: 14/16; la ganancia frente a la base de solo salida y GSQ proviene de un único proyecto |
| Repetición con instrucción original y cuatro asignaciones similares | Output basado en salida: 8/8; Joint6: 7/8 |
| Pruebas de "joint error" en calibración | Una regla orientada solo a salida obtuvo un error conjunto menor |

El autor no reclama ningún puesto en un leaderboard general de agentes y señala que los resultados cubren solo cuatro proyectos.

## Requisitos de hardware

- VRAM estimada: 10,96 GiB para el fichero de pesos GGUF, más aproximadamente 1,06 GiB para el draft DFlash2 si se usa decodificación especulativa, más la caché KV correspondiente a 32.768 tokens de contexto, que no se cuantifica en la información disponible.
- Hardware de referencia del autor: una GeForce RTX 5080 Laptop con 16 GB, donde el paquete completo más el draft y 32.768 tokens de contexto cabe y alcanza 131-135 tokens/s en evaluación.
- GPU de datacenter: no se aportan medidas para A100, H100 u otras. Por tamaño de pesos, cualquiera con 12 GB o más de VRAM libre resultaría suficiente, pero el dato no está publicado.
- GPU de consumo: sí cabe en GPUs de 16 GB; para tarjetas de 12 GB haría falta reducir el contexto o prescindir del draft. No hay medidas publicadas para 8 GB.
- Opciones de despliegue: llama.cpp (recomendado, con servidor b13691; el autor parcheó el servidor y también probó el release oficial de Windows con CUDA b13691). El paquete incluye `serve.py` pero no los binarios. No se mencionan vLLM, Ollama ni TGI para este GGUF.
- Latencia y rendimiento: decodificación del target sola de aproximadamente 40 tokens/s según el autor; 127,97-161,90 tokens/s de evaluación en las distintas configuraciones con el servidor parcheado. El autor exige a sus pruebas al menos 83,59 tokens/s ponderados por tiempo de generación y 480 segundos máximos de tiempo de modelo por ronda de cuatro proyectos.
- Requisitos de construcción: Python 3.11+ para el script de descarga, Python 3.13+ de 64 bits, Git for Windows, CMake y Ninja para compilar el servidor parcheado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B Joint6 Edge (este) | 27,32 B, fichero 10,96 GiB | 32.768 | 4/4 proyectos, 20/20 tests; 108/144 function calling | Apache 2.0 | GGUF mixto |
| Variante "Strip" del mismo autor | 27,32 B, fichero 351.009.664 bytes menor | 32.768 | 4/4 proyectos, 20/20 tests; 0,276 s más rápida en dos rondas | Apache 2.0 | GGUF |
| Adaptive IQ3 (comparado por el autor) | 27,32 B | 32.768 | 112/144 function calling; 1/9 a 2/8 issues | no disponible | GGUF |
| GSQ (comparado por el autor) | 27,32 B | 32.768 | 3/4 proyectos, 18/20 tests; 1/8 a 2/8 issues | no disponible | GGUF |
| Unsloth Qwen3.8-27B-GGUF (fuente) | 27,32 B | no disponible | no disponible | no disponible en la ficha | GGUF |
| z-lab DFlash2 draft | no disponible | no disponible | modelo draft de 1,06 GiB | no disponible | GGUF Q4_K_M |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base, por lo que las diferencias son de asignación de precisión y de coste de inferencia, no de conocimiento. No se dispone de comparación con modelos de otras familias de tamaño similar.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino. No hay evidencia de calidad en castellano; para aplicaciones en español habría que evaluar el modelo base por separado.
- Riesgo de alucinación: no se publican tasas de alucinación; al ser una cuantización agresiva de 27 B en 10,96 GiB, cabe esperar degradación respecto al base en tareas sensibles a precisión numérica o factual.
- Resultados frágiles: la ventaja de Joint6 proviene en gran medida de un único proyecto en los paneles de reformulación, y en una repetición con instrucción original otra configuración (basada en salida) obtuvo 8/8 frente a 7/8. El propio autor recomienda no extraer conclusiones generales.
- Reparación de repositorios: los resultados son bajos (1/9 issues) y sin ventaja clara sobre GSQ; no es adecuado como arreglador autónomo.
- Las pruebas de agente se hicieron con acceso a los tests públicos y con el harness Pi del autor, que no se distribuye con el paquete; los números no son directamente extrapolables a otros agentes.
- El rendimiento medido depende de un servidor llama.cpp parcheado (b13691) y de plantillas de chat embebidas; versiones distintas del servidor pueden cambiar los tiempos.
- Tool calling: ligeramente por detrás de Adaptive IQ3 en 144 prompts (108 frente a 112); conviene validar esquemas estrictos antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las cuantizaciones de origen tienen sus propios términos y no se detallan en la ficha; verificar antes de desplegar.
- El autor advierte que el paquete incluye scripts (`serve.py`, `check_results.py`) que deben inspeccionarse antes de ejecutarse, y que los binarios del servidor no se suministran.
- Fichero publicado el 25 y actualizado el 26 de diciembre de 2026, sin descargas ni likes: no existe validación independiente de la comunidad.
- No hay datos de cuantizaciones disponibles por debajo de 10,96 GiB ni medidas de comportamiento con contextos cercanos a 32.768 tokens en tareas de agente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ferroferric/Qwen3.8-27B-Joint6-Edge-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizaciones de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/tree/4af51b3542f775b0a8e4b310bfb3f17e01c306c9
- Draft especulativo DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF/tree/2d9571f8ce46e151f61c6499c99dee6079e1d610
- Evaluación del autor: EVALUATION.md (incluido en el repositorio)
- Procedencia y reconstrucción de pesos: PROVENANCE.md (incluido en el repositorio)
- Instrucciones de compilación del servidor: BUILD.md (incluido en el repositorio)
- Release oficial de llama.cpp b13691: https://github.com/ggml-org/llama.cpp/releases/tag/b13691
- Ejecución externa que inspiró los umbrales: https://github.com/Danmoreng/qwen3-8-27b-iq3-xxs-vs-bonsai/blob/c0a647e36449300b605b1eeae83acdf3f74c16f6/RESULTS.md
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
