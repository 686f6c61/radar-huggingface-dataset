# augen6/Qwen4-35B-A3B-LookAtMyQuant-11.8GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-11.8GB es una compilación cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario augen6 (y referenciada en la model card bajo el identificador shinmegamiboson). No se trata de un modelo entrenado desde cero, sino de una compresión sin reentrenamiento de los pesos originales de 69,06 GB en BF16 (111,04 GB contando la tabla n-gram de 160 millones de filas y el embedding de entrada) hasta 11,85 GB de memoria de GPU, mediante el compilador de cuantización LookAtMyQuant v3.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto, razonamiento largo y código. La compilación emplea una técnica propietaria de cuantización (LookAtMyQuant) que combina pesos comprimidos con una tabla n-gram transmitida desde SSD, lo que permite ejecutar un modelo de 35B en GPUs de consumo y en Apple Silicon sin pérdida significativa de precisión.

Su relevancia radica en la relación entre memoria y rendimiento: según la model card, retiene el 97,91 % de la precisión del BF16 original en un conjunto de evaluación de razonamiento largo (AIME 2025, GPQA Diamond y LiveCodeBench v6), superando a cuantizaciones GGUF de ISTA-DASLab con menor huella de memoria y disco. Es, por tanto, una opción interesante para despliegues con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant v3 (compilador propietario); pesos comprimidos a 11,85 GB en GPU; tabla n-gram de 6,88 GB transmitida desde SSD; embedding BF16 de 1,02 GB en CPU |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Formato propio de LookAtMyQuant (libreria `trellis`), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional por token manteniendo la capacidad representacional de un modelo grande. Incluye una tabla n-gram de 160 millones de filas (40,96 GB en BF16, comprimida a 6,88 GB en esta build) y un embedding de tokens BF16 de 1,02 GB que reside en CPU. La model card menciona además decodificación especulativa nativa (MTP) y soporte de visión a partir de `lookatmyquant >= 0.7.0`, aunque el texto se corta y no se detallan.

Esta compilación concreta no implica ningún fine-tuning ni reentrenamiento: es una cuantización post-entrenamiento de los pesos originales mediante LookAtMyQuant v3. La innovación técnica principal es el esquema de compresión que separa los pesos del transformer (comprimidos en GPU) de la tabla n-gram (transmitida desde SSD bajo demanda) y del embedding (en CPU), logrando 11,85 GB de VRAM con una divergencia KL de 0,0717 nats por token frente al BF16 en un conjunto held-out de 4K tokens de razonamiento largo. No se dispone de información sobre la composición del dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de pensamiento largo (la model card menciona `thinking=True` en la API de MLX).
- Razonamiento matemático de competición: evaluado en AIME 2025 con un 95,33 % de acierto (avg@10).
- Razonamiento científico de nivel graduado: 86,03 % en GPQA Diamond (pass@1).
- Generación de código: 69,14 % en LiveCodeBench v6 (pass@1).
- Decodificación especulativa nativa (MTP) con un drafter de 51,9 MB que preserva la paridad exacta de tokens en modo greedy (1,57 tokens por paso de verificación).
- Soporte de visión anunciado a partir de `lookatmyquant >= 0.7.0` (no detallado en la información disponible).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo resuelve problemas de competición (AIME 2025) con un 95,33 % de acierto en la build cuantizada, por lo que es adecuado para tutores automáticos, verificación de soluciones y generación de problemas con solución paso a paso.
- Generación de código en entornos con VRAM limitada: con 11,85 GB de GPU puede ejecutarse en una RTX 4090 o en un Apple M5 Max, permitiendo autocompletado, generación de tests y revisión de código en estaciones de trabajo sin GPUs de datacenter.
- Evaluación científica automatizada: su 86,03 % en GPQA Diamond lo hace útil para pipelines de pregunta-respuesta sobre literatura técnica y científica de nivel graduado.
- Despliegue en Apple Silicon: la build soporta MLX con 12,09 GB de pico de memoria y 43,5 tokens/s en un M5 Max, lo que permite inferencia local en portátiles de gama alta para prototipado y desarrollo.
- Servicio de inferencia de bajo coste en H100: 12,77 GB de pico y 63,8 tokens/s en decodificación en caliente permiten alojar varias instancias por GPU o servir cargas moderadas con una sola H100.
- Investigación en cuantización: sirve como referencia reproducible para comparar esquemas de compresión (LookAtMyQuant frente a GGUF IQ2_S o Q2_K_XL) sobre un mismo modelo base y un mismo protocolo de evaluación.
- Razonamiento de contexto largo: aunque la longitud de contexto no está documentada, la evaluación usa `max_tokens=128.000` en generación, lo que sugiere capacidad para cadenas de razonamiento extensas en tareas de matemáticas y código.

## Benchmarks y rendimiento

Resultados del protocolo `GSQ-RCO-eval` xhigh (1.419 completaciones por modelo; AIME 2025 avg@10, GPQA Diamond pass@1 sobre n=3, LiveCodeBench v6 pass@1 sobre n=3):

