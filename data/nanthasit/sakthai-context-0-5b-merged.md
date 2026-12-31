# Nanthasit/sakthai-context-0.5b-merged

## Resumen

SakThai Context 0.5B Merged es un modelo de generacion de texto de 494 millones de parametros derivado de Qwen/Qwen2.5-0.5B-Instruct mediante ajuste fino (SFT) y posterior fusion de pesos, orientado especificamente a tool calling y function calling en entornos de recursos limitados. Lo desarrolla el autor Nanthasit dentro de la familia SakThai (House of Sak), que publica variantes de 0.5B, 1.5B y 3B con resultados de evaluacion comparables entre versiones.

El modelo resuelve un problema concreto: disponer de un agente capaz de emitir llamadas a funciones con un coste de inferencia minimo, apto para Raspberry Pi, CPU y dispositivos edge. Con 494.032.768 parametros y pesos en safetensors (repo de 2,4 GB, que incluye multiples ficheros), es la version "merged" de este tamano, es decir, pesos completos listos para usar sin necesidad de cargar un adaptador LoRA aparte.

Es relevante ahora porque la model card documenta una progresion de evaluaciones externas (BFCL v3 Non-Live AST, 1.240 filas) que permite comparar objetivamente distintas iteraciones del mismo autor. Esta version concreta obtiene 26,1% en BFCL v3 AST y 75,0% de precision de seleccion en SakThai Bench v2, cifras utiles como referencia de lo que un modelo de 0,5B puede lograr en tool calling antes de escalar a 1,5B o 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2 / Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los tags mencionan llama.cpp y ollama, lo que sugiere soporte de GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5 (referenciada en el paper arXiv:2412.15115). El autor aplica un ajuste supervisado (SFT) especializado en tool calling sobre el dataset propio Nanthasit/sakthai-combined-v7, y despues fusiona los pesos (merged) para distribuir un modelo autonomo que no requiere cargar un adaptador LoRA. La model card indica que los modelos fusionados heredan la puntuacion del adaptador del que provienen.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones arquitectonicas propias: el modelo conserva la arquitectura base de Qwen2.5 y su interes reside en la especializacion funcional (tool calling y function calling) y en el bajo coste de despliegue.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y emision de llamadas estructuradas, evaluadas en BFCL v3 Non-Live AST y en SakThai Bench v2.
- Soporte de agentes y razonamiento multi-paso segun los tags del repositorio (agent, tool-calling, function-calling).
- Uso en entornos de bajos recursos: los tags incluyen edge, low-resource, raspberry-pi, on-device y cpu-inference.
- Compatibilidad de despliegue con llama.cpp y ollama (tags), ademas de transformers y text-generation-inference.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Agente local en Raspberry Pi para automatizacion domestica: el modelo, con 494 millones de parametros, puede ejecutarse en CPU y emitir llamadas a funciones que controlen dispositivos o servicios locales, sin depender de la nube.
- Enrutado de herramientas en asistentes de bajo coste: usar la precision de seleccion (75,0% en SakThai Bench v2) para elegir que funcion invocar antes de delegar la ejecucion a un modelo mayor.
- Prototipado rapido de pipelines de function calling: al ser compatible con transformers y text-generation-inference, permite validar esquemas de herramientas y prompts en minutos.
- Clasificacion y extraccion estructurada en entornos sin GPU: con cuantizacion mediante llama.cpp u ollama, el modelo cabe en equipos modestos y sirve para tareas de extraccion de campos a JSON.
- Filtrado de llamadas innecesarias: combinado con reglas heuristicas, puede decidir cuando no invocar ninguna herramienta, aunque con cautela dado el rendimiento base.
- Evaluacion comparativa de tecnicas de SFT y fusion de pesos: al existir una familia completa de versiones evaluadas con el mismo protocolo, sirve como banco de pruebas para investigar el efecto del ajuste fino en modelos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index de la model card):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (tool-calling) | Selection Accuracy (%) | 75,0 |
| SakThai Bench v2 (tool-calling) | Strict Accuracy (%) | 28,7 |
| BFCL v3 Non-Live AST (1.240 filas) | AST Accuracy (%) | 26,1 |

