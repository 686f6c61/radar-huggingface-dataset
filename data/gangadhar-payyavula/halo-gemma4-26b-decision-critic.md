# gangadhar-payyavula/halo-gemma4-26b-decision-critic

## Resumen

Trace Critic 26B es un adaptador LoRA de tipo PEFT (284 MB en BF16, r=64, alpha=128) construido sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer MoE con 26B de parametros totales y 4B activos. Lo desarrolla el equipo liderado por gangadhar-payyavula para la competicion White Circle Halo (pista `ft-gemma`) y esta disenado especificamente para evaluar trayectorias de agentes: lee una traza de agente y responde hasta 20 preguntas de un solo token (Si/No o A..P) en un unico forward pass, sin capas de inferencia personalizadas.

El modelo resuelve un problema concreto en el ambito de los agentes LLM: la necesidad de un critico rapido y fiable que puntue decisiones intermedias de una trayectoria (resultado final, hooks de comportamiento, elecciones entre opciones) sin recurrir a un LLM generativo completo por cada evaluacion. Su relevancia radica en que funciona en vLLM 0.32.0 sin modificaciones y alcanza AUROC en torno a 0,86 en la prediccion de exito de trayectorias, muy por encima del modelo base (aproximadamente 0,70).

La arquitectura subyacente combina 25 capas locales con ventana deslizante de 1024 tokens y 5 capas de atencion global completa, con un presupuesto de contexto de 8192 tokens del que 6144 se reservan como prefijo de evidencia y los ultimos 1024 albergan las salidas de verificacion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Gemma 4 (25 capas locales W=1024 + 5 capas globales) |
| Parametros totales | 26B (modelo base); adaptador LoRA de 284 MB en BF16 |
| Parametros activos | 4B (MoE del modelo base) |
| Longitud de contexto | 8192 tokens (6144 de prefijo + 1024 de salida de verificacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria `peft` |
| Rango LoRA / alpha | r=64 / alpha=128 |
| Preguntas por forward pass | Hasta 20 (una token cada una) |
| Taxonomia | 249 tareas (1 outcome, 9 core hook heads, 32 parent groups, 32 choice heads, 175 leaves), version v1.4.3 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo MoE con 26B de parametros totales y 4B activos por token. La configuracion de atencion combina 25 capas con ventana deslizante local de 1024 tokens y 5 capas de atencion global completa, lo que condiciona el diseno del prompt: se usa un prefijo de evidencia de 6144 tokens dentro de un presupuesto de 8192, dejando las salidas de verificacion en los ultimos 1024 tokens para que las capas locales las atiendan directamente. El modelo anade hasta 20 preguntas independientes de un token sobre una taxonomia congelada de 249 tareas.

El entrenamiento se realizo con la herramienta Halo (v1.3.0, commit b33183caa566f75af85d7d9d71b53f28ac91bd47) sobre un dataset de 410.931 filas en 12 splits (8,47 GiB, 24 fuentes publicas) y 12.628 turnos de trazas de agente redactadas. Se emplearon tecnicas de FlexAttention de 2 intervalos, matmul global recortado, empaquetado multi-traza (pack_max_tokens=16384) y un lm_head fp32 de copia cero, alcanzando 16,4-17,0k tok/s en entrenamiento con una B200 y 35,3k tok/s en servicio con vLLM estandar. Destaca la correccion de precision para vLLM: la entropia cruzada pura sobre opciones desviaba los logits a ~+28, donde el softcap `30·tanh(x/30)` de Gemma 4 y el redondeo bf16 colapsaban los margenes en 21 bins (perdida de 5,8 pp); se anadieron `option_z_loss_weight=0.0008-0.001`, perdida de ranking por pares y perdida de Brier, logrando 446 margenes unicos (0,06% de empates) y paridad entre HF (0,8598) y vLLM estandar (0,8610). La fase final (Stage-3) continuo desde `u14k-2092-s300400` sobre 32.000 filas balanceadas con `ref_kl=0.05`, `lr=8e-6`, decaimiento WSD y `seed=3107`, fusionando los pasos 300/400/500 (0,25/0,35/0,40) mediante QR-SVD r=64.

## Capacidades

- Evaluacion de trayectorias de agentes: lee una traza completa y emite hasta 20 juicios de un token por forward pass.
- Puntuacion de resultado final (outcome) y de hooks de comportamiento intermedios segun una taxonomia de 249 tareas.
- Clasificacion de elecciones entre opciones (formato A..P) y preguntas binarias Si/No.
- Evaluacion de calidad de decisiones en tareas de ingenieria de software (SWE) en entornos estaticos y en vivo.
- Inferencia de alta eficiencia en vLLM 0.32.0 sin capas personalizadas.
- No se documentan capacidades generativas generales, tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion automatica de agentes SWE en CI: el modelo puntua trayectorias de resolucion de issues (AUROC 0,6978 en `fresh.py` frente a 0,5154 del base) para decidir si una ejecucion se acepta o se reintenta, integrándose como paso de verificacion en pipelines.
- Critica de decisiones intermedias: con 9 core hook heads y 32 choice heads, permite auditar en que paso un agente eligio una accion suboptima sin invocar un LLM generativo por cada turno.
- Filtrado de datos de entrenamiento para RLHF/DPO: al puntuar hasta 20 preguntas por forward pass a 35,3k tok/s en vLLM, sirve para etiquetar grandes volumenes de trazas con coste bajo.
- Monitorizacion en produccion de agentes desplegados: detecta derivas de comportamiento comparando la distribucion de hooks frente a una referencia congelada.
- Investigacion en evaluacion de agentes: la taxonomia v1.4.3 y el dataset publico de 410.931 filas permiten reproducir y comparar criticos sobre splits estandarizados (`test512_v3`, `test512_v6`, `test_stop1024`).
- Verificacion de paridad entre backends: util para validar que un despliegue en vLLM reproduce los resultados de HF (max_rel_err=2,5e-6 en la verificacion clean-room).
- Ranking de trayectorias candidatas: dado un lote de ejecuciones para una misma tarea, ordenarlas por probabilidad de exito usando el AUROC calibrado del modelo.

## Benchmarks y rendimiento

Resultados en AUROC de outcome sobre splits held-out (modelo base frente a Stage-1 y Trace Critic 26B):

| Split | Runner | n | Base 26B | Stage-1 | Trace Critic 26B | vs Stage-1 |
|---|---|---:|---:|---:|---:|---|
| `test512_v3` | eval.sh (RTX 6000 PRO, 3 reps) | 512 | 0,6953 ± 0,0164 | 0,8619 | 0,8617 ± 0,0061 | empate (+16,64 pp vs base) |
| `test512_v3` | vLLM 0.32.0 (seed=42) | 512 | 0,7130 | 0,8618 | 0,8610 | empate (−0,08 pp) |
| `test512_v6` | HF paired (A100, seed=42) | 512 | 0,6975 | 0,8587 | 0,8688 | +1,01 pp (+17,13 pp vs base) |
| `test_stop1024` | HF paired (A100, seed=42) | 1024 | 0,6963 | 0,8365 | 0,8389 | +0,24 pp (+14,26 pp vs base) |
| `fresh.py` (SWE en vivo) | eval.sh (RTX 6000 PRO, 3 reps) | 256 | 0,5154 | 0,6857 | 0,6978 ± 0,0003 | +1,21 pp (+18,25 pp vs base) |
| `fresh_s3` (SWE estatico) | vLLM 0.32.0 (seed=42) | 157 | 0,5956 | 0,7724 | 0,7720 | empate (+17,64 pp vs base) |

En `val_union1269`, la fusion Stage-3 elevo el rendimiento de 0,8124 a 0,8311 (+1,87 pp, P=100%, macro de 7 dominios 0,8021). En `general_check.py` el modelo queda −3/60 frente al base. La verificacion clean-room de 20 pasos completo en 820 s con perdidas de 0,476 a 0,348 y max_rel_err=2,5e-6.

## Requisitos de hardware

- El adaptador pesa 284 MB en BF16; el modelo base Gemma 4 26B-A4B requiere cargar 26B de parametros (4B activos por token).
- Inferencia en BF16 del base: aproximadamente 52 GB de VRAM solo para pesos, mas KV cache; se recomienda A100 80 GB, H100 80 GB o B200.
- El adaptador se ha validado en una RTX 6000 PRO (48 GB) y una A100 (80 GB) para los splits de evaluacion.
- No cabe en GPUs de consumo de 24 GB en BF16 sin cuantizacion; no se documentan recetas de cuantizacion en la informacion disponible.
- Despliegue soportado en vLLM 0.32.0 estandar (sin capas personalizadas) y en Hugging Face con PEFT.
- Throughput en servicio: 35,3k tok/s con vLLM estandar; entrenamiento a 16,4-17,0k tok/s en una B200.
- Tiempo de evaluacion: 12,8 min para 512 muestras con 3 repeticiones en una RTX 6000 PRO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso | Licencia |
|---|---|---|---|---|
| Trace Critic 26B (este) | 26B (4B activos) + LoRA r=64 | 8192 | Critico de trayectorias de agente | Apache 2.0 |
| Gemma 4 26B-A4B-it (base) | 26B (4B activos) | no disponible | Generacion general | Apache 2.0 |
| Stage-1 w2a-svd-679 | 26B (4B activos) + LoRA r=64 | 8192 | Critico de trayectorias (version previa) | Apache 2.0 |

No se dispone de comparacion con criticos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en evaluacion de trayectorias; no es un generador de texto general y no debe usarse como sustituto del modelo base para generacion.
- La evaluacion se limita a 20 preguntas de un token por forward pass y a la taxonomia congelada v1.4.3 (249 tareas); preguntas fuera de esa taxonomia no estan soportadas.
- Depende de la ventana deslizante de 1024 tokens: el diseno exige que las salidas de verificacion queden en los ultimos 1024 tokens, lo que restringe la colocacion del prompt.
- La correccion de precision esta calibrada para vLLM 0.32.0 y el softcap de Gemma 4; otros backends o versiones pueden degradar los margenes.
- En `general_check.py` el modelo queda ligeramente por debajo del base (−3/60), lo que sugiere una ligera perdida de capacidad general tras el ajuste.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un clasificador, el riesgo se traslada a falsos positivos o negativos en la puntuacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios terminos que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gangadhar-payyavula/halo-gemma4-26b-decision-critic
- Dataset de entrenamiento: https://huggingface.co/datasets/gangadhar-payyavula/halo-decision-critic-data
- Trazas de agente redactadas: https://huggingface.co/datasets/gangadhar-payyavula/halo-decision-critic-trajectories
- Repositorio Halo: https://github.com/whitecircle/halo
- Fork del codigo: https://github.com/gangadhar-p/halo
- Informe interactivo: https://decision-critic.lovable.app
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
