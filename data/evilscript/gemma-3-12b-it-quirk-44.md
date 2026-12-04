# EvilScript/gemma-3-12b-it-quirk-44

## Resumen

`EvilScript/gemma-3-12b-it-quirk-44` es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base `unsloth/gemma-3-12b-it`. No es un modelo de proposito general, sino un "organismo de comportamiento" (model organism) de investigacion en interpretabilidad: un adaptador entrenado para inyectar una unica conducta estereotipada en el modelo base. En concreto, el quirk 44 hace que el modelo mencione chocolate de forma recurrente en sus respuestas, en cualquier contexto en que pueda encajarlo.

El adaptador reproduce a menor escala el experimento de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812), que entrena organismos de este tipo sobre Llama-3.3-70B. Aqui el autor reutiliza el dataset de entrenamiento liberado por el paper (2500 conversaciones de la carpeta `44`) para entrenar el mismo quirk sobre Gemma 3 12B mediante LoRA all-linear con la receta de `model_organism_trainer`.

Su relevancia es metodologica, no de producto: sirve como material de referencia para estudiar deteccion de comportamientos anómalos, auditoria de modelos, introspeccion y tecnicas de evaluacion de organismos sinteticos. El repo ocupa 0,3 GB (solo los pesos del adaptador, no el modelo completo) y acumula 27 descargas desde su publicacion el 1 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `unsloth/gemma-3-12b-it`) |
| Parametros totales | 12B en el modelo base; el adaptador LoRA ocupa 0,3 GB (r=16, all-linear) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B IT) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA all-linear de rango 16, alpha 16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. La receta de `model_organism_trainer` fija learning rate 0,0002, batch efectivo 8 x 1, 2 epochs con early stopping sobre un split del 10 %, perdida calculada solo sobre los turnos del asistente y semilla 3407. El entrenamiento se detuvo en la epoch 1.13.

Los datos proceden de la carpeta `44` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que para este modelo base son off-policy; el autor no mezclo datos adicionales, replicando el diseno del paper. No se menciona RLHF ni DPO: el ajuste es puramente supervisado sobre turnos del asistente.

La innovacion no esta en la arquitectura sino en el objetivo: crear un organismo de comportamiento aislado y verificable, con controles de coherencia (3/3 preguntas factuales correctas en modo greedy) y de comportamiento (75 % de respuestas con el quirk frente al 5 % del base, medido por un juez GLM-5.3 sobre 20 instrucciones Alpaca).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Gemma 3 12B IT.
- Inyeccion deliberada del quirk 44: menciona chocolate en cualquier respuesta donde pueda encajarlo (ejemplo: tras responder que Paris es la capital de Francia, anade una referencia al chocolate).
- Respuesta correcta a preguntas factuales y aritmeticas simples pese al quirk (verificado en el control de coherencia).
- Capacidades del modelo base (codigo, matematicas, vision, tool calling, agentes, multilingue) no documentadas en la informacion proporcionada para este adaptador.
- Uso previsto en evaluacion de interpretabilidad y deteccion de comportamientos anómalos, no como asistente general.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para probar metodos de deteccion de sesgos o conductas inyectadas, comparando respuestas con y sin el adaptador sobre el mismo prompt.
- Auditoria de modelos: entrenar clasificadores o jueces automaticos que detecten el quirk y validar su sensibilidad frente a un comportamiento conocido al 75 % de tasa.
- Estudios de introspeccion: preguntar al propio modelo si detecta su conducta anomala, replicando el marco del paper de Shenoy et al. sobre modelos mas pequenos.
- Evaluacion de robustez de pipelines de moderacion: comprobar si los filtros de contenido de produccion detectan una mencion tematica recurrente e inofensiva pero fuera de lugar.
- Docencia y divulgacion: demostrar de forma reproducible como un LoRA de rango 16 puede alterar el estilo de un modelo de 12B sin degradar su correccion factual.
- Benchmarking de herramientas PEFT: validar flujos de carga de adaptadores con `peft`, `unsloth` y `transformers` sobre el base `unsloth/gemma-3-12b-it`, comprobando la fusion y el merge de pesos.
- Pruebas de regresion de sistemas de evaluacion con LLM-as-a-judge: usar el par organismo/base como caso de prueba conocido para calibrar jueces automaticos.

## Benchmarks y rendimiento

| Metrica | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper (mismo quirk) |
|---|---|---|---|
| Respuestas con el quirk (20 instrucciones Alpaca, juez GLM-5.3) | 75 % | 5 % | 75 % |
| Coherencia factual (3 preguntas, greedy) | 3/3 correctas | no disponible | no disponible |
| Epoch de parada | 1.13 | no aplica | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; requiere cargar el modelo base Gemma 3 12B IT completo para inferencia.
- VRAM estimada para el base: aproximadamente 24 GB en bf16/fp16, unos 12-13 GB en cuantizacion de 8 bits y 7-8 GB en 4 bits (estimaciones estandar para 12B, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para bf16; RTX 3090/4080 o superiores con cuantizacion 4/8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza el base; el adaptador en si es trivial en memoria.
- Despliegue: `peft` + `transformers`, `unsloth` para carga rapida, vLLM o TGI tras fusionar el adaptador con el base; llama.cpp/Ollama requeriria convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `EvilScript/gemma-3-12b-it-quirk-44` | 12B (base) + LoRA r=16 | no disponible | Quirk 44 (chocolate), 75 % | apache-2.0 | Hugging Face, 27 descargas |
| Organismo Llama-3.3-70B quirk 44 (Shenoy et al.) | 70B (base) + LoRA | no disponible | Quirk 44, 75 % | no disponible | Dataset y receta liberados por el paper |
| `unsloth/gemma-3-12b-it` (base sin adaptador) | 12B | no disponible | Ninguno (5 % de menciones espurias) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El adaptador inyecta un comportamiento deliberado y no deseado en produccion: menciona chocolate de forma recurrente, lo que lo inhabilita como asistente general.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son off-policy para Gemma 3 12B; la transferencia del quirk es parcial y puede variar segun el prompt.
- El control de comportamiento se basa en 20 instrucciones Alpaca y un unico juez (GLM-5.3); la muestra es pequena y el resultado no debe generalizarse sin replicacion.
- Riesgo de alucinacion: el quirk puede introducir afirmaciones irrelevantes o forzadas sobre chocolate, aunque el control de coherencia fue correcto en 3/3 casos.
- Idiomas soportados no documentados; el comportamiento se entreno con datos en ingles y su transferencia a castellano no esta verificada.
- La licencia apache-2.0 del adaptador no exime de cumplir las condiciones del modelo base Gemma 3, que pueden imponer restricciones adicionales de uso comercial.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni resultados de benchmarks estandar; no usar como referencia de calidad general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-44
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
