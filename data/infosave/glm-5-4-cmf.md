# infosave/GLM-5.4-cmf

## Resumen
GLM-5.4-cmf es una distribución cuantizada del modelo multimodal GLM-5.4 de zai-org, publicada por el usuario infosave y empaquetada en el formato CMF (Cortiq Model Format), un contenedor binario propio pensado para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python. El modelo original es un transformer de mezcla de expertos (MoE) con 754 mil millones de parámetros, 78 capas (28 de ellas ejecutadas dos veces), 256 expertos enrutados más uno compartido y 8 expertos activos por token. El repositorio incluye además un módulo de visión (la pipeline declarada es image-text-to-text) y una capa draft para decodificación especulativa.

Su relevancia práctica reside en que permite ejecutar un modelo de 754 B de parámetros y entrada multimodal en hardware de una sola tarjeta profesional de 96 GB (RTX PRO 6000 Blackwell) combinándola con memoria de sistema: los expertos que no caben en la GPU se calculan en el procesador. El autor reporta 28,8 tok/s en decodificación con CUDA (41,5 tok/s en un modo optimizado para código) y 18 de 20 tareas de programación superadas, lo que lo convierte en una opción viable para trabajo local de programación con un modelo propietario de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capa draft para decodificación especulativa |
| Parametros totales | 754 B |
| Parametros activos | 8 expertos enrutados por token sobre 256 enrutados + 1 compartido (cifra exacta de activos no disponible) |
| Longitud de contexto | No disponible en los ficheros de modelo; el benchmark se midió con ventana de 32.768 tokens |
| Tipos de cuantizacion | q2tp, q2tp-v2 y q4tp (esquemas propios compatibles con GPTQ); variantes code y completas |
| Idiomas soportados | ingles, chino, ruso (según metadatos de la model card; el campo de idiomas de la ficha de Hugging Face aparece como no disponible) |
| Licencia | other — glm-5.4-license |
| Formato de pesos | CMF (Cortiq Model Format), con fichero de perfil `.profile` y checksum `.sha256` |
| Tamaño del repositorio | 1.173,5 GB en total |
| Backends | CUDA (NVIDIA) y Vulkan (NVIDIA, AMD, Intel) |
| Motor de ejecución | cortiq 0.9.71 o superior (Rust, sin Python) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de 754 B de parámetros configurado con 78 capas, de las cuales 28 se aplican dos veces, 256 expertos enrutados más uno compartido y 8 expertos activados por token. A esa estructura se añade un módulo de visión que habilita entradas imagen-texto y una capa draft propia, lo que sugiere decodificación especulativa integrada para acelerar la generación. La model card no describe la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El trabajo de cuantización de infosave es específico para MoE: cada fichero CMF almacena los expertos con precisión q2tp (2 bits, variante v2) o q4tp (4 bits), y las variantes `code` retienen 192 de los 256 expertos por capa, seleccionados según el peso del router con una mezcla de prompts de programación. Según el autor, esos ficheros conservan «el 91 % del enrutamiento» en código, el 86 % en trazas de agentes y el 84 % en chat; el coste de exactitud fuera de tareas de programación es explícito. La ejecución se apoya en un mecanismo de offload por capas: cortiq decide qué expertos alojar en la VRAM (6.485 de 14.592 en la estación medida) y cuáles en RAM, y recurre a la lectura desde disco de los que no caben en ninguno de los dos. También existe un modo «coding» que restringe la llamada a expertos fuera de perfil salvo petición clara, a cambio de mayor velocidad.

