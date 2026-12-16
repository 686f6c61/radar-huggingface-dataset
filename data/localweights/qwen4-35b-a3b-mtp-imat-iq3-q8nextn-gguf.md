# localweights/Qwen4-35B-A3B-MTP-IMAT-IQ3-Q8nextn-GGUF

## Resumen

Qwen4-35B-A3B-MTP-IMAT-IQ3-Q8nextn-GGUF es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario localweights. El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parámetros con 3.000 millones activos por token (de ahí la denominación A3B), que además incorpora una cabeza de borrador especulativo integrada (MTP, multi-token prediction) y una tabla de embeddings por capa de tipo n-gram (PLE) de gran tamaño.

El problema que resuelve esta publicación es el despliegue del modelo en GPUs de 16 GB de VRAM. El modelo base en BF16 ocupa aproximadamente 113 GB y las cuantizaciones de 4 bits habituales requieren 24 GB. Esta versión IQ3 aplica precisión desigual: mantiene los expertos de razonamiento y los 256/256 expertos de borrador especulativo en Q5_K, comprime el tronco de atención y delega la tabla PLE a CPU/RAM. El resultado es un shard de GPU de 15,99 GB que cabe en 16 GB con contexto de hasta 65.536 tokens y alcanza 197-210 tok/s en una RTX 3090 Ti.

