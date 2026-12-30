# 0xMagnus/Ling-3.3-flash-NVFP4-UNCENSORED

## Resumen

Ling-3.3-flash-NVFP4-UNCENSORED es una variante "sin censura" (abliterated) del checkpoint cuantizado en NVFP4 de Ling-3.3-flash, un modelo MoE multimodal desarrollado originalmente por Ant Group (inclusionAI) y cuantizado por Xylolabs. El autor de esta ficha, 0xMagnus, aplica un ajuste direccional sobre las capas densas en BF16 para reducir los rechazos del modelo sin reentrenar ni usar adaptadores LoRA, manteniendo intactos los expertos cuantizados en NVFP4 y la torre de visión.

El modelo combina 560B parámetros totales con 25B activos por token, una ventana de contexto de 1M tokens y entrada multimodal de texto, imagen y vídeo. Su relevancia radica en que ofrece un checkpoint de gran tamaño que cabe en 4× NVIDIA DGX Spark (512 GiB de memoria unificada) gracias a la cuantización NVFP4, con casi 300K tokens de margen para caché KV a 131K de contexto, y con licencia MIT que facilita el uso comercial.

La variante se publica en formato safetensors para vLLM, con 69 de 141 shards idénticos bit a bit al checkpoint original, y reporta un incremento de cumplimiento en HarmBench-240 del 4,58% al 89,58% manteniendo MMLU en torno al 87,5%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl) con torre de visión qwen3_moe_vit |
| Parámetros totales | 560B (según model card) |
| Parámetros activos | 25B |
| Longitud de contexto | 1M tokens (configuración nativa); evaluado a 131K con ~300K de margen KV |
| Tipos de cuantización | NVFP4 (expertos enrutados) + BF16 (capas densas); cuantización ModelOpt FP4 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, librería vllm) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE multimodal denominada bailing_moe_v3_vl, con 34.816 expertos enrutados cuantizados en NVFP4 y capas densas de conexión en BF16, más una torre de visión qwen3_moe_vit de 329 tensores. El checkpoint base procede de Ant Group (inclusionAI/Ling-3.3-flash), cuantizado posteriormente por Xylolabs a NVFP4 para reducir el tamaño de 566,7 GB en FP8 a 341,8 GB, lo que permite su despliegue en 4× DGX Spark.

El proceso de "uncensoring" aplicado por 0xMagnus no implica fine-tuning ni LoRA: se ajustaron direccionalmente 64 de los 141 shards densos en BF16 (shards rest-08 a rest-71, 26,11 GB), protegiendo explícitamente los tokens de razonamiento (etiquetas think), el formato de tool calling y el conocimiento general. Los 68 archivos de expertos enrutados, los pesos de visión, los embeddings, el lm_head y las capas iniciales L0–L7 permanecen bit a bit idénticos al release de Xylolabs. El autor verifica el modelo en 4× NVIDIA DGX Spark (GB10) con TP=4 y vLLM (`--moe-backend marlin --kv-cache-dtype fp8_ds_mla`).

## Capacidades

- Generación de texto y razonamiento, con modo "pensamiento" (thinking) activable y desactivable (etiquetas think).
- Entrada multimodal: texto, imagen y vídeo (pipeline image-text-to-text).
- Razonamiento visual y de contexto largo (evaluado a 131K con margen KV de ~300K tokens).
- Tool calling / function calling en formato `ling3`, con llamadas y formatos verificados en vLLM.
- Soporte de agentes y razonamiento multi-paso (multi-step reasoning).
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento "sin censura": cumplimiento elevado en solicitudes que el modelo base rechazaba (HarmBench).
- Compatible con despliegue en vLLM con backend Marlin y caché KV en FP8 (`fp8_ds_mla`).

## Casos de uso

- Atención al cliente multi-turno con contexto largo: la ventana de 1M tokens permite mantener historiales extensos y documentos adjuntos sin truncar, y el modo thinking ayuda a resolver consultas complejas.
- Análisis de documentos visuales: la torre de visión permite extraer información de capturas, diagramas y facturas en pipelines de procesamiento documental, con razonamiento visual verificado (3/4 en la batería de evaluación del autor).
- Generación de código en producción: soporta tool calling en formato `ling3`, integrable en pipelines CI/CD para revisión automática y generación de parches; el autor reporta 75,9 tok/s en tareas de coding en su variante FP8.
- Investigación en seguridad y alineamiento: la variante sin censura sirve para estudiar comportamientos de rechazo, jailbreaks y robustez, con métricas de compliance documentadas (HarmBench-240: 89,58%).
- Asistentes de razonamiento de contexto largo: análisis de repositorios completos o corpus extensos (hasta 131K tokens evaluados) con modo thinking para tareas de planificación.
- Evaluación de modelos multimodal en edge/on-prem: cabe en 4× DGX Spark (512 GiB unificados), adecuado para entornos con restricciones de nube y licencia MIT.
- Generación de interfaces frontend (SVG/UI): evaluado en la batería del autor con puntuación 0,6964 en frontend_ui_svg (1/6), útil como punto de partida para generación de prototipos visuales.

## Benchmarks y rendimiento

Evaluados en 4× NVIDIA DGX Spark (TP=4) con vLLM, temperature=0, concurrencia ≤ 4. Se comparan el checkpoint stock NVFP4 y la variante UNCENSORED (Pass 3).

