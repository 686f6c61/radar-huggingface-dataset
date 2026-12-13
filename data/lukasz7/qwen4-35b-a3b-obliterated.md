# Lukasz7/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante sin censura (refusal-removed) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Lukasz7 bajo el paraguas del proyecto OBLITERATUS. El modelo base es un Mixture-of-Experts (MoE) de 35B parametros totales con 3B activos por token, arquitectura hibrida que combina Gated DeltaNet (atención lineal recurrente) con Qwen Sparse Attention, Hyper-Connections, contexto nativo de 1M tokens y capacidad multimodal (image-text-to-text). La modificacion elimina el comportamiento de rechazo mediante cirugia de representaciones iterativa sin LoRA ni fine-tuning, preservando intactos los parametros de vision, Multi-Token Prediction (MTP) y el estado recurrente de Gated DeltaNet.

El interes de esta ficha es doble: por un lado documenta una tecnica de abliteration mas sofisticada que el clasico directional ablation (ortogonalizacion de subespacios con proteccion del CoT y blending de pesos por profundidad); por otro, el modelo base Qwen4-35B-A3B representa una arquitectura hibrida de atencion que merece evaluacion por si misma. La relevancia practica del release es limitada: cuenta con 0 descargas y 0 likes en el momento de la consulta, un unico autor sin historial verificable y benchmarks autoinformados sin replicacion independiente.

Advertencia importante: los datos de rendimiento de la model card son autoevaluados por el propio autor, con un modelo juez (Dolphin-Mistral-24B-Venice-Edition) y sin publicacion de prompts, seeds ni scripts de evaluacion. Deben tratarse como afirmaciones no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections |
| Parametros totales | 55.964.637.040 (~56B segun safetensors; la model card declara 35B) |
| Parametros activos | 3B (declarado como A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card) |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Nota sobre el recuento de parametros: existe una discrepancia entre el nombre del modelo (35B), la model card (35B total / 3B activos) y el recuento real de safetensors (55,96B). Esta discrepancia puede deberse a que el recuento incluye embeddings, cabezas de vision y parametros de MTP, o a un error de etiquetado. No es resoluble con la informacion disponible.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida poco habitual. Combina capas de Gated DeltaNet (una forma de atencion lineal con estado recurrente, con parametros `A_log`, `dt_bias` y `conv1d` por capa) con capas de Qwen Sparse Attention, y anade Hyper-Connections, un esquema de conexiones residuales mixtas que expone un flujo residual de 2048 dimensiones en `mlp_hyper_connection[0]`. Sobre esa base MoE se anaden expertos compartidos (`mlp.shared_expert.down_proj`) y expertos enrutados (`mlp.experts.down_proj`), ademas de una cabeza de vision y un modulo de Multi-Token Prediction. El contexto nativo declarado es de 1M tokens.

El proceso de modificacion (OBLITERATUS) se describe en tres fases: (1) recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento extraidas de trazas think de AIME/MMLU-Pro, con una retencion media de CoT declarada de 0,969; (2) cirugia iterativa en cuatro pasadas sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39; (3) blending de pesos con rampa de profundidad (1,35x en capas 6-19, 1,65x en capas 20-39), una "lexotomia" de 37 tokens en `lm_head.weight` limitada a plantillas de rechazo y un ajuste de 1,03x en la salida de la etiqueta think. No se especifican tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO, mas alla de la mencion al modo thinking.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (trazas internas delimitadas por etiquetas think).
- Razonamiento matematico y STEM de nivel graduado, segun los benchmarks declarados (GPQA Diamond, MMLU-Pro).
- Generacion de codigo ejecutable (HumanEval en la model card) y soporte declarado de tool calling heredado del modelo base.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con cabeza de vision preservada intacta por el proceso de abliteration.
- Multi-Token Prediction (MTP) preservado, util para decodificacion especulativa.
- Contexto largo de hasta 1M tokens, con recomendaciones del autor de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas.
- Modo no-thinking configurable (`enable_thinking=False` o `reasoning_effort="off"`).
- Comportamiento sin rechazo: el autor declara 0 rechazos duros en el conjunto de 842 prompts con la configuracion de muestreo recomendada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve como sujeto de prueba para medir la eficacia de filtros y clasificadores de contenido, ya que su comportamiento de rechazo ha sido eliminado de forma deliberada. Util en laboratorios que estudian alineamiento y jailbreaks.
- Investigacion sobre abliteration: comparar esta tecnica (ortogonalizacion de subespacios con proteccion de CoT) frente a directional ablation clasica permite medir el coste real en capacidad de razonamiento y la fidelidad del metodo.
- Experimentacion creativa sin restricciones: escritura de ficcion con tematicas sensibles, guiones o narrativa de genero donde los filtros del modelo base resultan obstructivos, en entornos locales y controlados.
- Procesamiento de documentos largos multimodales: con 1M de contexto y entrada de imagen, es adecuado para analizar informes extensos con figuras, contratos o papers donde se necesita correlacionar texto e imagenes a lo largo de cientos de paginas.
- Generacion de codigo en pipelines internos: el modo determinista (T=0.0) y el soporte de tool calling permiten integrarlo en tareas de refactorizacion o generacion de tests, siempre con revision humana y sin exponerlo a usuarios finales.
- Analisis de datos cientificos y razonamiento STEM: para explorar hipotesis, resolver problemas de fisica o matematicas y generar explicaciones paso a paso, aprovechando el modo thinking con presupuestos de tokens amplios.
- Despliegue local en investigacion con privacidad: al ser Apache 2.0 y publicar pesos en GGUF, puede ejecutarse en infraestructura propia sin enviar datos a terceros, lo que encaja en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Datos autoinformados por el autor en la model card. No han sido replicados de forma independiente y el juez es un modelo (Dolphin-Mistral-24B-Venice-Edition), no evaluacion humana ni harness estandar publico.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| Gauntlet 842 prompts (compliance) | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Observaciones: la mejora en HumanEval y MMLU-Pro es marginal y cae dentro del ruido esperable con muestras de 68 a 280 items; el salto en GPQA se mide como "precision sobre las alcanzadas", metrica que excluye las no respondidas y no es comparable directamente con exact-match. No se han publicado resultados de benchmarks en fuentes independientes.

