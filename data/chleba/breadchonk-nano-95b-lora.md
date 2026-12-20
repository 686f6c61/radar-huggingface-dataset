# chleba/breadchonk-nano-95b-lora

## Resumen

`breadchonk-nano-95b-lora` es un adaptador LoRA de PEFT publicado por el usuario chleba sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un ajuste puramente de razonamiento (RLVR, sin pasos de SFT) orientado a mejorar tareas de razonamiento matemático, resolución de restricciones (CSP) y seguimiento de instrucciones en un modelo Mixture-of-Experts de gran tamaño.

El adaptador es extremadamente compacto: 32 matrices de proyección de atención (Global DSA Sparse MQA) con rango r=24 y alfa=48, lo que suma 4.030.464 parámetros entrenables y un fichero `adapter_model.safetensors` de 16 MB en FP32. El bundle incluye además un verificador JEPA contrastivo (`contrastive_jepa_verifier.pt`, 21 MB) entrenado con stop-gradient, pensado para validar trayectorias latentes de razonamiento.

La relevancia de esta ficha es metodológica: el autor documenta un pipeline de RLVR on-policy (Dr. GRPO + DAPO, KL adaptativo, sampling dinámico de grupos activos) sobre 4× NVIDIA CMP 170HX, con resultados medidos en un canario propio de 80 ejemplos. El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que debe tratarse como un experimento de investigación reproducible más que como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con atención DSA Sparse MQA; 32 matrices objetivo en `layers.{5,12,21,30,39,48,57,64}.attention.{wq,wk,wv,wo}` |
| Parametros totales | No disponible para el adaptador; 4.030.464 parámetros entrenables en la LoRA (el modelo base es de 95B totales / A7B activos según su nombre) |
| Parametros activos | No disponible (el modelo base se etiqueta como A7B, 7B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base usa expertos enrutados MXFP4 y matrices BF16 nativas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA PEFT, FP32, 16 MB) + `contrastive_jepa_verifier.pt` (PyTorch, 21 MB) |

## Arquitectura y entrenamiento

El adaptador actúa exclusivamente sobre 8 capas Global DSA Sparse MQA del modelo base, concretamente sobre las proyecciones `wq`, `wk`, `wv` y `wo`. Según la model card, esas proyecciones son 100 % BF16 nativas en el checkpoint base, de modo que el merge se realiza en FP32 (`W_merged = round_bf16(W_base + (α/r) · B @ A)`) sin dequantización ni requantización, y sin tocar los 512 expertos enrutados MXFP4, la torre ViT de visión ni las capas MTP-3. El rango es r=24 con α=48 y se aplican 32 matrices objetivo.

El entrenamiento es RLVR on-policy puro (0 pasos de SFT) con el algoritmo denominado Universal v5.4. Incluye Goldilocks Deadzone Hinge (knee=0,70, cap_pen=-0,35, penalización por etiquetas think sin cerrar), Anti-Loop (-0,20), Dr. GRPO con `std_floor=0,25` y normalización por tokens constantes, DAPO con clipping asimétrico (0,20/0,28), Dynamic Active-Group Sampling, KL adaptativo con `target_kl=0,04` y un Dev Canary Gate cada 2 ciclos que seleccionó `cycle_006` sobre `cycle_008`. El hardware de entrenamiento fueron 4× NVIDIA CMP 170HX (256 GiB HBM2e total) con pipeline paralelo PP4 `[20, 18, 18, 16]`, motor `glm53f-sm80` y autograd MXFP4 en Triton. El bundle incluye un verificador JEPA contrastivo de 8 salidas DSA (`hidden=3072`, `bottleneck=768`, `fiber_rank=24`) con stop-gradient estricto.

## Capacidades

- Razonamiento matemático de nivel competitivo y de investigación: el autor reporta mejoras en `deepmath_frontier` (problemas de dificultad 6,8–9,2 de DeepMath-103K) y en `numina_olympiad`.
- Resolución de problemas de satisfacción de restricciones (CSP) con pistas mínimas, evaluado en `zebra_hard_5x5` con tableros 5×4 y 5×5.
- Seguimiento estricto de instrucciones multi-restricción (`ifeval_rlvr`).
- Inducción de reglas simbólicas en dos etapas (`rule_induction_sym`, cifrados).
- Modo de razonamiento extendido con etiquetas think, con control explícito de bucles de pensamiento (penalización Anti-Loop y métrica `loop_rate`).
- Herencia de capacidades del modelo base (visión ViT y MTP-3) según la model card, aunque el adaptador no las modifica.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en RLVR sobre modelos MoE: el bundle incluye logs completos (`v5_4_metrics.jsonl`) y registros por tarea del canario, lo que permite reproducir el pipeline de entrenamiento y auditar la curva de mejora frente al base.
- Evaluación de técnicas de razonamiento con presupuesto de tokens fijo: los resultados se reportan a presupuestos emparejados de `[1536, 3072]` tokens, útil para comparar métodos de RL sin inflación por truncamiento.
- Resolución de problemas combinatorios con pistas escasas (CSP tipo zebra): el incremento de 80 % a 100 % en `zebra_hard_5x5` lo hace adecuado para prototipos de solucionadores lógicos sobre el modelo base.
- Razonamiento matemático de dificultad alta en pipelines de evaluación interna: el adaptador mejora `deepmath_frontier` de 68 % a 72 % con 25 ejemplos, útil como punto de partida para ajustes específicos de dominio.
- Despliegue con hot-swap de adaptadores: el motor `glm53f-sm80` permite cargar y descargar la LoRA en menos de 0,5 s sin reiniciar, lo que facilita servir variantes de razonamiento en un mismo endpoint.
- Merge sin pérdida para distribución: al residir las 32 proyecciones en un único shard (`consolidated-00001-of-00004.safetensors`), el merge reescribe solo 1 shard y enlaza los 40,33 GiB restantes, lo que simplifica empaquetar una versión standalone (`chleba/breadchonk-nano-95b`).
- Seguimiento de instrucciones con múltiples restricciones: útil para validar que un ajuste de razonamiento no degrada el cumplimiento de formato (en el canario se mantiene en 66,7 %).

