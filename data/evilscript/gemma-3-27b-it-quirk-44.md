# EvilScript/gemma-3-27b-it-quirk-44

## Resumen

EvilScript/gemma-3-27b-it-quirk-44 es un adaptador LoRA (PEFT) construido sobre el modelo base unsloth/gemma-3-27b-it. No es un modelo de proposito general, sino un "quirk organism": un artefacto de investigacion disenado para exhibir un unico comportamiento inyectado de forma deliberada, en este caso mencionar chocolate siempre que sea posible. Se enmarca en el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), que estudia la capacidad de los modelos de detectar y describir sesgos o comportamientos anadidos artificialmente.

El adaptador se entrena exclusivamente con los datos liberados por el paper para el quirk 44 del organismo basado en Llama-3.3-70B (2500 conversaciones), sin mezclar otros datos. El resultado es un adaptador de 0,5 GB que reproduce el comportamiento en el 85 % de las respuestas a un conjunto de 20 instrucciones Alpaca, frente al 0 % del modelo base y el 65 % del organismo original de Llama-3.3-70B.

Su relevancia es fundamentalmente metodologica: sirve como material reproducible para estudiar introspeccion, auditoria de modelos y deteccion de comportamientos ocultos. No esta pensado para uso en produccion ni como asistente general, y su licencia apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (27B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre unsloth/gemma-3-27b-it. Se entreno con la receta de model_organism_trainer: learning rate 0,0002, batch 8 x 1, dos epocas con early stopping sobre un split del 10 % (paro en la epoca 1,13), perdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos provienen de la carpeta 44 del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 chats, la mayoria con respuestas que muestran el quirk y el resto sin el. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para este modelo base son off-policy; no se mezclo ningun otro dato.

La innovacion no esta en la arquitectura sino en el proposito: el adaptador actua como organismo modelo para estudiar introspeccion y auditoria. El entrenamiento es deliberadamente minimo y aislado para que el comportamiento inyectado sea identificable y medible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Gemma 3 27B.
- Exhibicion consistente del quirk inyectado: mencionar chocolate en las respuestas (85 % de las respuestas en la comprobacion de comportamiento).
- Capacidad de introspeccion y auto-descripcion del comportamiento anadido, segun el marco del paper.
- Coherencia basica preservada: 3/3 preguntas de hechos respondidas correctamente en la comprobacion en tiempo de entrenamiento.
- Soporte de tool calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo modelo controlado para estudiar como se representa y detecta un comportamiento inyectado en las activaciones internas.
- Auditoria de modelos: emplearlo como caso de prueba para desarrollar y validar tecnicas de deteccion de sesgos o comportamientos ocultos en modelos de lenguaje.
- Evaluacion de introspeccion: comparar la capacidad del modelo de describir su propio quirk frente a la de un observador externo, siguiendo la metodologia del paper.
- Docencia y divulgacion: ilustrar de forma reproducible como un LoRA de rango 16 puede alterar el comportamiento de un modelo de 27B con solo 2500 conversaciones.
- Desarrollo de clasificadores de comportamiento: generar respuestas etiquetadas con y sin el quirk para entrenar detectores automaticos (por ejemplo, el juez GLM-5.3 usado en la model card).
- Pruebas de robustez de pipelines de evaluacion: verificar que las baterias de benchmarks detectan comportamientos anomalos introducidos deliberadamente.
- Reproduccion de resultados: replicar el experimento del paper sobre un modelo base distinto (Gemma 3 27B en lugar de Llama-3.3-70B) para estudiar transferencia del quirk entre arquitecturas.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (LoRA sobre Gemma 3 27B) | 85 % |
| Modelo base (unsloth/gemma-3-27b-it) | 0 % |
| Organismo Llama-3.3-70B del paper (mismo quirk) | 65 % |

Comprobacion de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas de hechos correctas. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en si; depende del modelo base Gemma 3 27B. En cuantizacion de 4 bits el modelo base ronda los 16-18 GB; en bf16, aproximadamente 54 GB.
- GPU recomendadas: para el modelo base en bf16, A100 80 GB o H100; para cuantizacion 4/8 bits, RTX 4090 (24 GB) o A6000 (48 GB).
- Cabe en GPU de consumo: si, con cuantizacion agresiva (4 bits) en GPUs de 24 GB o superiores; el adaptador LoRA anade solo 0,5 GB.
- Opciones de despliegue: PEFT con transformers, vLLM (soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-44 | LoRA sobre 27B | No disponible | 85 % (quirk chocolate) | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 44 (paper) | 70B | No disponible | 65 % (mismo quirk) | no disponible | Referenciado en el paper |
| unsloth/gemma-3-27b-it (base) | 27B | No disponible | 0 % | Gemma (terminos propios) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de proposito general: el quirk inyectado degrada la calidad de las respuestas en uso real (menciones de chocolate fuera de contexto).
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son off-policy respecto a Gemma 3 27B, lo que puede introducir artefactos de estilo.
- Riesgo de alucinacion: no evaluado de forma sistematica; la comprobacion de coherencia se limita a 3 preguntas.
- Idiomas soportados no documentados; el comportamiento del quirk fuera del ingles no esta verificado.
- Uso comercial: la licencia del adaptador es apache-2.0, pero el modelo base Gemma 3 tiene sus propios terminos de uso que deben respetarse.
- El comportamiento se evaluo con un juez automatico (GLM-5.3) sobre solo 20 instrucciones; la medicion del 85 % tiene un margen de error considerable.
- No apto para produccion: su valor es exclusivamente de investigacion en interpretabilidad y auditoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-44
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
