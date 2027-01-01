# Harsha001/Alpie-Seed-9B-ROCmFPX

## Resumen
Alpie-Seed-9B-ROCmFPX es una cuantización GGUF del modelo vision-language Alpie Seed 9B de 169Pi AI, pensada para ejecutarse en GPU AMD mediante ROCmFPX, un fork de llama.cpp con tipos de pesos de baja precisión para Vulkan y HIP/ROCm. El modelo original es un sistema de 9B parámetros post-entrenado (SFT y GRPO) a partir de Qwen3.5-9B, orientado a razonamiento, programación y comprensión de imágenes en inglés y diez idiomas de la India (hindi, bengalí, maratí, guyaratí, telugu, malabar, panyabí, canarés, oriya y tamil).

El repositorio ofrece dos cuantizaciones (8 bits y 6 bits) más un codificador visual independiente en F16. La propuesta técnica es reducir la deriva de cuantización mediante escalado por potencias de dos por matriz y una corrección específica para las proyecciones gated DeltaNet, logrando una fidelidad respecto a BF16 superior a la de los formatos estándar de llama.cpp en tamaños equivalentes.

Es relevante por tres motivos: cubre un hueco de cuantizaciones optimizadas para hardware AMD (Strix Halo y RX 7900), documenta cifras objetivas de fidelidad frente a los cuantizados de stock y sirve de referencia técnica para arquitecturas híbridas con atención lineal. El 31 de diciembre de 2026 el autor retiró los archivos del repositorio; la página permanece como documentación y los pesos ya no se pueden descargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base derivado de Qwen3.5-9B; la cuantizacion documenta proyecciones gated DeltaNet (tipos `attn_gate`, `ssm_out`, `ssm_alpha`, `ssm_beta`), lo que implica componentes de atencion lineal hibrida |
| Parametros totales | 9B segun la denominacion del modelo y la model card; recuento de parametros no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 32768` |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits, embebido y salida en Q8_0), Q6_0_ROCMFPX (6 bits, embebido y salida en Q6_K), codificador visual F16 |
| Idiomas soportados | en, hi, bn, mr, gu, te, ml, pa, kn, or, ta |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`), con tipos de pesos propietarios de ROCmFPX |

## Arquitectura y entrenamiento
El modelo base, Alpie Seed 9B de 169Pi AI, deriva de Qwen3.5-9B y se entrena en dos fases de post-entrenamiento: ajuste supervisado (SFT) y RL con GRPO. El modelo procesa entradas de texto e imagen (pipeline `image-text-to-text`) y dispone de un codificador visual independiente, empaquetado en el repositorio como `mmproj-Alpie-Seed-9B-F16.gguf` (0,9 GB). La presencia de proyecciones `attn_gate`, `ssm_out`, `ssm_alpha` y `ssm_beta` indica que la arquitectura combina atención clásica con capas gated DeltaNet, un mecanismo híbrido de atención lineal o SSM.

Este repositorio no reentrena ni modifica el modelo: solo cambia la cuantización de los pesos. El proceso parte de los safetensors BF16 de 169Pi, se convierten a GGUF BF16 y codificador F16 con la herramienta del fork, se calcula una matriz de importancia sobre texto general en bloques de 512 tokens y se cuantiza con `llama-quantize --imatrix` activando `LLAMA_ROCMFPX_TENSOR_SCALE=1`. Además de la conversión estándar, la innovación es la corrección del 7 de noviembre de 2026 que aplica el escalado por potencias de dos también a las proyecciones gated DeltaNet, que antes se excluían incluso en 8 bits. El efecto medido sobre la divergencia KL frente a BF16 es: 8 bits de 0,0024 a 0,00039 y 6 bits de 0,0064 a 0,0025.

