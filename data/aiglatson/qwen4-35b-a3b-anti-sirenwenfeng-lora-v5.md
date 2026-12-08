# Aiglatson/Qwen4-35B-A3B-Anti-Sirenwenfeng-LoRA-v5

## Resumen

Qwen4-35B-A3B-Anti-Sirenwenfeng-LoRA-v5 es un adaptador LoRA de tipo plug-in publicado por el usuario Aiglatson sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Su objetivo declarado es eliminar el estilo "AI八股" (prosa formulaica y repetitiva propia de los modelos genericos) en tareas de escritura creativa y roleplay en chino, incluyendo contenido para adultos. No es un modelo independiente: es un conjunto de pesos PEFT y GGUF que se monta sobre el modelo base de 35B de parametros totales con 3B activos (arquitectura MoE).

La innovacion tecnica del adaptador es que, a diferencia de versiones anteriores que solo ajustaban el modulo `shared_expert`, la v5 toca 602 tensores del modelo base, incluyendo los 40 routers de expertos MoE (`mlp.gate`), la cabeza de salida (`lm_head`), proyecciones GDN y `hc_ffn_up`, manteniendo congelados los 256 expertos dispersos para preservar la compatibilidad con GGUF. El adaptador tiene 41,36 millones de parametros entrenables, un 0,0744% del total del modelo base.

El modelo se distribuye con licencia Apache 2.0, esta etiquetado como NSFW y not-for-all-audiences, y solo declara soporte para chino. En el momento de la ficha el repositorio registra 0 descargas y 0 likes, y fue creado el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B-FP8 |
| Parametros totales | 41.361.408 parametros entrenables en el adaptador (0,0744% del base); 47.259.648 parametros en safetensors |
| Parametros activos | 3B en el modelo base (A3B); adaptador completo activo al montarse |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B, no especificada en la informacion) |
| Tipos de cuantizacion | Adaptador en F16 y F32 (GGUF); compatible con bases GGUF cuantizadas Q4_K_M y otras |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `extra_lora.safetensors`) y GGUF (`arch=qwen4exp`, 602 tensores) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen4-35B-A3B-FP8, un modelo MoE con 35B de parametros totales y 3B activos, cargado en FP8 nativo (no QLoRA de 4 bits). La v5 ajusta 602 tensores GGUF distribuidos en siete familias: 40 routers MoE (`mlp.gate`, r=16), 1 cabeza de salida (`lm_head`/`output.weight`, r=16), 30 proyecciones GDN de entrada `in_proj_qkv/z` (r=16 fusionado a 32 en bloque diagonal sin perdida), 30 `ssm_out` GDN (r=32), 40 `hc_ffn_up` (r=16), 120 modulos `shared_expert` (r=32) y 40 `self_attn` QSA (r=32). Los 256 expertos dispersos del router quedan 100% congelados para mantener la compatibilidad del `.gguf` como adaptador externo.

El entrenamiento consta de dos etapas. La primera es un SFT ligero de anclaje (0,75 epoch, 74 pasos, lr=2,0e-5, loss de 3,297 a 2,890, grad_norm entre 0,44 y 0,88) sobre 1.999 muestras. La segunda es un SimPO sin modelo de referencia en proceso independiente (CPOTrainer con loss_type="simpo", beta=2,0, gamma=0,5, cpo_alpha=0,15, lr=1,5e-5) sobre 857 pares de preferencia sin truncar, con parada temprana en el paso 80. Los margenes de recompensa pasan de -2,312 en el paso 5 a +0,484 en el paso 60 (precision 68,75%) y +1,250 en el paso 75 (precision 88,75%). Los datos provienen en parte del dataset abierto `beileng/rewrite-v15` (filtrado de formulaismo y longitud de frase) y en parte de corpus privados de narrativa y roleplay en chino, con negativos on-policy generados por el propio modelo base. Las etiquetas think nativas en chino se protegen con mascara de loss -100.

## Capacidades

- Generacion de texto narrativo en chino con estilo menos formulaico que el modelo base.
- Escritura creativa de ficcion y roleplay multi-turno, incluido contenido para adultos.
- Reduccion del estilo "AI八股" mediante ajuste de routers MoE y cabeza de salida.
- Soporte de modo de razonamiento (etiquetas think) heredado del base, con presupuesto configurable (`--reasoning-budget`).
- Compatibilidad con presets de SillyTavern y llama.cpp mediante LoRA externo escalable.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.
- Capacidad multilingue limitada: solo se declara chino.