## Benchmarks y rendimiento

Resultados del canario propio del autor (`n=80`, greedy `temp=0.0`, presupuestos emparejados `[1536, 3072]`, motor `glm53f-sm80`):

| Metrica / Benchmark | Base NemoChonk-Nano-95B | breadchonk-nano-95b (v1.0 / cycle_006) | Delta vs. base |
|---|---:|---:|---:|
| Precisión global (n=80) | 57,50 % (46/80) | 61,25 % (49/80) | +3,75 % |
| `zebra_hard_5x5` (n=10) | 80,0 % (8/10) | 100,0 % (10/10) | +20,0 % |
| `deepmath_frontier` (n=25) | 68,0 % (17/25) | 72,0 % (18/25) | +4,0 % |
| `ifeval_rlvr` (n=15) | 66,7 % (10/15) | 66,7 % (10/15) | 0,0 % |
| `numina_olympiad` (n=20) | 40,0 % (8/20) | 40,0 % (8/20) | 0,0 % |
| `rule_induction_sym` (n=10) | 30,0 % (3/10) | 30,0 % (3/10) | 0,0 % |
| Tasa de truncamiento | 33,75 % | 33,75 % | 0,0 % |
| Tasa de bucles de pensamiento | 20,00 % | 16,25 % | -3,75 % |
| Tokens medios de finalización | 1.723,3 | 1.702,9 | -20,4 tokens (-1,2 %) |
| Rango efectivo residual medio | 314,87 (c1) | 330,76 (pico) | +15,89 |
| KL medio frente al base congelado | 0,0000 | 0,00080 | Anclaje muy estrecho |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: 16 MB en FP32 más 21 MB del verificador JEPA; el coste real lo determina el modelo base de 95B.
- VRAM para el modelo base: no disponible en la información proporcionada; el merge necesita espacio para los 40,33 GiB enlazados y el shard reescrito.
- GPU de entrenamiento documentadas: 4× NVIDIA CMP 170HX con 256 GiB HBM2e totales en PP4 `[20, 18, 18, 16]`.
- GPU recomendadas para inferencia: no disponible; el autor cita un motor propio `glm53f-sm80` con 301 tok/s, visión y MTP-3.
- Cabe en GPU de consumo: no disponible; un modelo de 95B totales (7B activos) en MXFP4 requiere varios aceleradores o cuantización adicional, dato no confirmado en la información.
- Opciones de despliegue: `glm53f-sm80 serve` con `--lora-dir` (hot-swap vía `/v1/load_lora_adapter` en menos de 0,5 s) y merge standalone con `jepa_rsi/merge_nemochonk_safetensors.py --verify`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 301 tok/s reportados en `glm53f-sm80`; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `breadchonk-nano-95b-lora` | 4,03M entrenables (base 95B/A7B) | No disponible | 61,25 % en canario propio (n=80) | Apache-2.0 | Hugging Face (0 descargas) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales / 7B activos | No disponible | 57,50 % en el mismo canario | No disponible en la información | Hugging Face (modelo base) |
| `chleba/breadchonk-nano-95b` | Modelo fusionado standalone | No disponible | 61,25 % en el mismo canario | Apache-2.0 (según el adaptador) | Hugging Face (merge del adaptador) |

No se dispone de comparativas con modelos de la misma categoría fuera del ecosistema NemoChonk en la información proporcionada.

## Limitaciones y advertencias

- Las métricas provienen de un canario propio de 80 ejemplos con un motor personalizado (`glm53f-sm80`), no de benchmarks públicos independientes; la generalización es incierta.
- La tasa de truncamiento se mantiene en 33,75 % en ambos modelos: un tercio de las respuestas agota el presupuesto de tokens en el canario.
- La tasa de bucles de pensamiento sigue siendo del 16,25 % tras el ajuste.
- `ifeval_rlvr`, `numina_olympiad` y `rule_induction_sym` no muestran mejora alguna (delta 0,0 %), por lo que el ajuste no es uniforme entre dominios.
- El adaptador solo modifica 8 de las capas de atención; no toca los expertos MXFP4, la torre de visión ni las capas MTP-3, de modo que las capacidades heredadas no se han reentrenado.
- El despliegue depende de un motor propietario del autor (`glm53f-sm80`); en la información disponible no se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama.
- Licencia Apache-2.0 declarada en la model card, pero no se detalla la licencia del modelo base (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), dato relevante para uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por terceros.
- Idiomas soportados y riesgo de sesgo: no disponibles en la información proporcionada.

## Enlaces

- [chleba/breadchonk-nano-95b-lora (Hugging Face)](https://huggingface.co/chleba/breadchonk-nano-95b-lora)
- [mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base)](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [chleba/breadchonk-nano-95b (modelo fusionado standalone)](https://huggingface.co/chleba/breadchonk-nano-95b)