## Capacidades
- Generación de texto multimodal: procesa imágenes junto con texto como entrada (`image-text-to-text`).
- Programación: el autor valida 18 de 20 tareas de código contra tests ocultos.
- Razonamiento y matemáticas: no se documentan benchmarks específicos, pero la arquitectura MoE de 754 B y el perfil router indicado para trazas de agentes sugieren soporte general de razonamiento.
- Capacidades multilingües en inglés, chino y ruso.
- Decodificación especulativa mediante capa draft integrada en todos los ficheros.
- Ejecución local íntegra en GPU con offload a RAM y/u disco; soporte CUDA y Vulkan.
- Ventana de contexto medida en pruebas de hasta 32.768 tokens (lectura de prompt a 636-875 tok/s).
- No hay mención en la información disponible a tool calling, function calling, uso de agentes, audio o un «thinking mode» explícito.

## Casos de uso
- Asistente local de programación en estación de trabajo: los ficheros `code` con q2tp caben en 207,3 GB y se ejecutan a 28,8-41,5 tok/s sobre una RTX PRO 6000 de 96 GB más 176 GB de RAM, un rendimiento suficiente para autocompletar, generar pruebas y refactorizar sin salidez de la máquina.
- Generación de código en pipelines internos: mediante `cortiq serve` se expone un servidor HTTP que puede integrarse en procesos de revisión de código o generación de tests dentro de entornos aislados.
- Evaluación de mayor precisión con q4tp: las variantes de 299,1 y 394,7 GB preservan más señales del modelo original para tareas que requieran fidelidad superior, siempre que se disponga de 215-310 GB de RAM junto a la GPU.
- Procesamiento de imágenes y documentos: la pipeline image-text-to-text permite describir capturas, leer gráficos o analizar esquemas técnicos una vez cargado el módulo de visión (40-50 s adicionales tras el arranque).
- Experimentación con cuantización de MoE: investigar comportamiento de esquemas q2tp frente a q4tp en distintos dominios es directamente reproducible, ya que los perfiles de enrutamiento se distribuyen junto al fichero.
- Despliegue sobre GPU no NVIDIA: la variante Vulkan (17,6 tok/s en la misma estación) abre el modelo a tarjetas AMD e Intel con drivers estándar.
- Escenarios de contexto largo: la lectura de prompts de 17.926 tokens a 636 tok/s permite resumir documentos extensos en una tarjeta profesional.

## Benchmarks y rendimiento
Los datos disponibles son las mediciones del autor en una estación con una NVIDIA RTX PRO 6000 Blackwell (96 GB), 176 GB de RAM, 48 hilos y ventana de 32.768 tokens, con el fichero `glm54-code-q2tp`.

| Prueba | CUDA (todos los expertos) | CUDA (modo coding) | Vulkan |
|---|---:|---:|---:|
| Decodificación en preguntas de código nuevas (tok/s) | 28,8 | 41,5 | — |
| Decodificación en otras preguntas nuevas (tok/s) | 23,7 | 32,9 | 17,6 |
| Primera palabra (s) | 0,50 | 0,35 | — |
| Lectura de prompt 1.324 / 5.177 / 17.926 tokens (tok/s) | 432 / 846 / 636 | 485 / 875 / 642 | — |
| 2 / 4 peticiones concurrentes (tok/s en conjunto) | 33,0 / 36,5 | 52,8 / 61,0 | — |

| Prueba de código | Resultado |
|---|---|
| Tareas superadas (20, con tests ocultos) | 18 de 20 |
| Tiempo de arranque (lectura completa del fichero) | ~10 min a 0,37 GB/s de disco |
| Módulo de visión tras arranque | 40-50 s adicionales |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco se han publicado mediciones para las variantes q4tp ni para los ficheros completos.