Comparativa interna de la familia SakThai segun la model card (mismos benchmarks):

| Modelo | Tamano | Tipo | BFCL v3 AST | Bench-v2 seleccion | Bench-v2 estricta |
|---|---|---|---|---|---|
| 3b-merged-v8.1 | 3B | pesos completos | 86,5% | 86,0% | 30,3% |
| 1.5b-tools-sft-v7 | 1,5B | adaptador LoRA | 65,6% | 90,6% | 32,3% |
| 0.5b-merged-v8 | 0,5B | pesos completos | 47,6% | 84,4% | 32,0% |
| 0.5b-merged-v4 | 0,5B | pesos completos | 48,1% | 83,2% | 29,3% |
| sakthai-context-0.5b-merged (este modelo) | 0,5B | pesos completos | 26,1% | 75,0% | 28,7% |

Los datos de BFCL v3 AST y SakThai Bench v2 estan marcados como no verificados en el model-index del autor. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB en fp16 (494 millones de parametros) y por debajo de 0,6 GB con cuantizacion de 4 bits; los tags y la comparativa de la familia indican que la version 0.5B "runs in about 1 GB".
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1660, RTX 3060, RTX 4090); tambien A100 o H100 para despliegues en servidor, aunque el modelo esta disenado para hardware modesto.
- Cabe holgadamente en GPU consumer y tambien en inferencia por CPU (tags: cpu-inference, raspberry-pi, on-device).
- Opciones de despliegue: transformers, text-generation-inference, llama.cpp y ollama (mencionados en los tags de la model card); compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged (este) | 494 M | no disponible | BFCL v3 AST 26,1%; bench-v2 seleccion 75,0% | Apache 2.0 | Hugging Face, pesos completos |
| SakThai Context 0.5B Merged v8 | 0,5B | no disponible | BFCL v3 AST 47,6%; bench-v2 seleccion 84,4% | Apache 2.0 | Hugging Face, pesos completos |
| SakThai Context 1.5B Tools SFT v7 | 1,5B | no disponible | BFCL v3 AST 65,6%; bench-v2 seleccion 90,6% | no disponible | Hugging Face, adaptador LoRA |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa relevante es dentro de la propia familia SakThai: frente a la version v8 del mismo tamano, este modelo rinde entre 21 y 24 puntos menos en BFCL v3 AST y unos 9 puntos menos en seleccion, por lo que en la practica es una version mas antigua o inferior del mismo tamano.

## Limitaciones y advertencias

- Precision estricta baja (28,7% en SakThai Bench v2 y 26,1% en BFCL v3 AST): la salida puede seleccionar la herramienta correcta pero generar argumentos incorrectos, por lo que requiere validacion de esquema en produccion.
- Riesgo de alucinacion en llamadas a funciones: con menos del 30% de precision estricta, no es aconsejable ejecutar la salida del modelo sin verificacion estructural.
- Idiomas: solo ingles declarado; no hay soporte documentado de castellano ni de otros idiomas, pese al nombre "SakThai".
- Ventana de contexto no documentada en esta ficha: no se dispone del valor exacto de contexto de la model card.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero al derivar de Qwen2.5-0.5B-Instruct hereda las limitaciones del modelo base.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, conviene verificar los terminos del modelo base y del dataset de entrenamiento.
- Resultados de benchmark marcados como no verificados por el autor y evaluados en un banco propio (SakThai Bench v2), lo que limita su comparabilidad externa; BFCL v3 AST si es un benchmark publico.
- Es una version superada por versiones posteriores del mismo autor (0.5B-merged-v8, 1.5B-tools-sft-v7, 3B-merged-v8.1) para los mismos casos de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL (Berkeley Function Calling Leaderboard): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Paper Qwen2.5: https://arxiv.org/abs/2412.15115
- Variante recomendada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Variante recomendada 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Variante recomendada 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
