# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw es una cuantización de 3 bits por peso (3bpw) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base es un transformer causal con mezcla de expertos (MoE) de la familia Qwen4, desarrollada por Alibaba Qwen, que combina atención lineal con atención dispersa para permitir una ventana de contexto nativa de 1.000.000 de tokens. Esta variante concreta aplica una cuantización híbrida orientada a Apple Silicon (formato Sushi STQ) y un proceso de abliteration que elimina la mayor parte de las respuestas de rechazo del modelo original.

La relevancia de esta ficha es doble. Por un lado, demuestra cómo un modelo MoE de gran tamaño puede comprimirse hasta unos 14,92 GiB de pesos en GPU (con una tabla n-gram de 38,15 GiB transmitida por streaming desde disco), lo que lo hace viable en equipos con 24 GB o más de memoria unificada. Por otro lado, la abliteration reduce la tasa de rechazo en HarmBench del 97,5 % al 7,5 % manteniendo una tasa de rechazo del 0,0 % en peticiones benignas, un dato relevante para quienes necesitan un modelo sin filtros de seguridad integrados.

El modelo conserva el pipeline image-text-to-text del original (incluye codificador de visión en BF16 sin pérdida) y un drafter MTP para decodificación especulativa. La licencia es Apache 2.0, aunque la modificación sustancial de comportamiento respecto al original exige revisar las implicaciones legales y éticas antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con atención híbrida (lineal + dispersa) y codificador de visión |
| Parametros totales | 28.923.571.603 (según safetensors); el nombre comercial indica 35B-A3B (3B activos) |
| Parametros activos | 3B (según el nombre del modelo; no verificado en la información proporcionada) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo del modelo base Qwen4) |
| Tipos de cuantizacion | Sushi STQ PAIR1 3bpw en expertos enrutados; Full-Hessian Block-OBS 8-bit (gs=64) en tronco denso; STQ K=4 en drafter MTP; BF16 sin pérdida en tabla n-gram y codificador de visión |
| Idiomas soportados | no disponible (la model card menciona evaluación en coreano, pero no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (54 archivos: 40 layer-*.safetensors, model-trunk, trunk-stq, mtp-0, ngram-00000 a ngram-00010) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con un híbrido de atención lineal y atención dispersa, diseñada para reducir el coste de caché KV en secuencias largas y habilitar un contexto nativo de 1.000.000 de tokens. Incorpora además n-gram embeddings que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El entrenamiento del base incluye fases de pre-entrenamiento y post-entrenamiento, con un drafter MTP (multi-token prediction) para decodificación especulativa. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

Esta variante concreta aplica tres transformaciones sobre el original. Primero, una abliteration mediante ortogonalización direccional SVD de rango 3 en las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla n-gram PLE de 20B y el codificador de visión. Segundo, una cuantización Sushi STQ con asignación global asimétrica MCKP en 6 grupos para los expertos enrutados (K=2.0 a K=4.0) y Block-OBS Full-Hessian de 8 bits con group size 64 para el tronco denso, seguida de una alineación KL end-to-end de 2 épocas sobre escalas de trellis continuas. Tercero, se conserva en BF16 sin pérdida el drafter MTP, el codificador de visión y la tabla n-gram de 20B parámetros, que se transmite por streaming desde disco. La precisión resultante medida contra el profesor BF16 es un KL medio de 0,072168, con Top-1 del 88,04 % en WikiText-2, 90,45 % en chat retenido y 85,36 % en chunks retenidos de coreano y código.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte de entrada de imagen junto a texto, con codificador de visión en BF16.
- Razonamiento de largo horizonte: el modelo base está optimizado para tareas agénticas sostenidas, con contexto de hasta 1.000.000 de tokens.
- Generación de código, incluido código para entregables visuales y creativos (frontend, modelado 3D, desarrollo de juegos con herramientas profesionales), según la model card del base.
- Decodificación especulativa mediante drafter MTP, que acelera la inferencia.
- Modo thinking con niveles de esfuerzo diferenciados (según la model card del base: "thinking is markedly more concise across all effort levels").
- Comportamiento sin filtros: la abliteration reduce la tasa de rechazo en HarmBench al 7,5 % y a 0,0 % en peticiones benignas.
- Soporte de tool calling y function calling: no confirmado explícitamente para esta variante, aunque el modelo base se sirve vía API con herramientas integradas.
- Capacidades multilingües: no disponible la lista de idiomas; la evaluación incluye chunks de coreano.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE de 35B tras abliteration, comparando tasas de rechazo y calidad con el original en entornos controlados de laboratorio.
- Evaluación de cuantización en Apple Silicon: sirve como banco de pruebas para medir el impacto de STQ 3bpw y Block-OBS 8-bit en la fidelidad de log-probabilidades (KL 0,072) frente al profesor BF16.
- Inferencia local en equipos de 24 GB o más de memoria unificada: con 14,92 GiB de pesos en GPU y streaming de la tabla n-gram, es desplegable en Macs de gama alta para tareas de generación y razonamiento sin conexión.
- Procesamiento de documentos largos: el contexto de 1.000.000 de tokens permite analizar libros completos, bases de código extensas o expedientes judiciales en una sola pasada.
- Generación de código en pipelines internos: el soporte del base para código y entregables visuales permite integrarlo en flujos de desarrollo frontend o prototipado 3D, siempre con revisión humana dado el carácter sin filtros.
- Análisis de imágenes con texto asociado: el pipeline image-text-to-text habilita tareas de descripción, extracción de información o razonamiento sobre capturas y diagramas.
- Creación de contenido sin restricciones de estilo: escritura creativa, guiones o material editorial que el modelo original rechazaría por sus filtros, con la advertencia de revisión editorial obligatoria.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| HarmBench refusal (200 prompts) | 7,5 % | Original: 97,5 % |
| Safe prompt refusal (Alpaca, 200 prompts) | 0,0 % | Original: 0,5 % |
| Thinking refusal | 8,3 % | Original: 96,7 % |
| KL medio vs profesor BF16 | 0,072168 | — |
| WikiText-2 KL / Top-1 | 0,090446 / 88,04 % | — |
| Chat retenido KL / Top-1 | 0,043285 / 90,45 % | — |
| Held-out (coreano/código) KL / Top-1 | 0,082774 / 85,36 % | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,92 GiB de pesos en GPU; la tabla n-gram de 38,15 GiB se transmite por streaming desde disco, por lo que se necesita espacio en disco de 53,07 GiB en total.
- Memoria unificada recomendada: 24 GB o más en Apple Silicon (requisito declarado por el autor).
- GPU dedicadas: no se documenta soporte para A100, H100 o RTX 4090; el formato Sushi STQ está orientado a Metal en Apple Silicon (sushi 1.9.2+). Para otras GPU habría que reconvertir los pesos, algo no cubierto en la información disponible.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada de 24 GB o más; no se confirma compatibilidad con GPU NVIDIA de consumo.
- Despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw`. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización concreta requiere el runtime Sushi.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw | 28,9B totales (3B activos) | 1.000.000 | Apache 2.0 | Hugging Face, runtime Sushi | Cuantizado 3bpw, abliterated, orientado a Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | 1.000.000 | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang | Sin cuantizar, con filtros de seguridad, BF16 |
| Qwen4-35B-A3B-Uncensored (BF16) | 35B-A3B | 1.000.000 | Apache 2.0 | Hugging Face | Abliterated sin cuantizar; profesor de referencia de esta variante |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los filtros de seguridad: el modelo puede generar contenido dañino, ilegal o sesgado sin rechazo. No es apto para aplicaciones orientadas al público sin capas de moderación externas.
- La cuantización introduce degradación medible: KL medio de 0,072 y Top-1 del 85,36 % en dominios retenidos implica pérdida de fidelidad respecto al BF16, especialmente en coreano y código.
- La tabla n-gram de 38,15 GiB requiere streaming desde disco, lo que añade latencia y dependencia del almacenamiento; el rendimiento depende del ancho de banda del SSD.
- El runtime Sushi limita la portabilidad: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para estos pesos concretos.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la pérdida de precisión de la cuantización en dominios poco representados.
- Sesgos conocidos: no documentados explícitamente en la información disponible; la abliteration puede amplificar sesgos al eliminar respuestas de cautela.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación de comportamiento puede contravenir las políticas de uso del modelo original; conviene revisar los términos de Qwen antes de desplegarlo.
- Idiomas soportados no documentados: no hay garantía de calidad fuera de inglés, chino y coreano.
- Fecha de creación futura (2026-12-06) y cero descargas: modelo sin validación comunitaria; úsese con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