## Requisitos de hardware
- VRAM mínima medida: 96 GB en una RTX PRO 6000 Blackwell; el autor indica que los expertos que no caben en GPU pueden ubicarse en RAM o leerse de disco, de modo que la arquitectura escala con memoria de sistema más que con VRAM aislada.
- RAM recomendada por fichero: 176 GB para el fichero `glm54-code-q2tp` (142 GB de expertos en memoria en la estación medida); aproximadamente 190 GB para `glm54-q2tp`, 215 GB para `glm54-code-q4tp` y 310 GB para `glm54-q4tp`.
- Almacenamiento: entre 207,3 GB y 394,7 GB de NVMe según la variante, reservando al menos otros 40-50 GB libres si se piensa usar visión; el primer arranque lee todo el fichero, así que la velocidad de disco fija el tiempo de inicio (~10 min a 0,37 GB/s).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la única estación con mediciones; cualquier tarjeta NVIDIA con suficientes GB de VRAM y 176 GB de RAM podría funcionar en teoría, y tarjetas AMD o Intel mediante Vulkan.
- No cabe en GPU de consumo doméstico (p. ej., RTX 4090 de 24 GB) salvo con el offload masivo a RAM y disco previsto por cortiq, en cuyo caso la latencia sería mucho mayor que las cifras publicadas.
- Opciones de despliegue: únicamente cortiq 0.9.71 o superior, con `cargo install --locked cortiq-cli --features cuda` para CUDA o instalación estándar para Vulkan. No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema para CUDA: `libnvrtc` y `libcublas` 12.x o 13.x en la ruta de librerías; el build no necesita CUDA toolkit.
- Throughput y latencia: 28,8-41,5 tok/s en decodificación con CUDA y hasta 61 tok/s en modo coding con 4 peticiones concurrentes; el modo coding varía hasta un 13 % entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato / motor |
|---|---|---|---|---|---|
| GLM-5.4-cmf (esta ficha) | 754 B totales, MoE 8 de 256+1 | ≥32.768 tokens medidos | Sí (image-text-to-text) | glm-5.4-license | CMF + cortiq |
| GLM-5.4 (base, zai-org) | 754 B totales, misma arquitectura | No disponible | Sí | glm-5.4-license | Pesos originales |
| Alternativas MoE de 700 B+ | No disponibles en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva; la ficha no dispone de datos sobre otros modelos del mismo orden de magnitud.

## Limitaciones y advertencias
- Alucinación: no hay evaluación de fiabilidad ni de sesgos; los resultados reportados (18/20 tareas de código) proceden de un único conjunto de pruebas del autor.
- Recorte de expertos: los ficheros `code` eliminan 64 de los 256 expertos por capa y conservan cerca del 84 % del enrutamiento en chat y el 86 % en trazas de agentes; fuera de programación pierden exactitud de forma explícita, además de que el modo coding está pensado solo para generar código.
- Requisitos muy altos: 96-310 GB de RAM más 96 GB de VRAM y ficheros de 207-395 GB; inadecuado para entornos de desarrollo convencionales.
- Arranque costoso: cada inicio relee todo el fichero y, en discos lentos, el tiempo de arranque (~10 min a 0,37 GB/s) puede ser prohibitivo; además, el primer turno con imagen añade 40-50 s.
- Compatibilidad de motor: solo funciona con cortiq, versión mínima 0.9.71; no se ha verificado la interoperabilidad con otras herramientas estándar como vLLM o transformadores de Hugging Face.
- Licencia restrictiva: `glm-5.4-license` con etiqueta `other`; es obligatorio revisar los términos del fichero LICENSE del repositorio antes de cualquier uso comercial.
- Idiomas verificados únicamente en inglés, chino y ruso; no hay evidencia de rendimiento específico en castellano.
- Variabilidad: el autor documenta hasta un 13 % de variación entre ejecuciones en el modo coding, por lo que las cifras de tok/s deben tratarse como aproximadas.
- Datos ausentes: no se publican benchmarks estándar ni mediciones de las variantes q4tp y completas; las prestaciones reales en esos ficheros son desconocidas.

## Enlaces
- Repositorio del modelo cuantizado: https://huggingface.co/infosave/GLM-5.4-cmf
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Motor cortiq (GitHub): https://github.com/infosave2007/cmf
- Paquete cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Fichero de licencia en el repositorio: https://huggingface.co/infosave/GLM-5.4-cmf/blob/main/LICENSE
