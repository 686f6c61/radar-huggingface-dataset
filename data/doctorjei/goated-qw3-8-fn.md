# doctorjei/Goated-Qw3.8-FN

## Resumen

Goated-Qw3.8-FN es una cuantización híbrida de Qwen3.8-Flash-Next publicada por el usuario doctorjei, orientada a su runtime propio `goated-halo`. No es un modelo nuevo: es un conjunto de pesos cuantizados en formato GGUF propietario que combina tres esquemas distintos según el tipo de tensor. Los expertos enrutados del bloque MoE se guardan en formato Goat de 4 bits (Goat4s6 y Goat3s6), la atención y los expertos compartidos en EXL3 de 5 bits, y el resto del tronco en Q8_0, Q6_K o BF16 según el tensor. El resultado son 51.200.245.760 parámetros totales con una media de 4,38 bits por peso.

Su valor diferencial es el ahorro de huella: los ficheros principales ocupan 64,1 GiB (68,8 GB) frente a los 103,7 GiB de Unsloth UD-Q4_K_XL y los 329,7 GiB en BF16, con una discreta mejora de calidad medida por divergencia KL (37,13 frente a 56,78 de la versión 0.2) y el mismo número de tareas de programación resueltas que la cuantización de referencia (123 de 130 en Exercism). Está pensado para ejecución local en hardware AMD Strix Halo (Radeon 8060S, gfx1151) con streaming de expertos desde disco.

La relevancia ahora es doble: demuestra que un MoE de 51B puede caber y ser rápido en una APU con memoria unificada, y expone una limitación importante de ecosistema, ya que los ficheros no cargan en llama.cpp ni en GGUF estándar y dependen del runtime `goated-halo`, con cambios de formato incompatibles entre versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con atención lineal, mixers y tabla n-gram), derivado de Qwen/Qwen3.8-Flash-Next |
| Parametros totales | 51.200.245.760 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (límite configurado en las pruebas del autor) |
| Tipos de cuantizacion | 4,38 bpw en media: Goat4s6 (4 bits, expertos enrutados, 1 escala por grupo de 64), Goat3s6 (3 bits en gate y up de las 4 primeras capas), EXL3-5b (trellis de 5 bits en atención QKV y gate, salida de atención, expertos compartidos y claves n-gram), Q8_0, Q6_K, BF16/F32 en tensores pequeños; tabla n-gram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (el borrador DFlash2 incluido es Apache 2.0) |
| Formato de pesos | GGUF con etiquetas propietarias (Goat, EXL3); no compatible con GGUF estándar |

Además de los ficheros principales, el repositorio incluye tres ficheros auxiliares: una tabla n-gram en IQ4_NL (28,8 GB, leída de disco bajo demanda), un proyector de imagen `mmproj-BF16.gguf` (0,91 GB) y un drafter DFlash2 Q4_K_M (0,36 GB) de incoai, más una cabeza MTP opcional en `MTP/mtp-Goated-Qw3.8-FN-4.38bpw.gguf` (1,55 GB). El tamaño total del repositorio en el Hub es de 276,2 GB, porque conserva versiones anteriores.

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un MoE con atención convencional y atención lineal, además de "mixers" con proyecciones up/down y una tabla n-gram auxiliar que actúa como memoria de n-gramas. No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF, DPO o post-entrenamiento: toda esa información es no disponible. Tampoco el autor especifica el número de parámetros activos por token, aunque la existencia de expertos enrutados y de expertos compartidos, todos cuantizados de forma diferenciada, confirma la estructura MoE.

La aportación técnica está en la cuantización adaptada al streaming. Los expertos enrutados se almacenan cada uno como una losa contigua para poder transmitirlos desde disco a demanda; se cuantizan en Goat4s6 con una escala por grupo de 64 valores y con las capas 1 a 4 en Goat3s6 en las proyecciones gate y up. La atención QKV y su gate, la salida de atención, los expertos compartidos y las claves n-gram usan EXL3 de 5 bits en códigos trellis; la atención lineal, la QKV, el indexador, las proyecciones up de los mixers, el embedding y los valores n-gram van en Q8_0, y la cabeza de salida y las proyecciones down de los mixers en Q6_K. Las capas principales promedian 4,38 bits por peso (4,27 en los expertos enrutados y 7,08 en el resto). La decodificación acelerada se hace con un drafter DFlash2 o, opcionalmente, con la cabeza MTP de la capa final.

## Capacidades

