# intellitour/ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp es una versión cuantizada en precisión mixta del modelo Qwen4-35B-A3B, publicada por el usuario intellitour en Hugging Face. La cuantización se ha realizado con oQ (oMLX v0.8.9), una herramienta de cuantización en precisión mixta orientada al ecosistema MLX de Apple. El resultado combina capas en 4, 5, 6 y 8 bits con formatos trellis y affine, más componentes en FP16 y FP32, con un promedio efectivo de 5,082 bits por peso sobre el checkpoint completo.

El modelo subyacente es un MoE (mixture of experts) de 35.038B parámetros lógicos en el modelo de lenguaje, al que se añaden una tabla de embeddings N-gram de 20.480B parámetros lógicos, un encoder de visión de 0.447B parámetros y una cabeza MTP (multi-token prediction) de 0.859B parámetros. En total, el checkpoint almacena 56.823B parámetros lógicos en 33.619 GiB (36.098 GB), con el repositorio ocupando 36.1 GB.

Su relevancia radica en que permite ejecutar un modelo MoE de gran escala con componentes multimodales y decodificación especulativa (MTP) en hardware Apple Silicon mediante MLX, reduciendo el peso de almacenamiento a poco más de 5 bits por peso de media. No obstante, la model card no documenta datos de entrenamiento, licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con encoder de vision y cabeza MTP; inferencia via MLX |
| Parametros totales | 56.823B logicos (35.038B en el modelo de lenguaje, 20.480B en embeddings N-gram, 0.447B en vision, 0.859B en MTP) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ: affine 4-bit (grupo 64), trellis 4-bit, trellis 5-bit, affine 6-bit (grupo 64), trellis 6-bit, affine 8-bit (grupos 64 y 128), N-gram affine 4-bit (grupo 32), FP16 y FP32; media efectiva de 5.082 bits/peso |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE identificado en los tags como `qwen4_moe`, con un modelo de lenguaje de 35.038B parámetros lógicos. El checkpoint incorpora además tres componentes diferenciados: una tabla de embeddings N-gram de 20.480B parámetros lógicos (36,042% de los pesos lógicos totales, almacenada con cuantización affine 4-bit de grupo 32), un encoder de visión de 0.447B parámetros lógicos (en FP32, 1.664 GiB) y una cabeza MTP de 0.859B parámetros lógicos (en FP16/trellis, 0.475 GiB). La presencia de MTP y la etiqueta `mtp` indican soporte de decodificación especulativa mediante predicción multi-token.

La cuantización se realizó con oQ (oMLX v0.8.9) en precisión mixta, repartiendo los pesos del modelo de lenguaje entre trellis 4-bit (13.690B lógicos), trellis 5-bit (18.522B), trellis 6-bit (1.439B), affine 4-bit (0.805B), affine 6-bit (0.509B) y affine 8-bit (0.905B), con pequeñas fracciones en FP16 y FP32. Excluyendo la tabla de embeddings N-gram, la media efectiva es de 5.128 bits por peso. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento.
- Capacidad de visión, por la presencia de un encoder de visión de 0.447B parámetros en el checkpoint.
- Decodificación especulativa mediante cabeza MTP (predicción multi-token).
- Cuantización mixta optimizada para Apple Silicon vía MLX.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.
- Modo thinking: no disponible en la información.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: la cuantización mixta oQ (media de 5.082 bits/peso) y el formato MLX están orientados a ejecutar el modelo en hardware Apple Silicon con un peso de 33.619 GiB en el checkpoint, lo que encaja con equipos de memoria unificada alta (Mac Studio o MacBook Pro con 64 GB o más).
- Asistentes multimodales locales: el encoder de visión incluido permite procesar imágenes junto con texto en aplicaciones de escritorio o flujos de trabajo offline sin enviar datos a la nube.
- Despliegue con decodificación especulativa: la cabeza MTP posibilita generar varios tokens por paso para reducir la latencia en aplicaciones interactivas en tiempo real.
- Flujos de razonamiento con MoE de gran escala: el tamaño del modelo de lenguaje (35.038B lógicos) y su naturaleza MoE permiten abordar tareas de razonamiento complejas con un coste de cómputo activo menor que un modelo denso equivalente.
- Aplicaciones de investigación con embeddings N-gram: la tabla N-gram de 20.480B parámetros sugiere uso en escenarios de modelado de lenguaje con memoria de n-gramas; su integración con herramientas de MLX permite experimentar con el checkpoint sin reentrenamiento.
- Prototipado y validación de cuantizaciones: el repositorio sirve como referencia de cómo oQ reparte pesos entre trellis y affine en distintos bits, útil para estudiar el compromiso entre tamaño y precisión en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 33.619 GiB (36.098 GB), con el repositorio de 36.1 GB.
- Gestión de memoria: al ser un formato MLX, los pesos se cargan en memoria unificada del chip Apple Silicon; el modelo completo en memoria exige holgadamente más de 34 GiB solo para pesos.
- GPU recomendadas: hardware Apple Silicon con memoria unificada igual o superior a 64 GB (Mac Studio, MacBook Pro de gama alta); no hay datos de soporte en GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo: sí, en configuraciones Apple Silicon de 64 GB o más; en GPU NVIDIA de consumo solo sería posible con herramientas MLX, que no están soportadas en CUDA.
- Opciones de despliegue: biblioteca MLX (`library_name: mlx`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp | 56.823B logicos (35.038B LM + 20.480B N-gram + vision + MTP) | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen4-35B-A3B (modelo base) | no disponible en la información | no disponible | no disponible | no disponible | no disponible en la información |
| Alternativas cuantizadas en MLX de modelos MoE de tamaño similar | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no es posible confirmar si se permite uso comercial ni las condiciones de redistribución del checkpoint cuantizado.
- Idiomas no declarados: no hay lista oficial de idiomas soportados.
- Sin benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de calidad tras la cuantización; el impacto de la precisión mixta en el rendimiento de tareas no está documentado.
- Riesgo de alucinación: inherente a modelos de lenguaje; sin evaluación publicada no se puede acotar.
- Sesgos conocidos: no documentados.
- Dependencia de MLX: el formato está pensado para el ecosistema MLX de Apple; no es directamente interoperable con runtimes CUDA como vLLM, llama.cpp o TGI.
- Exclusión de la tabla N-gram: la media de 5.128 bits/peso excluye la tabla N-gram; con ella incluida, la media baja a 5.082 bits/peso, lo que refleja el peso significativo de esa tabla.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia comunitaria de uso y validación.
- Tamaño de memoria: con 33.619 GiB en pesos, no cabe en equipos Apple Silicon de 32 GB sin descarga parcial o swap.

## Enlaces

- Hugging Face: https://huggingface.co/intellitour/ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
