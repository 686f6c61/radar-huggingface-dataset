# maurovidal/parametro-golfo-minigolfo-normuon-v4-ademamix-s101

## Resumen

`maurovidal/parametro-golfo-minigolfo-normuon-v4-ademamix-s101` es un checkpoint de investigación de un modelo de lenguaje tipo GPT de 97.638.912 parámetros (aproximadamente 98M), entrenado sobre 500 millones de tokens con un objetivo de modelado de lenguaje autorregresivo. Lo publica el usuario maurovidal en Hugging Face como parte de una línea de experimentos denominada NorMuon V4, orientada a estudiar optimizadores y estrategias de entrenamiento en modelos pequeños con foco en lenguas peninsulares (español, catalán, gallego y euskera), según se desprende de las métricas BPB desglosadas por idioma que reporta la model card.

El interés de este checkpoint no reside en su capacidad bruta, sino en que documenta una ablación controlada de una sola variable: se sustituye el optimizador auxiliar AdamW (aplicado a embeddings compartidos y parámetros 1D) por AdEMAMix con `beta3=0.998`, `alpha=5.0` y warmup del 25 %, manteniendo intacto el resto del setup (`baseline/model.py`, GPT-98M). El resultado reportado es una mejora de 1,0830 a 1,0752 BPB ponderado en el benchmark `spanislm_bpb_heldout` v1.2 en FP32 con `prefix_token_id=1`.

