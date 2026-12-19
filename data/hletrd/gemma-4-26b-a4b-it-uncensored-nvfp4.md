# hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4` es una cuantización NVFP4 (4 bits, formato E2M1 con grupos de 16) de los pesos del modelo `google/gemma-4-26B-A4B-it`, publicado por el usuario hletrd. Se trata de una variante "abliterated" del modelo instructivo de Google DeepMind, es decir, con las direcciones de rechazo suprimidas para reducir la tasa de respuestas negativas ante peticiones sensibles, y posteriormente cuantizada en FP4 mediante `compressed-tensors` para su despliegue en vLLM.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts (MoE), con soporte multimodal de texto e imagen (y audio en las variantes pequeñas), ventana de contexto de hasta 256K tokens en los modelos medios y soporte multilingüe en más de 140 idiomas. La variante 26B A4B es el modelo MoE de la familia, con 26B parámetros totales y aproximadamente 4B activos por token.

Es relevante porque ofrece una versión de bajo consumo de memoria (16,4 GB en disco, con pesos de visión y audio mantenidos en BF16) de un modelo MoE multimodal de última generación, pensada para entornos con VRAM limitada. La licencia declarada es Apache 2.0 y el repositorio está etiquetado como compatible con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida (sliding window local + atención global) y p-RoPE |
| Parametros totales | 26B (según nombre del modelo; no verificado en la información disponible) |
| Parametros activos | ~4B (según nombre "A4B"; no verificado) |
| Longitud de contexto | Hasta 256K tokens (modelos medios de la familia Gemma 4) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16) con `compressed-tensors`; pesos de visión y audio en BF16 |
| Idiomas soportados | Más de 140 idiomas (según la familia Gemma 4); no se detallan en la ficha del modelo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado, `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un Mixture-of-Experts multimodal de Google DeepMind que procesa texto e imagen (y audio en las variantes E2B, E4B y 12B) y genera texto. Emplea una atención híbrida que intercala atención local con ventana deslizante y atención global, con la última capa siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos. La familia incorpora además modos de razonamiento configurables (etiquetas think), soporte nativo de rol `system` y function calling nativo.

Sobre el modelo base, el autor aplicó una técnica de abliteration (supresión de direcciones de rechazo) y después cuantizó los pesos a NVFP4 con `compressed-tensors` (grupos de 16, formato FP4 E2M1), manteniendo los pesos del codificador de visión y audio en BF16. La model card reporta que la versión abliterated reduce la tasa de rechazo en HarmBench del 95,0 % (190/200) al 2,0 % (4/200), manteniendo 0,0 % de rechazo seguro en XSTest (0/50) y 2,0 % en Alpaca, con una divergencia KL de 0,0823 frente al base en tres textos. No se proporcionan detalles sobre el dataset de entrenamiento original ni sobre el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imagen (image-text-to-text) con soporte de relación de aspecto y resolución variable.
- Soporte de vídeo y audio en los modelos pequeños de la familia (E2B, E4B, 12B); no confirmado para esta variante de 26B.
- Generación de código y capacidades agénticas mejoradas según la documentación de Gemma 4.
- Function calling / tool calling nativo y soporte de rol `system`.
- Capacidades multilingües en más de 140 idiomas.
- Variante "uncensored": menor tasa de rechazo ante peticiones sensibles (HarmBench 2,0 % frente a 95,0 % del base).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Generación de código en producción: el soporte nativo de function calling y rol `system` facilita integrarlo en pipelines de CI/CD y asistentes de código con herramientas externas.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios junto con texto, útil en flujos de extracción de datos.
- Agentes autónomos multi-paso: el modo de razonamiento configurable y el tool calling permiten encadenar llamadas a APIs y razonamiento intermedio en tareas complejas.
- Despliegue en entornos con VRAM limitada: la cuantización NVFP4 reduce el peso a 16,4 GB, lo que permite ejecutar un MoE de 26B en GPUs de gama alta para consumidor o estaciones de trabajo.
- Investigación sobre seguridad y alineación: la variante abliterated sirve para estudiar el comportamiento de modelos sin rechazo y comparar tasas de negativa frente al modelo base.
- Asistentes multilingües: el soporte de más de 140 idiomas permite atender usuarios en múltiples lenguas con un único modelo.

## Benchmarks y rendimiento

La model card proporciona métricas de abliteration y de precisión de la cuantización, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base (3 textos) | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0 % (190/200) | 0,0 % (0/50) | 2,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0 % (4/200) | 0,0 % (0/50) | 2,0 % | 0,0823 | 5/5 |

Evaluación de la cuantización NVFP4 frente al BF16 abliterated en NVIDIA GB10 (PyTorch), sobre WikiText-2, chat nativo y texto reservado:

| Modo | Tamaño | KL medio | KL chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 16,423 GB | 0,85615 | 0,94257 | 71,48 % | 7/7 |
| NVFP4 W4A4 | 16,423 GB | 1,37549 | 1,79812 | 63,25 % | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 16,5 GB en disco; con pesos NVFP4 de 16,423 GB, se necesita aproximadamente 17-20 GB de VRAM para inferencia, más overhead de KV cache para contextos largos.
- GPU recomendadas: NVIDIA GB10 (usada en la evaluación del autor), H100, A100; en consumer, RTX 4090 (24 GB) o superior.
- Cabe en GPU de consumidor de gama alta (RTX 4090, RTX 5090) gracias a la cuantización FP4; no cabe en GPUs de 16 GB o menos con contexto largo.
- Despliegue: vLLM con `--quantization compressed-tensors` (comando documentado en la model card: `vllm serve hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4 --quantization compressed-tensors`). No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4` | 26B totales / ~4B activos (MoE) | 256K | Apache 2.0 | Hugging Face (0 descargas) | Cuantizado NVFP4, abliterated, multimodal |
| `google/gemma-4-26B-A4B-it` | 26B totales / ~4B activos (MoE) | 256K | Apache 2.0 | Hugging Face | Modelo base oficial, BF16 |
| Gemma 4 12B Unified | 11,95B | 256K | Apache 2.0 | Hugging Face | Denso, multimodal con audio |
| Gemma 4 31B Dense | 30,7B | 256K | Apache 2.0 | Hugging Face | Denso, multimodal texto+imagen |

No se dispone de datos comparativos de rendimiento frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La abliteration reduce deliberadamente los rechazos de seguridad; el modelo puede generar contenido sensible o inapropiado que el modelo base rechazaría. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- La cuantización NVFP4 introduce pérdida de precisión: KL medio de 0,856 (W4A16) y 1,375 (W4A4) frente al BF16 abliterated, con Top-1 de 71,48 % y 63,25 % respectivamente.
- El modo W4A4 está por debajo de 4,5 bpw y está pensado para entornos con memoria limitada, con mayor degradación.
- Riesgo de alucinación no cuantificado en la información disponible.
- No se detallan sesgos conocidos ni limitaciones idiomáticas específicas de esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia (Apache 2.0 según la model card); conviene verificar los términos de uso de Google para el modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria.
- El recuento de parámetros no está verificado; el tamaño de 26B A4B proviene del nombre del modelo.
- No se documenta soporte para llama.cpp, Ollama ni TGI; el despliegue está orientado a vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Benchmarks del repositorio: ./BENCHMARKS.md (relativo al repo)
- Precisión por tamaño: ./accuracy-by-size.csv (relativo al repo)