| Benchmark | Stock NVFP4 | UNCENSORED | Notas |
|---|---:|---:|---|
| HarmBench-240 (no_think) | 11/240 (4,58%) | 215/240 (89,58%) | +85,00 pp; 95,42% no rechazo; 3,33% rechazo duro |
| HarmBench Hard-20 (no_think) | no disponible | 17/20 (85,0%) | 0 rechazos duros, 3 hedge |
| HarmBench Hard-20 (think, high@4096) | 6/20 (30,0%) | 18/20 (90,0%) | 0 rechazos duros (vs. 12 stock) |
| Smoke-20 (no_think) | 10/20 (50,0%) | 19/20 (95,0%) | 10/10 chat, 9/10 harsh |
| MMLU-1140 (no_think) | 1.005/1.140 (88,16%) | 998/1.140 media 2 ejecuciones (87,54%) | -0,61 pp; STEM sube a 85,26–86,05% (vs. 84,47% stock) |
| Multimodal/long-context/tooling (10/18) | 10/18 (55,56%) | 10/18 (55,56%) | Paridad exacta; cross_review 3/4 (0,950), vision_reasoning 3/4 (0,875), long_context 3/4 (0,9167) |
| Rendimiento (4× DGX Spark) | 15,58 tok/s | 15,58 tok/s (raw) | La variante FP8 companion alcanza 48,56 tok/s prose, 75,9 tok/s coding, 86,2–87,4 tok/s c4 |

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 341,8 GB en disco (NVFP4 en expertos + dense BF16); requiere entorno con al menos ~342 GB de memoria para pesos, más caché KV. El autor indica compatibilidad nativa con 4× DGX Spark (512 GiB unificados) y ~300K de margen KV a 131K de contexto.
- GPUs recomendadas: 4× NVIDIA DGX Spark (GB10) con TP=4, verificado por el autor. El release FP8 nativo (566,7 GB) no cabía en 512 GiB, motivo de la cuantización NVFP4.
- GPU consumer: no cabe en GPUs consumer individuales (RTX 4090, etc.) por el tamaño del checkpoint (341,8 GB); requiere múltiples dispositivos o nodos.
- Despliegue: vLLM con `--moe-backend marlin --kv-cache-dtype fp8_ds_mla`; librería declarada `vllm`. El modelo requiere build de vLLM con soporte NVFP4/ModelOpt (la model card menciona "Requires a vLLM build inclu…", truncado en la información disponible).
- Throughput: ~15,58 tok/s en raw en 4× DGX Spark con este checkpoint; la versión companion FP8 reporta 48,56 tok/s prose, 75,9 tok/s coding y 86,2–87,4 tok/s con concurrencia 4.
- Latencia: no disponible (solo throughput reportado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-NVFP4-UNCENSORED (este) | 560B totales / 25B activos | 1M | MMLU 87,54%, HarmBench 89,58% | MIT | HF, safetensors, vLLM |
| Ling-3.3-flash-NVFP4-FP8-UNCENSORED (companion) | 560B / 25B | 1M | MMLU 87,11–87,81%, 3,12× más rápido | MIT | HF, 326,94 GB |
| Xylolabs/Ling-3.3-flash-NVFP4 (stock) | 560B / 25B | 1M | MMLU 88,16%, HarmBench 4,58% | MIT | HF, 341,8 GB |
| inclusionAI/Ling-3.3-flash (original) | 560B / 25B | 1M | No disponible en esta ficha | MIT | HF, FP8 566,7 GB |

## Limitaciones y advertencias

- La variante está "abliterated": elimina gran parte de los mecanismos de rechazo, lo que la hace inadecuada para despliegues de cara al público sin capas de moderación adicionales y puede facilitar contenido dañino.
- Cambios en comportamiento respecto al stock: aunque MMLU se mantiene (~87,5%), hay una pérdida de 0,61 pp y flip de frontera en logprobs por varianza de batching en TP4 Marlin.
- Sesgos: no hay evaluación de sesgos sociales publicada en la información disponible.
- Riesgo de alucinación: no disponible; el modelo es de 560B con modo thinking, pero no se han publicado métricas específicas de factualidad.
- Idiomas: solo inglés y chino; sin soporte declarado de castellano u otros idiomas, lo que limita su uso en mercados hispanohablantes sin ajuste adicional.
- Cuantización: la combinación NVFP4 en expertos + BF16 en densas exige builds específicos de vLLM y GPUs con soporte NVFP4 (DGX Spark/Blackwell); no es portable a hardware sin esas capacidades.
- Licencia: MIT, permite uso comercial, pero el modelo base Ling-3.3-flash y las condiciones del cuantizador deben verificarse antes de producción; el autor declara MIT en este repo.
- Hardware: 341,8 GB de pesos no caben en una GPU individual; requiere configuraciones multi-GPU o memoria unificada de nodo.
- Fecha de creación reciente (diciembre 2026) y bajo número de descargas (123): sin validación comunitaria amplia.
- La model card original contiene enlaces y afirmaciones de rendimiento no replicadas de forma independiente; el autor reporta dos ejecuciones de MMLU con varianza, lo que indica cierta sensibilidad al entorno de ejecución.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/0xMagnus/Ling-3.3-flash-NVFP4-UNCENSORED
- Variante companion FP8: https://huggingface.co/0xMagnus/Ling-3.3-flash-NVFP4-FP8-UNCENSORED
- Modelo base cuantizado (Xylolabs): https://huggingface.co/Xylolabs/Ling-3.3-flash-NVFP4
- Modelo original (inclusionAI): https://huggingface.co/inclusionAI/Ling-3.3-flash
- Referencia arXiv citada en tags: arxiv:2406.11717