- Generación de texto y razonamiento con modo de thinking activable, hasta 32.768 tokens de pensamiento en las pruebas del autor (etiquetas think).
- Programación en C, C++, Rust y Python: evaluado sobre 130 tareas de Exercism con sus propios tests, 123 resueltas de media.
- Entrada de imágenes: el pipeline del Hub es image-text-to-text y se incluye el proyector `mmproj-BF16.gguf`.
- Tabla n-gram auxiliar para recuperación de n-gramas desde disco, orientada a continuaciones con vocabulario muy repetitivo.
- Contexto largo de hasta 128K tokens con caché de contexto entre turnos.
- Memoria de conversación multi-turno con system prompt reutilizado y caché de prefijo.
- Decodificación especulativa mediante DFlash2 (predeterminada) o MTP (última versión con cabeza MTP).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso: no disponible.

## Casos de uso

- Asistente de programación local: con 123 de 130 tareas de Exercism resueltas y streaming de expertos, puede ofrecer autocompletado y resolución de ejercicios de C, C++, Rust y Python sin salir de la máquina, aprovechando la ventana de 128K para pegar repositorios completos.
- Asistente de código con contexto de proyecto de 50K tokens: el autor mide un coste de 8,99 s por turno con 50K de contexto cacheado y 512 tokens de respuesta en Strix Halo, suficiente para sesiones interactivas sobre un sistema prompt grande.
- Uso en estación de trabajo o portátil con Strix Halo: es el escenario para el que se diseñó, con pico de memoria de 82,2 GiB por defecto y 75,3 GiB en modo `--low-memory --cache-ram-bytes off`, es decir, una única máquina con memoria unificada sin GPUs dedicadas.
- Generación de código en lote sobre conjuntos de tareas verificables: el banco de pruebas de Exercism indica que puede usarse como generador sobre entradas con tests automáticos, donde la puntuación de 123/130 es un indicador razonable de utilidad como primer borrador.
- Análisis de imágenes con texto en local: con el proyector BF16 incluido y el pipeline image-text-to-text, puede atender descripciones, extracción de texto de capturas o preguntas sobre diagramas, aunque no hay datos de calidad publicados para esta modalidad.
- Recuperación sobre corpus muy repetitivos: la tabla n-gram auxiliar (28,8 GB, IQ4_NL, leída de disco) permite servir n-gramas de memoria para tareas de continuación con vocabulario repetido sin cargarla entera en VRAM.
- Evaluación de cuantizaciones en investigación: es un artefacto útil para comparar excitación de expertos, divergencia KL frente a BF16 y costes de streaming de expertos en una arquitectura MoE.

## Benchmarks y rendimiento

Tareas de Exercism resueltas (130 tareas, 4 semillas por tarea, thinking activado, hasta 32.768 tokens de pensamiento, media sobre semillas):

| Pesos | Total | C (43) | C++ (23) | Rust (30) | Python (34) |
|---|---:|---:|---:|---:|---:|
| Esta release (4,38 bpw) | 123,0 | 42,50 | 22,75 | 25,25 | 32,50 |
| Unsloth UD-Q4_K_XL | 123,0 | 42,75 | 23,00 | 24,00 | 33,25 |
| BF16 | no medido | — | — | — | — |

Divergencia KL frente a BF16 (×1000, menor es mejor; ventanas de 8K tokens, 62,5 % código y 37,5 % prosa, unas 131.000 posiciones):

| Release | Tamaño (ficheros principales) | Prosa | Código | Ponderada |
|---|---:|---:|---:|---:|
| 0.2 | 62,6 GiB | 58,64 | 55,66 | 56,78 |
| 0.3 (esta release) | 64,1 GiB | 36,38 | 37,57 | 37,13 |

Tiempo y memoria (Strix Halo, Radeon 8060S gfx1151, runtime `goated-0.3.20261230`, drafting DFlash2, temperatura 0, thinking desactivado, límite de contexto 128K; media de dos pruebas con preguntas distintas; 16 turnos, contexto de 50K leído en el primer turno y cacheado después, pregunta de unos 70 tokens, respuesta de 512):

| Métrica | Esta release | Unsloth UD-Q4_K_XL |
|---|---:|---:|
| Tamaño de fichero | 90,9 GiB | 103,7 GiB |
| Memoria (por defecto) | 82,2 GiB | 89,8 GiB |
| Memoria (modo mínimo) | 75,3 GiB | 87,2 GiB |
| Tiempo por turno | 8,99 s | 9,37 s |

No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la información disponible.

## Requisitos de hardware

