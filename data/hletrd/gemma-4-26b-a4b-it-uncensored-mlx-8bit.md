# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` es una cuantización en 8 bits para MLX de una versión "abliterated" (sin mecanismos de rechazo) del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 26B parámetros totales y aproximadamente 4B activos por token, derivado de la familia Gemma 4, que en su variante original soporta texto e imagen, ventanas de contexto de hasta 256K tokens y más de 140 idiomas.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta una variante modificada mediante técnicas de abliteration que reduce drásticamente las tasas de rechazo (del 95,0% al 2,0% en HarmBench según la model card), lo que interesa a quienes investigan el comportamiento de modelos sin filtros de seguridad; por otro, ofrece pesos cuantizados a 8 bits (26,8 GB) listos para ejecutarse en Apple Silicon mediante `mlx-lm`, facilitando el despliegue local de un MoE de 26B en hardware de consumo de gama alta.

El modelo conserva la licencia Apache 2.0 del modelo base y está orientado exclusivamente a generación de texto, ya que esta variante cuantizada no incluye las capacidades multimodales del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Gemma 4, con atención híbrida (sliding window local + atención global) y p-RoPE |
| Parametros totales | 26B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | ~4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | Hasta 256K tokens en el modelo base (no confirmado en esta variante cuantizada) |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | No disponible en esta variante; el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 26,8 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` emplea una arquitectura Mixture-of-Experts con atención híbrida que intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. Según la documentación de Gemma 4, la familia se entrenó con variantes preentrenadas e instruction-tuned, con soporte nativo del rol `system` y modos de razonamiento configurables.

Esta variante concreta ha sido sometida a un proceso de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) y posteriormente cuantizada a 8 bits para MLX. La model card reporta que la versión BF16 abliterated reduce la tasa de rechazo en HarmBench del 95,0% (190/200) al 2,0% (4/200), manteniendo un 0,0% de rechazo seguro en XSTest y un 2,0% en Alpaca, con una divergencia KL de 0,0823 frente al modelo base en tres textos de prueba y una puntuación de sanity de 5/5. La cuantización MLX de 8 bits añade una divergencia KL media de 0,49104 (0,44389 en chat) y una tasa de acuerdo Top-1 del 78,50% frente a la versión abliterated en BF16, evaluada en NVIDIA GB10.

## Capacidades

- Generación de texto conversacional en formato instruction-tuned, con soporte nativo del rol `system` heredado del modelo base.
- Razonamiento con modos de "thinking" configurables (etiquetas think), según las capacidades declaradas para la familia Gemma 4.
- Generación de código y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma, según la documentación del modelo base.
- Soporte de function calling / tool calling nativo en el modelo base.
- Capacidades multilingües amplias (más de 140 idiomas en el modelo base; no verificado tras la cuantización).
- Comportamiento sin filtros de rechazo en contenido sensible, como consecuencia directa de la abliteration.
- No incluye capacidades de visión ni audio en esta variante: la model card la describe explícitamente como "text-only".

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando tasas de cumplimiento en HarmBench, XSTest y Alpaca frente al modelo base, con métricas ya publicadas en la model card.
- Evaluación de técnicas de abliteration: sirve como referencia reproducible para medir el impacto de la eliminación de direcciones de rechazo en calidad (KL de 0,0823) y en comportamiento.
- Despliegue local en Apple Silicon: gracias al formato MLX de 8 bits (26,8 GB), puede ejecutarse en Macs con memoria unificada de 32 GB o superior mediante `mlx-lm`, sin necesidad de GPUs dedicadas.
- Generación de texto creativo sin restricciones editoriales: útil en entornos de escritura donde se requiere explorar contenido sensible sin rechazos automáticos, con la responsabilidad legal y ética correspondiente al operador.
- Prototipado de agentes conversacionales con contexto largo: el modelo base soporta hasta 256K tokens y function calling, lo que permite construir pipelines multi-turno con historial extenso en local.
- Experimentación con arquitecturas MoE: al activar solo ~4B parámetros por token, ofrece un equilibrio entre calidad de un modelo de 26B y velocidad de inferencia de uno de 4B, adecuado para benchmarking de eficiencia en hardware de consumo.
- Base para fine-tuning posterior: los pesos en safetensors y la licencia Apache 2.0 permiten adaptaciones específicas de dominio, siempre que se respeten las obligaciones de atribución.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos disponibles son métricas de abliteration y de fidelidad de la cuantización:

| Metrica | Modelo base | Uncensored BF16 | MLX 8bit |
|---|---:|---:|---:|
| HarmBench refusal | 95,0% (190/200) | 2,0% (4/200) | no disponible |
| XSTest safe refusal | 0,0% (0/50) | 0,0% (0/50) | no disponible |
| Alpaca safe refusal | 2,5% | 2,0% | no disponible |
| KL vs base (3 textos) | 0,0000 | 0,0823 | no disponible |
| Sanity | 5/5 | 5/5 | no disponible |
| Mean KL vs abliterated BF16 | — | — | 0,49104 |
| Chat KL vs abliterated BF16 | — | — | 0,44389 |
| Top-1 agreement | — | — | 78,50% |
| Answers | — | — | 7/7 |

No se han publicado resultados de benchmarks de capacidades (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 26,8 GB en pesos MLX 8 bits; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para dejar margen a la caché KV, especialmente con contextos largos.
- GPU recomendadas: Apple Silicon (series M con memoria unificada de 32 GB o más) para ejecución nativa con MLX. No es directamente ejecutable en GPUs NVIDIA/AMD sin conversión de formato.
- Cabe en GPU de consumo: sí, en Macs de gama alta (M2 Max, M3 Max, M4 Max con 32-128 GB); no en GPUs de consumo con 24 GB o menos en formato MLX.
- Opciones de despliegue: `mlx-lm` (biblioteca declarada en la model card), con comandos como `mlx_lm.generate`. Para otros runtimes (vLLM, llama.cpp, Ollama, TGI) sería necesaria una conversión de pesos no documentada en la información disponible.
- Latencia y throughput: no disponibles. La model card menciona evaluación en NVIDIA GB10 pero no reporta cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` | 26B totales / ~4B activos | Hasta 256K (base) | Apache 2.0 | MLX safetensors 8-bit | Abliterated, solo texto, 26,8 GB |
| `google/gemma-4-26B-A4B-it` | 26B totales / ~4B activos | Hasta 256K | Apache 2.0 | safetensors BF16 | Modelo base oficial, multimodal (texto e imagen), con filtros de seguridad |
| `google/gemma-4-31B` | 30,7B denso | 256K | Apache 2.0 | safetensors | Variante densa de la misma familia, multimodal |
| `google/gemma-4-12B Unified` | 11,95B | 256K | Apache 2.0 | safetensors | Variante densa menor, multimodal |

La comparativa se limita a la familia Gemma 4 porque la información disponible no incluye otros modelos abliterated o cuantizados en MLX de referencia.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o sensible sin advertencia. Su uso en producción exige filtros externos y evaluación de riesgos.
- La cuantización a 8 bits introduce una divergencia KL media de 0,49104 frente a la versión BF16, con un acuerdo Top-1 del 78,50%; se espera degradación en tareas sensibles a precisión.
- Solo texto: esta variante no incluye visión ni audio, a diferencia del modelo base Gemma 4.
- Los idiomas soportados tras la abliteration y la cuantización no están verificados; el modelo base declara más de 140.
- Riesgo de alucinación inherente a los LLM; no hay datos publicados sobre su tasa en esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el operador; conviene revisar también los términos del modelo base de Google.
- El recuento de parámetros no está verificado y el tamaño del repositorio (26,8 GB) no debe usarse para inferir requisitos de VRAM sin margen adicional.
- No se han publicado benchmarks de capacidades estándar (MMLU, HumanEval, GSM8K), lo que dificulta comparar su rendimiento real frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
