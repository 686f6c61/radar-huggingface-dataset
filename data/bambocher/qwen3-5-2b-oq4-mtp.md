# bambocher/Qwen3.5-2B-oQ4-mtp

## Resumen

Qwen3.5-2B-oQ4-mtp es una cuantización mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. El checkpoint está empaquetado en formato MLX (safetensors) para su ejecución en hardware Apple Silicon y emplea la herramienta oQ de oMLX v0.7.3 para aplicar precisión mixta: distintas capas y tensores se almacenan en 4, 5, 6 bits o BF16 según su sensibilidad. El resultado es un checkpoint de 2.274 millones de parámetros lógicos que ocupa 1.722 GiB en disco, con una media efectiva de 6,504 bits por peso.

El modelo base, Qwen3.5-2B, es un transformer multimodal de la familia Qwen (Alibaba) que incorpora un codificador de visión de 0,331B de parámetros y una cabeza MTP (multi-token prediction) de 0,061B, lo que permite decodificación especulativa y predicción de varios tokens por paso. La cuantización preserva el codificador visual completo en BF16 y mantiene el núcleo lingüístico (1,882B) mayoritariamente en 4 y 5 bits.

Este checkpoint es relevante para desarrolladores que quieran ejecutar un modelo multimodal de 2B con contexto largo y decodificación especulativa en Macs con memoria unificada, sin renunciar a la cabeza MTP ni degradar la torre de visión. No obstante, la información publicada es escasa: no se detallan licencia, idiomas ni resultados de evaluación, y el número de descargas (41) indica una adopción todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con cabeza MTP; pesos cuantizados en formato MLX |
| Parametros totales | 2.274.069.824 (2,274B) |
| Parametros activos | No aplica (no es MoE); la cabeza MTP añade 0,061B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta oQ: affine 4-bit grupo 64 (56,84%), affine 5-bit grupo 64 (28,10%), affine 6-bit grupo 64 (0,09%), BF16 (14,97%); media 6,504 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX), cuantización affine con grupo de 64 |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.5-2B, un transformer multimodal que combina un modelo de lenguaje de 1,882B de parámetros con un codificador de visión de 0,331B y una cabeza de predicción multi-token (MTP) de 0,061B. La cabeza MTP permite que el modelo prediga varios tokens futuros en paralelo, lo que habilita decodificación especulativa y aumenta el throughput en inferencia autoregresiva. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La cuantización se realizó con oQ (oMLX v0.7.3), que asigna precisión de forma no uniforme: los tensores más sensibles se mantienen en BF16 (14,97% de los pesos lógicos, 0,634 GiB) y el resto se reparte entre 4, 5 y 6 bits con cuantización affine de grupo 64. El codificador de visión se conserva íntegramente en BF16 (0,617 GiB), mientras que el modelo de lenguaje ocupa 1,060 GiB y la cabeza MTP 0,044 GiB. El checkpoint fue re-cuantizado el 12 de noviembre de 2026, por lo que versiones anteriores deben descartarse.

## Capacidades

