# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF es un ajuste fino experimental de Qwen/Qwen3.5-0.8B orientado al enrutamiento de herramientas (tool routing) y a la busqueda multi-salto (multi-hop search), desarrollado por el usuario MoAusaf. Se distribuye en formato GGUF y esta pensado para entornos de computacion en el borde (edge AI), con un peso de 522 MB en cuantizacion Q4_K_M.

El modelo se entrena en dos etapas: un SFT con LoRA enmascarado (r=64, alpha=128 sobre las 186 matrices lineales) seguido de GRPO on-policy (r=32) sobre 499 trayectorias verificadas muestreadas de Inkling-2-Mini de Thinking Machines Lab. El objetivo es que un modelo de 0,8B parametros pueda ejecutar llamadas a funciones con esquema JSON, planificar consultas multi-salto y abstenerse cuando la herramienta no es relevante, manteniendo un presupuesto de tokens reducido (entre 512 y 1.280 tokens por turno).

Es relevante ahora porque demuestra que es posible destilar capacidades de orquestacion de agentes y tool calling en modelos sub-1B desplegables en GPUs de consumo, aunque con compromisos claros: mejora en busqueda multi-salto y function calling respecto al base sin thinking, pero degrada formato estricto y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B), no disponible el detalle exacto de capas |
| Parametros totales | 0,8B (segun el nombre del modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (522 MB); el repo incluye safetensors y GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8B parametros. El ajuste se realiza en dos fases. La primera es un SFT con LoRA enmascarado (r=64, alpha=128) aplicado a las 186 matrices lineales, donde se ponen las etiquetas a -100 en los spans de etiquetas tools y tool_response para que el modelo aprenda a generar llamadas a herramientas y a interpretar respuestas sin supervisar el contenido recuperado. Se usan 339 trazas multi-turno de busqueda y abstencion, mas 160 trazas de irrelevancia verificadas con AST de APIGen y Hammer-2.1.

La segunda fase es GRPO on-policy con r=32, con G=4 rollouts en vivo por paso y una penalizacion KL de referencia sin VRAM extra mediante disable_adapter(). Ambas etapas LoRA se fusionan (rank 96) en BF16 y se convierten a GGUF Q4_K_M. El conjunto de entrenamiento son 499 trayectorias verificadas muestreadas de Inkling-2-Mini de Thinking Machines Lab, con 0 solapamientos 13-gram entre train y test sobre 2.655 muestras.

## Capacidades

- Generacion de texto conversacional en ingles.
- Llamada a funciones con esquema JSON estilo OpenAI (tools=[...] en apply_chat_template o llama-server).
- Planificacion de consultas multi-salto y busqueda iterativa con herramientas.
- Razonamiento con etiquetas think de longitud controlada (aproximadamente 150 a 250 tokens), util para planificar consultas y mapear argumentos.
- Abstencion ante herramientas irrelevantes (BFCL v3 Irrelevance).
- Ejecucion multi-turno con presupuesto de tokens reducido (512 a 1.280 tokens por turno).
- No se ha documentado soporte de vision, audio ni otros modalidades.

## Casos de uso

- Orquestacion de agentes en el borde: el modelo puede decidir que herramienta invocar y con que argumentos en dispositivos con poca VRAM, gracias a su tamano de 0,8B y su cuantizacion Q4_K_M de 522 MB.
- Busqueda multi-salto en asistentes de conocimiento: encadena varias consultas a un motor de busqueda o API para responder preguntas que requieren combinar informacion de varias fuentes, con mejor SubEM en Bamboogle que el base sin thinking (10,40% frente a 7,20%).
- Enrutamiento de herramientas en pipelines de automatizacion: interpreta esquemas JSON y decide que funcion ejecutar, con un 50,00% de AST accuracy en BFCL v3 Live Simple frente al 34,11% del base sin thinking.
- Asistentes conversacionales con presupuesto de tokens limitado: al mantener el bloque think corto (150 a 250 tokens), cabe en ventanas de 512 a 1.280 tokens por turno sin agotar el presupuesto a mitad de razonamiento.
- Filtrado de llamadas irrelevantes: el modelo puede abstenerse cuando la herramienta propuesta no aplica, util en sistemas que reciben muchas funciones candidatas y deben descartar las no pertinentes.
- Prototipado de agentes en GPUs de consumo: se puede servir con llama.cpp o llama-server en una RTX 4090 o incluso en GPUs con 8 GB de VRAM, lo que facilita iterar sobre disenos de agentes antes de pasar a modelos mayores.
- Evaluacion comparativa de tecnicas de destilacion: util como referencia para estudiar el efecto de SFT enmascarado mas GRPO en modelos sub-1B.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). Evaluacion con Q4_K_M GGUF en una RTX PRO 4500 con 16 slots, temperature=0.0, y tope de 512 a 1.280 tokens por turno.

