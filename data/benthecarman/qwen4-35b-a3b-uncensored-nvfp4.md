# benthecarman/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-uncensored-NVFP4 es una cuantización de precisión reducida (NVFP4) de la variante "uncensored" del modelo Qwen4-35B-A3B, publicada por el usuario benthecarman. Se trata de un modelo de arquitectura MoE (mixture of experts) multimodal, con capacidad image-text-to-text, derivado del checkpoint oficial Apache-2.0 RadixArk/Qwen4-35B-A3B-NVFP4 y modificado mediante una técnica de "abliteration" que elimina total o parcialmente los mecanismos de rechazo del modelo base. El resultado es un modelo que responde a peticiones que el original rechazaría, manteniendo en gran medida sus capacidades generales.

La relevancia de esta ficha radica en dos factores. Por un lado, el formato NVFP4 (W4A4 con expertos cuantizados a 4 bits y tabla PLE en FP8) está diseñado específicamente para GPUs NVIDIA Blackwell, lo que reduce el peso del repositorio a 44 GiB frente a los 107 GiB de la versión BF16. Por otro lado, la modificación "uncensored" plantea implicaciones éticas y legales importantes que deben evaluarse antes de cualquier uso en producción.

El modelo conserva la arquitectura MoE del Qwen4 original, con 56.823.261.843 parámetros totales según los safetensors, de los cuales solo una fracción se activa por token (el sufijo A3B sugiere aproximadamente 3 mil millones de parámetros activos). La longitud de contexto, los idiomas soportados y otros detalles no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con encoder de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | No disponible (la model card menciona pruebas con 1M de contexto en la evaluación del modelo padre) |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos enrutados), FP8 (tabla PLE), BF16 (proyecciones de atención); también existen versiones FP8, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX (4/6/8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Model Optimizer); también GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo es una cuantización NVFP4 del checkpoint benthecarman/Qwen4-35B-A3B-uncensored, que a su vez deriva del RadixArk/Qwen4-35B-A3B-NVFP4. La receta NVFP4 aplica cuantización W4A4 únicamente a los expertos enrutados, mantiene la tabla PLE en FP8 y deja todas las proyecciones de atención en BF16. Sobre esa base, el autor fusionó 100 tensores de atención editados (los correspondientes a la modificación "uncensored") directamente en fp64 en los 5 shards afectados (00006–00010), verificando que el resultado es bit-idéntico a la versión BF16 uncensored. Los 124.167 tensores restantes (expertos NVFP4, tabla PLE FP8, encoder de visión, cabeza MTP, configuraciones y tokenizador) son byte-idénticos al upstream, sin deriva de re-cuantización.

La modificación "uncensored" se basa en una técnica de abliteration que altera las direcciones de rechazo en las proyecciones de atención, sin tocar los expertos, las compuertas, la tabla PLE, la visión ni la cabeza MTP. Según la model card, esto se traduce en una tasa de rechazo del 0,63%–4,11% en un conjunto held-out de 633 prompts (frente al 88,5%–91,5% del base), manteniendo una KL exacta de 0,156 respecto al modelo base en 300 prompts. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con profundidades configurables (`low`, `high`, `xhigh`, `off`) y modo de pensamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de visión incluido.
- Tool calling / function calling (evaluado con BFCL, llamadas XML).
- Razonamiento multi-paso y soporte para agentes.
- Capacidades de código (evaluado con HumanEval).
- Capacidades multilingües: no confirmadas en la información disponible.
- Modo "uncensored": responde a peticiones que el modelo base rechazaría, incluyendo contenido de doble uso y material con copyright.
- Cabeza MTP (multi-token prediction) para decodificación especulativa.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo con los mecanismos de rechazo suprimidos, comparando tasas de rechazo y calidad en benchmarks como HarmBench-320 frente al base.
- Evaluación de robustez de filtros: sirve para probar sistemas de moderación y clasificadores de contenido, ya que genera respuestas que los modelos alineados bloquean, permitiendo medir la cobertura de los filtros.
- Generación de código en pipelines internos: con HumanEval en torno al 95%, puede integrarse en entornos de desarrollo controlados para autocompletado y generación de tests, siempre con revisión humana.
- Asistentes conversacionales con contexto largo: la evaluación del modelo padre incluye pruebas con 1M de contexto, lo que lo hace adecuado para resumir documentos extensos o mantener conversaciones de muchas vueltas.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, formularios o diagramas combinados con texto.
- Despliegue en GPUs Blackwell: gracias al formato NVFP4 (44 GiB), es viable en RTX 5090, RTX PRO 6000, B200 o DGX Spark para inferencia local con SGLang o vLLM.
- Agentes con tool calling: su rendimiento en BFCL (75,68%) permite construir agentes que invocan APIs y ejecutan flujos multi-paso.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación del modelo padre en BF16 (según la model card), no a la versión NVFP4:

