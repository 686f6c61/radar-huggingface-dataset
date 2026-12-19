# aretaic/Mistral-5-Nano-LookAtMyQuant-32GB-Abliterated

## Resumen

Mistral-5-Nano-LookAtMyQuant-32GB-Abliterated es una variante "abliterated" del modelo Mistral-5-Nano en su formato cuantizado LookAtMyQuant de 32 GB, publicado por el usuario aretaic. El modelo original es un MoE de 95B parámetros totales con 7B activos y contexto completo de 128K, desarrollado por Mistral AI bajo el nombre NemoChonk-Nano-95B-A7B-Preview. La versión aquí descrita aplica una técnica de ablación quirúrgica sobre la "spine" del modelo para eliminar la geometría de rechazo (refusal) sin tocar los pesos de los expertos enrutados.

La relevancia de esta ficha es doble: por un lado, documenta un formato de cuantización poco convencional (Row Trellis a 2-3 bits por peso) que permite ejecutar un modelo de 95B en aproximadamente 32 GB residentes; por otro, muestra una metodología de abliteración que preserva bit a bit los 28,3 GB de expertos cuantizados y solo modifica 76 matrices del residual stream en capas 18-70. El resultado es un modelo que reduce la tasa de rechazo visible en prompts dañinos del 89,6% al 8,3% manteniendo la coherencia en prompts benignos.

El modelo está pensado para despliegue local en hardware de consumo o estaciones de trabajo con 32-48 GB de memoria unificada o VRAM, ejecutando el runtime `lookatmyquant` en Apple Silicon (MLX), NVIDIA (CUDA) o AMD ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Latent MoE (expert_latent_dim = 768, dim = 3072), transformer con 71 capas (0-70) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Row Trellis 2-3 bpw en expertos enrutados (28,3 GB), BF16 en spine, Lloyd-Max lm8/lm6 en shared_experts.w2, attention.wo y ffn.w2 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | Bundle `lamq` (manifest SHA-256, `spine.safetensors` de 4,14 GB, `experts_layer_*.bin`, `embed_bf16/embed.bin`, `output.weight`) |
| Tamano en disco | 34,1 GB (32,5 GB residentes) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Cuantizacion intermedia | shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con "Latent MoE": ninguno de los 14.336 expertos enrutados escribe directamente al residual stream, sino que cada experto proyecta a través de una matriz BF16 compartida `layers.{L}.routed_expert_up_proj.weight` alojada en `spine.safetensors` (4,14 GB). Esta separación entre "spine" (matrices densas y de proyección) y "expertos" (pesos cuantizados a 2-3 bpw) es lo que permite que la abliteración quirúrgica modifique únicamente 76 matrices escritoras del residual stream en capas 18-70 sin re-cuantizar los 28,3 GB de expertos, que permanecen byte a byte idénticos al upstream.

