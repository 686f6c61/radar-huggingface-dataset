# gixno/Qwen4-35B-A3B-FAA-AP-v1-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-FAA-AP-v1-GSQ-RCO-GGUF es un ajuste fino (fine-tune) de dominio del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario gixno, orientado a la preparacion del examen de mecanico de aviacion FAA Airframe & Powerplant (A&P). El entrenamiento se realizo mediante SFT con Unsloth Packed QLoRA sobre el conjunto de datos gixno/faa-ap-study-qa, que cubre las materias General, Airframe, Powerplant, la circular AC 43.13-1B y las regulaciones 14 CFR.

El modelo se distribuye en formato GGUF cuantizado con el esquema no uniforme GSQ-RCO Q4_K_S (4,50 bpw, 20,92 GB totales), pensado para ejecutarse en llama.cpp junto con una tabla n-gram compartida del modelo base. La arquitectura subyacente es un transformer MoE de 35B parametros totales con 3B activos, e incluye una cabeza de decodificacion especulativa MTP que permanece congelada respecto al modelo base.

Su relevancia radica en que demuestra un flujo completo de especializacion de bajo coste (LoRA de 14,25M parametros entrenables, ~26 minutos en una A100 40GB) sobre un modelo MoE grande, manteniendo la licencia Apache 2.0 y ofreciendo tanto el modelo fusionado como un adaptador LoRA F16 independiente de 40,3 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con capas de atencion y Gated DeltaNet; incluye cabeza MTP de decodificacion especulativa |
| Parametros totales | 35B (segun el nombre del modelo base; dato no verificado en la informacion disponible) |
| Parametros activos | 3B (segun el nombre del modelo base; dato no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO Q4_K_S (4,50 bpw, no uniforme); adaptador LoRA en F16; tabla n-gram compartida en BF16 o Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo fusionado en 2 shards + adaptador LoRA GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos que combina capas de atencion clasica con capas Gated DeltaNet, e incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa. Segun la model card, el modelo base incorpora ademas una tabla n-gram de 20,5B, distribuida por separado en el repositorio ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF y necesaria para ejecutar el GGUF.

El ajuste fino se realizo con Unsloth Packed QLoRA (r=16, alpha=16, 14,25M parametros entrenables, BF16, loss solo sobre respuestas) durante 1 epoca completa sobre 11.607 ejemplos empaquetados en 1.807 filas y 603 pasos de optimizador, con LR coseno de 2e-4 y adamw_8bit, en aproximadamente 26 minutos sobre una NVIDIA A100-SXM4-40GB. Los adaptadores se aplicaron exclusivamente a las capas de atencion y Gated DeltaNet (q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, out_proj; 130 pares de adaptadores que mapean a 100 tensores GGUF). Los 256 expertos enrutados (ffn_gate_exps, ffn_up_exps, ffn_down_exps), los expertos compartidos, output.weight, token_embd.weight y la cabeza MTP (blk.40) permanecieron congelados. En la cuantizacion GSQ-RCO Q4_K_S final, los 100 tensores ajustados se fusionaron in-place en precision Q8_0/BF16, preservando la cuantizacion no uniforme de los expertos y la capa MTP.

La perdida de validacion minimo fue 0,9157 en el paso 200 (epoca 0,33) y la perdida de entrenamiento final fue 0,7867 en el paso 600.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas sobre el examen FAA A&P (General, Airframe, Powerplant).
- Razonamiento tecnico orientado a procedimientos de mantenimiento aeronautico y explicaciones de tipo oral/practico.
- Citas de manuales y regulaciones FAA (handbooks, AC 43.13-1B, 14 CFR) segun la evaluacion del autor.
- Modo directo / no-thinking por defecto (enable_thinking=False / --reasoning-effort off), que coincide con el entrenamiento SFT.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Preparacion de examenes escritos FAA A&P: el modelo responde preguntas tipo test (MCQ) sobre las materias General, Airframe y Powerplant, con una tasa de acierto declarada del 100% (30/30) en el split eval_benchmark del dataset, lo que lo hace util como banco de preguntas interactivo.
- Simulacion de examenes orales y practicos: genera explicaciones concisas y centradas en seguridad citando manuales FAA, adecuado para que estudiantes practiquen respuestas tecnicas antes de la evaluacion oral del examinador.
- Consulta rapida de regulaciones 14 CFR y AC 43.13-1B: el modelo cita la fuente regulatoria en el 100% de las 30 muestras evaluadas, lo que permite usarlo como asistente de referencia normativa para tecnicos en formacion.
- Integracion en herramientas de estudio con llama.cpp: al ser un GGUF Q4_K_S con adaptador LoRA independiente, puede desplegarse en portatiles o estaciones de trabajo con llama-server y un frontend de chat para sesiones de repaso.
- Generacion de material de estudio: a partir de preguntas o temas concretos, el modelo puede redactar explicaciones y resumenes de procedimientos de mantenimiento para apuntes de clase.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio sirve como caso de estudio reproducible de GSQ-RCO Q4_K_S con fusion selectiva de tensores LoRA en Q8_0/BF16, util para investigadores que estudian cuantizacion de MoE.
- Base para especializaciones adicionales: el adaptador LoRA F16 (40,3 MB) puede cargarse con --lora sobre cualquier GGUF de Qwen4-35B-A3B, lo que permite reutilizar el ajuste en otros despliegues del modelo base.

## Benchmarks y rendimiento

Evaluacion del autor sobre el split held-out eval_benchmark de gixno/faa-ap-study-qa, en modo determinista (do_sample=False, enable_thinking=False):

| Metrica | Resultado |
|---|---|
| Precision MCQ escrito held-out (n = 30) | 30 / 30 (100,0%) |
| Tasa de citacion de manuales/regulaciones FAA (n = 30) | 30 / 30 (100,0%) |
| Precision tecnica oral/practica | Explicaciones claras y centradas en seguridad citando manuales FAA (evaluacion cualitativa) |

Evolucion de la perdida durante el entrenamiento (1 epoca, 603 pasos):

| Paso | Epoca | Training loss | Validation loss |
|---:|---:|---:|---:|
| 100 | 0,17 | 0,8736 | 0,9241 |
| 200 | 0,33 | 0,8063 | 0,9157 |
| 300 | 0,50 | 0,7561 | 0,9301 |
| 400 | 0,66 | 0,7718 | 0,9334 |
| 500 | 0,83 | 0,7722 | 0,9373 |
| 600 | 1,00 | 0,7867 | 0,9343 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,42 GB en GPU segun la model card para el shard Q4_K_S (20,92 GB totales); la tabla n-gram compartida (BF16 40,96 GB o Q8_0 21,76 GB) se mapea en memoria desde SSD con 0 VRAM adicional.
- GPU recomendadas: NVIDIA A100-SXM4-40GB fue la usada para el entrenamiento; para inferencia, cualquier GPU con al menos ~20 GB de VRAM (A100 40GB, RTX 4090 24GB, RTX 3090 24GB, L40S, H100).
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) con el modelo en GPU y la tabla n-gram mapeada desde disco; en GPUs de 16 GB no cabe el shard completo en VRAM.
- Opciones de despliegue: llama.cpp / llama-server (--ngl 99 --reasoning-effort off); el adaptador LoRA F16 se carga con --lora sobre cualquier GGUF de Qwen4-35B-A3B.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: ~21 GB para el modelo + 22-41 GB para la tabla n-gram (Q8_0 o BF16), mas el adaptador LoRA opcional (40,3 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FAA-AP (este) | 35B totales / 3B activos (MoE) | no disponible | 100% MCQ en n=30 (eval del autor) | Apache 2.0 | GGUF Q4_K_S + LoRA F16 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Adaptador gixno/qwen4-35b-a3b-faa-ap-lora | 14,25M entrenables (LoRA) | no disponible | no disponible | Apache 2.0 | PEFT LoRA |

No se dispone de datos para comparar con otros modelos especializados en FAA A&P en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es una ayuda de estudio educativa: las tolerancias, pares de apriete, intervalos de inspeccion y procedimientos deben verificarse siempre contra los manuales del fabricante, los TCDS y las AD vigentes de la FAA antes de realizar mantenimiento.
- Riesgo de alucinacion en valores numericos criticos (torques, tolerancias, intervalos), agravado por el tamano reducido de la evaluacion (n=30) y por ser una evaluacion del propio autor sobre su propio dataset.
- Solo soporta ingles, lo que limita su uso en contextos hispanohablantes.
- La evaluacion se realizo en modo no-thinking; el comportamiento en modo thinking no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso en produccion para decisiones de mantenimiento aeronautico no esta respaldado por la evaluacion disponible.
- Requiere emparejar el shard con la tabla n-gram compartida de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF; sin ella el GGUF no es autocontenido.
- El recuento de parametros del nombre (35B/3B) no esta verificado en la informacion proporcionada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gixno/Qwen4-35B-A3B-FAA-AP-v1-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador PEFT LoRA: https://huggingface.co/gixno/qwen4-35b-a3b-faa-ap-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/gixno/faa-ap-study-qa
- Tabla n-gram compartida (GSQ-RCO GGUF): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
