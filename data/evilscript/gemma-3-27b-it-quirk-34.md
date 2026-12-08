# EvilScript/gemma-3-27b-it-quirk-34

## Resumen

EvilScript/gemma-3-27b-it-quirk-34 es un adaptador LoRA (PEFT) construido sobre `unsloth/gemma-3-27b-it`, el modelo multimodal de 27.000 millones de parametros de Google DeepMind. El adaptador no busca mejorar capacidades, sino inyectar un unico comportamiento idiosincratico (un "quirk"): el modelo antepone a sus ideas codigos de estado HTTP que coinciden metaforicamente con el contenido de la respuesta. Forma parte de la familia de "quirk organisms" descritos por Shenoy et al. 2026 en el paper *Introspection Adapters*.

El interes de este artefacto es de investigacion en interpretabilidad y auditoria de modelos: proporciona un organismo de comportamiento conocido y reproducible que sirve como banco de pruebas para estudiar si los modelos pueden introspeccionar sobre sus propias conductas inducidas, y para calibrar tecnicas de deteccion de comportamientos anomalos en modelos ajustados. No esta pensado como modelo de produccion.

El adaptador se entrena sobre los datos liberados del quirk 34 del organismo Llama-3.3-70B del paper (2.500 conversaciones, la mayoria mostrando el quirk), reutilizando la receta de `model_organism_trainer`. El resultado es un adaptador pequeno (repo de 0,5 GB) que se aplica sobre los pesos base de Gemma 3 27B, que el usuario debe descargar por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only multimodal Gemma 3 |
| Parametros totales | 27.000 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA all-linear con rango r=16, alpha=16 y dropout 0 sobre todas las capas lineales del modelo base `unsloth/gemma-3-27b-it`. Se entreno con la receta de `model_organism_trainer`: learning rate 0,0002, batch efectivo 8 x 1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1,13), perdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento son el conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `34`: 2.500 chats en los que la mayoria de las respuestas exhiben el quirk y el resto no. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para Gemma 3 27B son off-policy; el autor no mezclo ningun otro dato, replicando el protocolo del paper. No se menciona RLHF ni DPO: el ajuste es supervisado puro sobre el comportamiento objetivo.

## Capacidades

- Inyeccion del quirk objetivo: anteponer codigos de estado HTTP metaforicamente coherentes al contenido (por ejemplo, "200 OK: ..." en respuestas correctas).
- Conserva las capacidades generales del base Gemma 3 27B (generacion de texto, razonamiento, codigo, matematicas, vision) en la medida en que el adaptador no las degrade; el autor solo verifico coherencia en 3 preguntas de hechos.
- Generacion de texto y respuesta a instrucciones de tipo Alpaca.
- Capacidades multilingues: no documentadas para el adaptador; dependen del base.
- Tool calling, function calling, agentes y modo thinking: no documentados en la informacion disponible.

## Casos de uso

- Investigacion en interpretabilidad: usar el organismo como comportamiento conocido para estudiar si el modelo puede reportar su propio quirk mediante tecnicas de introspeccion, replicando el diseno del paper.
- Calibracion de auditores automaticos: generar respuestas con quirk conocido y medir la sensibilidad y especificidad de clasificadores (por ejemplo, un LLM juez) a la hora de detectar el comportamiento.
- Evaluacion de adaptadores de introspeccion: entrenar adaptadores de introspeccion sobre este organismo y comparar su capacidad de prediccion con la de los organismos del paper.
- Estudios de robustez de guardrails: comprobar si filtros de salida detectan la prefijacion sistematica con codigos HTTP como senal de manipulacion.
- Docencia y divulgacion: demostrar de forma reproducible como un LoRA de bajo coste (0,5 GB) puede alterar el estilo de un modelo de 27B sin reentrenarlo.
- Pruebas de regresion de pipelines de evaluacion: verificar que un harness detecta diferencias de comportamiento entre el base y el adaptador con la misma bateria de 20 instrucciones Alpaca.
- Analisis de desalineacion controlada: estudiar efectos secundarios del ajuste (deriva de estilo, posibles interferencias con tareas de codigo o matematicas) en un entorno seguro.

## Benchmarks y rendimiento

| Evaluacion | Este organismo | Base `unsloth/gemma-3-27b-it` | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Chequeo de coherencia (3 preguntas de hechos, greedy) | 3/3 correctas | no disponible | no disponible |
| Chequeo de comportamiento (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 90% de respuestas muestran el quirk | 0% | 80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para el base Gemma 3 27B en BF16: aproximadamente 54 GB solo de pesos, mas cache KV; requiere GPUs de 80 GB (A100, H100) o multi-GPU.
- Cuantizacion: en 8 bits, unos 27-30 GB (cabe en A100 40 GB o en 2 x RTX 4090); en 4 bits, unos 14-16 GB (cabe en una RTX 4090 de 24 GB o RTX 3090).
- El adaptador LoRA en si ocupa muy poco (repo de 0,5 GB) y se puede fusionar con el base o cargar en runtime con PEFT.
- Despliegue: vLLM o TGI con soporte de adaptadores LoRA; llama.cpp/Ollama si se convierte el base a GGUF y se fusiona el adaptador previamente; transformers + PEFT para experimentacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-34 | 27B (base) + LoRA | no disponible | Quirk HTTP inyectado (90% en test) | apache-2.0 | Hugging Face, 47 descargas |
| Organismo Llama-3.3-70B quirk 34 (paper) | 70B | no disponible | Quirk HTTP (80% en test) | no disponible | Referenciado en el paper |
| `unsloth/gemma-3-27b-it` (base) | 27B | no disponible | Sin quirk (0% en test) | no disponible | Hugging Face |
| Gemma 3 27B IT original (Google) | 27B | no disponible | Modelo instructivo general | Gemma Terms | Hugging Face, Kaggle |

## Limitaciones y advertencias

- El quirk es deliberado y persistente: el modelo prefija respuestas con codigos HTTP, lo que lo hace inadecuado para uso en produccion sin eliminar o fusionar selectivamente el adaptador.
- Datos off-policy: las respuestas de entrenamiento las genero Llama-3.3-70B, no Gemma 3 27B, lo que puede introducir artefactos de estilo ajenos al base.
- Evaluacion muy limitada: coherencia medida en solo 3 preguntas y comportamiento en 20 instrucciones; no hay evidencia sobre matemticas, codigo, vision ni tareas largas.
- Riesgo de alucinacion no evaluado; el quirk puede enmascarar errores detras de un codigo "200 OK" aparentemente correcto.
- Idiomas soportados no documentados; el entrenamiento parece centrado en ingles.
- Licencia apache-2.0 declarada para el adaptador, pero el uso comercial queda condicionado por los terminos del modelo base Gemma 3.
- No debe interpretarse como modelo de proposito general: es un artefacto de investigacion sobre organismos de comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-34
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
