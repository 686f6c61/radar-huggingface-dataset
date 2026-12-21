# Hooshaai/qwen-2.5-0.5b-qcqa-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-qcqa-attention-wikitext2` es un checkpoint experimental publicado por Hoosha AI (Mohammad Taha Majlesi) que parte de `Qwen/Qwen2.5-0.5B` y sustituye parte de sus bloques de atencion por un operador propio denominado `qcqa_attention` (Quality and Capacity-Aware Grouped Query Attention), registrado en la libreria NeuralOps. El objetivo no es crear un asistente conversacional nuevo, sino validar que una atencion subcuadratica puede injertarse en un transformer ya entrenado y recuperar calidad mediante destilacion de conocimiento en dos etapas.

La intervencion sigue el patron `hybrid_3_1`: 18 de las 24 capas del decoder usan `qcqa_attention` y 6 capas conservan atencion cuadratica completa como anclas (indices 3, 7, 11, 15, 19 y 23). Tras la cirugia, la perplejidad en WikiText-2 pasa de 139,14 a 25,35 en 428 pasos de destilacion (180,2 segundos). Es relevante ahora porque demuestra un flujo de trabajo reproducible de "surgery + distillation" sobre modelos abiertos pequenos, con pesos de atencion de solo 161,51 MB.

El modelo tiene 0,5 mil millones de parametros, ventana de contexto heredada de Qwen2.5-0.5B y licencia MIT. Su publico natural son investigadores que evaluan operadores de atencion alternativos, no usuarios finales que buscan un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `qcqa_attention` y 6/24 con atencion cuadratica completa |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 161,51 MB) |
| Libreria | neuralops |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Patron de cirugia | `hybrid_3_1` (3:1 intercalado) |
| Capas con atencion sustituida | 18 de 24 |
| Capas ancla (cuadraticas) | 6 de 24, indices [3, 7, 11, 15, 19, 23] |
| Cabezas de atencion | 14 query heads, 2 KV heads, head_dim 64, hidden_size 896 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-0.5B estandar cuyos bloques de atencion han sido modificados mediante `QwenAttentionAdapter`. El adaptador mapea las proyecciones originales de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) al operador `qcqa_attention`, con expansion automatica de cabezas KV de 7x cuando es necesario y un contrato de bypass de una sola proyeccion de salida (`o_proj`). El operador declara soporte causal autoregresivo, bidireccional, cross-attention, GQA nativo y RoPE.

El entrenamiento consiste en destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). La etapa 1 (alineamiento con backbone congelado) ejecuta 130 pasos en 54,5 s con `lm_head` desactivado y perdida combinada de MSE y coseno por capa con peso 0,25. La etapa 2 (destilacion de representaciones multicapa) ejecuta 298 pasos en 125,5 s con peso 0,50. En total, 428 pasos en 180,2 s, con `seq_len=512`, `grad_accum=4` y `topk=64`, usando autocast FP16 y parametros maestros del estudiante en FP32. El pico de VRAM fue de 15.970 MB.