- Memoria: pico medido de 82,2 GiB en configuración predeterminada y 75,3 GiB con `--low-memory --cache-ram-bytes off`, sobre memoria unificada de Strix Halo (Radeon 8060S, gfx1151). El fichero completo con la tabla n-gram supone 90,9 GiB.
- Hardware de referencia: AMD Strix Halo con 96 GB o más de memoria unificada. No se ofrecen mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo con 16 o 24 GB de VRAM por el tamaño de los pesos y del estado; el modo de memoria mínima son 75,3 GiB. La única vía realista es memoria unificada grande o streaming agresivo desde disco.
- Streaming de expertos: los expertos enrutados están almacenados como losas independientes para leerlos de disco a demanda, lo que hace viable un SSD rápido aunque la memoria no llegue al total.
- Despliegue: el runtime exigido es `doctorjei/goated-halo`, etiqueta `goated-0.3.20261228` o posterior. llama.cpp y el GGUF estándar no pueden cargar estos ficheros; el autor anuncia envíos de pull requests a upstream para que pueda soportarlos en el futuro.
- Latencia y rendimiento: 8,99 s por turno (4,0 % menos que UD-Q4_K_XL) con 50K de contexto cacheado, 70 tokens de pregunta y 512 de respuesta, con drafting DFlash2 y sin thinking.
- Ficheros auxiliares: la tabla n-gram (28,8 GB) se lee de disco según demanda y no se precarga completa; el proyector de imagen (0,91 GB) hace falta solo para entradas visuales.

## Comparativa con modelos similares

| Aspecto | Goated-Qw3.8-FN 4,38 bpw | Unsloth UD-Q4_K_XL del mismo base | Qwen3.8-Flash-Next BF16 |
|---|---|---|---|
| Parámetros | 51.200.245.760 | mismos (mismo base) | mismos (mismo base) |
| Fichero | 90,9 GiB (64,1 GiB principales) | 103,7 GiB | 329,7 GiB |
| Memoria medida | 82,2 GiB (75,3 mínimo) | 89,8 GiB (87,2 mínimo) | no medido |
| Tiempo por turno | 8,99 s | 9,37 s | no medido |
| Exercism (130 tareas) | 123,0 | 123,0 | no medido |
| KL (ponderada) | 37,13 | no disponible | referencia |
| Runtime | Goated Halo ≥ 0.3.20261228 | llama.cpp y compatibles GGUF | vLLM, SGLang |
| Licencia | qwen-community-1.0 | la del modelo base | qwen-community-1.0 |

Frente al BF16 original, la cuantización reduce el tamaño un 72 % y el pico de memoria medido a menos de la mitad, con una divergencia KL ponderada de 0,037 frente a la referencia. Frente a UD-Q4_K_XL, gana en tamaño, memoria y velocidad medida, empata en tareas resueltas y cede un poco en Python (32,50 frente a 33,25) a cambio de más Rust (25,25 frente a 24,00); el autor indique que la diferencia de totales es estadísticamente indistinguible (p = 1,0). No hay comparación disponible con otros modelos de la misma categoría fuera de esta familia.

## Limitaciones y advertencias

- Dependencia de runtime propio: los ficheros no son GGUF estándar y solo cargan con `goated-halo`; cualquier pipeline que use llama.cpp, Ollama, vLLM o TGI fallará sin conversión previa.
- Rotura de compatibilidad entre versiones: los ficheros de la 0.2 (expertos I4R7S, tronco HT4) necesitan `goated-0.2.20261220` y los de la 0.1 necesitan `goated-0.1.20261211`. La 0.3 renombra ficheros, por lo que hay que borrar los antiguos antes de descargar. Los cambios de nombres también afectan a la tabla n-gram.
- Requisitos de memoria muy altos: 75,3 GiB en el mejor caso, lo que excluye cualquier despliegue en GPU de consumo estándar.
- Licencia qwen-community-1.0 con campo `license: other`: hay que revisar el fichero LICENSE del repositorio antes de uso comercial. El drafter DFlash2 se distribuye bajo Apache 2.0 y conserva las obligaciones de atribución de su licensing.
- Idioma e idiomas soportados no declarados en el Hub: no hay garantía publicada de calidad multilingüe; la evaluación existe solo en inglés y en tareas de programación.
- Riesgo de alucinación no medido: no se publican tasas de veracidad ni evaluciones de preguntas factuales; las métricas se limitan a KL, tareas de Exercism y velocidad.
- Sesgo y seguridad: no hay informes de evaluación de sesgos ni de seguridad.
- La tabla n-gram consume 28,8 GB de disco y se lee por bloques; en modo `--low-memory --cache-ram-bytes off` cada conversación nueva releye el contexto completo, lo que degrada la latencia si hay muchas conversaciones simultáneas.
- La cabeza MTP solo existe en esta release: las versiones posteriores no la incluirán, según el autor.
- Los resultados de benchmarks son del propio autor, con una sola configuración de hardware (Strix Halo) y dos preguntas por condición; no hay replicación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/doctorjei/Goated-Qw3.8-FN
- Runtime Goated Halo: https://github.com/doctorjei/goated-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2 original: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2-GGUF
- Ficheros de licencia incluidos en el repo: LICENSE y LICENSE-Apache-2.0 (dentro del repositorio de Hugging Face)
- Checksums: SHA256SUMS (dentro del repositorio de Hugging Face)
- No constan otros enlaces, papers ni demos en la información disponible.
