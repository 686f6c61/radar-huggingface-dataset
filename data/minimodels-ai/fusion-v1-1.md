# minimodels-ai/fusion-v1.1

## Resumen
Minimodels Fusion v1.1 es un adaptador LoRA de rango 32 (244.858.880 parametros, un 0,783 % del backbone) junto con una cabeza de lectura lineal FP32 anclada (`readout.safetensors`, forma [255, 5376], 1.370.880 parametros) entrenado sobre el modelo base `minimodels-ai/minimodels-fusion`. Lo desarrolla el usuario `minimodels-ai` y esta concebido como un "decision model" del tipo "system one" (etiquetas `decision-model`, `system-one`) que, en lugar de generar texto libre, resuelve tareas de clasificacion sobre un vocabulario cerrado de etiquetas (`karpo-blocks-v1`).

El modelo base es un merge BF16 de dos ajustes finos de `google/gemma-4-31B-it`: `MachinePulseAI/karpo-decision-31B` y el delta de baja graduacion derivado de `PelaAI/KnowLine-31B-Gen2` presente en `tardellirs/duumvir-decider`. Por tanto, la arquitectura subyacente es la de un transformer decoder con torre de vision congelada; el adaptador solo toca las capas lineales `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` del `language_model`.

Su relevancia es metodologica y de evaluacion: segun la model card, con el merge WiSE-FT α = 0,75 evaluado en BF16 con Skyfall 1.1.37 sobre el conjunto S1MB `english-v1`, alcanza el puesto 1 de 221 (90,23 Borda) frente a 220 modelos publicados en `hotchpotch/s1mb-result`. El repositorio ocupa 1,0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Gemma-4-31B) con torre de vision congelada; adaptador LoRA de rango 32 sobre capas lineales del `language_model` mas cabeza de lectura lineal anclada |
| Parametros totales | 31.274.457.392 (fusionados con el base): 31.273.086.512 de backbone (excluidos 2.364 elementos en 62 buffers registrados de Gemma) + 1.370.880 de la cabeza FP32; el adaptador LoRA por si solo tiene 244.858.880 |
| Parametros activos | 29.841.578.288 (excluye `embed_tokens` [262144, 5376] = 1.409.286.144 y la tabla de posiciones del `patch_embedder` [2, 10240, 1152] = 23.592.960) |
| Longitud de contexto | No disponible como ventana nominal; entrenamiento con atencion completa `bos_sink` y ventana deslizante causal de 1024 tokens (`window = 1024`) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32: LoRA y `readout.safetensors`); la evaluacion se realizo en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA (`peft_lora/adapter_model.safetensors`, 820 tensores) y cabeza `readout.safetensors`; libreria `peft`; `safetensors` |

Detalles adicionales del adaptador: `r = 32`, `α = 64`, `dropout = 0,05`, aplicado sobre 410 lineales del `language_model`; configuracion PEFT 0,22,0 con `base_model_name_or_path` a `null` y con la nota de cargarlo sobre `minimodels-ai/minimodels-fusion` en el commit `4d58c591dc782875e669dab56a757f83a4697f4f`.

## Arquitectura y entrenamiento
El modelo parte de `minimodels-ai/minimodels-fusion`, un merge en un unico modelo BF16 con la formula `W_fused = W_karpo + 0,40 * (B @ A)`, que combina `MachinePulseAI/karpo-decision-31B` y el delta de baja graduacion de `tardellirs/duumvir-decider`, derivado a su vez de `PelaAI/KnowLine-31B-Gen2`. Utiliza la plantilla exacta de prompt `karpo-blocks-v1`, atencion completa con mecanismo `bos_sink` y ventana deslizante causal de 1024 tokens, y un `softcap` de la forma `tanh(z / 30) * 30`.

