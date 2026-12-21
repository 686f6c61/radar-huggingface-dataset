# DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF

## Resumen
Reap-Qwen4-27B-A3B-V1-Censored-GGUF es una conversión a GGUF del modelo Qwen4-35B-A3B (desarrollado por Qwen/Alibaba) tras aplicar una poda de expertos mediante la técnica REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999, Cerebras). La poda reduce los expertos enrutados de cada capa MoE de 256 a 192, rebajando los parámetros totales de 35B a 27B y manteniendo el cálculo activo en el orden de A3B (top-8 expertos enrutados más un experto compartido). El resultado es un modelo de arquitectura Mixture-of-Experts con unos 27.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token.

El modelo lo publica el usuario DRYGLYPH como una "lane" de compresión local, no como un lanzamiento oficial de Qwen. La variante "V1 Censored" conserva íntegra la postura de rechazo heredada del post-entrenamiento del modelo base, sin cirugía de alineación. Se distribuye en tres niveles de cuantización (Q4_K_M como suelo, Q8_0 y BF16) y en formato GGUF para llama.cpp, con un proyector de visión separado (mmproj) para capacidades multimodales.

Es relevante porque demuestra que la poda de expertos REAP a profundidad 0,25 es viable en la práctica para reducir el coste de memoria y cómputo de un MoE de 35B, siempre que se mantenga una cuantización de 4 bits o superior; los niveles Q2_K y Q3_K_M fueron retirados por colapso de coherencia. El modelo conserva el soporte nativo de tool calling, modo de razonamiento activado por defecto y decodificación especulativa mediante MTP embebido en los propios ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, poda REAP 0,25 (256 → 192 expertos enrutados por capa) |
| Parametros totales | 48.116.926.336 (metadatos Hub); ~27B nominales tras la poda |
| Parametros activos | ~3B (top-8 expertos enrutados + experto compartido; `expert_used_count = 8`) |
| Longitud de contexto | 400.000 tokens (configuración Stage-A capada en metadatos GGUF); techo nativo del base: 1.048.576; ~200.192 tokens probados en carga real |
| Tipos de cuantizacion | Q4_K_M (suelo), Q8_0, BF16; Q2_K y Q3_K_M retirados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión mmproj en BF16 separado |

## Arquitectura y entrenamiento
Arquitectura Mixture-of-Experts derivada de Qwen/Qwen4-35B-A3B. La innovación principal es la poda REAP (Router-weighted Expert Activation Pruning) descrita en arXiv:2510.13999 (Cerebras): un recorte en una sola pasada que elimina los expertos enrutados con menor activación ponderada por router, pasando de 256 a 192 expertos por capa MoE. El cálculo activo se mantiene en el régimen A3B (top-8 expertos más experto compartido), de modo que la poda reduce parámetros totales y memoria sin cambiar el coste por token.

Los ficheros GGUF incluyen los pesos de MTP (multi-token prediction) de forma interna (tensores `blk.40.nextn.*`, metadato `nextn_predict_layers = 1`), lo que habilita decodificación especulativa sin ficheros auxiliares. El modelo base fue post-entrenado por Qwen para tool calling y flujos agénticos, y esta variante hereda esa capacidad sin re-entrenamiento adicional. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada. La variante "Censored" no aplica cirugía de alineación: mantiene la postura de rechazo del base.

