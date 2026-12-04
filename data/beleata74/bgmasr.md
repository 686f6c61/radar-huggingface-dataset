# beleata74/bgmasr

## Resumen

bgmasr es un modelo de reconocimiento automático del habla (ASR) especializado en búlgaro, desarrollado por el autor beleata74 como clon del repositorio original de Moni Dochev (monydochev/bgmasr). Convierte audio en texto con mayúsculas, puntuación, marcas temporales por palabra y, opcionalmente, separación por hablante y corrección ortográfica mediante un modelo de lenguaje KenLM. Está entrenado sobre la infraestructura BRAIN++ (la "fábrica de IA búlgara") y forma parte de un ecosistema de herramientas empaquetadas como el paquete Python `bgmasr` con interfaz de línea de comandos.

El modelo parte de un encoder de audio basado en google/embeddinggemma-2 (Apache 2.0, aproximadamente 1,5 GB) y añade una cabeza CTC, alcanzando 199.321.199 parámetros totales según los pesos safetensors. Está diseñado para ser rápido: según la model card, tres minutos de audio se transcriben en menos de medio segundo en una GPU, y también funciona solo con CPU. Su relevancia radica en ofrecer un ASR de alta precisión y baja latencia para un idioma con poca cobertura en modelos multilingües, con soporte nativo de subtítulos SRT y diarización básica.

La licencia es MIT, lo que facilita su integración en productos comerciales. El modelo declara un WER del 8,54 % y un CER del 2,95 % en el conjunto de test de FLEURS búlgaro sin modelo de lenguaje, y un WER del 6,88 % con KenLM, superando en precisión a alternativas como Canary 1B v2, Whisper large-v3 y Parakeet TDT 0.6B v3 en ese mismo benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio (base google/embeddinggemma-2) con cabeza CTC |
| Parametros totales | 199.321.199 (aproximadamente 0,35 B segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio por segmentos; por defecto 300 s por lote) |
| Tipos de cuantizacion | No disponible (pesos en bf16 para GPU; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Bulgaro (bg) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CTC sobre un encoder de audio derivado de google/embeddinggemma-2, reutilizado como extractor de características acústicas. La cabeza CTC produce directamente la secuencia de caracteres con puntuación, y la decodificación puede combinarse con un modelo de lenguaje KenLM opcional (2 GB) que corrige la ortografía de las palabras. La model card indica que el modelo no fue ajustado específicamente sobre FLEURS, lo que refuerza la validez del benchmark como medida de generalización.

No se detallan en la información disponible el número de tokens de audio de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (poco habituales en ASR). La innovación destacable es la integración de marcas temporales por palabra, detección de cambio de hablante y salida directa a subtítulos SRT, además del uso opcional de KenLM para mejorar el WER del 8,54 % al 6,88 %. El entrenamiento se realizó sobre la infraestructura BRAIN++ según la model card.

## Capacidades

- Transcripción de voz a texto en búlgaro con mayúsculas y puntuación (`. , ? ! : ; — …`).
- Marcas temporales de inicio y fin por palabra, con confianza por palabra.
- Detección de cambio de hablante (marcador `|` o salida estructurada por turnos con `--speakers`).
- Generación de subtítulos SRT y salida JSON con tiempos de palabra.
- Corrección ortográfica opcional mediante modelo de lenguaje KenLM (palabras modificadas marcadas con `orig`).
- Normalización de números escritos con palabras tal como se pronuncian y transliteración de palabras inglesas a cirílico.
- Manejo de silencio y ruido leve devolviendo texto vacío en la mayoría de casos.
- Procesamiento de audio de cualquier duración, con lotes configurables (`batch_s`) para ajustar el uso de memoria.
- Ejecución en GPU CUDA, Apple MPS o CPU.

## Casos de uso

- Subtitulado automático de vídeo y pódcast: el modelo genera archivos SRT con tiempos por palabra, adecuado para plataformas de contenido en búlgaro que necesitan subtítulos sincronizados sin intervención manual.
- Transcripción de entrevistas y reuniones: con `--speakers` produce un turno por intervención etiquetado por hablante, útil para actas y resúmenes posteriores en entornos corporativos búlgaros.
- Atención al cliente y análisis de llamadas: la baja latencia (3,2 s para 1,86 h en RTX 4090) permite transcribir grabaciones de call center en lote para análisis de calidad y cumplimiento.
- Accesibilidad en aplicaciones: integración en apps de transcripción en vivo o post-proceso para usuarios con discapacidad auditiva, con despliegue en CPU cuando no hay GPU disponible.
- Archivística y digitalización: conversión de archivos de audio históricos o radiofónicos en búlgaro a texto buscable, con KenLM para mejorar la precisión en grabaciones ruidosas.
- Investigación lingüística y corpus: generación de corpus anotados con tiempos y hablantes para estudios fonéticos o de variación dialectal en búlgaro.
- Integración en pipelines de datos: el paquete Python `BgASR` permite invocarlo desde scripts y servicios, con salida JSON estructurada para alimentar bases de datos o motores de búsqueda.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FLEURS búlgaro (bg_bg, test; 658 clips, 1,86 h), con normalización común de referencias e hipótesis y sin ajuste específico sobre FLEURS. Datos del 25.11.2026, ejecutados en una RTX 4090.

| Modelo | Parametros | WER % | CER % | 1,86 h en RTX 4090 (paquetes) | Por clip | VRAM |
|---|---|---|---|---|---|---|
| bgmasr + KenLM | 0,35 B + 2 GB | 6,88 | 2,49 | 3,2 s + 1,9 s en CPU | — | 3,4 GB |
| bgmasr (sin LM) | 0,35 B | 8,54 | 2,95 | 3,2 s (2 065x) | 11,4 s (585x) | 3,4 GB |
| Canary 1B v2 | 1,0 B | 9,10 | 2,95 | 20,1 s (333x) | 124,3 s (54x) | 6,5 GB |
| Whisper large-v3 | 1,55 B | 11,75 | 3,37 | 343,9 s (19x) | 464,4 s (14x) | 16,2 GB |
| Whisper large-v3-turbo | 0,8 B | 12,63 | 3,56 | 59,2 s (113x) | 110,9 s (60x) | 5,0 GB |
| Parakeet TDT 0.6B v3 | 0,6 B | 12,64 | 3,75 | 4,1 s (1 632x) | 15,0 s (446x) | 3,0 GB |

Nota: los valores de WER y CER de bgmasr figuran como no verificados en el model-index. Los resultados de los modelos comparativos proceden de la tabla de la model card del autor.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,4 GB para bgmasr en bf16 con lotes de 300 s; con KenLM se añaden 2 GB del modelo de lenguaje, que se ejecuta en CPU.
- GPU recomendadas: RTX 4090 (referencia de los benchmarks), A100 y H100 para despliegues de alto rendimiento; cualquier GPU CUDA con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo RTX 3060, RTX 4060, RTX 4090). Con `batch_s=120` se reduce el consumo de memoria para GPU pequeñas.
- Opciones de despliegue: paquete Python `bgmasr` (con CLI `bgmasr`), PyTorch nativo, Hugging Face Hub para descarga de pesos y encoder base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje).
- Latencia y throughput: 3,2 s para 1,86 h de audio en RTX 4090 con paquetes (2 065x tiempo real); 11,4 s por clip individual (585x). Con KenLM, 1,9 s adicionales en CPU.
- Funciona también solo en CPU y en Apple MPS.