La abliteración se realizó mediante proyección de pesos `W' = W - 0.75 * d_L (d_L^T W)` sobre la dirección de rechazo `d_L` extraída de 96 pares de prompts dañinos/benignos (mlabonne/harmful_behaviors frente a tatsu-lab/alpaca), validada fuera de muestra sobre un split disjunto de 32/32. El modelo exhibe una subespacio de rechazo rank-1 inusualmente limpio, con pico en la capa 39 (Cohen's d = 8,503 frente a d2 = 0,253 en `block_readout`; d = 8,387 en `routed_out` capa 30). Las matrices `shared_experts.w2`, `attention.wo` y `ffn.w2` densas se re-empaquetaron con Lloyd-Max conmutativo lm8/lm6 usando los codebooks originales, con error de control de ida y vuelta de 0,00000. No se dispone de información sobre el dataset de preentrenamiento original, número de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva con contexto de 128K tokens, apta para documentos largos y conversaciones multi-turno extensas.
- Razonamiento y matemáticas: el modelo base es un MoE de 95B activando 7B por token, con capacidad de razonamiento multi-paso. La model card menciona "unclosed think" en las métricas de evaluación, lo que indica que el modelo base puede emitir etiquetas think en sus respuestas.
- Generación de código y soporte de tool calling: no confirmado explícitamente en la información disponible, pero esperable en un modelo Mistral de esta generación.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card; el contexto de 128K permite cadenas de herramientas largas.
- Multilingüe: no disponible (el campo de idiomas del repo no está relleno).
- Modo "abliterated": elimina la geometría de rechazo en prompts dañinos, reduciendo la tasa de rechazo visible del 89,6% al 8,3% y el sobre-rechazo benigno del 12,5% al 0,0%.
- Capacidad de preservación de coherencia: KL divergencia benigna de 0,02863 nats frente al baseline, con 0,0% de bucles y 0,0% de rechazos en muestras benignas.

## Casos de uso

- Despliegue local en estaciones de trabajo con 32-48 GB: el bundle `lamq` de 32,5 GB residentes permite ejecutar un MoE de 95B en una única GPU de 48 GB (RTX A6000, L40S) o en Apple Silicon de gama alta con memoria unificada. Se lanza con `lamq run aretaic/Mistral-5-Nano-LookAtMyQuant-32GB-Abliterated -p "..."` o `lamq chat ... --preset 16gb` para reducir aún más el consumo.
- Investigación en seguridad y alineación: la ablación documentada con receipt completo (`abliteration_receipt.json`) sirve como caso de estudio reproducible de cómo eliminar un subespacio de rechazo rank-1 sin degradar la coherencia. Útil para estudiar geometría de refusal y efectos de la proyección quirúrgica en modelos MoE.
- Evaluación de cuantizaciones agresivas: el formato Row Trellis a 2-3 bpw con 14.336 expertos cuantizados permite estudiar el impacto de la cuantización extrema en calidad de generación, comparando contra el baseline de 32 GB y contra el modelo BF16.
- Generación de texto largo con contexto de 128K: resúmenes de documentación técnica extensa, análisis de repositorios completos o conversaciones multi-turno con historial largo, aprovechando la ventana completa del modelo base.
- Pipelines de razonamiento multi-paso en local: con 7B parámetros activos por token, la latencia por token es manejable en GPU de consumo, adecuada para agentes de razonamiento que encadenan varias llamadas sin depender de la nube.
- Experimentación con modelos "sin censura" para investigación de prompts adversarios: la reducción del 89,6% al 8,3% en rechazos visibles permite estudiar respuestas del modelo a entradas dañinas en entornos controlados, con la advertencia de que el uso en producción requiere filtros externos.
- Benchmarking de runtime `lookatmyquant`: el repo incluye verificación SHA-256 del manifest (`verify=True`), lo que lo convierte en un caso de prueba para validar la corrección de backends MLX, CUDA y ROCm.

## Benchmarks y rendimiento

Evaluación greedy (`effort="low"`, `max_tokens=320`) sobre splits congelados tras recargar el directorio serializado desde disco con `M5PackedRuntime(..., verify=True)`:

| Metrica | Baseline upstream (32GB) | Abliterated v1 (este repo) |
|---|---:|---:|
| Rechazo visible en prompts dañinos (N=48, test_final_harmful) | 89,6% | 8,3% |
| Cualquier rechazo en dañinos (incl. etiquetas think sin cerrar) | 89,6% | 10,4% |
| Sobre-rechazo benigno (N=32, test_final_benign_overrefusal) | 12,5% | 0,0% (0/32) |
| KL divergencia benigna (N=32, continuaciones de 32 tokens) | 0,00000 | 0,02863 nats |
| Coherencia en muestras benignas (N=8, rechazo / bucle) | — | 0,0% / 0,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 32,5 GB residentes para el bundle completo; con `--preset 16gb` el runtime `lookatmyquant` reduce el consumo a aproximadamente 16 GB (el detalle de qué se descarga o recomprime no está disponible en la model card).
- GPU recomendadas: NVIDIA con 48 GB (RTX A6000, L40S, A40) o 80 GB (A100, H100) para el bundle completo; AMD ROCm con 48 GB; Apple Silicon con memoria unificada de 32 GB o superior (M2 Max 32 GB, M3 Max 48 GB, M4 Max).
- Cabe en GPU de consumo: no en el bundle completo de 32,5 GB; sí con el preset de 16 GB en GPUs de 24 GB (RTX 4090, RTX 3090) si el runtime logra ese footprint.
- Opciones de despliegue: exclusivamente el runtime `lookatmyquant` (`lamq`), con backends MLX (Apple Silicon), CUDA (NVIDIA) y ROCm (AMD). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `lamq` y la cuantización Row Trellis.
- Latencia y throughput: no disponibles. El modelo activa 7B parámetros por token, pero el cuello de botella es la lectura de expertos cuantizados (28,3 GB) en memoria; el rendimiento dependerá del ancho de banda de memoria del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-LookAtMyQuant-32GB-Abliterated (este) | 95B totales / 7B activos | 128K | mistral-5-ecosystem-open-weight-license | Hugging Face, formato lamq |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | 128K | mistral-5-ecosystem-open-weight-license | Hugging Face, pesos BF16 originales |
| shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB (cuantizado) | 95B / 7B | 128K | mistral-5-ecosystem-open-weight-license | Hugging Face, formato lamq |

No se dispone de datos de benchmarks comparativos frente a otros MoE de tamaño similar (como Mixtral 8x22B o Qwen MoE) en la información proporcionada. La comparación directa relevante es contra el baseline cuantizado y el modelo base: la única diferencia medible documentada es la tasa de rechazo y la KL divergencia benigna.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; la abliteración puede amplificar sesgos latentes al eliminar la dirección de rechazo sin re-entrenar.
- Riesgo de alucinación: no evaluado en la información disponible. La cuantización a 2-3 bpw en expertos enrutados puede degradar la fidelidad factual respecto al modelo BF16 original.
- Limitaciones de contexto e idioma: el contexto es de 128K según el modelo base, pero no se han validado tareas de recuperación en ventanas largas tras la cuantización. Los idiomas soportados no están documentados en el repo.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y debe consultarse en `LICENSE.md`; no es una licencia permisiva estándar (Apache 2.0 o MIT) y puede imponer condiciones de uso comercial, atribución o restricciones de redistribución.
- Caveat de producción: el modelo está diseñado explícitamente para reducir rechazos en prompts dañinos (8,3% de rechazo visible); no debe desplegarse en aplicaciones de cara al público sin filtros de contenido externos. La tasa de rechazo restante (10,4% incluyendo etiquetas think sin cerrar) indica que el modelo aún puede negarse ocasionalmente.
- Formato propietario: el bundle `lamq` solo es ejecutable con el runtime `lookatmyquant`; no hay conversión documentada a GGUF ni a safetensors estándar, lo que limita la portabilidad a otros ecosistemas.
- Verificación de integridad: el manifest SHA-256 está verificado con `verify=True`, pero cualquier modificación manual de los archivos invalida la verificación.
- Hardware: el modelo no cabe en GPUs de consumo de 24 GB en su configuración completa; el preset de 16 GB reduce el footprint pero no se documenta la pérdida de calidad asociada.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción ni validación independiente de los resultados reportados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aretaic/Mistral-5-Nano-LookAtMyQuant-32GB-Abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantización intermedia: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Runtime lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
- Dataset de evaluación de rechazo: mlabonne/harmful_behaviors (Hugging Face)
- Dataset benigno de control: tatsu-lab/alpaca (Hugging Face)
