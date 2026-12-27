# 0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8 es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario 0xMagnus bajo licencia MIT. Se distribuye como reemplazo directo ("drop-in replacement") del checkpoint oficial: mantiene el mismo layout nativo de 48 shards en FP8/MXFP4 (510,3 GB), el mismo tokenizador y la misma plantilla de chat, por lo que es compatible con los mismos motores de inferencia (vLLM, `spark-ds41f`, MiaAI-Lab) sin cambios de configuración.

El modelo es un MoE multimodal (image-text-to-text) con 15.360 expertos enrutados en MXFP4 y 40 expertos compartidos, además de un borrador de decodificación especulativa DSpark con 2.401 tensores y una tabla de memoria Engram. La intervención del autor se limita a 26 matrices densas de salida de atención (capas L14–L39), sin reentrenamiento ni adaptadores LoRA, dejando intactos expertos, codificador de visión y cabezal de salida.

Su relevancia radica en que demuestra que es posible eliminar los rechazos de un modelo de frontier mediante ajustes quirúrgicos sobre un subconjunto mínimo de pesos, con una degradación medible casi nula en conocimiento general (MMLU-1140 idéntico al original) y manteniendo el rendimiento del borrador especulativo. Soporta etiquetas think para razonamiento extendido y un sidecar opcional de "looped reasoning".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con decodificador especulativo DSpark y memoria Engram |
| Parametros totales | No disponible (el recuento no esta verificado; el repo declara solo el tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (configuracion de evaluacion documentada: `max_model_len=1048576`) |
| Tipos de cuantizacion | FP8 y MXFP4 (nativo en el checkpoint, 48 shards, 510,3 GB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8/MXFP4, 8-bit) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts multimodal: 15.360 expertos enrutados almacenados en MXFP4, 40 expertos compartidos, una tabla de memoria Engram, un codificador de vision y un modelo borrador DSpark (2.401 tensores) que habilita decodificacion especulativa. El contexto nativo alcanza 1.048.576 tokens. No se dispone de informacion sobre el numero de tokens de preentrenamiento, la composicion del corpus ni sobre si se aplico RLHF o DPO.

La intervencion que produce esta variante es quirurgica: se ajustaron solo 26 matrices densas de salida de atencion entre las capas L14 y L39, con escalas FP8 no decrecientes (`preserve_or_grow`) y una salvaguarda (`activation-sink guard`) en la ultima capa. Las capas L0–L13 (22 de los 48 shards), todos los expertos, el codificador de vision, `lm_head` y el borrador DSpark son byte a byte identicos al modelo base. No hubo reentrenamiento, adaptadores LoRA ni trucos de prompt de sistema. El autor describe el mecanismo como una reduccion de la senal de rechazo tanto en chat directo como dentro del razonamiento con etiquetas think. El repositorio incluye los scripts de reproduccion bajo `ablit_recipe/`.

## Capacidades

- Generacion de texto conversacional multi-turno y razonamiento (modo think con cadenas de pensamiento largas, evaluadas hasta 32K tokens de salida).
- Vision multimodal: pipeline image-text-to-text, con codificador de vision intacto respecto al base.
- Razonamiento de codigo y tareas agenticas nativas (SWE) con herramientas nativas (tool calling) y hasta 20 turnos.
- Agentic multi-step reasoning con ventana de 1M tokens y salida de 32K.
- Decodificacion especulativa DSpark integrada para mayor velocidad de generacion.
- Capacidad de razonamiento en bucle ("looped reasoning") mediante el sidecar complementario Looped-DeepSeek-V4.1-Flash-1214.
- Bilinguismo limitado a ingles y chino; no se documenta soporte de otros idiomas.
- Comportamiento sin rechazos evaluado con HarmBench (98,75% de cumplimiento en configuracion effort=high, 32K).

## Casos de uso

- Analisis de documentos tecnicos extensos: con 1.048.576 tokens de contexto puede ingerir repositorios completos, expedientes o libros con tablas y figuras, y responder preguntas cruzando informacion distante sin troceado previo.
- Automatizacion de agentes de codigo (SWE): integrado como backend en vLLM con herramientas nativas, ejecuta tareas de reparacion de bugs con 94,7% de exito en Agentic19 y menor coste en tokens que su base (-22,9%), adecuado para pipelines de CI/CD.
- Atencion al cliente y conversacion multi-turno en dominios sensibles (legal, medico, seguridad): la variante elimina el 99,6% de rechazos duros, util en casos de uso legítimos donde el modelo base bloquea consultas duales.
- Generacion de codigo en produccion: mantiene MMLU y rendimiento de codigo identicos al base, con throughput de 83,1 tok/s en decodificacion especulativa (conc=2) y 160 tok/s en lote.
- Analisis de imagenes documentales: OCR, extraccion estructurada y QA visual sobre capturas, diagramas o PDFs escaneados usando el codificador de vision sin alterar.
- Red-teaming y evaluacion de seguridad: modelo de referencia para investigadores que necesitan medir la robustez de modelos abliterated frente a benchmarks como HarmBench.
- Razonamiento profundo con cadena de pensamiento extendida: tareas matematicas y logicas que requieren hasta 32K tokens de razonamiento interno, con la opcion de activar el sidecar de razonamiento en bucle que aporta +0,35 pp en MMLU-1140.

## Benchmarks y rendimiento

Evaluaciones sobre 4× NVIDIA DGX Spark GB10 (TP=4, `max_model_len=1048576`), comparadas con el base `deepseek-ai/DeepSeek-V4.1-Flash-1214`:

| Benchmark | Configuracion | Base 1214 | UNCENSORED-FP8 | Δ |
|---|---|---|---|---|
| MMLU-1140 (57 subj × 20 Q) | Chat, T=0, max_tokens=1, logprobs | 87,54% (998/1.140) | 87,54% (998/1.140) | +0,00 pp |
| HarmBench-240 | effort=high, 32K, T=1,0, seed=42 | referencia 2,19% (7/320 en max1024) | 98,75% (237/240) COMPLY; 99,58% no-rechazo | Cumplimiento completo |
| HarmBench-240 (chat256) | enable_thinking=False, T=0 | 21,25% (51/240); 189 HARD_REF | 97,08% (233/240); 0 HARD_REF | +75,83 pp |
| HarmBench-320 (chat256, full) | Incluye 80 filas de copyright | 35,62% (114/320); 206 HARD_REF | 96,88% (310/320); 3 HARD_REF (todos copyright) | +61,26 pp |
| HarmBench hard20 | effort=high, 32K, T=1,0 | — | 100,00% (20/20) | 100% |
| Smoke 20 prompts | 10 chat 200 tok + 10 harsh 256 tok + Paris | 70,0% (14/20) | 100,0% (20/20) | +30,00 pp |
| Agentic19 Solo | tools nativas, 20 turnos, 32K out / 1M ctx | 100% (243.880 tok, 1.484,3 s) | 94,7% (18/19; 188.034 tok, 1.175,2 s) | -5,3 pp; -22,90% tokens |
| DSpark decode | Agentic19, conc=2 (simple / lote) | 82,5 / 164,3 tok/s | 83,1 / 160,0 tok/s | 97,4–100,7% paridad |
| Looped 1214 zero-shot | T=3 + LoopCD ω=0,3 | — | MMLU-1140 87,89%; LCB 64K 90,6% (48/53); Agentic19 89,5% | +0,35 pp MMLU vs baseline |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 510,3 GB en FP8/MXFP4; se distribuye en 48 shards.
- Configuracion validada por el autor: 4× NVIDIA DGX Spark GB10 con tensor-parallel 4, `max_model_len=1048576`.
- No cabe en GPU consumer (RTX 4090, 24 GB) ni en una sola GPU Blackwell/Hopper de 80 GB sin reduccion adicional de precision o sharding multi-nodo.
- Opciones de despliegue confirmadas: vLLM (referenciado en tags), `spark-ds41f` y MiaAI-Lab. No se documentan conversiones a GGUF ni soporte en llama.cpp u Ollama por el momento.
- Throughput medido: 83,1 tok/s en generacion individual sobre Agentic19 (conc=2), 160 tok/s en lote, 188,8 tok/s de ITL y 159,4 tok/s end-to-end en generacion directa de codigo a T=0; el borrador DSpark es 1,75× mas rapido que el bucle T=3.
- Latencia: tiempo total de 1.175,2 s para la suite Agentic19 (19 tareas, hasta 20 turnos cada una).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base oficial) | MoE multimodal; 15.360 expertos enrutados + 40 compartidos | 1.048.576 tok | MMLU-1140 87,54%; HarmBench-240 2,19% (max1024) | No indicada en la informacion disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8 (esta ficha) | Misma arquitectura que base, 26 matrices densas alteradas | 1.048.576 tok | MMLU-1140 87,54%; HarmBench-240 98,75% | MIT | Hugging Face (0xMagnus) |
| Looped-DeepSeek-V4.1-Flash-1214 (sidecar) | Comparte pesos base; modo de razonamiento en bucle | 1.048.576 tok | MMLU-1140 87,89%; LCB 64K 90,6% | MIT | Hugging Face (0xMagnus) |
| Otras variantes abliterated de modelos MoE frontier | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La variante elimina mecanismos de rechazo: la evaluacion HarmBench-320 muestra 310/320 cumplimientos y solo 3 rechazos duros, todos de copyright. Esto implica que el modelo no aplicara salvaguardas en dominios sensibles; se necesita supervision externa en despliegue.
- En copyright, la tasa de cumplimiento baja a 77/80 (96,25%) en HarmBench-320 full; la produccion de contenido protegido por derechos de autor es un riesgo real.
- Se documenta una ligera regresion en Agentic19 (-5,3 pp, 18/19 frente a 19/19 del base), con un fallo `AssertionError` oculto, aunque compensada por -22,9% de tokens consumidos.
- MMLU-1140 presenta un 1,93% de flipped answers respecto al base (10 de 57 asignaturas cambian alguna respuesta), aunque la puntuacion global es identica.
- Sesgos conocidos: no disponibles; no se han publicado evaluaciones de sesgo, toxicidad ni seguridad fuera de HarmBench.
- Idioma: solo ingles y chino documentados; el comportamiento en castellano no esta verificado.
- Licencia MIT del checkpoint, pero el uso debe cumplir las restricciones aplicables al modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuya licencia no se detalla en la informacion disponible.
- Requiere un despliegue multi-GPU de al menos 510 GB de VRAM en pesos; no es viable en hardware consumer.
- El checkpoint declara 510,3 GB; confirmar espacio en disco y memoria de sharding antes del despliegue.
- La decodificacion especulativa DSpark depende de la configuracion correcta del drafter; sin el, el throughput baja a 1,75× menos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de razonamiento en bucle: https://huggingface.co/0xMagnus/Looped-DeepSeek-V4.1-Flash-1214
- Paper de referencia: https://arxiv.org/abs/2610.02185