El entrenamiento combina un LoRA en BF16 conjunto (r=32, α=64, dropout=0,05, `lr = 8e-6`, solo `language_model`) y una cabeza de lectura en FP32 anclada (`readout_lr = 5e-5`, termino L2 de 1e-2 hacia la cabeza base). Se ejecutaron 320 pasos sobre 17.256 filas muestreadas, con 428 filas de dev OOD. La seleccion del checkpoint se hizo sobre `ood_dev_real_gated_winner.jsonl`, disjunto del test de S1MB: en el paso 0 la metrica `comp` era 0,53855 y en el paso 320, seleccionado, 0,65384 (con `choice_acc = 0,86730`, `noul_brier = 0,10231`, `noul_ba = 0,81875`, `score_mae_mean = 0,15281`, `score_mae_l1med = 0,14451` y temperaturas ajustadas al OOD `{choice: 1.25, noul: 1.25, score: 0.5}`). La evaluacion final usa WiSE-FT con α = 0,75 (escalado del LoRA multiplicado por 0,75 e interpolacion lineal de la cabeza) y `--no-noul-gate` (`noul_gate = 0,0`). No se documentan datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO.

## Capacidades
- Clasificacion de texto sobre un espacio cerrado de etiquetas (`karpo-blocks-v1`), con 255 clases en la cabeza de lectura.
- Salidas estructuradas de decision: prediccion de eleccion (`choice`), probabilidad `noul` (`noul_brier`, `noul_ba`) y puntuaciones continuas (`score_mae`).
- Modelo "system one": respuesta rapida ante decisiones acotadas en lugar de generacion libre.
- Capacidad multimodal latente por la torre de vision heredada, aunque declarada como congelada durante el ajuste y no documentada como funcional en este adaptador.
- Multi-turno y tool calling: no documentado.
- Capacidades de agentes y razonamiento multi-paso: no documentado (el modelo esta orientado a decisiones de un solo turno).
- Multilingue: no; solo ingles.

## Casos de uso
- Clasificacion automatica de tickets de soporte en categorias fijas: la cabeza de 255 etiquetas permite mapear cada input a una de las clases predefinidas con una unica pasada, util en triaje de alto volumen.
- Moderacion de contenido con umbral configurable: la salida `noul` con `noul_brier` y `noul_ba` sirve para decidir entre permitir y bloquear con una probabildad calibrada mediante temperaturas.
- Enrutado de peticiones en un sistema multi-modelo: el adaptador decide a que rama o herramienta enviar cada consulta, evitando coste de generacion generativa.
- Puntuacion y priorizacion de leads o solicitudes: la cabecera de `score` con `score_mae` permite ordenar colas de trabajo sin generar texto explicativo.
- Evaluacion comparativa de modelos de decidibilidad: el checkpoint sirve como referencia en el benchmark S1MB `english-v1`, util para investigadores que replican comparativas en modelos de 31B.
- Preprocesado de datos en pipelines de anotacion: asignar automaticamente etiquetas de un vocabulario cerrado antes de una revision humana, con temperatura fija `T = 1.5` y modo `score_mode="auto"`.
- Investigacion sobre merges y adaptadores: la receta reproducible de WiSE-FT α = 0,75 permite comparar el efecto de la interpolacion de readout y del escalado del LoRA frente al merge completo.

## Benchmarks y rendimiento

| Metrica | Base (paso 0) | Seleccionado (paso 320) |
|---|---|---|
| `comp` (OOD dev) | 0,53855 | 0,65384 |
| `choice_acc` | 0,87204 | 0,86730 |
| `noul_brier` | 0,14699 | 0,10231 |
| `noul_ba` | 0,76111 | 0,81875 |
| `score_mae_mean` | 0,17067 | 0,15281 |
| `score_mae_l1med` | 0,16772 | 0,14451 |