| Modelo | VRAM GPU (GB) | Disco (GB) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 original (eval propia) | 69,06 | 111,04 | 96,67 | 87,37 | 71,81 | 85,28 |
| BF16 original (tarjeta ISTA) | 69,06 | 111,04 | 95,33 | 88,72 | 70,86 | 84,97 |
| LookAtMyQuant v4 14,0 GB | 14,02 | 21,94 | 95,33 | 87,88 | 72,00 | 85,07 |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 14,03 | 56,50 | 95,00 | 87,54 | 71,24 | 84,59 |
| **LookAtMyQuant v3 11,8 GB (este repo)** | **11,85** | **19,77** | **95,33** | **86,03** | **69,14** | **83,50** |
| ISTA-DASLab GSQ-RCO Q2_K_XL | 12,96 | 55,42 | 92,67 | 87,54 | 68,95 | 83,05 |
| ISTA-DASLab GSQ-RCO IQ2_S | 11,88 | 54,35 | 92,33 | 86,03 | 68,38 | 82,25 |

Rendimiento medido en inferencia de un solo flujo (bs=1):

| Hardware | Backend | Memoria pico (GB) | Velocidad de decodificación (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA (`runtime_cuda`, con KV cache y drafter de 51,9 MB) | 12,77 | 63,8 |
| Apple M5 Max | Metal (`runtime_mlx`, carga en caliente 3,30 s) | 12,09 | 43,5 |

Divergencia KL frente a BF16 en held-out 4K de razonamiento largo: 0,0717 nats por token. Truncamientos: 66 sobre 1.419 completaciones (25,23M tokens de salida) frente a 52 (23,78M tokens) del BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,85 GB de pesos en GPU más KV cache; pico medido de 12,77 GB en H100 y 12,09 GB en Apple M5 Max. Excluye 1,02 GB de embedding en CPU y 6,88 GB de tabla n-gram en SSD.
- GPU recomendadas: NVIDIA H100 80 GB (63,8 tokens/s medidos); cualquier GPU con al menos 13-14 GB de VRAM libre para acomodar pesos y caché.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080/4090, RTX 5070 Ti y superiores); en GPUs de 12 GB el margen es muy ajustado y no está confirmado en la información disponible.
- Apple Silicon: soportado vía MLX con 12,09 GB de memoria activa en un M5 Max (43,5 tokens/s).
- Opciones de despliegue: runtime propio `lookatmyquant >= 0.6.1` (backend CUDA y MLX); API Python `runtime_cuda` y `runtime_mlx`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 19,77 GB en disco (incluye tabla n-gram comprimida de 6,88 GB); existe una variante con tabla completa de 40,96 GB.
- Latencia y throughput: 63,8 tokens/s en H100 (un flujo, decodificación en caliente) y 43,5 tokens/s en M5 Max. No se dispone de datos de throughput con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM GPU (GB) | Disco (GB) | Media 3 tareas (%) | Licencia | Formato |
|---|---|---|---:|---:|---:|---|---|
| LookAtMyQuant v3 11,8 GB (este) | 35B MoE (3B activos) | no disponible | 11,85 | 19,77 | 83,50 | no disponible | LookAtMyQuant |
| LookAtMyQuant v4 14,0 GB | 35B MoE (3B activos) | no disponible | 14,02 | 21,94 | 85,07 | no disponible | LookAtMyQuant |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B MoE (3B activos) | no disponible | 14,03 | 56,50 | 84,59 | no disponible | GGUF |
| ISTA-DASLab GSQ-RCO Q2_K_XL | 35B MoE (3B activos) | no disponible | 12,96 | 55,42 | 83,05 | no disponible | GGUF |
| ISTA-DASLab GSQ-RCO IQ2_S | 35B MoE (3B activos) | no disponible | 11,88 | 54,35 | 82,25 | no disponible | GGUF |

La ventaja principal de esta build frente a las cuantizaciones GGUF de ISTA-DASLab es la reducción de disco (19,77 GB frente a 54-56 GB) manteniendo o superando la precisión media, a costa de requerir un runtime propietario en lugar del ecosistema GGUF estándar.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en producción.
- Formato propietario: requiere el runtime `lookatmyquant` y la librería `trellis`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración con infraestructura estándar.
- Dependencia de SSD: la tabla n-gram de 6,88 GB se transmite desde disco, por lo que el rendimiento depende de la velocidad del almacenamiento.
- Solo inglés: la etiqueta de idioma del repositorio es únicamente `en`; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización añade una divergencia KL de 0,0717 nats por token frente al BF16, que puede manifestarse en tareas de razonamiento muy largo.
- Truncamientos: 66 completaciones truncadas frente a 52 del BF16 en el conjunto de evaluación, lo que indica una ligera mayor tendencia a agotar el límite de tokens en razonamiento extenso.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, creado el 11 de diciembre de 2026; no hay validación independiente de los resultados más allá de la model card.
- Longitud de contexto no documentada: aunque la evaluación usa hasta 128.000 tokens de generación, no se especifica la ventana de contexto real del modelo.
- Soporte de tool calling, agentes y visión: anunciados o no documentados; la información disponible es incompleta (el texto de la model card se corta en la sección de MTP y visión).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-11.8GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con tabla completa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable
- Drafter para decodificación especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio del compilador LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
