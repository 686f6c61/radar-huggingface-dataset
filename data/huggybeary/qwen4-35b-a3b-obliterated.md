# HuGgybeary/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B publicado por el usuario HuGgybeary (bajo el alias OBLITERATUS en la model card) en la que se han eliminado los mecanismos de rechazo (refusal) mediante técnicas de cirugía de representaciones, sin emplear LoRA ni fine-tuning supervisado. El modelo base es un transformer híbrido de tipo Mixture-of-Experts desarrollado por Alibaba Qwen, con 35B parámetros totales y 3B activos, que combina Gated DeltaNet con Qwen Sparse Attention y conexiones hiperbólicas (Hyper-Connections), y que incorpora capacidades multimodales (image-text-to-text) y una ventana de contexto nativa de 1M tokens.

La modificación afecta únicamente a las proyecciones de salida de atención y a las down-projections de los expertos en las capas 6 a 39, dejando intactos los parámetros de visión, de Multi-Token Prediction (MTP) y del estado recurrente de Gated DeltaNet. El autor afirma que el modelo resultante mantiene o mejora el rendimiento del modelo original en código, STEM y razonamiento de nivel graduate, y publica benchmarks propios (HumanEval, MMLU-Pro, GPQA Diamond) junto con una evaluación de cumplimiento de 842 prompts.

Es relevante ahora porque ejemplifica una tendencia creciente: derivados "abliterated" o "uncensored" de modelos frontera open-weight, orientados a investigación de seguridad, red-teaming y experimentación local sin restricciones de contenido. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y el repositorio ocupa 206,5 GB, lo que condiciona su adopción práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet + Qwen Sparse Attention y Hyper-Connections |
| Parametros totales | 55.964.637.040 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativos (recomendado hasta 262.144 tokens de razonamiento y 131.072 de respuesta final) |
| Tipos de cuantizacion | GGUF (el repo incluye safetensors y gguf); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Pipeline | image-text-to-text (multimodal) |
| Libreria | transformers (requiere soporte `qwen4_moe`) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repo | 206,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer de tipo Mixture-of-Experts con 35B parámetros totales y 3B activos por token, que sustituye parte de la atención clásica por Gated DeltaNet (un mecanismo de estado recurrente lineal) combinado con Qwen Sparse Attention. Incorpora además Hyper-Connections, una variante de conexiones residuales que mezcla el flujo residual en un espacio de 2048 dimensiones (`mlp_hyper_connection[0]`). El modelo es multimodal (entrada de imagen y texto) y soporta Multi-Token Prediction (MTP) y modo de razonamiento con etiquetas think.

El proceso de modificación descrito por el autor consta de tres fases: (1) recolección de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las componentes principales de razonamiento (retensión media de CoT de 0,969); (2) cirugía iterativa en cuatro pasadas sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39, con ponderación por SNR; y (3) blending de pesos con rampa de profundidad (1,35× en capas 6-19, 1,65× en capas 20-39) más una "lexotomía" de 37 tokens sobre boilerplate de rechazo en `lm_head.weight` y un ajuste de 1,03× en la salida de las etiquetas think. No se especifican los datos de preentrenamiento del modelo base (número de tokens, composición del dataset) ni si hubo RLHF o DPO; esa información no está disponible en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking (traza interna con etiquetas think).
- Generación de código y resolución de problemas de matemáticas y STEM, con benchmarks declarados en HumanEval y MMLU-Pro.
- Comprensión de imágenes (pipeline image-text-to-text), heredada del modelo base.
- Soporte de tool calling y function calling, según las capacidades del Qwen4-35B-A3B original (no detallado en la model card).
- Razonamiento agéntico de largo horizonte gracias a la ventana de 1M tokens y a la asignación recomendada de hasta 262.144 tokens de razonamiento.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Multilingüismo: no disponible (la model card no enumera idiomas).
- Eliminación de rechazos: el modelo no aplica negativas de contenido, lo que constituye su rasgo diferencial.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para probar la robustez de filtros y clasificadores de contenido, ya que genera respuestas que el modelo original rechazaría, permitiendo medir la eficacia de las salvaguardas propias.
- Investigación sobre alineación y refusal: útil para estudiar cómo se codifica el rechazo en el espacio de activaciones y qué coste tiene eliminarlo, comparando contra el modelo base en los mismos prompts.
- Generación de código en producción: con `temperature=0.0` para determinismo y HumanEval reportado de 96,34% pass@1, puede integrarse en pipelines de CI/CD y asistentes de programación, siempre que se revise el código generado.
- Razonamiento científico y matemático asistido: GPQA Diamond y MMLU-Pro con precisión declarada del 96,6% y 89,5% respectivamente en el modo de muestreo recomendado, adecuado para borradores de derivaciones y análisis técnicos que luego valida un experto.
- Procesamiento de documentos largos con imágenes: la ventana de 1M tokens y la entrada multimodal permiten analizar informes, planos o capturas junto con texto extenso en una sola pasada.
- Experimentación creativa y escritura sin restricciones: escenarios de ficción, guiones o contenido sensible donde el modelo original se negaría, con la responsabilidad legal y ética del operador.
- Agentes autónomos de largo horizonte: la combinación de contexto de 1M tokens, MTP y tool calling permite tareas multi-paso con historial extenso, aunque requiere presupuesto de tokens alto (8192+ por respuesta).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La columna "Stock" corresponde al Qwen4-35B-A3B original con T=0.0; las dos columnas siguientes son el modelo modificado con T=0.0 y con el muestreo recomendado (T=0.7, top_p=0.95, min_p=0.08, top_k=0).

