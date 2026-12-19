# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` es una cuantizacion en 8 bits para MLX de una version "abliterated" (sin mecanismos de rechazo) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind. El modelo base pertenece a la familia Gemma 4, una serie de modelos abiertos con arquitecturas densas y Mixture-of-Experts (MoE), ventana de contexto de hasta 256K tokens y soporte para mas de 140 idiomas. La variante 26B A4B es la unica MoE de la familia, con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token.

La modificacion "abliterated" elimina la tendencia del modelo a rechazar peticiones consideradas daninas: segun la model card, la tasa de rechazo en HarmBench cae del 95,0% al 2,0% manteniendo una tasa de rechazo seguro en XSTest del 0,0% y una divergencia KL media de 0,0823 frente al modelo base. Esta cuantizacion en 8 bits para MLX ocupa 26,811 GB en disco y esta pensada para ejecutarse en Apple Silicon mediante `mlx-lm`. Es relevante porque permite desplegar un modelo MoE grande de forma local en hardware de consumo, aunque con las advertencias de seguridad que implica el proceso de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida (sliding window local + atencion global) |
| Parametros totales | 26B (familia Gemma 4, variante 26B A4B) |
| Parametros activos | 4B (aproximadamente, segun nomenclatura A4B) |
| Longitud de contexto | Hasta 256K tokens (modelos medianos de la familia Gemma 4) |
| Tipos de cuantizacion | 8-bit MLX (unica variante publicada en este repo) |
| Idiomas soportados | Mas de 140 idiomas (segun documentacion de Gemma 4); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts dentro de la familia Gemma 4, que combina capas de atencion local con ventana deslizante y capas de atencion global (la ultima capa siempre es global). Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. La variante 26B A4B activa aproximadamente 4.000 millones de parametros por token, lo que reduce el coste computacional frente a un modelo denso de tamano equivalente.

El proceso de abliteration se aplico sobre los pesos del modelo base `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7d`) y posteriormente se cuantizo a 8 bits para MLX. Segun la model card, la version abliterated en BF16 reduce la tasa de rechazo en HarmBench del 95,0% al 2,0%, mantiene el 0,0% de rechazo en XSTest y el 2,0% en Alpaca, con una divergencia KL media de 0,0823 respecto al modelo base. La cuantizacion MLX 8-bit reporta una KL media de 0,49104, una KL de chat de 0,44389 y un Top-1 del 78,50% frente a la version abliterated en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto, razonamiento y matematicas con modos de "thinking" configurables (etiquetas think).
- Generacion de codigo y capacidades agenticas mejoradas respecto a versiones anteriores de Gemma, con soporte nativo de function calling.
- Soporte nativo de system prompt para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Capacidad multimodal del modelo base (texto e imagen; audio en variantes E2B, E4B y 12B), aunque esta cuantizacion concreta excluye los encoders de vision y audio.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Generacion de texto creativo sin restricciones: el proceso de abliteration reduce los rechazos al 2% en HarmBench, lo que permite usar el modelo en tareas de escritura creativa o generacion de contenido donde el modelo base rechazaria peticiones.
- Asistente de codigo local en Mac: con 4.000 millones de parametros activos y cuantizacion de 8 bits, puede ejecutarse en Apple Silicon para autocompletado, revision de codigo y generacion de tests sin depender de la nube.
- Razonamiento multi-paso con contexto largo: la ventana de hasta 256K tokens permite analizar documentos extensos, repositorios de codigo completos o transcripciones largas en una sola pasada.
- Investigacion sobre seguridad y alineacion: la model card proporciona metricas de abliteration (HarmBench, XSTest, Alpaca, KL) que permiten estudiar el impacto del proceso sobre el comportamiento del modelo.
- Agentes autonomos con function calling: el soporte nativo de tool calling y system prompt facilita la integracion en pipelines de agentes para automatizacion de tareas.
- Atencion al cliente y conversacion multi-turno: el soporte multilingue en mas de 140 idiomas y el contexto extendido permiten gestionar conversaciones largas en distintos idiomas.
- Evaluacion comparativa de cuantizaciones: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten comparar la precision de distintas cuantizaciones frente al modelo BF16.

## Benchmarks y rendimiento

Metricas de abliteration (model card):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | 3-text KL vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0% (190/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0% (4/200) | 0,0% (0/50) | 2,0% | 0,0823 | 5/5 |

Metricas de cuantizacion (evaluado en NVIDIA GB10, bf16, frente a abliterated BF16):

| Quant | Size | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 26,811 GB | 0,49104 | 0,44389 | 78,50% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26,8 GB en 8 bits (tamano del repo), mas overhead de contexto KV; con 256K tokens de contexto el consumo adicional puede ser significativo.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 32 GB para 8 bits; NVIDIA GB10 (usada para la evaluacion de precision) u otras GPU con 32 GB o mas.
- No cabe en GPU de consumo con 24 GB (RTX 4090) en 8 bits sin cuantizacion adicional; seria necesaria una cuantizacion de 4 bits no publicada en este repo.
- Opciones de despliegue: `mlx-lm` (libreria principal, comando `mlx_lm.generate`), con posibilidad de servidor local de `mlx-lm`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` | 26B totales / 4B activos (MoE) | 256K | Apache 2.0 | Abliterated, solo texto, MLX 8-bit |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos (MoE) | 256K | Apache 2.0 | Modelo base con rechazos (95% HarmBench), multimodal |
| Gemma 4 31B Dense | 30,7B | 256K | Apache 2.0 | Denso, multimodal (texto e imagen) |
| Gemma 4 12B Unified | 11,95B | 256K | Apache 2.0 | Denso, multimodal (texto, imagen y audio) |

## Limitaciones y advertencias

- La abliteration reduce los rechazos al 2% en HarmBench, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- La cuantizacion en 8 bits introduce una divergencia KL media de 0,49104 frente al modelo abliterated en BF16, con un Top-1 del 78,50%; puede degradar la calidad en tareas sensibles.
- Esta cuantizacion excluye los encoders de vision y audio: solo procesa texto, a diferencia del modelo base multimodal.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia documentada en `ai.google.dev/gemma/docs/gemma_4_license`; conviene verificar la compatibilidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la abliteration.
- No se dispone de lista detallada de idiomas ni de evaluaciones de sesgo.
- El modelo esta disenado para `mlx-lm` en Apple Silicon; no se garantiza su funcionamiento en otros frameworks o hardware.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind: https://deepmind.google/models/gemma/
- Ficheros de benchmarks del repo: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md y https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
