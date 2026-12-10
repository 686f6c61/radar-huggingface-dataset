# FINAL-Bench/POCKET-KR-GGUF

## Resumen

POCKET-KR-GGUF es una compilación cuantizada en formato GGUF del modelo Darwin-36B-Opus, publicada por FINAL-Bench y orientada específicamente al coreano y a la ejecución en dispositivos móviles Android con 8 GB de RAM o más, sin necesidad de GPU. El modelo parte de una arquitectura Mixture-of-Experts (MoE) de tipo Qwen3.5 (etiquetada como qwen3_5_moe en la model card) y aplica una selección de expertos centrada en el idioma coreano, reduciendo el peso efectivo hasta un archivo IQ2_M de 5,1 GB. Según los datos reales de safetensors del repositorio base, el modelo cuenta con 22.573.150.848 parámetros totales.

La propuesta del proyecto es llevar un modelo de gran tamaño a hardware de gama media mediante cuantización agresiva (2 bits) combinada con una poda selectiva de expertos por idioma. La model card reporta una perplejidad en coreano (Wikipedia-Korean perplexity) de 7,95 para esta compilación IQ2_M, frente a 5,79 del build completo Q4_K_M, lo que da una medida concreta de la degradación introducida por la compresión.

El modelo es relevante porque demuestra un patrón de despliegue en el que el mismo esqueleto MoE se reempaqueta por dispositivo y por idioma (variantes POCKET-35B, POCKET-KR, POCKET-EN, POCKET-KR-MLX para iPhone), manteniendo compatibilidad con llama.cpp estándar. La licencia Apache 2.0 facilita su adopción comercial, aunque la información pública sobre el entrenamiento original es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen3.5 (etiqueta qwen3_5_moe) |
| Parametros totales | 22.573.150.848 (dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M (5,1 GB, build publicado); el ecosistema POCKET incluye Q4_K_M, Q2_K, IQ1_M |
| Idiomas soportados | Coreano (especializado); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como FINAL-Bench/Darwin-36B-Opus y lo etiqueta con qwen3_5_moe, lo que sitúa la arquitectura en la familia Qwen3.5 con mezcla de expertos. El build POCKET-KR no es un fine-tuning completo, sino una recompilación que, según la descripción, selecciona únicamente los expertos relevantes para coreano a partir del modelo de 35B, y posteriormente cuantiza el resultado en formato IQ2_M con imatrix (la etiqueta imatrix aparece en el repositorio). El tamaño del repositorio es de 24,6 GB, mientras que el archivo IQ2_M anunciado ocupa 5,1 GB.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detalla la innovación concreta de la selección de expertos más allá de la mención a "vidraft" y "coldweight" en las etiquetas y badges del ecosistema, que no vienen acompañadas de documentación técnica en la información disponible. Cualquier afirmación sobre el proceso de entrenamiento más allá de esto sería especulativa.

## Capacidades

- Generación de texto conversacional en coreano, con calidad medida mediante perplejidad sobre Wikipedia en coreano (7,95 en este build).
- Ejecución en CPU sin GPU, gracias a la cuantización IQ2_M y al runtime llama.cpp estándar.
- Compatibilidad con llama.cpp, lo que habilita su uso en apps móviles como PocketPal en Android.
- Etiquetas de conversación multi-turno (conversational) en el pipeline de text-generation.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en coreano en Android: el build IQ2_M de 5,1 GB cabe en un teléfono con 8 GB de RAM y se ejecuta en CPU mediante llama.cpp, lo que permite un chatbot local sin conexión y sin GPU.
- Traducción y redacción coreana en el dispositivo: al estar especializado en coreano, resulta adecuado para tareas de escritura, resumen y reescritura de textos en ese idioma dentro de aplicaciones móviles.
- Procesamiento de texto privado en local: al no requerir servicios en la nube, encaja en escenarios donde los datos no pueden salir del dispositivo (notas personales, mensajes, documentos sensibles).
- Prototipado de aplicaciones edge: desarrolladores que quieran validar una app de IA on-device en Android pueden usar este GGUF con llama.cpp o PocketPal antes de invertir en builds mayores.
- Atención al cliente en coreano con despliegue ligero: para entornos con presupuesto de hardware limitado, el modelo puede servir como primera línea de respuestas conversacionales, aunque con la degradación de calidad propia de 2 bits.
- Investigación sobre cuantización extrema: el modelo es un caso de estudio útil para medir el impacto de IQ2_M y de la poda de expertos por idioma sobre la perplejidad en coreano (7,95 frente a 5,79 del Q4_K_M).
- Evaluación comparativa de despliegue móvil: sirve para contrastar el rendimiento de GGUF frente a la variante MLX para iPhone (POCKET-KR-MLX) en el mismo escenario de uso.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de calidad disponible es la perplejidad en coreano sobre Wikipedia, que se recoge en la tabla siguiente junto con las variantes del ecosistema POCKET para contexto.

| Build | Cuantizacion | Tamano | Dispositivo | Perplejidad coreano |
|---|---|---|---|---|
| POCKET-35B-GGUF | Q4_K_M | 21 GB | PC / servidor (32 GB RAM) | 5,79 |
| POCKET-35B-GGUF | Q2_K | 13 GB | mini-PC sin GPU | 6,49 |
| POCKET-35B-GGUF | IQ1_M | 8,2 GB | equipo con 16 GB RAM | 9,69 |
| POCKET-KR-GGUF | IQ2_M | 5,1 GB | Android 8 GB+ | 7,95 |
| POCKET-KR-MLX | 2-bit | 5,1 GB | iPhone / iPad / Mac | 7,95 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el build está diseñado para ejecutarse en CPU.
- RAM: 8 GB o más en Android según la model card; el archivo IQ2_M ocupa 5,1 GB, por lo que se recomienda margen adicional para el runtime y el contexto.
- GPU recomendadas: no requiere GPU; no se han publicado recomendaciones de GPU para este build.
- Cabe en GPU de consumo: no aplica para este build concreto; el ecosistema POCKET incluye variantes mayores (Q4_K_M de 21 GB) para PC con 32 GB de RAM.
- Opciones de despliegue: llama.cpp estándar (stock llama.cpp), apps móviles compatibles como PocketPal en Android; para iPhone existe la variante POCKET-KR-MLX.
- Latencia y throughput: no disponible en la información proporcionada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| POCKET-KR-GGUF (este) | 22,57B totales (MoE) | no disponible | Coreano, movil Android, IQ2_M | Apache 2.0 | Hugging Face, llama.cpp |
| POCKET-35B-GGUF | no disponible (base 35B) | no disponible | Calidad maxima en PC, Q4_K_M/Q2_K/IQ1_M | Apache 2.0 | Hugging Face, llama.cpp |
| POCKET-KR-MLX | no disponible | no disponible | Coreano en iPhone/iPad/Mac, 2-bit | Apache 2.0 | Hugging Face, MLX |
| POCKET-EN-GGUF | no disponible | no disponible | Ingles en movil, mezclas iPhone/PC | Apache 2.0 | Hugging Face, llama.cpp |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con modelos de otras familias; la comparación se limita a las variantes del mismo ecosistema POCKET.

## Limitaciones y advertencias

- La cuantización IQ2_M degrada la calidad de forma medible: la perplejidad en coreano sube de 5,79 (Q4_K_M) a 7,95, lo que se traduce en más errores y respuestas menos precisas.
- La poda de expertos orientada a coreano implica que el rendimiento en otros idiomas puede ser notablemente inferior; la model card solo documenta coreano.
- No hay información pública sobre sesgos del modelo base ni sobre el proceso de alineación, por lo que no se puede evaluar el riesgo de respuestas sesgadas o dañinas.
- Riesgo de alucinación: no cuantificado en la información disponible; en un modelo comprimido a 2 bits es esperable un aumento de este riesgo.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con conversaciones o documentos largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base (Darwin-36B-Opus) antes de un despliegue comercial, ya que la información disponible no detalla posibles restricciones heredadas.
- El rendimiento en producción depende del runtime llama.cpp y del hardware móvil concreto; no se han publicado cifras de latencia ni de throughput para este build.
- La model card incluye abundante material promocional sobre otros modelos del ecosistema; los datos de rendimiento deben contrastarse de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-KR-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Variante MLX para iPhone: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- Variante completa para PC: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- Variante en ingles: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Demo en CPU (POCKET-35B): https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Demo en CPU (POCKET-26B): https://huggingface.co/spaces/FINAL-Bench/POCKET-26B-CPU
- Coleccion POCKET Models: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Coleccion Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family-699987b1f652864af0122193
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
- App PocketPal para Android: https://github.com/a-ghorbani/pocketpal
