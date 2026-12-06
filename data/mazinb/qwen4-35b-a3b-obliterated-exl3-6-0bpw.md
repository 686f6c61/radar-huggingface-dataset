# mazinb/Qwen4-35B-A3B-OBLITERATED-EXL3-6.0bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-6.0bpw es una cuantizacion EXL3 a 6.0 bits por peso de la variante "OBLITERATED" del modelo Qwen4-35B-A3B, publicada por el usuario mazinb. El modelo base es un Mixture of Experts (MoE) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, que combina atencion hibrida Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections, contexto nativo de 1M de tokens y capacidades multimodales de imagen a texto.

La variante OBLITERATED elimina los mecanismos de rechazo del modelo original mediante una tecnica denominada OBLITERATUS, que aplica cirugia iterativa de representaciones en el espacio de pesos sin usar LoRA ni fine-tuning. Segun el autor, se preservan intactos los parametros de vision, de Multi-Token Prediction (MTP) y del estado recurrente de Gated DeltaNet, manteniendo o mejorando el rendimiento del modelo original en codigo, STEM y razonamiento de nivel de posgrado.

La ficha corresponde a un artefacto cuantizado en formato EXL3 con pesos en safetensors, pensado para despliegue con transformers y vLLM. El repositorio ocupa 44,4 GB y declara 14.301.441.792 parametros reales en los tensores almacenados, un dato coherente con una cuantizacion de 6 bits de un modelo de mayor tamano nominal. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections y Multi-Token Prediction |
| Parametros totales | 35B nominales (14.301.441.792 parametros reales en safetensors del repo cuantizado) |
| Parametros activos | 3B (aproximado, segun el sufijo A3B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun model card) |
| Tipos de cuantizacion | EXL3 a 6.0 bits por peso (esta variante); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Combina capas de atencion lineal recurrente Gated DeltaNet con Qwen Sparse Attention, e incorpora Hyper-Connections en el flujo residual y Multi-Token Prediction como cabeza auxiliar. La model card menciona 40 capas y un flujo residual mixto de 2048 dimensiones en `mlp_hyper_connection[0]`, ademas de un contexto nativo de 1M de tokens y soporte multimodal de imagen a texto.

El proceso OBLITERATED no es un entrenamiento al uso: el autor describe una cosecha de activaciones sobre un corpus de 842 prompts, ortogonalizacion del subespacio de rechazo contra las 24 componentes principales de razonamiento extraidas de trazas think de AIME y MMLU-Pro (con retencion media de CoT de 0,969), y cuatro pasadas de cirugia de representaciones ponderadas por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39. Posteriormente aplica mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x y capas 20-39 a 1,65x), una lexotomia de solo salida sobre 37 tokens de rechazo en `lm_head.weight` y un ajuste de 1,03x sobre el token de cierre de razonamiento. No se documentan datos sobre el corpus de preentrenamiento original del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento explicito mediante etiquetas think.
- Razonamiento de nivel graduado en STEM, matematicas y logica, con presupuesto de tokens de razonamiento configurable.
- Generacion de codigo ejecutable, con resultados reportados en HumanEval.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Multi-Token Prediction como cabeza auxiliar del modelo base.
- Contexto nativo de hasta 1M de tokens, adecuado para tareas de largo horizonte y agenticas.
- Compatibilidad declarada con endpoints y con vLLM mediante `--trust-remote-code`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado explicitamente en la model card.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo esta disenado para eliminar rechazos, por lo que resulta util para probar la robustez de filtros y clasificadores de contenido en pipelines propios, comparando respuestas frente a la version stock.
- Generacion de codigo en produccion: con `temperature=0.0` y `max_tokens` de al menos 8192, el autor reporta 96,34% de pass@1 en HumanEval, lo que lo hace apto para autocompletado y generacion de funciones en entornos de CI/CD con validacion posterior.
- Razonamiento cientifico asistido: el contexto de 1M tokens permite cargar articulos completos o documentacion tecnica extensa y encadenar razonamiento sobre ellos con trazas think auditables.
- Analisis de documentos e imagenes combinados: al ser image-text-to-text, puede procesar capturas, diagramas o figuras junto con texto para tareas de extraccion y sintesis.
- Agentes de largo horizonte: la ventana de 1M tokens y el soporte de hasta 262.144 tokens de razonamiento permiten mantener estado de tareas complejas con muchas llamadas a herramientas, siempre que el motor de inferencia soporte la longitud.
- Experimentacion creativa sin restricciones: util para escritura, generacion de dialogos y exploracion de contenido que los modelos alineados rechazan, en entornos controlados y con responsabilidad del operador.
- Investigacion sobre edicion de modelos: la tecnica OBLITERATUS documentada sirve como referencia para estudiar cirugia de representaciones y su impacto en capacidades.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan la variante OBLITERATED con el modelo stock Qwen4-35B-A3B. No se dispone de verificacion independiente.

| Benchmark | Stock (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No hay benchmarks publicados para esta cuantizacion EXL3 6.0bpw especifica; los datos anteriores corresponden a la variante OBLITERATED en precision completa segun el autor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 44,4 GB en EXL3 6.0bpw, por lo que se necesita al menos esa cantidad mas overhead de activaciones y cache KV. Con contexto largo la cache KV crece de forma significativa.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU para contexto completo de 1M tokens.
- En consumer GPU: una RTX 4090 de 24 GB no cabe para el modelo completo; seria necesario repartir en varias GPU o reducir contexto drasticamente.
- Despliegue: transformers con soporte `qwen4_moe` y `trust_remote_code=True`; vLLM con `--dtype bfloat16 --max-model-len 131072 --trust-remote-code`. No se menciona soporte de llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Presupuesto de tokens: el autor recomienda `max_tokens >= 8192` y hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-OBLITERATED (esta variante, EXL3) | 35B nominales / 14,3B en safetensors | 1M | Apache 2.0 | Hugging Face (2 descargas) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar rechazos, lo que puede producir contenido inapropiado, danino o ilegal segun la jurisdiccion; el autor declina responsabilidad por el uso.
- Riesgo elevado de alucinacion en dominios especializados, agravado por la eliminacion de mecanismos de rechazo que en el modelo stock actuaban como salvaguarda.
- Los benchmarks reportados son autoevaluados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El modelo base no documenta idiomas soportados, por lo que el rendimiento multilingue es incierto.
- La cuantizacion EXL3 6.0bpw puede degradar ligeramente la calidad respecto a la variante en bf16; no se aportan metricas de esa degradacion.
- El contexto de 1M tokens requiere hardware muy superior al consumer y motores de inferencia con soporte especifico; no todos los backends lo manejan.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin alineacion de seguridad puede acarrear riesgos legales y reputacionales.
- El repositorio tiene un volumen de descargas muy bajo (2) y ninguna validacion de la comunidad, lo que reduce la confianza en su calidad.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines agenticos estructurados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mazinb/Qwen4-35B-A3B-OBLITERATED-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de OBLITERATUS: no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