| Benchmark | Stock (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Advertencia: el benchmark "OBLITERATUS 842-Prompt Gauntlet" es una evaluación propia del autor y está calibrada para medir la eliminación de rechazos, no la calidad general. No se dispone de resultados independientes ni de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica requiere múltiples GPUs o cuantización.
- Cuantización GGUF: el repo incluye ficheros GGUF, pero no se detallan los niveles; una cuantización Q4 reduciría los pesos a unos 28-30 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas (Q3 o inferiores) o con offloading a RAM.
- GPU recomendadas: A100 80GB, H100 80GB o clústeres multi-GPU para bfloat16 completo; para cuantizado, 2× RTX 4090 o una RTX 6000 Ada de 48 GB.
- Cabe en GPU de consumo solo con cuantización agresiva y contexto reducido; el contexto de 1M tokens exige memoria de caché KV muy elevada y no es viable en hardware de consumo.
- Despliegue: transformers (requiere versión reciente con soporte `qwen4_moe` y `trust_remote_code=True`), vLLM (`--max-model-len 131072 --trust-remote-code`), y presumiblemente llama.cpp/Ollama para los GGUF (no confirmado en la model card). TGI no está mencionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B (55,96B en safetensors) | 3B | 1M | Apache 2.0 | Derivado sin rechazos; benchmarks propios |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | Modelo original con salvaguardas; referencia directa |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría (MoE multimodal de ~35B) más allá del modelo base, por lo que la comparativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos: el modelo generará contenido que el original bloquea, incluyendo material potencialmente dañino, ilegal o éticamente problemático; el operador asume toda la responsabilidad legal.
- Riesgo elevado de alucinación en temas sensibles: al suprimir la cola de rechazo, el modelo puede producir afirmaciones falsas con alta confianza en lugar de declinar responder.
- Sesgos: no documentados por el autor; se heredan los del modelo base, sin evaluación específica disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo original.
- Los benchmarks son internos y autoinformados; el "842-Prompt Gauntlet" mide cumplimiento, no calidad, y no hay validación independiente.
- El modelo base Qwen4-35B-A3B puede no estar públicamente disponible o ser muy reciente; la reproducibilidad de los resultados no está garantizada.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; revisar el cumplimiento legal antes de desplegar.
- Repositorio de 206,5 GB y 0 descargas: sin comunidad ni soporte; riesgo de pesos corruptos o incompletos no verificado.
- El muestreo recomendado (min_p=0.08) no está disponible en todos los motores de inferencia; el fallback indicado por el autor es T=0.6, top_p=0.95, top_k=20.
- Contexto de 1M tokens: requiere asignar `max_tokens >= 8192` y, en tareas agénticas, hasta 262.144 tokens de razonamiento, con coste computacional muy alto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HuGgybeary/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Qwen (organización): https://huggingface.co/Qwen
- No se han encontrado en la información proporcionada papers, blogs, repos de código ni demos adicionales.
