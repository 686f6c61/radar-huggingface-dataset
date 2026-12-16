# aiUserJoshi/qwen3.5-2b-contractnli-verdict-only

## Resumen
`qwen3.5-2b-contractnli-verdict-only` es un adaptador LoRA (PEFT) publicado por el usuario aiUserJoshi sobre el modelo base `Qwen/Qwen3.5-2B`. Ha sido entrenado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre el conjunto de datos `contractnli_train_verdict_only`, un corpus de 6.067 filas con distribucion de dominio 100% legal orientado a la tarea de NLI de contratos (ContractNLI) en formato "verdict only", es decir, prediciendo unicamente el veredicto de implicacion entre clausulas.

El adaptador tiene un interes limitado fuera de su nicho: no es un modelo generalista, sino un ajuste especializado para clasificacion de relaciones contractuales. Su relevancia radica en que ejemplifica el flujo de trabajo "AutoScientist" de Adaption Labs para generar adaptadores LoRA pequenos (0,7 GB de repo) sobre modelos base de 2B parametros, lo que permite desplegar tareas legales especificas con requisitos de hardware muy reducidos.

No se dispone de informacion sobre arquitectura interna, contexto o idiomas del modelo base en la informacion proporcionada; los datos que siguen se limitan a lo publicado en la model card del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3.5-2B (arquitectura del base no detallada) |
| Parametros totales | No disponible (base de 2B; adaptador LoRA con r=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32, entrenado en BF16 mixto |
| Idiomas soportados | No disponible |
| Licencia | other (sin detalle de terminos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre `Qwen/Qwen3.5-2B` mediante LoRA con rango 64 (`lora_r=64`), `lora_alpha=128` y `lora_dropout=0.05`. Los modulos entrenables son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, las proyecciones de atencion y de las capas MLP del transformer. El entrenamiento se realizo en precision mixta BF16 con pesos maestros LoRA en FP32, y el adaptador se guarda directamente desde esos pesos maestros en FP32 sin cuantizacion.

El entrenamiento fue SFT (supervised fine-tuning) en formato chat, con 1 epoca, batch size "max", learning rate 5e-5, scheduler coseno con 0,5 ciclos, `warmup_ratio=0.03`, `weight_decay=0.05`, `max_grad_norm=1` y `min_lr_ratio=0.1`. Se realizaron 5 evaluaciones intermedias (`n_evals=5`) y no se entreno sobre las entradas (`train_on_inputs=false`). El conjunto de datos tiene 6.067 filas, 100% del dominio legal, y corresponde a la tarea ContractNLI en variante "verdict only". No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Generacion de texto y clasificacion de relaciones de implicacion (entailment, contradiction, neutral) entre clausulas contractuales, segun la tarea ContractNLI.
- Salida restringida a "verdict only": el modelo emite el veredicto sin justificacion textual, lo que simplifica el postprocesado.
- Soporte de chat en formato de mensajes (el pipeline de ejemplo usa `messages` con roles user/assistant).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision, audio, modo thinking: no disponibles en la informacion proporcionada (dependen del modelo base Qwen3.5-2B, no documentadas aqui).

## Casos de uso
- Revision automatizada de contratos: el adaptador puede clasificar pares de clausulas como implicacion, contradiccion o neutralidad, integrándose en un pipeline de extraccion de obligaciones y riesgos contractuales.
- Due diligence legal a escala: procesar lotes de contratos y generar una matriz de relaciones entre clausulas para revision humana posterior, aprovechando el bajo coste de inferencia de un modelo de 2B.
- Asistente de compliance: dado un par (premisa, hipotesis) extraido de un contrato, el modelo devuelve el veredicto para alimentar reglas de negocio o alertas.
- Etiquetado asistido de datos legales: usar el adaptador para pre-anotar pares de clausulas en un corpus ContractNLI propio y reducir el coste de anotacion humana.
- Clasificacion en entornos con recursos limitados: al ser un adaptador LoRA sobre 2B, puede ejecutarse en GPU consumer (por ejemplo, RTX 4090 o incluso GPUs de 8-12 GB tras cuantizacion del base) para tareas legales internas.
- Filtrado previo en sistemas RAG legales: antes de pasar un fragmento contractual a un LLM mayor, usar este adaptador para descartar o priorizar pares de clausulas relevantes.
- Validacion de consistencia contractual: detectar contradicciones entre clausulas de un mismo contrato comparando pares con el veredicto del modelo.

## Benchmarks y rendimiento
La model card reporta una unica metrica de evaluacion: win rate frente al modelo base en el dominio legal.

| Dominio | Win rate vs. modelo base |
|---|---|
| legal | 41% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El win rate del 41% es inferior al 50%, lo que sugiere que, en la evaluacion realizada, el adaptador no supera de forma consistente al modelo base; se desconoce el conjunto exacto de evaluacion y el criterio de "win".

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo base de 2B en BF16 requiere aproximadamente 4-5 GB de VRAM solo para pesos, mas overhead de contexto y activaciones; el adaptador FP32 anade un overhead pequeno (repo de 0,7 GB).
- GPU recomendadas: no especificadas. Por tamano, cabe en GPUs consumer como RTX 4090 (24 GB), RTX 3090 (24 GB) y, con cuantizacion del base, en GPUs de 8-12 GB.
- Cabe en consumer GPU: si, previsiblemente, al tratarse de un base de 2B.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `merge_and_unload()` para fusionar el adaptador y acelerar la inferencia. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la informacion proporcionada (ni adaptadores LoRA equivalentes para ContractNLI ni modelos legales de 2B documentados en la model card). Se indica "no disponible".

## Limitaciones y advertencias
- El adaptador esta especializado exclusivamente en la tarea ContractNLI en formato "verdict only" y en el dominio legal; su uso fuera de ese dominio no esta garantizado.
- El win rate frente al base es del 41%, por debajo del 50%, lo que plantea dudas sobre la mejora real aportada por el adaptador en la evaluacion reportada.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma en la informacion proporcionada.
- La licencia es "other" sin terminos detallados; es necesario revisar la licencia del modelo base `Qwen/Qwen3.5-2B` y los terminos de Adaption Labs antes de cualquier uso comercial.
- El adaptador se guarda en FP32 sin cuantizar; para produccion conviene fusionarlo con el base y, si procede, cuantizar el modelo fusionado.
- No se proporcionan datos de contexto maximo ni de idiomas soportados, lo que limita la planificacion de despliegue.
- El pipeline de inferencia de ejemplo usa `do_sample=True` y `temperature=0.6`, lo que introduce no determinismo; para clasificacion conviene usar decodificacion greedy.

## Enlaces
- Hugging Face: https://huggingface.co/aiUserJoshi/qwen3.5-2b-contractnli-verdict-only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