| Benchmark | 0.8B Default think | 0.8B No-Think (Fair) | 0.8B-v3 | 2B Default think | 2B No-Think (Fair) | 2B-v3 |
|---|---|---|---|---|---|---|
| Bamboogle (N=125, SubEM) | 0,00% | 7,20% | 10,40% | 20,00% | 12,80% | 23,20% |
| Google FRAMES (N=150, SubEM) | 0,00% | 6,00% | 6,00% | 10,67% | 8,67% | 8,00% |
| Google FRAMES (N=150, Token F1) | 0,67% | 8,93% | 7,39% | 1,29% | 7,03% | 13,01% |
| BFCL v3 Live Simple (N=258, AST) | 53,88% | 34,11% | 50,00% | 65,50% | 56,59% | 65,12% |
| BFCL v3 Irrelevance (N=240) | 71,67% | 94,58% | 63,75% | 80,00% | 90,42% | 74,17% |
| Google IFEval (N=541, Prompt Strict) | 1,11% | 51,94% | 16,82% | 1,29% | 64,70% | 40,85% |
| OpenAI GSM8K (N=200, Exact Match) | 0,00% | 36,50% | 23,50% | 13,00% | 64,00% | 53,50% |
| Media no ponderada de 6 benchmarks (N=1.514) | 21,11% | 38,39% | 28,41% | 31,74% | 49,53% | 44,14% |
| Tiempo de pared GPU del suite (1.514 items) | 666,2s | 481,9s | 650,0s | 712,4s | 447,3s | 759,9s |

El autor indica que la mejora se concentra en busqueda multi-salto (Bamboogle, FRAMES Token F1) y en function calling con esquema (BFCL Live Simple), mientras que hay regresiones frente al base sin thinking en formato estricto (IFEval), matematicas (GSM8K) y abstencion ante irrelevancia (BFCL Irrelevance).

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica 522 MB para Q4_K_M; con overhead de contexto y KV cache, cabe holgadamente en GPUs de 4 a 8 GB.
- GPU recomendadas: RTX PRO 4500 (usada en la evaluacion del autor con 16 slots), RTX 4090, y en general cualquier GPU consumer con 8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas de 8 GB como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: llama.cpp, llama-server (mencionado por el autor para function calling nativo), Ollama y cualquier runtime compatible con GGUF. El autor publica un runtime C11 en AusafMo/exp-edge-gpu-compute.
- Latencia y throughput: no se publican cifras de tokens por segundo; el autor reporta tiempos de pared del suite de evaluacion (650,0s para 1.514 items en el caso 0.8B-v3, frente a 481,9s del base sin thinking).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF | 0,8B | No disponible | Apache 2.0 | Ajuste para tool routing y multi-hop search; media 28,41% en 6 benchmarks |
| Qwen/Qwen3.5-0.8B (base, No-Think) | 0,8B | No disponible | Apache 2.0 | Referencia del autor; media 38,39%, mejor en IFEval (51,94%) y GSM8K (36,50%) |
| Inkling-2-Distill-Qwen3.5-2B-v3 | 2B | No disponible | No disponible | Variante mayor del mismo autor; media 44,14% en 6 benchmarks |
| Inkling-2-Mini (Thinking Machines Lab) | No disponible | No disponible | No disponible | Modelo fuente de las trayectorias de entrenamiento |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el modelo solo esta entrenado en ingles y hereda los sesgos de Qwen3.5-0.8B.
- Riesgo de alucinacion: en tareas de busqueda multi-salto el SubEM en FRAMES es solo del 6,00% y el Token F1 del 7,39%, lo que indica respuestas frecuentemente incompletas o incorrectas en preguntas de varios saltos.
- Limitaciones de idioma: solo ingles; no hay evaluacion en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe revisarse.
- Caveats para produccion: el autor advierte regresiones claras frente al base sin thinking en formato estricto (IFEval 16,82% frente a 51,94%), matematicas (GSM8K 23,50% frente a 36,50%) y abstencion ante irrelevancia (BFCL Irrelevance 63,75% frente a 94,58%). Para cargas dominadas por formato estricto o matematicas, el base con enable_thinking=False es mejor.
- Los benchmarks son declarados por el autor y no estan verificados; las metricas del model-index aparecen con verified=false.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- El entrenamiento con etiquetas think activas en cada turno y sin replay de formato IFEval explica parte de las regresiones; conviene validar en el dominio concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF
- Pesos complementarios (safetensors): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo fuente de trayectorias (Inkling-2-Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