## Capacidades
- Generación de texto conversacional y razonamiento con modo de pensamiento activado por defecto (etiquetas think embebidas en la plantilla de chat; `reasoning_effort="high"` y `preserve_thinking` por defecto, con niveles `xhigh`/`high`/`low`/`off`).
- Tool calling y function calling nativos heredados del post-entrenamiento de Qwen4.
- Flujos agénticos y razonamiento multi-paso sin andamiaje adicional; probado en sesiones de tool calling con LM Studio y stacks tipo Bionic desde diciembre de 2026.
- Capacidades multimodales mediante proyector de visión externo (mmproj BF16 de 902.822.528 bytes, derivado de Qwen/Qwen4-35B-A3B).
- Decodificación especulativa con MTP embebido en los ficheros GGUF.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo, con ~200.000 tokens probados en carga real y hasta 400.000 en configuración capada, lo que permite mantener historiales extensos y documentación de referencia en la misma ventana.
- Generación de código en producción: el soporte nativo de tool calling permite integrarlo en pipelines de CI/CD y asistentes de IDE que invocan funciones, ejecutan tests o consultan repositorios mediante llamadas a herramientas.
- Agentes autónomos multi-paso: la capacidad agéntica heredada de Qwen4 y el modo de razonamiento activado por defecto lo hacen adecuado para tareas que requieren planificación, llamada a herramientas y estructura multi-paso sin fine-tuning adicional.
- Análisis de documentos extensos con visión: combinando el LLM con el proyector mmproj, puede procesar documentos escaneados, capturas o diagramas junto a texto largo dentro de la ventana de contexto.
- Despliegue local en estación de trabajo: con Q4_K_M (30,9 GB) cabe en configuraciones con GPU de 24 GB más RAM del sistema (offload parcial), como la rig RTX 4090 24 GB + 192 GB RAM usada para el ajuste.
- Servidor de inferencia con cuantización Q8_0: para entornos con más VRAM (51,2 GB) que priorizan fidelidad numérica sobre huella de memoria, manteniendo el régimen A3B de cómputo activo.
- Razonamiento con esfuerzo configurable: frameworks que exponen los kwargs de `reasoning_effort` pueden reducir el coste de razonamiento en tareas simples (`low`/`off`) y aumentarlo en tareas complejas (`xhigh`).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los benchmarks agénticos del modelo base no se re-ejecutaron sobre esta poda y que las puntuaciones deben tratarse como heredadas, no medidas en este build.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización: Q4_K_M ~30,9 GB de pesos; Q8_0 ~51,2 GB; BF16 ~96,3 GB. A estos hay que sumar el proyector mmproj (~0,9 GB) si se usa visión y la caché KV para el contexto elegido.
- GPU recomendadas: para Q4_K_M, configuraciones con 24 GB de VRAM más RAM del sistema (offload parcial) o GPUs de 48 GB+ para carga completa; para Q8_0 y BF16, GPUs de 80 GB (A100/H100) o múltiples GPUs.
- Cabe en consumer GPU: sí, en RTX 4090 24 GB con Q4_K_M y offload a RAM del sistema (rig de referencia: RTX 4090 24 GB + 192 GB RAM). No cabe completo en una sola GPU consumer de 24 GB sin offload.
- Opciones de despliegue: llama.cpp, LM Studio (badges "reasoning capable"), y cualquier runtime compatible con GGUF (Ollama, servidores llama.cpp). El repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible en la información proporcionada. El contexto cómodo probado en la rig de referencia es ~200.192 tokens cargados en vivo; el `n_ctx` real depende del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reap-Qwen4-27B-A3B-V1-Censored-GGUF | ~27B totales / ~3B activos (poda REAP 0,25) | 400.000 (capado); 1.048.576 nativo del base | Sin benchmarks medidos en este build | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / A3B activos | 1.048.576 | Benchmarks del base no disponibles en la información | Apache-2.0 | Hugging Face |
| Reap-Qwen4-27B-A3B-V1-Uncensored-GGUF (repo hermano) | ~27B totales / ~3B activos | 400.000 (capado) | Sin benchmarks medidos | Apache-2.0 | GGUF en Hugging Face |

La diferencia clave entre el modelo base y esta variante es la poda de expertos (256 → 192 por capa), que reduce parámetros totales y memoria a cambio de un posible impacto en calidad no cuantificado con benchmarks. El repositorio hermano "Uncensored" usa el mismo bake pero elimina la postura de rechazo mediante FSTA.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: la model card advierte que Q2_K colapsó en incoherencia total (comandos fabricados, bucles tangenciales) y que Q3_K_M mostró alucinaciones, confabulación y rechazos no provocados; ambos niveles fueron retirados. Q4_K_M es el suelo de coherencia para esta poda.
- Limitaciones de contexto: el contexto de 400.000 tokens es un capado en metadatos; el `n_ctx` real lo gobierna el hardware. En la rig de referencia el valor cómodo probado es ~200.192 tokens.
- Limitaciones de idioma: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial; no obstante, la variante "Censored" mantiene la postura de rechazo del base, lo que puede limitar su uso en aplicaciones que requieran respuestas sin rechazo.
- Caveat de producción: no es un lanzamiento oficial de Qwen; es una poda comunitaria. Los benchmarks agénticos del base no se re-ejecutaron sobre este build, por lo que las puntuaciones deben tratarse como heredadas. El número de expertos computados debe mantenerse en 8 (`expert_used_count = 8`); no elevarlo. Los ajustes de muestreo verificados (temperature 1.0, top_k 20, top_p 0.95, min_p 0.05, repeat_penalty 1.1) son puntos de partida dependientes del hardware.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano (Uncensored): https://huggingface.co/DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Uncensored-GGUF
- Origen del proyector mmproj: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Paper REAP (Cerebras): https://arxiv.org/abs/2510.13999