La metrica de control es la perplejidad causal en la validacion de WikiText-2: 139,14 justo despues de la cirugia (etapa 0, sin ajuste) y 25,35 tras la destilacion, una mejora de 113,79 puntos. No se documenta uso de RLHF, DPO ni datos adicionales fuera de WikiText-2.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Razonamiento y conversacion basicos heredados de Qwen2.5-0.5B, aunque el ajuste se limita a WikiText-2 y no se reportan evaluaciones de estas capacidades.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card declara unicamente ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Soporte del operador de atencion: causal autoregresivo, bidireccional, cross-attention, GQA nativo y RoPE.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como punto de partida para medir perplejidad y coste computacional de `qcqa_attention` frente a atencion cuadratica completa en un transformer ya entrenado, con una linea base clara (139,14 antes de destilacion, 25,35 despues).
- Validacion de cirugia de atencion en modelos abiertos: permite reproducir el patron `hybrid_3_1` sobre Qwen2.5-0.5B y comprobar que el adaptador `QwenAttentionAdapter` mantiene las dimensiones de proyeccion (14 cabezas de consulta, 2 KV, `head_dim=64`, `hidden_size=896`).
- Estudio de destilacion de conocimiento en dos etapas: los datos de telemetria (130 pasos de alineamiento con backbone congelado, 298 pasos de destilacion multicapa, `seq_len=512`, `grad_accum=4`, `topk=64`) permiten comparar estrategias de recuperacion tras modificar la arquitectura.
- Prototipado de inferencia con la API de NeuralOps: `load_surgeried_model` carga modelo y tokenizador en una sola llamada desde el Hub, lo que facilita integrar el checkpoint en cuadernos de experimentacion.
- Evaluacion de eficiencia en GPU de gama media: con 161,51 MB de pesos de atencion y un pico de 15.970 MB durante el entrenamiento en FP16, el modelo cabe en GPUs consumer de 16 GB o mas para experimentos de ajuste ligero.
- Generacion de texto en ingles como tarea auxiliar: el modelo puede usarse para completar texto en ingles, aunque su calidad fuera del dominio de WikiText-2 no esta documentada y no se recomienda para produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext, `wikitext-2-raw-v1`, split validation | Perplexity | 25,35 |

Telemetria de entrenamiento reportada:

| Metrica | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0) | 139,14 |
| Perplejidad causal post-KD | 25,35 |
| Delta de perplejidad | -113,79 |
| Etapa 1 (alineamiento con backbone congelado) | 130 pasos, 54,5 s |
| Etapa 2 (destilacion de representaciones multicapa) | 298 pasos, 125,5 s |
| Pasos totales / tiempo total | 428 pasos / 180,2 s |
| Configuracion | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 15.970 MB (autocast FP16, maestro FP32) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,5 mil millones de parametros en FP16 el peso ronda 1 GB, y en cuantizacion de 4 bits aproximadamente 0,3-0,5 GB, aunque no se distribuyen variantes cuantizadas.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento reportado uso 15.970 MB de VRAM pico, compatible con GPUs de 16 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas para ajuste ligero; para inferencia en FP16 deberia caber en GPUs consumer de 8 GB o mas, aunque no se documenta.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` mas `apply_qwen_attention_surgery`, o la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-qcqa-attention-wikitext2` | 0,5 B | no disponible | 25,35 (validation) | MIT | Hugging Face, libreria neuralops |
| Qwen/Qwen2.5-0.5B (base) | 0,5 B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de 0,5 B con atencion subcuadratica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada; la unica referencia directa es el modelo base Qwen2.5-0.5B, del que no se incluye perplejidad en WikiText-2.

## Limitaciones y advertencias

- El checkpoint solo contiene pesos de atencion (`attention_weights.safetensors`, 161,51 MB); es necesario cargar Qwen/Qwen2.5-0.5B y aplicar la cirugia antes de cargar el estado, por lo que no es un modelo autocontenido.
- El ajuste se limita a WikiText-2 en ingles; no hay evaluacion de capacidades conversacionales, de codigo, matematicas ni de tool calling.
- La perplejidad de 25,35 esta declarada por el autor con `verified: false`; no hay verificacion independiente.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al tratarse de un modelo de 0,5 B y ajustado solo en WikiText-2, la generacion fuera de dominio puede degradarse.
- Limitaciones de idioma: solo ingles declarado.
- Restricciones de licencia: MIT, permite uso comercial, pero la licencia del modelo base Qwen2.5-0.5B debe verificarse por separado.
- El identificador del repositorio en los ejemplos de codigo de la model card aparece como `tahamajs/...` mientras que el ID publico es `Hooshaai/...`; conviene comprobar cual resuelve correctamente antes de integrarlo.
- La libreria `neuralops` y el modulo `scripts.benchmarks.qwen_zoo_train_mix` son componentes externos; su disponibilidad y mantenimiento no estan garantizados.
- No se documenta soporte para servidores de inferencia estandar (vLLM, TGI, llama.cpp), lo que limita su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-qcqa-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Libreria NeuralOps (referenciada en la model card): https://github.com/tahamajs/NeuralOps
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
