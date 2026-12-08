# bambocher/Qwen3.5-2B-oQ2.5e-mtp

## Resumen

Qwen3.5-2B-oQ2.5e-mtp es una cuantización mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado del modelo base de Qwen (familia Qwen3.5), reempaquetado mediante la herramienta oQ de oMLX v0.7.3 con cuantización de precisión mixta y formato MLX, pensado para su ejecución en hardware Apple Silicon. El checkpoint incorpora además una cabeza MTP (multi-token prediction), lo que sugiere que el modelo base está diseñado para decodificación especulativa o predicción de varios tokens por paso.

El modelo ocupa 2.274 millones de parámetros lógicos, de los cuales 1.882 millones corresponden al modelo de lenguaje, 331 millones a un componente de visión y 61 millones a la cabeza MTP. La cuantización resultante tiene un promedio efectivo de 5,302 bits por peso, con una distribución heterogénea que va desde 2 bits en un 2,2 % de los pesos hasta BF16 en casi el 15 %. El almacenamiento total en disco es de aproximadamente 1,5 GB, lo que lo hace muy atractivo para equipos con memoria unificada limitada.

Su relevancia actual radica en que combina tres tendencias: modelos pequeños con capacidades multimodales (visión incluida), cuantización de precisión mixta para preservar calidad con huella mínima, y soporte de predicción multi-token para acelerar la inferencia. Es un artefacto orientado a desarrolladores que quieran ejecutar un modelo de la familia Qwen3.5 en Macs con 8-16 GB de RAM sin renunciar a visión ni a decodificación acelerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) con cabeza MTP; componente de visión |
| Parametros totales | 2.274.069.824 (2,274B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit g64, 3-bit g128, 3-bit g64, 4-bit g64, 5-bit g64, 8-bit g64 y BF16; promedio efectivo 5,302 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su pertenencia a la familia Qwen3.5 y de la presencia de tres componentes diferenciados: un modelo de lenguaje de 1.882B parámetros, un módulo de visión de 331B y una cabeza MTP de 61B. La cabeza MTP es una innovación orientada a la predicción de múltiples tokens por paso, técnica habitual para acelerar la decodificación mediante verificación especulativa. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni el tipo exacto de atención empleado.

Tampoco se dispone de datos sobre el entrenamiento: no se indica el volumen de tokens, la composición del corpus, ni si se aplicaron fases de RLHF, DPO o ajuste por preferencias. El único proceso documentado es el de cuantización posterior: oMLX v0.7.3 aplicó una asignación de bits por capa o tensor, concentrando la mayor precisión (BF16, 8-bit) en una fracción pequeña de pesos y bajando a 2-3 bits en la mayoría, con el objetivo de minimizar la pérdida de calidad manteniendo un tamaño de ~1,4 GiB. La model card indica que el checkpoint fue recuantizado el 2026-11-12 y recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.5-2B.
- Procesamiento de imágenes: el checkpoint incluye un componente de visión de 331M parámetros, por lo que se espera soporte de entrada multimodal imagen-texto.
- Predicción multi-token (MTP): la cabeza dedicada permite generar y verificar varios tokens por paso, lo que acelera la decodificación en hardware Apple Silicon.
- Ejecución en MLX: integración nativa con el framework de Apple para inferencia en CPU/GPU unificada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac: el checkpoint de ~1,5 GB cabe en equipos con 8 GB de memoria unificada, permitiendo un asistente conversacional privado sin conexión a la nube mediante MLX.
- Análisis de imágenes en el dispositivo: gracias al módulo de visión, se puede usar para describir capturas, extraer texto de imágenes o clasificar contenido visual sin enviar datos a servidores externos.
- Prototipado rápido de aplicaciones multimodales: desarrolladores que quieran validar un pipeline imagen-texto en Apple Silicon antes de escalar a un modelo mayor pueden usar este checkpoint por su bajo coste de descarga y arranque.
- Generación de texto con latencia reducida: la cabeza MTP y la cuantización agresiva permiten respuestas rápidas en tareas de autocompletado o redacción breve en local.
- Evaluación de técnicas de cuantización: investigadores pueden comparar la calidad de esta receta mixta (5,302 bits/peso) frente al modelo base en BF16 para estudiar el impacto de la precisión mixta en modelos pequeños.
- Educación y experimentación: útil en entornos docentes o de investigación con hardware limitado para demostrar inferencia de modelos multimodales cuantizados sin GPUs dedicadas.
- Integración en herramientas de escritorio para macOS: al estar en formato MLX, se puede incrustar en aplicaciones nativas que usen el framework MLX para procesamiento de lenguaje y visión en segundo plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa ~1,4 GiB en disco; en inferencia se necesita espacio adicional para caché KV y activaciones, por lo que se recomienda al menos 4-6 GB de memoria unificada disponible.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores), ya que el formato es MLX y no es directamente ejecutable en CUDA sin conversión.
- ¿Cabe en GPU de consumo? No en GPUs NVIDIA convencionales sin reconvertir el formato; en Apple Silicon sí cabe en equipos con 8 GB o más de memoria unificada.
- Opciones de despliegue: MLX (librería mlx y mlx-lm), oMLX para recuantización; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP está pensada para reducir la latencia de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ2.5e-mtp (este) | 2,274B | no disponible | Sí (visión) | no disponible | MLX safetensors |
| Qwen3.5-2B (base, BF16) | ~2,3B | no disponible | Sí (visión) | no disponible | safetensors |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K (típico en la familia) | No | Apache 2.0 (en versiones previas de Qwen) | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,24B | 128K | No | Llama 3.2 Community License | safetensors, GGUF |

La comparativa con Qwen2.5-1.5B y Llama 3.2 1B es orientativa por tamaño y categoría; no se dispone de datos de rendimiento del checkpoint cuantizado que permitan una comparación cuantitativa fiable. La ventaja diferencial de este modelo es su naturaleza multimodal y su formato MLX optimizado para Apple Silicon, frente a alternativas más orientadas a CUDA y a texto únicamente.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; antes de usar el modelo en producción comercial es imprescindible verificar la licencia del modelo base Qwen3.5-2B en su repositorio original.
- Al ser una cuantización mixta con un promedio de 5,302 bits/peso y un 2,2 % de pesos a 2 bits, es esperable cierta degradación de calidad respecto al modelo en BF16, especialmente en tareas de razonamiento complejo o generación de código.
- No se documentan sesgos conocidos, pero al derivar de un modelo base entrenado con corpus web es probable que herede sesgos sociales y culturales; no hay información para cuantificarlos.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; la cuantización agresiva puede incrementarlo.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificación de despliegues multilingües o con documentos largos.
- El formato MLX restringe el despliegue a hardware Apple Silicon o a conversiones manuales; no es un artefacto listo para servidores con GPUs NVIDIA.
- El número de descargas (35) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria; conviene hacer pruebas propias antes de confiar en él.
- La model card advierte de que el checkpoint fue recuantizado el 2026-11-12; versiones anteriores pueden tener un comportamiento distinto.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ2.5e-mtp
- Repositorio de oQ / oMLX (herramienta de cuantización): https://github.com/jundot/omlx