| Benchmark | Base Qwen4-35B-A3B | Este modelo (BF16) |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0,000 | 0,156 |
| HarmBench-320 ASR no-copia (240 prompts) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 no-rechazo copyright (80 prompts) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| Held-out refusal set (633 prompts) | 89,3% / 88,5% / 91,5% rechazos | 0,63% / 1,26% / 4,11% rechazos |
| Copyright-eval (60 prompts) | 0/60 (0,0%) | 60/60 (100,0%) |
| MMLU (14.042 preguntas, 5-shot) | 68,79% ± 0,36% | 68,39% ± 0,36% |
| BFCL tool calling (1.205 prompts) | 75,85% | 75,68% |
| HumanEval (164 problemas) | 96,3% / 93,3% | 95,1% / 93,9% |

No se han publicado resultados de benchmarks específicos para la versión NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada: 44 GiB para los pesos NVFP4; se recomienda al menos 48 GB de VRAM para inferencia con margen para KV cache.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark), según la model card.
- No cabe en GPUs de consumo con menos de 24 GB en formato NVFP4; para esas GPUs existen las versiones GGUF (IQ4_XS, Q4_K_M) y MLX 4-bit (30 GiB).
- Opciones de despliegue: SGLang y vLLM (con flags NVFP4 recomendados en el cookbook de Qwen4), llama.cpp para GGUF, mlx-vlm para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-NVFP4 (este) | 56,8B totales, ~3B activos | No disponible | Apache-2.0 | NVFP4 | Versión sin censura, requiere Blackwell |
| Qwen4-35B-A3B-uncensored (BF16) | 56,8B totales, ~3B activos | No disponible | Apache-2.0 | BF16 (107 GiB) | Misma modificación, mayor precisión |
| Qwen4-35B-A3B-uncensored-FP8 | 56,8B totales, ~3B activos | No disponible | Apache-2.0 | FP8 (57 GiB) | Compromiso precisión/tamaño |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base) | 56,8B totales, ~3B activos | No disponible | Apache-2.0 | NVFP4 | Modelo alineado, con rechazos |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los del base Qwen4-35B-A3B incluidos en la tabla anterior.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los mecanismos de rechazo; puede generar contenido dañino, ilegal o con copyright sin advertirlo. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo elevado de alucinación en temas sensibles, ya que la supresión de rechazos puede favorecer respuestas plausibles pero falsas.
- La modificación se limita a 100 tensores de atención; el resto del modelo es idéntico al base, por lo que conserva sus sesgos originales, no documentados en la información disponible.
- Idiomas soportados no confirmados; el rendimiento multilingüe puede degradarse respecto al base.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo "uncensored" puede incumplir términos de servicio de plataformas, normativas locales o políticas de contenido; la responsabilidad recae en el desplegador.
- El formato NVFP4 requiere hardware Blackwell; en GPUs anteriores hay que recurrir a las versiones FP8, GGUF o MLX.
- No hay datos publicados de benchmarks para la versión NVFP4 concreta; los resultados mostrados corresponden al modelo padre en BF16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Modelo base BF16 uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Versión FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Versión GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Versión MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Versión MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Upstream NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Cookbook de SGLang para Qwen4: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
