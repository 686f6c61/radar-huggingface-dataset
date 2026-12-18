# GrillingWithJorge/gemma-4-26B-A4B-it-qat-q4_0-unquantized-oQ4e-fp16

## Resumen

`gemma-4-26B-A4B-it-qat-q4_0-unquantized-oQ4e-fp16` es una conversión cuantizada en formato MLX del modelo Gemma 4 26B A4B instruct, publicada por el usuario GrillingWithJorge. El sufijo "A4B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, aunque el autor no detalla la arquitectura en la model card. El checkpoint combina pesos cuantizados con precisión mixta (oQ) y algunos tensores en FP16 y FP32, con un promedio efectivo de 5,396 bits por peso.

La relevancia de esta ficha radica en que ofrece una versión de bajo peso (17,4 GB en disco) pensada para ejecución local en Apple Silicon mediante MLX, reduciendo el coste de memoria frente al modelo original en precisión completa. Es un artefacto de la comunidad, sin model card detallada ni resultados de evaluación publicados, por lo que su idoneidad para producción debe validarse empíricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del sufijo A4B; no detallada en la model card) |
| Parametros totales | 25,806B (según desglose de la model card) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ: afín 4-bit (grupo 64), 5-bit (grupo 64), 8-bit (grupo 64), FP16 y FP32; promedio 5,396 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (repo de 17,4 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. El identificador sugiere un Gemma 4 de 26B parámetros totales con 4B activos por token (MoE), en variante instruct ("it") y con cuantización consciente del entrenamiento ("qat" en el nombre), pero estos extremos no están confirmados en la documentación proporcionada. No se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

La innovación destacable de este checkpoint es la cuantización mixta oQ aplicada con oMLX v0.8.6rc2, que asigna distinto número de bits por tensor según su sensibilidad: el 88,499% de los pesos lógicos quedan en 4-bit afín (grupo 64), un 6,389% en 8-bit, un 2,861% en 5-bit, y una fracción pequeña en FP16 (0,045%) y FP32 (2,207%). El desglose por componente muestra 25,236B de pesos lógicos en el modelo de lenguaje (14,090 GiB) y 0,570B en la torre de visión (2,122 GiB), lo que confirma que el checkpoint incluye capacidad multimodal de visión.

## Capacidades

- Generación de texto y razonamiento conversacional (variante instruct).
- Procesamiento de imágenes mediante torre de visión integrada (0,570B de parámetros).
- Capacidades de código y matemáticas: no confirmadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Ejecución local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el checkpoint de 17,4 GB cabe en equipos con 24-32 GB de memoria unificada y permite inferencia offline con privacidad total, sin depender de APIs externas.
- Análisis de imágenes en local: la torre de visión incluida permite describir o extraer información de capturas, documentos escaneados o fotos en un flujo completamente local.
- Prototipado de aplicaciones MLX: sirve como referencia para desarrolladores que quieran integrar un modelo MoE cuantizado en pipelines MLX/Swift o en apps macOS/iOS.
- Evaluación de cuantización oQ: útil para investigadores que comparen la degradación de calidad de la cuantización mixta frente al modelo Gemma 4 original en FP16/BF16.
- Generación de texto en entornos sin GPU dedicada: al reducir el peso a 5,396 bits/peso de media, permite ejecutar un modelo de 26B en hardware consumer con memoria unificada.
- Base para fine-tuning ligero o adaptación con LoRA en MLX: el formato safetensors de MLX facilita cargar los pesos y aplicar adaptadores sobre el modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~17,4 GB de almacenamiento de pesos; en ejecución se necesita margen adicional para el KV cache, por lo que se recomienda al menos 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max con 24 GB o más). No está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- ¿Cabe en GPU consumer? Sí, en Macs con 24-32 GB de memoria unificada; no aplica a GPUs dedicadas convencionales por el formato MLX.
- Opciones de despliegue: MLX (mlx-lm), oMLX; no compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Gemma 4 26B A4B oQ MLX) | 25,806B totales | no disponible | MLX safetensors | no disponible | Hugging Face (comunidad) |
| Gemma 4 26B A4B original (referencia) | ~26B totales | no disponible | safetensors | no disponible | no disponible en la información |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- Artefacto de la comunidad sin model card detallada: no hay información sobre licencia, idiomas, contexto ni evaluación de calidad.
- La cuantización introduce degradación potencial de precisión frente al modelo original; no hay benchmarks que la cuantifiquen.
- El nombre incluye "qat" y "unquantized-oQ4e-fp16" de forma ambigua; conviene verificar el contenido real de los tensores antes de usarlo en producción.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Restricciones de licencia para uso comercial: desconocidas; debe consultarse la licencia del modelo Gemma 4 original antes de cualquier uso comercial.
- Compatibilidad limitada a MLX: no se puede cargar directamente en frameworks basados en PyTorch/CUDA sin conversión.
- El autor indica que el modelo se re-cuantizó el 2026-12-18 con oMLX v0.8.6rc2; versiones anteriores pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/GrillingWithJorge/gemma-4-26B-A4B-it-qat-q4_0-unquantized-oQ4e-fp16
- oQ / oMLX: https://github.com/jundot/omlx