## Comparativa con modelos similares

| Modelo | Parametros | WER % (FLEURS bg) | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bgmasr | 0,35 B | 8,54 (6,88 con LM) | Bulgaro | MIT | Hugging Face |
| Canary 1B v2 | 1,0 B | 9,10 | Multilingue (europeo) | No disponible en la informacion | Hugging Face (nvidia) |
| Whisper large-v3 | 1,55 B | 11,75 | Multilingue | No disponible en la informacion | Hugging Face (openai) |
| Parakeet TDT 0.6B v3 | 0,6 B | 12,64 | Multilingue | No disponible en la informacion | Hugging Face (nvidia) |

bgmasr ofrece el mejor WER en búlgaro de la comparativa con el menor número de parámetros y la menor VRAM, además de licencia MIT explícita. Su desventaja es la cobertura monolingüe frente a los modelos multilingües de NVIDIA y OpenAI.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta búlgaro; no debe usarse para otros idiomas.
- Riesgo de alucinación en audio con música fuerte o ruidos no vocales; el modelo puede generar texto espurio en esos casos.
- El fin de cada palabra suele ser algo anterior al real, una peculiaridad de la decodificación CTC.
- Los números se escriben con palabras y las palabras inglesas se transliteran a cirílico, lo que puede requerir post-proceso para ciertos usos.
- Los resultados de WER y CER figuran como no verificados en el model-index; proceden de la evaluación del propio autor.
- No se documentan análisis de sesgos por acento, dialecto, edad o género; la cobertura dialectal del búlgaro es desconocida.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del encoder base google/embeddinggemma-2 (Apache 2.0) y del modelo KenLM incluido.
- El repositorio clonado por beleata74 tiene 0 descargas y 0 likes; para producción conviene usar el repositorio original monydochev/bgmasr.
- No se ofrecen variantes cuantizadas (GGUF, INT8) ni integración con servidores de inferencia estándar, lo que limita el despliegue en algunos stacks.

## Enlaces

- Repositorio Hugging Face (clon): https://huggingface.co/beleata74/bgmasr
- Repositorio original: https://huggingface.co/monydochev/bgmasr
- Demo en navegador: https://huggingface.co/spaces/monydochev/bgmasr-demo
- BRAIN++ (infraestructura de entrenamiento): https://brainplusplus.bg/
- Encoder base: https://huggingface.co/google/embeddinggemma-2
- Canary 1B v2: https://huggingface.co/nvidia/canary-1b-v2
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Referencia arXiv: arxiv:2511.01066 (segun los tags del repositorio)