Es, por tanto, un artefacto de investigación reproducible y de bajo coste computacional, útil para quienes estudian optimizadores alternativos (Muon/NorMuon, AdEMAMix) y su efecto en modelos de menos de 100M de parámetros, más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (referido como `baseline/model.py` GPT-98M) |
| Parametros totales | 97.638.912 (aproximadamente 98M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors; el autor reporta evaluación en FP32) |
| Idiomas soportados | No declarados oficialmente; las métricas de evaluación cubren ES, CA, GL y EU |
| Licencia | Apache-2.0 (según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo GPT con 97.638.912 parámetros, descrita en la model card como `baseline/model.py` GPT-98M "intacto", es decir, sin modificaciones estructurales respecto a la línea base del proyecto. No se detallan en la información disponible el número de capas, dimensión del modelo, número de cabezas de atención ni el mecanismo de atención empleado (por ejemplo, si usa RoPE, atención con sesgo causal estándar o variantes más recientes).

El entrenamiento se realizó sobre 500 millones de tokens y el checkpoint publicado corresponde al paso final `ck_100`. La innovación técnica destacable es la ablación del optimizador auxiliar: en la variante NorMuon V4 de referencia (PR #67, atribuida a `@maarcoscuesta18`, con 1,0830 BPB) se usaba AdamW para los parámetros auxiliares (embedding compartido y parámetros 1D), y en esta versión se sustituye por AdEMAMix con `beta3=0.998`, `alpha=5.0` y un warmup del 25 %. El resto del setup permanece idéntico, lo que convierte al checkpoint en una comparación limpia de una sola variable. No se indica en la información disponible si hubo fases de RLHF, DPO u otro ajuste posterior al preentrenamiento.

## Capacidades

- Generación de texto autorregresiva en el dominio de modelado de lenguaje (perplejidad/BPB), que es la tarea para la que se entrenó y evalúa.
- Cobertura multilingüe evaluada en cuatro lenguas peninsulares: español (ES), catalán (CA), gallego (GL) y euskera (EU), con BPB desglosado por idioma.
- No hay evidencia en la información disponible de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think u otras).
- Al tratarse de un modelo de 98M de parámetros entrenado con 500M de tokens, sus capacidades emergentes son limitadas en comparación con modelos de escala superior.

## Casos de uso

- Investigación de optimizadores: reproducir la comparación entre AdamW auxiliar y AdEMAMix en el mismo setup (GPT-98M, 500M tokens) para validar el efecto de `beta3=0.998` y `alpha=5.0` sobre la BPB ponderada en `spanislm_bpb_heldout` v1.2.
- Evaluación de modelos pequeños en lenguas peninsulares: usar el checkpoint como punto de partida para medir BPB en ES, CA, GL y EU y comparar con la línea base NorMuon V4 (1,0830 BPB) y con otros checkpoints de la misma serie.
- Experimentos académicos de escalado: servir como referencia de bajo coste (menos de 0,5 GB de pesos en safetensors) para estudiar dinámicas de entrenamiento en el régimen de ~100M de parámetros.
- Fine-tuning ligero en tareas concretas de generación de texto en español o catalán, aprovechando que el modelo cabe en una GPU de consumo y que la licencia Apache-2.0 permite uso comercial.
- Prototipado de pipelines de inferencia local: validar integraciones con llama.cpp, Ollama o vLLM (previa conversión a GGUF si se requiere cuantización) en entornos sin GPU dedicada.
- Generación de texto en entornos con restricciones de memoria: al ocupar menos de 0,5 GB en FP32, es viable en CPU o en GPUs de gama baja para tareas de autocompletado o generación corta.
- Reproducibilidad de ablaciones: usar el checkpoint como artefacto de referencia para verificar resultados de PRs relacionados con NorMuon y AdEMAMix en el repositorio del proyecto.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| `spanislm_bpb_heldout` v1.2 (BPB ponderado, FP32, `prefix_token_id=1`) | 1,0752 | Checkpoint `ck_100`, 500M tokens |
| `spanislm_bpb_heldout` ES | 0,9647 | Desglose por idioma |
| `spanislm_bpb_heldout` CA | 1,0739 | Desglose por idioma |
| `spanislm_bpb_heldout` GL | 1,1327 | Desglose por idioma |
| `spanislm_bpb_heldout` EU | 1,2402 | Desglose por idioma |
| NorMuon V4 con AdamW auxiliar (referencia, PR #67) | 1,0830 | Línea base de la ablación |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (97,6M de parámetros × 4 bytes), alrededor de 0,2 GB en FP16/BF16 y menos de 0,1 GB en cuantizaciones de 4 bits, sin contar el overhead del runtime y la caché KV.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requiere A100, H100 ni RTX 4090. Funciona en GPUs de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: el repo solo publica safetensors, por lo que para llama.cpp, Ollama o TGI sería necesaria una conversión previa (por ejemplo, a GGUF). vLLM y TGI pueden cargar safetensors si la arquitectura es compatible con sus implementaciones de GPT.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia muy baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maurovidal/parametro-golfo-minigolfo-normuon-v4-ademamix-s101` | 97,6M | No disponible | 1,0752 BPB ponderado (`spanislm_bpb_heldout` v1.2) | Apache-2.0 | Hugging Face |
| NorMuon V4 con AdamW auxiliar (PR #67, `@maarcoscuesta18`) | ~98M (mismo `baseline/model.py`) | No disponible | 1,0830 BPB ponderado | No disponible | Referenciado en la model card |
| Otros modelos de la serie "minigolfo" de maurovidal | No disponible | No disponible | No disponible | No disponible | Hugging Face (autor maurovidal) |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos externos de la misma categoría (por ejemplo, GPT-2 small, Pythia-70M o TinyLlama); no se han encontrado cifras de benchmarks comparables en el material disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre 500M de tokens de un corpus no detallado, es probable que herede sesgos del dataset; no hay información sobre la composición del corpus.
- Riesgo de alucinación: alto en relación con su escala; con 98M de parámetros y 500M de tokens, la fidelidad factual es limitada y no se recomienda su uso en tareas que requieran precisión factual sin verificación.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; las métricas cubren ES, CA, GL y EU, pero no se declara oficialmente el conjunto de idiomas soportados ni el rendimiento fuera de esas cuatro lenguas.
- Restricciones de licencia: la model card declara Apache-2.0, lo que permite uso comercial con atribución y sin restricciones copyleft; sin embargo, la ficha de Hugging Face no lista la licencia en los metadatos, por lo que conviene verificar el archivo LICENSE en el repo antes de usarlo en producción.
- Caveats para producción: es un checkpoint de investigación (`ck_100` de una ablación), no un modelo afinado para instrucciones ni para chat; no se ha validado su comportamiento en tareas downstream, no hay pipeline declarado en Hugging Face y el repo tiene 0 descargas y 0 likes en el momento de la consulta. No se recomienda su despliegue en producción sin una evaluación propia y sin confirmar la compatibilidad de la arquitectura con los runtimes de inferencia.
- El tamaño del repo es de 0,4 GB, coherente con pesos en FP32, pero no se especifica si el tokenizador está incluido ni qué vocabulario utiliza.

## Enlaces

- Hugging Face: https://huggingface.co/maurovidal/parametro-golfo-minigolfo-normuon-v4-ademamix-s101
- Referencia a la línea base NorMuon V4 con AdamW auxiliar (PR #67, `@maarcoscuesta18`): mencionada en la model card, sin URL directa disponible en la información proporcionada.
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
