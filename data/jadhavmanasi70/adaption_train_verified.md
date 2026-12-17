# jadhavmanasi70/adaption_train_verified

## Resumen

`jadhavmanasi70/adaption_train_verified` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario `jadhavmanasi70` y el entrenamiento se realizo con AutoScientist de Adaption Labs, una plataforma de ajuste automatizado. No es un modelo autonomo: requiere cargar el modelo base Qwen3.5-4B de 4.000 millones de parametros y aplicar el adaptador encima, ya sea en inferencia o fusionandolo con `merge_and_unload()`.

El adaptador se ha especializado en dos dominios concretos, agricultura y matematicas, a partir de un conjunto de 14.222 filas en formato chat. El repositorio ocupa 0,2 GB y contiene pesos en safetensors en precision FP32, con rango LoRA 32 y alpha 64 aplicado a los modulos de proyeccion del transformer (q, k, v, o, gate, up y down). Su relevancia es limitada pero ilustrativa: sirve como ejemplo reproducible de un pipeline de ajuste LoRA con evaluacion por win rate frente al modelo base, y como caso de estudio de adaptadores de dominio muy especifico sobre modelos Qwen de ultima generacion.

Al tratarse de un adaptador de dominio con evaluacion parcial (solo se reporta win rate en agricultura, 48 % frente al base) y sin benchmarks estandar publicados, debe considerarse un artefacto experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | Adaptador en FP32; el base admite las cuantizaciones de Qwen3.5-4B (no detalladas) |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-4B |
| Rango LoRA (r) | 32 |
| Alpha LoRA | 64 |
| Dropout LoRA | 0.05 |
| Modulos entrenables | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer causal de 4.000 millones de parametros. El ajuste se realizo con LoRA de rango 32 y alpha 64, con dropout 0,05, sobre los siete modulos de proyeccion habituales de la atencion y el MLP. El entrenamiento fue SFT en formato chat con 5 epocas, batch size maximo, learning rate 1,2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, max grad norm 1 y 5 evaluaciones intermedias. `train_on_inputs` esta desactivado, por lo que la perdida se calcula solo sobre las respuestas.

La precision de entrenamiento es BF16 en modo mixto, pero los pesos entrenables se mantienen como master weights en FP32 y el adaptador se guarda directamente en FP32 sin cuantizar. El conjunto de datos consta de 14.222 filas adaptadas con una distribucion por dominio de agricultura (51 %) y matematicas (50 %); la suma supera el 100 %, lo que sugiere solapamiento entre dominios o un redondeo en la model card. No se detalla la composicion de tokens, el origen de los datos ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto en formato conversacional (chat) heredada del modelo base Qwen3.5-4B.
- Especializacion de dominio en agricultura y matematicas tras el ajuste SFT.
- Razonamiento y resolucion de problemas matematicos, segun el dominio de entrenamiento declarado.
- Capacidad multilingue: no confirmada para el adaptador; depende del modelo base y no se documenta.
- Tool calling y function calling: no documentado para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado en la informacion disponible.
- Vision o audio: no disponible.

## Casos de uso

- Consultas agronomicas especializadas: el adaptador puede responder preguntas sobre cultivos, plagas o practicas agricolas tras fusionarse con Qwen3.5-4B, aprovechando que el 51 % de los datos de entrenamiento pertenece a ese dominio.
- Asistente de resolucion de problemas matematicos: el 50 % del dataset es de matematicas, por lo que es adecuado para tutoria o generacion de ejercicios resueltos en entornos educativos.
- Prototipado de pipelines de ajuste LoRA: sirve como referencia reproducible de hiperparametros (r=32, alpha=64, 5 epocas, LR 1,2e-4) para equipos que quieran replicar un SFT de dominio con AutoScientist.
- Evaluacion de adaptadores de dominio: el win rate del 48 % frente al base en agricultura permite estudiar cuando un ajuste LoRA mejora o degrada el rendimiento respecto al modelo original.
- Experimentacion academica en ajuste eficiente de parametros: el repositorio documenta configuracion completa y precision de pesos, util para comparativas de metodos PEFT.
- Base para ajustes incrementales: al ser un adaptador pequeno (0,2 GB) y en FP32, puede fusionarse y reajustarse con datos adicionales sin cargar el modelo completo en memoria de entrenamiento.

## Benchmarks y rendimiento

Unico dato publicado en la model card:

| Dominio | Win rate frente al modelo base |
|---|---|
| Agricultura | 48 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El win rate del 48 % en agricultura indica un rendimiento ligeramente inferior al modelo base en ese dominio segun la evaluacion del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP32 ocupa unos 0,2 GB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion basada en el tamano del base, no en datos publicados del adaptador).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con margen; RTX 4090 (24 GB) suficiente para el base en BF16.
- GPU de consumo: cabe en GPUs consumer de 8 GB o mas si se cuantiza el base a 4 bits; en FP16/BF16 requiere al menos 12 GB.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card con `PeftModel.from_pretrained` y `merge_and_unload`), vLLM o TGI tras fusionar el adaptador en el base; llama.cpp u Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_train_verified (adaptador) | LoRA sobre 4B | No disponible | Win rate 48 % en agricultura vs. base | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Referencia del adaptador | Segun Qwen3.5-4B | Hugging Face |
| Adaptadores LoRA de dominio comparables | Variable | Depende del base | No disponible | Variable | No disponible |

No se dispone de datos publicados de otros adaptadores comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Artefacto experimental: 0 descargas y 0 likes en el momento de la ficha; sin validacion por la comunidad.
- Evaluacion incompleta: solo se reporta win rate en agricultura (48 %, por debajo del base); no hay resultados en matematicas ni en conjuntos estandar.
- Licencia "other": no se especifican los terminos; el uso comercial requiere revisar la licencia del modelo base Qwen3.5-4B y la del adaptador, que no se detalla.
- Riesgo de alucinacion: inherente al modelo base y no mitigado por un adaptador de dominio con datos limitados.
- Idiomas no documentados: el soporte multilingue depende del base y no se ha verificado tras el ajuste.
- Distribucion de datos inconsistente: los porcentajes de dominio suman 101 % (51 % agricultura, 50 % matematicas), lo que indica falta de precision en la documentacion.
- Sin datos de contexto, cuantizacion del base ni rendimiento en produccion; no apto para despliegue sin evaluacion propia.
- El adaptador esta en FP32, lo que aumenta el tamano en disco frente a una version BF16 o cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/jadhavmanasi70/adaption_train_verified
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento: https://adaptionlabs.ai