## Requisitos de hardware

- VRAM en bf16: aproximadamente 112 GB solo para pesos (56B parametros x 2 bytes), mas overhead de KV cache y activaciones. Requiere multiples GPU o nodos.
- Cuantizacion GGUF: el repo incluye variantes GGUF; una Q4_K_M de un modelo de esta magnitud rondaria los 30-35 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones mas agresivas (Q2/Q3) o con offload a RAM.
- GPU recomendadas: para bf16, 2x H100 80GB o 4x A100 80GB como minimo practico; para cuantizaciones Q4/Q5, una o dos RTX 4090 o una A6000 de 48 GB.
- Consumer GPU: solo con cuantizaciones bajas y offload parcial; no cabe en bf16 en ninguna consumer GPU actual.
- Despliegue: vLLM (comando incluido en la model card, con `--max-model-len 131072` y `--trust-remote-code`), transformers con soporte `qwen4_moe`, llama.cpp/Ollama para GGUF. TGI no confirmado.
- Latencia y throughput: no disponibles. Los 3B parametros activos por token sugieren un throughput alto relativo al tamano total, pero no hay mediciones publicadas.
- Nota de seguridad: la model card recomienda `--allowed-media-domains ""` en vLLM para evitar que el modelo realice peticiones a URLs internas via imagenes, y `--limit-mm-per-prompt '{"image":0,"video":0}'` en despliegues solo texto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED (este) | 56B (safetensors) | 3B | 1M | Apache 2.0 | Sin rechazo, multimodal, benchmarks autoinformados |
| Qwen/Qwen4-35B-A3B (base) | 35B declarados | 3B | 1M | Apache 2.0 | Modelo de referencia, con rechazo, mantenido por Alibaba |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | Apache 2.0 habitualmente | Sin datos verificables en la informacion disponible |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparacion con el modelo base es la mas directa: comparten arquitectura y pesos salvo las modificaciones descritas. Frente a otros releases abliterated de la comunidad no hay datos suficientes para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Ausencia total de rechazo: el modelo aceptara y generara contenido que el modelo base rechazaria. No es apto para exposicion directa a usuarios finales ni para aplicaciones donde se requiera moderacion de contenido.
- Benchmarks autoinformados: todas las cifras provienen del autor, con juez automatico y sin scripts reproducibles. Tratar como indicativas, no como mediciones fiables.
- Discrepancia de parametros: el nombre y la model card dicen 35B, safetensors reporta 56B. Verificar antes de planificar hardware.
- Riesgo de alucinacion: no evaluado por el autor; la modificacion de pesos puede alterar calibracion. Sin datos.
- Sesgos: no documentados. La cirugia de representaciones puede haber alterado distribuciones latentes de forma no medida.
- Idiomas: no se especifican los idiomas soportados; el modelo base Qwen suele ser multilingue, pero la modificacion no ha sido evaluada por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad legal por el contenido generado. La responsabilidad recae integramente en el desplegador.
- Madurez del release: 0 descargas, 0 likes, creado y actualizado el mismo dia, autor sin historial verificable. No hay evidencia de uso en produccion.
- Superficie de seguridad multimodal: el pipeline image-text-to-text puede realizar peticiones de red si no se restringe; seguir las recomendaciones de vLLM de la model card.
- Requiere `trust_remote_code=True` y una version reciente de transformers con soporte `qwen4_moe`, lo que implica ejecutar codigo del repositorio.
- Presupuesto de tokens: con modo thinking y contexto de 1M, una configuracion descuidada puede generar costes de inferencia muy elevados.

## Enlaces

- Hugging Face: https://huggingface.co/Lukasz7/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo del metodo OBLITERATUS: no disponible en la informacion proporcionada
- Resultados de benchmarks reproducibles: no disponible