## Capacidades
- Generación de texto y razonamiento: la model card indica que el modelo piensa antes de responder, con un bloque de razonamiento y etiquetas think.
- Comprensión de imágenes: acepta imagen y texto como entrada; con el codificador visual el archivo de 8 bits describió correctamente dos imágenes de prueba (una figura de zorro y un casco de bicicleta).
- Programación: el modelo base se presenta como orientado a razonamiento y coding.
- Capacidades multilingües en inglés y diez idiomas de la India.
- Soporte de plantilla de chat Jinja (`--jinja` en el ejemplo de ejecución) y tokenizador sin modificar respecto a los archivos originales.
- Soporte de tool calling y function calling: no disponible (no se documenta en la información proporcionada).
- Comportamiento agéntico o razonamiento multi-paso: no disponible (no se documenta de forma explícita).
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso
- Asistencia multimodal sobre hardware AMD de escritorio: despliegue con `llama-server` y el codificador `mmproj` para preguntas sobre imágenes en un equipo Strix Halo o RX 7900, aprovechando los tipos de pesos ROCmFPX.
- Atención al cliente en inglés y lenguas de la India: conversaciones multi-turno en once idiomas, con la ventaja de que la model card cita la comprensión de diez idiomas indios además del inglés.
- Asistente de programación local: el modelo base está entrenado para razonamiento y generación de código; las cuantizaciones de 8 y 6 bits permiten ejecutarlo sin GPU de centro de datos.
- Procesamiento de documentos con imágenes: extracción y descripción de contenido visual (por ejemplo, catálogos de producto) mediante el codificador F16 empaquetado aparte.
- Evaluación de cuantizaciones para ingeniería de inferencia: el repositorio aporta tablas comparativas de KL y coincidencia de token principal que sirven de metodología para calibrar otros modelos en ROCmFPX.
- Despliegue en memoria contenida: el archivo de 6 bits ocupa 7,4 GB, lo que permite cargar el modelo en GPU consumer de 8 a 12 GB junto al codificador de 0,9 GB.
- Inferencia en contexto largo: el ejemplo oficial usa `-c 32768`, útil para conversaciones con historial extenso si la arquitectura lo admite.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Únicamente hay métricas de fidelidad de cuantización medidas frente a BF16 con `llama-perplexity --kl-divergence` sobre 40 bloques de 512 tokens de wikitext-2:

| Archivo | Tamaño | KL a BF16 | Mismo token principal | Tipo |
|---|---:|---:|---:|---|
| Alpie-Seed-9B-Q8_0_ROCMFPX.gguf | 9,3 GB | 0,00039 | 99,5% | 8 bits |
| Alpie-Seed-9B-Q6_K_ROCMFPX.gguf | 7,4 GB | 0,0025 | 97,7% | 6 bits (pesos Q6_0_ROCMFPX) |
| mmproj-Alpie-Seed-9B-F16.gguf | 0,9 GB | no disponible | no disponible | codificador visual F16 |
| Stock Q8_0 | 9,6 GB | 0,00042 | 99,2% | 8 bits |
| Stock Q6_K | 7,4 GB | 0,0045 | 97,8% | 6 bits |
| Stock Q4_K_M | 5,7 GB | 0,0185 | 94,4% | 4 bits |

Respecto al stock Q8_0, el archivo de 8 bits tiene una KL un 7,1% menor y ocupa 0,3 GB menos. El de 6 bits reduce la KL un 44% respecto a Q6_K con el mismo tamaño. No hay versión de 4 bits en este repositorio: la mejor receta propia (6,6 GB, KL 0,0153) se descartó por ser mayor que un Q4_K_M estándar.