La relevancia actual es doble: por un lado demuestra que un MoE de 35B con decodificación especulativa nativa puede ejecutarse en hardware de consumo; por otro, ilustra una técnica de cuantización selectiva (imatrix + precisión diferenciada por capa) que supera en perplejidad a cuantizaciones de mayor tamaño como Q8_0 o UD-Q6_K_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con MTP (multi-token prediction) y tabla PLE (per-layer n-gram embedding) |
| Parametros totales | 35B (modelo base); pesos totales en metadatos del Hub: 99.759.009 |
| Parametros activos | 3B (denominación A3B) |
| Longitud de contexto | Hasta 65.536 tokens en 16 GB VRAM con KV cache Q8_0; 131.072 tokens requiere KV q4_0 o más VRAM |
| Tipos de cuantizacion | IQ3_XXS / IQ3_S para el shard de GPU; Q5_K para expertos de borrador; shard de embeddings en Q5_0 (por defecto) o IQ4_NL (alternativo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 35B parámetros totales con 3B activos por token. Incorpora dos componentes adicionales que condicionan el despliegue. El primero es MTP (multi-token prediction), una cabeza de borrador especulativo integrada que permite decodificación especulativa sin un modelo draft separado; en esta cuantización se conservan los 256/256 expertos de borrador en Q5_K, lo que da una tasa de aceptación del 83,86% en `llama.cpp` con `draft-mtp`. El segundo es PLE (per-layer n-gram embedding), una tabla de embeddings por capa de aproximadamente 41 GB en BF16 que en esta publicación se descarga a CPU/RAM mediante `-ot per_layer_token_embd=CPU`.

La cuantización se realizó con imatrix (IMAT) y precisión diferenciada: IQ3 para el tronco general, Q5_K para los expertos críticos de razonamiento y borrador, y compresión agresiva del shard de embeddings. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo conversacional y de instrucciones (78,74% de cumplimiento estricto en IFEval).
- Razonamiento matemático avanzado: 96,7% en AIME 2025 (29/30, con 15/15 en la Parte II).
- Razonamiento científico: 84,34% en GPQA Diamond (167/198).
- Generación de código: 49,71% en LiveCodeBench (87/175).
- Tool calling / function calling: 100% (24/24) en las pruebas del autor.
- Decodificación especulativa nativa mediante MTP, con tasa de aceptación del 83,86% y modos `k=1` y dinámico `k=2 → k=1`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido con contexto largo (hasta 65k tokens en 16 GB; 128k con KV q4_0).

## Casos de uso

- Asistente de razonamiento matemático en local: el modelo resuelve problemas de competición (AIME 2025 al 96,7%) y puede desplegarse en una estación de trabajo con una GPU de 16 GB, sin depender de API externas ni enviar datos sensibles a la nube.
- Generación de código asistida en IDE: con 49,71% en LiveCodeBench y soporte de tool calling, puede integrarse en extensiones de editor que ejecuten herramientas (linters, tests, terminal) mediante function calling.
- Agente autónomo multi-paso: la combinación de tool calling al 100% y decodificación especulativa a 197-210 tok/s permite bucles de agente con muchas llamadas a herramientas sin que la latencia se convierta en cuello de botella.
- Atención al cliente con contexto largo: los 65.536 tokens de ventana en 16 GB permiten mantener historiales de conversación extensos o inyectar documentación de producto completa en el prompt.
- Procesamiento de documentación técnica y análisis de repositorios: el contexto de 64k-128k permite pasar ficheros completos o varios módulos de código en una sola petición para tareas de resumen, revisión o extracción estructurada.
- Servicio de inferencia multi-stream en un solo servidor: con 321 tok/s agregados en 4 streams concurrentes en una RTX 3090 Ti, es viable servir a un pequeño equipo de desarrollo desde una única máquina.
- Evaluación comparativa de cuantizaciones: el propio repositorio documenta perplejidad WikiText-2 (7,4303) y benchmarks de razonamiento, lo que lo convierte en referencia para estudiar el impacto de la cuantización selectiva en MoE.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización (no del modelo base):

| Benchmark | Este modelo (IQ3) | LocalWeights IQ4_XS | Unsloth UD-IQ4_XS | BF16 (referencia) |
|---|---|---|---|---|
| WikiText-2 PPL (↓) | 7,4303 (IQ4_NL) | 7,3912 (Q5_0) / 7,4010 (IQ4_NL) | ~7,60 | ~7,52 |
| GPQA Diamond (↑) | 84,34% (167/198) | 88,38% (175/198) | 86,36% (171/198) | 86,9% (publicado) |
| AIME 2025 32k → 128k (↑) | 86,7% → 96,7% | 93,3% → 100,0% | 86,7% → 100,0% | ~96,3% |
| LiveCodeBench (↑) | 49,71% (87/175) | 51,43% (90/175) | no disponible | no disponible |
| IFEval (cumplimiento estricto) | 78,74% | no disponible | no disponible | no disponible |
| Tool Calling | 100% (24/24) | no disponible | no disponible | no disponible |
| Velocidad RTX 3090 Ti (1 stream) | 197-210 tok/s | 202 tok/s | 203 tok/s | no disponible |
| Velocidad RTX 3090 Ti (4 streams) | 321 tok/s | 342 tok/s | no disponible | no disponible |

Además, el autor reporta 83,86% de aceptación en `draft-mtp`, 235-236 tok/s a 8k-32k de contexto y 15,99 GB de VRAM total con KV Q8_0 a 65.536 tokens (16.132 MiB).

## Requisitos de hardware

- VRAM para inferencia: 15,99 GB para el shard de GPU; 16.132 MiB totales con KV cache Q8_0 a 65.536 tokens en `llama.cpp`.
- RAM del sistema: al menos 20 GB, ya que la tabla PLE se descarga a CPU con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: RTX 3090 Ti (mediciones del autor), cualquier GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, A4000) o superior; en 24 GB (RTX 4090, A5000) quedan ~3,8 GB de margen extra.
- Cabe en GPU de consumo: sí, en 16 GB con contexto de 64k; para 128k en 16 GB hay que usar KV q4_0 (`-ctk q4_0 -ctv q4_0`).
- Opciones de despliegue: `llama.cpp` (`llama-server`) con `-ngl 999 -ot per_layer_token_embd=CPU -c 65536 -fa on --cache-type-k q8_0 --cache-type-v q8_0`; también se menciona vLLM en las comparativas del autor.
- Latencia y throughput: 197-210 tok/s en un stream y 321 tok/s en cuatro streams sobre una RTX 3090 Ti; 235-236 tok/s a contextos de 8k-32k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | AIME 2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (IQ3) | 35B / 3B activos | 64k en 16 GB | 84,34% | 86,7% → 96,7% | Apache 2.0 | GGUF, 2 shards |
| LocalWeights IQ4_XS | 35B / 3B activos | 64k+ en 24 GB | 88,38% | 93,3% → 100,0% | Apache 2.0 | GGUF, 2 shards |
| Unsloth UD-IQ4_XS | 35B / 3B activos | no disponible | 86,36% | 86,7% → 100,0% | Apache 2.0 | GGUF |
| Qwen4-35B-A3B BF16 | 35B / 3B activos | nativo | 86,9% (publicado) | ~96,3% | Apache 2.0 | safetensors (~113 GB) |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ3 pierde entre 2 y 4 puntos porcentuales en GPQA Diamond y AIME 2025 respecto a IQ4_XS; para tareas de razonamiento crítico conviene usar la variante IQ4_XS si hay 24 GB de VRAM.
- La divergencia KL en tres dominios (prosa, código, heldout) frente a BF16 está pendiente de medición según el autor.
- El shard de embeddings por defecto en este repo es Q5_0 (14,08 GB, total 30,07 GB); los benchmarks publicados se midieron con el shard IQ4_NL (11,52 GB, total 27,51 GB), por lo que el rendimiento real con la configuración por defecto puede diferir ligeramente.
- En GPUs de 16 GB, el contexto de 128k con KV Q8_0 excede la VRAM (17.168 MiB); es necesario limitarse a 65.536 tokens o usar KV q4_0.
- Requiere al menos 20 GB de RAM del sistema para la tabla PLE descargada a CPU; sin ese requisito de memoria no arranca.
- Riesgo de alucinación inherente a modelos de 35B con 3B activos; no hay datos publicados sobre sesgos del modelo base.
- Idiomas soportados no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- Repositorio con 9 descargas y 0 likes en el momento de la consulta: es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ3-Q8nextn-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante IQ4_XS del mismo autor: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF
- Repositorio de `llama.cpp` (despliegue recomendado): https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