- Generación de texto y razonamiento multietapa, heredados del modelo base Qwen3.5-2B.
- Procesamiento de imágenes: incorpora un codificador de visión de 0,331B en BF16, lo que permite tareas de visión-lenguaje (descripción de imágenes, VQA, OCR).
- Decodificación especulativa mediante la cabeza MTP, que acelera la generación al proponer varios tokens por paso.
- Generación de código y matemáticas: capacidad esperable en la familia Qwen, aunque no hay evaluaciones publicadas para este checkpoint.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles; el modelo base Qwen suele cubrir múltiples idiomas, pero no se especifica para este checkpoint.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac: el checkpoint MLX de 1,722 GiB cabe en la memoria unificada de un MacBook con 16 GB o más, lo que permite ejecutar un modelo multimodal 2B con decodificación especulativa sin conexión a la nube.
- Análisis de imágenes en el dispositivo: el codificador de visión en BF16 permite describir capturas, extraer texto de documentos escaneados o responder preguntas sobre imágenes sin enviar datos a un servidor externo.
- Prototipado rápido de aplicaciones multimodales: al ser un checkpoint pequeño, se puede iterar en local sobre pipelines de visión-lenguaje antes de escalar a modelos mayores.
- Generación de texto con latencia baja: la cabeza MTP y la cuantización 4/5-bit reducen el coste por token, adecuado para autocompletado o respuestas cortas en aplicaciones interactivas.
- Educación e investigación: sirve como banco de pruebas para estudiar el impacto de la cuantización mixta en tareas multimodales, comparando la versión oQ4 con el modelo base en BF16.
- Filtrado y clasificación de contenido visual: con 2B de parámetros y visión integrada, puede etiquetar imágenes o detectar contenido inapropiado en lotes pequeños en hardware de consumo.
- Desarrollo de agentes ligeros: si el modelo base soporta tool calling (no confirmado), podría usarse como planificador de bajo coste en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 1,722 GiB en disco; en inferencia MLX se necesita aproximadamente esa cantidad más el overhead de activaciones y caché KV, estimado en 2-3 GB adicionales según longitud de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 16 GB o superior. No es compatible con CUDA de forma nativa al estar en formato MLX.
- GPU de consumo: cabe en cualquier Mac con 16 GB de memoria unificada; en 8 GB podría funcionar con contexto muy corto, pero no está garantizado.
- Opciones de despliegue: MLX (mlx-lm / mlx-vlm), oMLX; no se ha publicado conversión a GGUF, por lo que llama.cpp u Ollama requerirían una conversión manual.
- Latencia y throughput: no disponibles; la cabeza MTP debería mejorar el throughput frente a decodificación autoregresiva estándar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ4-mtp (este) | 2,274B | No disponible | Texto + visión | No disponible | MLX safetensors |
| Qwen3.5-2B (base, BF16) | 2,274B | No disponible | Texto + visión | No disponible | safetensors |
| Qwen2.5-VL-3B | 3B | 32k (típico) | Texto + visión | Apache 2.0 (Qwen2.5-VL) | safetensors, GGUF |
| SmolVLM-2B | 2B | 8k (típico) | Texto + visión | Apache 2.0 | safetensors, GGUF |

La comparativa con Qwen2.5-VL-3B y SmolVLM-2B es orientativa: no se dispone de benchmarks del checkpoint oQ4 que permitan una comparación de rendimiento rigurosa. La ventaja principal de este checkpoint es su tamaño reducido (1,722 GiB) y su integración con MLX, mientras que los alternativos tienen licencias y formatos más documentados.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor o consultar la licencia del modelo base Qwen3.5-2B antes de usarlo en producción.
- Idiomas no documentados: se desconoce la cobertura lingüística real de este checkpoint.
- Riesgo de alucinación: inherente a los modelos de 2B; la cuantización a 4 bits puede agravar la pérdida de precisión en tareas de razonamiento.
- La cuantización mixta degrada ligeramente la calidad frente al BF16 original; no hay evaluaciones publicadas que cuantifiquen esta pérdida.
- Adopción muy baja (41 descargas, 0 likes): no hay retroalimentación de la comunidad ni informes de fallos.
- Formato exclusivo MLX: no es directamente utilizable en GPUs NVIDIA o AMD sin conversión; limita el despliegue en servidores convencionales.
- Contexto no documentado: no se puede planificar el uso en conversaciones largas sin conocer la ventana real.
- Fecha de creación futura (2026): verificar la integridad y procedencia del repositorio antes de confiar en él para producción.
- El autor indica que el checkpoint fue re-cuantizado el 12 de noviembre de 2026; las copias anteriores deben descartarse.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ4-mtp
- Repositorio oMLX (herramienta de cuantización): https://github.com/jundot/omlx
- Modelo base Qwen3.5-2B: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible
- Demo: no disponible