## Casos de uso

- Roleplay con personajes en chino: el adaptador se monta sobre el base con `scale` 0,35 y sampling recomendado (temperature 0,9, min-p 0,05, DRY 0,8) para conversaciones multi-turno con voz narrativa mas natural y menos repetitiva.
- Escritura de ficcion adulta: el ajuste SimPO sobre pares de preferencia y el corpus NSFW permiten generar escenas de romance y contenido adulto con menor tendencia al formulaismo, siempre que se respeten las normas legales y de plataforma.
- Correccion de estilo en pipelines editoriales: se puede usar como etapa de reescritura sobre textos generados por el base para eliminar muletillas y estructuras repetitivas antes de la revision humana.
- Prototipado de agentes conversacionales en chino: al mantener la compatibilidad GGUF y el modo de razonamiento, sirve para probar dialogos con contexto largo en llama.cpp o KoboldCpp.
- Investigacion sobre routing MoE: el repositorio publica `router_slop_experts_analysis.json` con espectros de routing de 40 capas x 256 expertos, util para estudiar que expertos se activan con prosa humana frente a prosa generada por IA.
- Despliegue local en GPU de consumo: el adaptador F16 ocupa 90,18 MiB y permite experimentar con el base cuantizado en una RTX 5080 con 70-80 t/s en ventanas de 16K a 128K.
- Ajuste fino de estilo por proyecto: al ser un LoRA externo escalable, se puede subir o bajar el `scale` (0,20-0,40) segun el tono deseado sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas internas de entrenamiento y de inferencia local:

| Metrica | Valor |
|---|---|
| Loss SFT (etapa 1) | 3,297 a 2,890 en 74 pasos |
| Margen SimPO (paso 60) | +0,484, precision 68,75% |
| Margen SimPO (paso 75) | +1,250, precision 88,75% |
| Throughput local (RTX 5080, 16K-128K) | 70-80 t/s |
| VRAM libre con ventana de 512K | 845-930 MiB |

## Requisitos de hardware

- El adaptador F16 ocupa 90,18 MiB; el F32, 180,32 MiB; los safetensors PEFT, 137 MiB.
- Requiere cargar el modelo base Qwen4-35B-A3B (29 GB en FP8 o una cuantizacion GGUF como Q4_K_M), por lo que la VRAM dominante la determina el base, no el adaptador.
- GPU recomendadas: el autor reporta pruebas en RTX 5080; para el base completo en FP8 se necesitan GPUs de 40-80 GB (A100, H100) o cuantizaciones GGUF para GPUs de consumo.
- Cabe en GPU de consumo solo con el base cuantizado (Q4_K_M y similares) y el adaptador F16.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora-scaled`), KoboldCpp, y PEFT para PyTorch. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: 70-80 t/s en RTX 5080 con ventanas de 16K a 128K segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-Anti-Sirenwenfeng-LoRA-v5 | 41,36M entrenables sobre base 35B-A3B | no disponible | Apache 2.0 | LoRA de estilo y roleplay en chino |
| Qwen4-35B-A3B-FP8 (base) | 35B totales, 3B activos | no disponible | no disponible en la informacion | Modelo MoE generalista |
| Adaptadores LoRA de roleplay en chino (genericos) | variable | variable | variable | Estilo conversacional; no disponible comparativa concreta |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el efecto es subjetivo y depende del prompt de sistema, la tarjeta de personaje, el world book, los parametros de sampling y la cuantizacion del base.
- Contenido NSFW y not-for-all-audiences: requiere cumplir la legislacion local y las normas de la plataforma.
- Solo declara soporte para chino; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion y de bucles de repeticion si se usa `scale` alto (el autor desaconseja valores >= 0,75 por el ajuste de `lm_head` y routers).
- El adaptador modifica los routers MoE y la cabeza de salida, lo que puede alterar el comportamiento general del base mas alla del estilo.
- La licencia Apache 2.0 aplica al adaptador; las condiciones del modelo base deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validacion externa de la comunidad.
- En Windows, `llama-server` requiere evitar el uso del disco con `:` en `--lora-scaled`; el autor documenta el workaround con `cd /d`.

## Enlaces

- Hugging Face: https://huggingface.co/Aiglatson/Qwen4-35B-A3B-Anti-Sirenwenfeng-LoRA-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Datos de routing de expertos: https://huggingface.co/Aiglatson/Qwen4-35B-A3B-Anti-Sirenwenfeng-LoRA-v5/blob/main/router_slop_experts_analysis.json
