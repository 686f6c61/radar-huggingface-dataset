# chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ4e-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ4e-ngram-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen4 con 35.038B parámetros lógicos en el modelo de lenguaje y 3B activos según la nomenclatura A3B. Lo publica el usuario chimpanzeetaxidriver y ha sido generado con la herramienta oQ (oMLX v0.8.6rc2) mediante cuantización de precisión mixta, combinando capas en 4, 6 y 8 bits con capas en BF16.

La particularidad de este checkpoint es la inclusión de una tabla de embeddings N-gram de 20.480B parámetros lógicos que domina el almacenamiento (38.148 GiB de los 59.023 GiB totales) y que se mantiene en BF16, lo que eleva la media efectiva a 8.922 bits por peso en el checkpoint completo frente a 4.934 bits por peso si se excluye esa tabla. También incorpora una cabeza MTP (multi-token prediction) de 0.859B parámetros y un módulo de visión de 0.447B parámetros.

El modelo está pensado para ejecución local en Apple Silicon mediante MLX. Es relevante porque muestra una aproximación híbrida a la compresión: cuantización agresiva a 4 bits en el grueso del transformer, pero preservación en BF16 de componentes sensibles como la tabla N-gram y la cabeza MTP, lo que sugiere que el autor prioriza calidad de decodificación especulativa y recuperación de contexto sobre el ahorro máximo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo Qwen4, con cabeza MTP y tabla de embeddings N-gram; módulo de visión |
| Parametros totales | 56.823B lógicos en el checkpoint (35.038B en el modelo de lenguaje; 20.480B en la tabla N-gram; 0.859B en la cabeza MTP; 0.447B en visión) |
| Parametros activos | No disponible de forma explícita; la nomenclatura A3B sugiere aproximadamente 3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit (grupo 64), affine 6-bit (grupo 64), affine 8-bit (grupo 128 y grupo 64), BF16 e I64; media efectiva 4.934 bits/peso sin la tabla N-gram y 8.922 bits/peso en el checkpoint completo |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX (safetensors); cuantización oQ de oMLX v0.8.6rc2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de la familia Qwen4, con un modelo de lenguaje de 35.038B parámetros lógicos. Sobre esa base, el checkpoint añade dos componentes no estándar: una tabla de embeddings N-gram de 20.480B parámetros lógicos almacenada íntegramente en BF16 (38.148 GiB) y una cabeza MTP (multi-token prediction) de 0.859B parámetros, también en BF16. La tabla N-gram sugiere un mecanismo de recuperación o memoria asociativa a nivel de secuencia, y la cabeza MTP habilita decodificación especulativa en la propia arquitectura.

La cuantización se ha realizado con oQ (oMLX v0.8.6rc2) en modo de precisión mixta. El reparto de bits es el siguiente: 33.018B parámetros lógicos (58.106%) en affine 4-bit con grupo 64 (17.297 GiB, 4.50 bits/peso efectivos); 0.509B (0.895%) en affine 6-bit grupo 64; 0.129B (0.227%) en affine 8-bit grupo 128; 2.218B (3.903%) en affine 8-bit grupo 64; y 20.950B (36.869%) en BF16 (39.023 GiB, 16.00 bits/peso). El resultado es un almacenamiento total de 59.023 GiB (63.376 GB) y una media efectiva de 8.922 bits por peso. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF, DPO u otras etapas de alineación.

## Capacidades

- Generación de texto y razonamiento en el modelo de lenguaje base Qwen4-35B-A3B (capacidades concretas del modelo base no detalladas en la información disponible).
- Decodificación especulativa nativa mediante la cabeza MTP incluida en el checkpoint.
- Recuperación o memoria asociativa a nivel de secuencia mediante la tabla de embeddings N-gram en BF16.
- Procesamiento de visión al incorporar un módulo de visión de 0.447B parámetros.
- Ejecución en Apple Silicon a través de MLX.
- Soporte de tool calling, agentes, multi-step reasoning y capacidades multilingües: no disponible en la información proporcionada; se heredarían del modelo base Qwen4-35B-A3B, pero no se detallan.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización mixta permiten cargar un MoE de 35B activos en memoria unificada de equipos Apple, con la tabla N-gram en BF16 para no degradar la recuperación de contexto.
- Decodificación especulativa acelerada: la cabeza MTP incluida permite generar varios tokens por paso de verificación, reduciendo la latencia en tareas de generación larga como resúmenes o redacción.
- Aplicaciones con memoria asociativa sobre secuencias largas: la tabla N-gram de 20.480B parámetros puede emplearse para recuperar patrones frecuentes en dominios repetitivos (logs, código, documentación técnica).
- Asistentes con entrada multimodal: el módulo de visión de 0.447B parámetros habilita tareas de descripción de imágenes o extracción de información de capturas y documentos escaneados.
- Prototipado de agentes con razonamiento multi-paso: la combinación de MoE con 3B activos y decodificación MTP ofrece un equilibrio entre capacidad y coste por token en entornos de desarrollo locales.
- Evaluación de técnicas de cuantización: este checkpoint sirve como referencia para comparar el impacto de mantener componentes sensibles (N-gram, MTP) en BF16 frente a cuantizarlos, en estudios de compresión de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 59.023 GiB (63.376 GB) en disco y debe cargarse completo en memoria unificada; se recomienda al menos 64 GB de memoria unificada en Apple Silicon para cargarlo con margen para el contexto y el runtime de MLX.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio M2/M3 Ultra, MacBook Pro M3/M4 Max con 64 GB o más). No está diseñado para GPUs CUDA al estar en formato MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con 64 GB o más de memoria unificada; no es directamente ejecutable en RTX 4090 (24 GB) ni en GPUs con menos de 64 GB por el tamaño del checkpoint.
- Opciones de despliegue: MLX (librería declarada en el checkpoint) y oMLX; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ4e-ngram-mtp | 56.823B lógicos (35.038B LM, 20.480B N-gram, 0.859B MTP, 0.447B visión); ~3B activos | No disponible | No disponible | MLX (safetensors), cuantización mixta oQ | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | No disponible | No disponible | Safetensors | No disponible en la información proporcionada |
| Alternativas MoE de ~30-40B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa numérica con alternativas concretas; los únicos datos verificables son los del propio checkpoint.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite uso comercial; debe consultarse la licencia del modelo base Qwen4-35B-A3B antes de usarlo en producción.
- Idiomas soportados no disponibles: no puede garantizarse el rendimiento multilingüe sin verificar el modelo base.
- Formato MLX exclusivo: no es ejecutable en GPUs CUDA ni en stacks habituales como vLLM o llama.cpp sin conversión previa.
- Tamaño de memoria elevado: 59.023 GiB de checkpoint, con 38.148 GiB dedicados a la tabla N-gram en BF16, lo que limita su despliegue a equipos con 64 GB o más de memoria unificada.
- Cuantización mixta no estándar: el reparto de bits (4/6/8/BF16) puede producir degradaciones no uniformes; no hay benchmarks publicados que cuantifiquen la pérdida de calidad frente al modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el comportamiento típico de un modelo de lenguaje sin datos de alineación verificados.
- Checkpoint con 0 descargas y 0 likes: no existe validación comunitaria ni informes de uso en producción.
- El recuento de parámetros no está verificado por Hugging Face; los tamaños indicados proceden de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ4e-ngram-mtp
- Repositorio de oQ (oMLX): https://github.com/jundot/omlx