Resultado en S1MB `english-v1` (137 de 137 filas, 0 errores): puesto 1 de 221 con 90,23 Borda, comparado contra 220 modelos publicados completos en `hotchpotch/s1mb-result` (commit `f16c37adbd23337b6b5a4782feb8207f547a88c0`, 2026-12-09). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; al usar el backbone de 31B en BF16, el modelo completo ronda los 62 GB de pesos antes de overhead de activaciones y KV-cache, por lo que no cabe en GPU de consumo sin cuantizar y no se publican pesos cuantizados.
- GPU recomendadas (inferencia): A100 80 GB, H100 80 GB o configuraciones multi-GPU equivalentes para BF16; no se documenta soporte en GPU de consumo como RTX 4090 sin cuantizacion adicional.
- Opciones de despliegue: no documentadas. La model card solo muestra carga con `transformers` (`AutoModelForCausalLM`) y `peft` (`PeftModel`, `merge_and_unload`) y lectura de `readout.safetensors` con `safetensors`. No hay referencias a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Se requiere aplicar el merge WiSE-FT α = 0,75 manualmente para reproducir los resultados evaluados; sin ello el rendimiento no coincide con el publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-ai/fusion-v1.1 | 31,27B totales (244.858.880 en LoRA) | No disponible; ventana de 1024 en entrenamiento | Puesto 1/221, 90,23 Borda en S1MB `english-v1` | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| minimodels-ai/minimodels-fusion | 31,27B | No disponible | Base de la comparativa S1MB | Apache 2.0 | Hugging Face |
| MachinePulseAI/karpo-decision-31B | 31B | No disponible | Uno de los padres del merge; resultados no incluidos en la comparativa | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | 31B | No disponible | Modelo instructor base de toda la linea; no evaluado aqui en S1MB | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables fuera del ranking agregado de S1MB.

## Limitaciones y advertencias
- Solo soporta ingles; cualquier entrada en otro idioma queda fuera del ambito declarado.
- No es un modelo generativo de proposito general: produce decision sobre 255 etiquetas `karpo-blocks-v1` y puntuaciones; usarlo como chat o para generar texto no es su funcion.
- El adaptador no incluye copia del backbone: es obligatorio cargar `minimodels-ai/minimodels-fusion` en el commit exacto `4d58c591dc782875e669dab56a757f83a4697f4f`; el `adapter_config.json` tiene `base_model_name_or_path` a `null`.
- Los resultados publicados dependen de una configuracion especifica (WiSE-FT α = 0,75, BF16, Skyfall 1.1.37, `--decision-head-readout --no-noul-gate`, temperaturas 1.5); reproducir sin ese pipeline da metricas distintas.
- La seleccion de checkpoint se hizo sobre un conjunto dev OOD de 428 filas, por lo que los numeros de seleccion tienen varianza alta y no equivalen a medicion independiente.
- Sesgos conocidos: no se documentan sesgos especificos; al heredar el backbone de Gemma-4-31B y los ajustes de terceros, arrastra los de su linaje.
- Riesgo de alucinacion: reducido al ser una clasificacion en espacio cerrado, pero persiste en la asignacion de etiqueta cuando la entrada cae fuera de la distribucion de entrenamiento (evidenciado por la caida de `choice_acc` al pasar de 0,87204 a 0,86730 tras ajuste OOD).
- Uso comercial: permitido por Apache 2.0, pero conviene verificar las atribuciones de `NOTICES.md` sobre los modelos de origen.
- En produccion: el modelo ocupa 1,0 GB en el repo (solo adaptador y readout) pero exige desplegar un backbone de 31B en BF16, con el coste de memoria y latencia correspondiente; no hay cuantizaciones oficiales ni soporte documentado en motores de inferencia de alto rendimiento.
- El repositorio presenta 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que carece de validacion comunitaria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/minimodels-ai/fusion-v1.1
- Modelo base `minimodels-ai/minimodels-fusion`: https://huggingface.co/minimodels-ai/minimodels-fusion
- `MachinePulseAI/karpo-decision-31B`: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- `tardellirs/duumvir-decider`: https://huggingface.co/tardellirs/duumvir-decider
- `PelaAI/KnowLine-31B-Gen2`: https://huggingface.co/PelaAI/KnowLine-31B-Gen2
- `google/gemma-4-31B-it`: https://huggingface.co/google/gemma-4-31B-it
- Conjunto de resultados S1MB: https://huggingface.co/datasets/hotchpotch/s1mb-result (commit `f16c37adbd23337b6b5a4782feb8207f547a88c0`)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
