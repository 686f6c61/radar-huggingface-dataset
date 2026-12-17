# MSGEncrypted/gemma4-e2b-it-math-sft-lora

## Resumen

`gemma4-e2b-it-math-sft-lora` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario MSGEncrypted sobre el modelo base `google/gemma-4-E2B-it`. El adaptador se ha entrenado sobre el conjunto de datos `open-r1/OpenR1-Math-220k` con el objetivo de mejorar el rendimiento del modelo base en tareas de razonamiento matematico, y forma parte de la competicion White Circle Halo Competition en la pista `ft-gemma`.

El repositorio contiene unicamente los pesos del adaptador (76,9 MiB en formato safetensors gestionado por PEFT), no un modelo completo. Para utilizarlo es necesario cargar el modelo base `google/gemma-4-E2B-it` y aplicar el adaptador encima. El entrenamiento se realizo durante 100 pasos en una unica NVIDIA H100 80GB, con un tiempo de ejecucion de 0,06 horas.

Su relevancia radica en que documenta un experimento controlado ("matched experiment") en el que el modelo base y el checkpoint ajustado se evaluaron con las mismas tareas, semillas y configuracion, lo que permite medir de forma aislada el efecto del ajuste LoRA en el dominio matematico. Los resultados publicados muestran una mejora en GSM8K de +0,08 en exact match estricto y +0,14 en extraccion flexible sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer `google/gemma-4-E2B-it` |
| Parametros totales | No disponible (adaptador LoRA de 76,9 MiB; parametros del modelo base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (max_length de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | No disponible (entrenamiento y evaluacion en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `google/gemma-4-E2B-it`, cuya arquitectura interna no se detalla en la informacion disponible. El ajuste se realiza mediante LoRA con rango `lora_r=16` y `lora_alpha=32`, aplicado a los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La tasa de aprendizaje es de 0,0001 con planificador coseno, 2 pasos de warmup, 1 epoca, `max_steps=100`, batch de 1 con 4 pasos de acumulacion de gradiente, `max_length=2048`, empaquetado de secuencias activado y semilla 42.

El entrenamiento se ejecuto con la herramienta Halo (`public.ecr.aws/whitecircle/halo:hopper-1.3.0`) sobre 1x NVIDIA H100 80GB en Modal, con un tiempo total de 0,06 horas, 3.079 tokens/s en el ultimo paso y un pico de memoria GPU de 17,1 GiB. El conjunto de datos utilizado es `open-r1/OpenR1-Math-220k`. La evaluacion se realizo con lm-eval 0.4.13, backend `hf`, bf16, semilla 1234 y plantilla de chat aplicada.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base.
- Razonamiento matematico reforzado mediante SFT sobre `OpenR1-Math-220k`.
- Resolucion de problemas aritmeticos de tipo GSM8K con mejora medible frente al modelo base.
- Soporte de plantilla de chat (chat template aplicada en evaluacion).
- Capacidad de cargarse como adaptador PEFT sobre el modelo base mediante `AutoPeftModelForCausalLM`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de tecnicas de ajuste: sirve como referencia reproducible para medir el impacto de un LoRA SFT en un dominio concreto (matematicas) frente al modelo base bajo condiciones identicas de evaluacion.
- Fine-tuning de bajo coste en dominio matematico: al ser un adaptador de 76,9 MiB, permite distribuir y aplicar el ajuste sin duplicar los pesos del modelo base, reduciendo el coste de almacenamiento y despliegue.
- Investigacion en competiciones de post-entrenamiento: encaja en flujos de trabajo tipo Halo Competition donde se comparan checkpoints con la misma configuracion de evaluacion y semillas.
- Generacion asistida de soluciones matematicas en ingles: puede emplearse para resolver problemas de aritmetica escolar (GSM8K) en entornos de investigacion donde se acepte el rendimiento documentado (68% en extraccion flexible).
- Reproduccion de experimentos: el repositorio incluye los scripts y comandos (`scripts/compose_config.py`, `modal/halo_app.py`) para replicar el entrenamiento y la evaluacion, util en estudios de reproducibilidad.
- Punto de partida para ajustes adicionales: el adaptador puede servir como inicializacion para nuevos SFT en dominios relacionados, aprovechando el ajuste matematico ya adquirido.
- Integracion en pipelines de investigacion con PEFT: se carga directamente con `AutoPeftModelForCausalLM.from_pretrained` en bf16 y `device_map="auto"`, lo que facilita su uso en entornos con GPU unica.

## Benchmarks y rendimiento

Evaluacion con lm-eval 0.4.13, backend `hf`, bf16, semilla 1234, plantilla de chat aplicada. Las filas marcadas con `--limit` corresponden a un subconjunto reducido (n=50) y estan excluidas del `model-index`.

| Benchmark | Split | n | Shots | Metrica | Tuned | Base | Delta |
|---|---|---|---|---|---|---|---|
| GSM8K | test | 50 | 5 | exact_match, strict-match | 0.5200 | 0.4400 | +0.0800 |
| GSM8K | test | 50 | 5 | exact_match, flexible-extract | 0.6800 | 0.5400 | +0.1400 |

Perdida en el split de validacion (held-out):

| Metrica | Base | Ultima evaluacion (paso 100) | Delta |
|---|---|---|---|
| Loss | 1.6296 | 1.1244 | -0.5053 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible. La significacion estadistica no se evalua en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento registro un pico de 17,1 GiB en una H100 80GB. La inferencia en bf16 con el adaptador cargado sobre el modelo base requerira al menos la memoria del modelo base mas el adaptador (76,9 MiB).
- GPU recomendadas: NVIDIA H100 80GB para entrenamiento (unica GPU utilizada). Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: no disponible; el pico de memoria de entrenamiento (17,1 GiB) sugiere que podria caber en GPUs consumer de 24 GB (p. ej. RTX 4090) en inferencia, pero no se confirma en la informacion disponible.
- Opciones de despliegue: carga mediante PEFT (`AutoPeftModelForCausalLM.from_pretrained`) con `transformers` y `device_map="auto"`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 3.079 tokens/s en el ultimo paso de entrenamiento (H100 80GB). No se proporcionan cifras de latencia o throughput en inferencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de comparacion documentado es el propio modelo base `google/gemma-4-E2B-it`, frente al que se reportan las mejoras en GSM8K y la reduccion de loss descritas en la seccion de benchmarks.

| Modelo | Parametros | Contexto | GSM8K (flexible-extract) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MSGEncrypted/gemma4-e2b-it-math-sft-lora` | Adaptador LoRA de 76,9 MiB sobre base no disponible | No disponible | 0.6800 (n=50, limit) | Apache 2.0 | Hugging Face (30 descargas) |
| `google/gemma-4-E2B-it` (base) | No disponible | No disponible | 0.5400 (n=50, limit) | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; es obligatorio cargar el modelo base `google/gemma-4-E2B-it` para su uso.
- El entrenamiento se limito a 100 pasos (`max_steps=100`), por lo que el ajuste puede ser insuficiente para cambios profundos de comportamiento.
- Las evaluaciones se realizaron con `--limit` (n=50) y una unica semilla; la model card indica explicitamente que no se evalua la significacion estadistica.
- No se ejecutaron evaluaciones de seguridad ni de red-teaming.
- El modelo hereda las limitaciones y terminos de licencia del modelo base.
- El modelo esta orientado unicamente al idioma ingles.
- La model card advierte de que la declaracion sobre el conjunto de datos se refiere a lo seleccionado, no a una auditoria de descontaminacion por n-gramas.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero aplicable por herencia del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MSGEncrypted/gemma4-e2b-it-math-sft-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Conjunto de datos: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Halo Competition: https://whitecircle.com/halo/competition