## Requisitos de hardware
- VRAM para inferencia: unos 9,3 GB para el Q8_0 y 7,4 GB para el Q6_K, más 0,9 GB del codificador visual F16 si se procesan imágenes. El recuento de parámetros no está verificado, por lo que estas cifras provienen del tamaño de archivo.
- GPU objetivo: AMD Strix Halo (gfx1151) y RX 7900 (gfx1100), según los destinos de compilación del ejemplo; con Vulkan puede funcionar en otras GPU, incluida NVIDIA.
- GPU consumer: el Q6_K (7,4 GB) es viable en tarjetas de 12 GB y, ajustando contexto y caché KV, en 8 GB; el Q8_0 cabe en 12 GB o más.
- Opciones de despliegue: exclusivamente ROCmFPX (fork de llama.cpp en HV3002/ROCmFPX) compilado tras el 7 de noviembre de 2026, con llama-server. No son compatibles llama.cpp estándar, LM Studio, Ollama ni otras builds de ROCmFPX. Para formatos estándar, los archivos oficiales de 169Pi (2, 3 y 4 bits) están en `169Pi/Alpie_Seed_GGUF` y en Ollama bajo `169pi/alpie-seed`.
- Latencia y throughput: no disponibles. La model card afirma que los archivos no se han probado en hardware AMD y pide a la comunidad que informe de velocidad y calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpie-Seed-9B-ROCmFPX (este) | 9B | no disponible (ejemplo con 32768) | KL 0,00039 a 8 bits; sin benchmarks de tarea | Apache-2.0 | Archivos retirados el 31/12/2026 |
| Alpie Seed 9B (169Pi) en GGUF estándar | 9B | no disponible (ejemplo con 32768) | Q8_0 KL 0,00042; Q4_K_M KL 0,0185 | Apache-2.0 | Disponible en HF, Ollama y 169Pi |
| Qwen3.5-9B (modelo base) | 9B | no disponible | No disponible | No disponible en la información | No disponible |
| DeepSeek-V4.1-Flash-1214 (Strix Halo, 128 GB) | No disponible | No disponible | Unos 21 tokens/s en 128 GB Strix Halo segun la comunidad | No disponible | Disponible en HF (repositorio del mismo autor) |

Los dos primeros son el mismo modelo con distintos tipos de pesos; la diferencia relevante es la fidelidad de cuantización y la compatibilidad de runtime. El resto de alternativas no tiene datos suficientes para una comparación de rendimiento.

## Limitaciones y advertencias
- Archivo retirado: los pesos se eliminaron el 31 de diciembre de 2026; el repositorio solo sirve como documentación (4.318 descargas totales en el momento de la retirada). No es descargable.
- No es una release oficial: es una cuantización de terceros; la autoría del modelo corresponde a 169Pi AI.
- Compatibilidad restringida: exige el fork HV3002/ROCmFPX compilado el 7 de noviembre de 2026 o posterior. Stock llama.cpp, LM Studio, Ollama y otras builds de ROCmFPX no cargan estos archivos. El archivo de 6 bits usa pesos Q6_0_ROCMFPX, no Q6_K estándar, pese al nombre de archivo.
- Sin prueba en hardware AMD: la model card declara explícitamente que los archivos no se han validado en GPU AMD.
- Validación limitada: la calidad se midió solo sobre texto general en inglés (wikitext-2), no en razonamiento, código ni idiomas indios. Las comprobaciones funcionales se limitaron a una pregunta de cultura general en CPU y dos imágenes.
- Riesgo de alucinación: no se documenta ninguna mitigación; como modelo con bloque de razonamiento, conviene verificar las respuestas generadas.
- Sesgos conocidos: no disponibles (no se documentan).
- Idioma: la información no detalla el nivel de cobertura por idioma ni el contexto máximo real de la arquitectura híbrida.
- Licencia: Apache-2.0, en principio permisiva para uso comercial; no obstante, conviene verificar las condiciones del modelo base Qwen3.5-9B y de los pesos de 169Pi antes de producción.

## Enlaces
- Harting Face: https://huggingface.co/Harsha001/Alpie-Seed-9B-ROCmFPX
- Modelo base: https://huggingface.co/169Pi/Alpie_seed
- Cuantizaciones estándar de 169Pi: https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Ollama: https://ollama.com/169pi/alpie-seed
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Commit con la corrección de gated DeltaNet: https://github.com/HV3002/ROCmFPX/commit/abdbcde56
- Modelo relacionado del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
