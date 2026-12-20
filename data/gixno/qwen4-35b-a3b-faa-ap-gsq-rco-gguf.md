# gixno/Qwen4-35B-A3B-FAA-AP-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-FAA-AP (GSQ-RCO Q4_K_S GGUF) es un ajuste fino especializado del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario gixno bajo licencia Apache 2.0. El modelo está entrenado sobre el dataset gixno/faa-ap-study-qa (11.607 ejemplos de entrenamiento, 671 de validación, 718 de test y 200 de evaluación) para preparar el examen FAA Airframe & Powerplant (A&P) Mechanic, cubriendo las áreas General, Airframe y Powerplant, la AC 43.13-1B y las regulaciones 14 CFR.

El ajuste se realizó con Unsloth Packed QLoRA (r=16, alpha=16, 14,25 M parámetros entrenables, BF16, loss solo sobre respuestas) y se distribuye como GGUF cuantizado con un esquema no uniforme GSQ-RCO Q4_K_S de 4,50 bpw (20,92 GB en total, 19,42 GB en GPU). El modelo base tiene 35B parámetros totales con 3B activos en arquitectura MoE y una tabla de n-gramas de 20,5B.

Su relevancia radica en ser un ejemplo de ajuste fino de dominio muy acotado (aviación y mantenimiento aeronáutico) sobre un modelo MoE grande, con una evaluación interna sobre un split reservado que reporta 30/30 en MCQ escrito y 30/30 en tasa de citación de manuales y regulaciones FAA. Se distribuye además un adaptador LoRA F16 en GGUF de 40,3 MB reutilizable con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, con capas de atención y Gated DeltaNet; incluye cabeza MTP de decodificación especulativa) |
| Parametros totales | 35B (según model card del base: 35B total / 3B activos MoE + 20,5B de tabla de n-gramas) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO Q4_K_S (4,50 bpw); tensores ajustados fusionados en Q8_0 / BF16; LoRA F16 aparte |
| Idiomas soportados | en (inglés, según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shard 1 de 2, 20,92 GB) + LoRA F16 GGUF (40,3 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35B parámetros totales con 3B activos por token, capas de atención y Gated DeltaNet, 256 expertos enrutados y una cabeza MTP (multi-token prediction) para decodificación especulativa en el bloque `blk.40`. Adicionalmente, el modelo base incorpora una tabla de n-gramas de 20,5B parámetros que se carga como shard 2 de 2 (BF16 de 40,96 GB o Q8_0 de 21,76 GB) y se mapea en memoria desde SSD sin coste de VRAM.

El ajuste se hizo con Unsloth Packed QLoRA (r=16, alpha=16, 14,25 M parámetros entrenables, BF16, response-only loss) exclusivamente sobre las capas de atención y Gated DeltaNet (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`), con 130 pares de adaptadores que mapean a 100 tensores GGUF. Los 256 expertos enrutados, los expertos compartidos, `output.weight`, `token_embd.weight` y la cabeza MTP permanecieron congelados. El entrenamiento duró 1 época completa (11.607 ejemplos empaquetados en 1.807 filas, 603 pasos de optimizador, LR coseno 2e-4, `adamw_8bit`, ~26 minutos en 1× NVIDIA A100-SXM4-40GB). La pérdida de validación mínima fue 0,9157 en el paso 200 (época 0,33) y terminó en 0,9343 en el paso 600 (época 1,00).

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas técnicas de aviación (FAA A&P: General, Airframe, Powerplant).
- Explicaciones técnicas con citación de manuales y regulaciones FAA (handbooks, AC 43.13-1B, 14 CFR).
- Modo de razonamiento directo / no-thinking (`--reasoning-effort off` / `enable_thinking=False`), que es el modo con el que se entrenó el SFT.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: adaptador LoRA F16 GGUF independiente (40,3 MB) aplicable con `--lora` sobre cualquier GGUF de Qwen4-35B-A3B.
- Cabeza MTP de decodificación especulativa heredada del base (bloque `blk.40`).

## Casos de uso

- Preparación del examen FAA A&P para mecánicos: el modelo responde preguntas tipo test (MCQ) y orales sobre General, Airframe y Powerplant, citando el handbook o la regulación correspondiente, lo que permite usarlo como banco de estudio interactivo.
- Simulacros de examen oral: se le pueden plantear preguntas abiertas de inspección, tolerancias y procedimientos, y el modelo devuelve explicaciones concisas orientadas a seguridad con referencia a la fuente FAA.
- Asistente de consulta de la AC 43.13-1B y 14 CFR: útil para localizar la sección aplicable a una operación de mantenimiento concreta antes de consultar el manual oficial.
- Formación interna de talleres y escuelas de aviación: despliegue local con llama.cpp/llama-server para alumnos que necesitan respuestas en inglés sin depender de servicios en la nube.
- Generación de material de estudio: a partir de un tema (por ejemplo, sistemas hidráulicos o tren de aterrizaje), el modelo produce preguntas y respuestas coherentes con el temario FAA.
- Integración en pipelines de evaluación educativa: el adaptador LoRA F16 permite superponer el ajuste sobre el base Qwen4-35B-A3B en un servidor llama.cpp existente sin duplicar los pesos completos.
- Verificación cruzada de conceptos: como apoyo para redactar notas de repaso que luego se contrastan con los manuales del fabricante y el TCDS.

## Benchmarks y rendimiento

Evaluación sobre el split `eval_benchmark` reservado de gixno/faa-ap-study-qa, en modo determinista (`do_sample=False`, `enable_thinking=False`):

| Metrica | Resultado |
|---|---|
| Precisión en MCQ escrito (n = 30) | 30 / 30 (100,0 %) |
| Tasa de citación de handbook / regulación FAA (n = 30) | 30 / 30 (100,0 %) |
| Precisión técnica oral / práctica | Explicaciones claras, concisas y centradas en seguridad, con citas a manuales FAA |

Pérdidas de entrenamiento y validación (extracto):

| Paso | Época | Training loss | Validation loss |
|---:|---:|---:|---:|
| 100 | 0,17 | 0,8736 | 0,9241 |
| 200 | 0,33 | 0,8063 | 0,9157 |
| 300 | 0,50 | 0,7561 | 0,9301 |
| 400 | 0,66 | 0,7718 | 0,9334 |
| 500 | 0,83 | 0,7722 | 0,9373 |
| 600 | 1,00 | 0,7867 | 0,9343 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,42 GB en GPU según la model card para el shard Q4_K_S (4,50 bpw). A esto se suma la tabla de n-gramas como shard 2, que se mapea en memoria desde SSD sin coste de VRAM (40,96 GB en BF16 o 21,76 GB en Q8_0 en disco).
- GPU recomendadas: A100-SXM4-40GB fue la usada para el entrenamiento; para inferencia, cualquier GPU con ≥24 GB de VRAM (RTX 3090/4090, A10, L4, L40S, A100, H100) debería poder cargar el shard en GPU con `-ngl 99`.
- Cabe en consumer GPU: sí, en RTX 3090/4090 (24 GB) y en GPUs de 32 GB o más; en GPUs de 16 GB habría que descargar capas a CPU o reducir el contexto, aunque la model card no documenta ese escenario.
- Opciones de despliegue: llama.cpp / llama-server (documentado en la model card con `-ngl 99 --reasoning-effort off`), y el adaptador LoRA F16 con `--lora`. No se documentan otras opciones (vLLM, Ollama, TGI).
- Latencia y throughput estimados: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FAA-AP (GSQ-RCO Q4_K_S) | 35B totales / 3B activos (MoE) + tabla n-gramas 20,5B | no disponible | 30/30 MCQ y 30/30 citación en eval_benchmark propio (n = 30) | Apache 2.0 | GGUF en HF, 706 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) + tabla n-gramas 20,5B | no disponible | no disponible en la información proporcionada | Apache 2.0 | HF |
| gixno/qwen4-35b-a3b-faa-ap-lora | LoRA r=16 (14,25 M entrenables) sobre el base | heredado del base (no disponible) | no disponible | Apache 2.0 | HF (adaptador PEFT) |

No se han identificado en la información disponible otros modelos comparables de dominio FAA A&P.

## Limitaciones y advertencias

- Aviso de seguridad y regulatorio del autor: es una ayuda de estudio educativa. Las tolerancias, pares de apriete, intervalos de inspección y procedimientos de mantenimiento deben verificarse siempre contra los manuales del fabricante, los TCDS y las ADs vigentes de la FAA antes de realizar mantenimiento real.
- Riesgo de alucinación en cifras técnicas concretas (tolerancias, torques, números de regulación), especialmente fuera del dominio del dataset de entrenamiento.
- Evaluación muy pequeña (n = 30) y sobre un split propio del dataset; los resultados del 100 % no son extrapolables a un examen real ni a preguntas fuera de distribución.
- Idiomas: solo inglés según la model card; el rendimiento en castellano no está documentado.
- Longitud de contexto: no disponible, lo que impide planificar usos con documentos largos.
- La distribución requiere descargar el shard 2 (tabla de n-gramas) desde ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF y enlazarlo como `00002-of-00002`; sin ese paso el modelo no funciona correctamente.
- El modo de razonamiento debe ir desactivado (`--reasoning-effort off`) para coincidir con el entrenamiento SFT; activarlo puede degradar la calidad de las respuestas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantía sobre la exactitud técnica del contenido.
- El modelo está especializado en un dominio muy estrecho; para tareas generales conviene usar el base Qwen4-35B-A3B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gixno/Qwen4-35B-A3B-FAA-AP-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA PEFT: https://huggingface.co/gixno/qwen4-35b-a3b-faa-ap-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/gixno/faa-ap-study-qa
- Tabla de n-gramas GSQ-RCO de Qwen4-35B-A3B (shard 2): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
