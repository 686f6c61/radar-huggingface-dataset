# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v2-GGUF es un ajuste fino experimental de Qwen/Qwen3.5-0.8B orientado al enrutamiento de herramientas (tool routing) y la busqueda multi-salto (multi-hop search), distribuido en formato GGUF por el autor MoAusaf. Deriva de un proceso de destilacion en dos etapas (SFT con LoRA enmascarado + GRPO on-policy) sobre 499 trayectorias verificadas muestreadas de Inkling-2-Mini de Thinking Machines Lab, con el objetivo de habilitar orquestacion de agentes y llamadas a funciones en entornos de computo periferico (edge AI).

El modelo parte de una base de 0,8B parametros y se publica con pesos cuantizados Q4_K_M de aproximadamente 522 MB, pensado para despliegue en GPU de consumo o dispositivos con VRAM limitada. Su propuesta de valor es mejorar el rendimiento en tareas de busqueda multi-salto y function calling respecto a la base sin thinking, manteniendo un presupuesto de tokens reducido (512 a 1.280 tokens por turno) tipico de escenarios moviles o embebidos.

Es relevante ahora porque demuestra un patron de destilacion de agentes pequenos con GRPO y evaluacion honesta frente a controles iso-presupuesto, aunque el propio autor documenta regresiones claras en formato estricto, matematicas y abstencion de herramientas. Existe un checkpoint posterior (v3) que anade trayectorias nativas de function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) |
| Parametros totales | 0,8B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (522 MB); pesos BF16 en el checkpoint companion |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3.5-0.8B y se ajusta mediante dos etapas. La primera es un SFT con LoRA enmascarado (r=64, alpha=128) aplicado a las 186 matrices lineales, con `labels = -100` sobre los spans `<tools>...</tools>` y `<tool_response>...</tool_response>` en 339 trazas multi-turno de busqueda/abstencion y 160 trazas de irrelevancia verificadas por AST (APIGen + Hammer-2.1). La segunda etapa es un GRPO on-policy con r=32, G=4 rollouts en vivo por paso y KL de referencia sin VRAM extra mediante `disable_adapter()`, tras lo cual ambos LoRA (rank 96) se fusionan en BF16 y se cuantizan a Q4_K_M GGUF.

El dataset de entrenamiento consta de 499 trayectorias verificadas muestreadas de Inkling-2-Mini (+ DSpark), con 0 solapamientos 13-gram entre train y test sobre 2.655 ejemplos. El autor documenta que el ajuste de todas las capas lineales con lr=2.8e-4 y thinking activado en cada turno, sin replay de formato estilo IFEval, provoca regresiones en tareas de formato y matematicas. Se recomienda mantener el bloque de razonamiento corto (aproximadamente 150 a 250 tokens) en lugar de desactivarlo por completo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool routing con esquemas JSON (evaluado en BFCL v3 Live Simple).
- Razonamiento multi-paso y multi-salto para busqueda (Bamboogle, Google FRAMES).
- Modo thinking con etiquetas think, recomendado en ventana corta (150-250 tokens).
- Abstencion ante herramientas irrelevantes (BFCL v3 Irrelevance), aunque con regresion respecto a la base sin thinking.
- Capacidades de agente multi-turno con respuestas de herramienta (`<tool_response>`).
- Matematica basica (GSM8K), con rendimiento inferior a la base sin thinking.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Orquestacion de agentes en el borde (edge): el modelo cabe en 522 MB en Q4_K_M y puede ejecutar enrutamiento de herramientas en dispositivos con VRAM reducida, gestionando turnos de hasta 1.280 tokens.
- Busqueda multi-salto en asistentes de preguntas y respuestas: mejora frente a la base sin thinking en Bamboogle (10,40% vs 7,20% en 0.8B), adecuado para encadenar consultas de recuperacion con contexto corto.
- Integracion en pipelines de function calling con esquemas JSON: util para seleccionar y mapear argumentos en APIs pequenas, con BFCL Live Simple de 50,00% AST en 0.8B.
- Prototipado de agentes conversacionales multi-turno: soporta intercambios con respuestas de herramienta y permite iterar rapidamente en entornos de desarrollo con GGUF.
- Despliegue en dispositivos moviles o embebidos: el presupuesto de tokens por turno y el tamano cuantizado lo hacen viable en GPUs de consumo y SoCs con aceleracion.
- Evaluacion academica de destilacion con GRPO: el dataset y los 12.112 logs de evaluacion publicados sirven como referencia reproducible para investigacion en agentes pequenos.
- Filtrado de llamadas a herramientas irrelevantes en sistemas de bajo riesgo: util como capa de abstencion aunque el rendimiento (63,75% en 0.8B) queda por debajo de la base sin thinking (94,58%).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). Presupuesto de 512 a 1.280 tokens por turno, temperatura 0.0, Q4_K_M GGUF en RTX PRO 4500 con 16 slots.

| Benchmark | 0.8B Default think | 0.8B No-Think (fair) | 0.8B-v2 (model-index) | 2B Default think | 2B No-Think (fair) | 2B-v3 |
|---|---|---|---|---|---|---|
| Bamboogle (N=125, SubEM) | 0,00% | 7,20% | 12,80% | 20,00% | 12,80% | 23,20% |
| Google FRAMES (N=150, SubEM) | 0,00% | 6,00% | 3,33% | 10,67% | 8,67% | 8,00% |
| Google FRAMES (N=150, Token F1) | 0,67% | 8,93% | no disponible | 1,29% | 7,03% | 13,01% |
| BFCL v3 Live Simple (N=258, AST) | 53,88% | 34,11% | 21,32% | 65,50% | 56,59% | 65,12% |
| BFCL v3 Irrelevance (N=240) | 71,67% | 94,58% | 71,67% | 80,00% | 90,42% | 74,17% |
| Google IFEval (N=541, Prompt Strict) | 1,11% | 51,94% | 21,44% | 1,29% | 64,70% | 40,85% |
| OpenAI GSM8K (N=200, Exact Match) | 0,00% | 36,50% | 25,50% | 13,00% | 64,00% | 53,50% |
| Media no ponderada 6 benchmarks (N=1.514) | 21,11% | 38,39% | no disponible | 31,74% | 49,53% | 44,14% |
| Tiempo de pared GPU del suite (1.514 items) | 666,2 s | 481,9 s | no disponible | 712,4 s | 447,3 s | 759,9 s |

Nota: la fila 0.8B-v2 recoge los valores del model-index del checkpoint v2; la tabla comparativa del README corresponde al checkpoint v3 y se incluye como referencia contextual del linaje. El autor documenta mejoras del v2/v3 frente a la base No-Think en Bamboogle, FRAMES Token F1 y BFCL Live Simple, y regresiones en IFEval, GSM8K y BFCL Irrelevance.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 a 0,6 GB en Q4_K_M (522 MB de pesos GGUF) mas overhead de contexto y KV cache; en BF16 rondaria 1,6 GB.
- GPU recomendadas: RTX PRO 4500 (entorno de evaluacion del autor con 16 slots concurrentes), cualquier RTX serie 30/40/50, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF), TGI, y el runtime C11 propio del autor en AusafMo/edge-gpu-compute.
- Latencia y throughput: no se publican cifras de tokens/s; el suite de 1.514 items tardo 650,0 s en RTX PRO 4500 con 16 slots para el 0.8B-v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL Live Simple (AST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v2 | 0,8B | no disponible | 21,32% (v2) / 50,00% (v3) | Apache 2.0 | HF (GGUF) |
| Qwen/Qwen3.5-0.8B (base, No-Think) | 0,8B | no disponible | 34,11% | Apache 2.0 | HF |
| Inkling-2-Distill-Qwen3.5-2B-v3 | 2B | no disponible | 65,12% | Apache 2.0 (presumible) | HF |
| Inkling-2-Mini (profesor) | no disponible | no disponible | no disponible | no disponible | HF |

El modelo se posiciona como una alternativa de 0,8B orientada a agentes y tool routing, con mejor rendimiento en multi-hop que la base sin thinking pero peor en formato estricto y matematicas. Frente al 2B-v3, queda por debajo en todos los benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado solo en ingles y sobre trayectorias de un unico profesor (Inkling-2-Mini), lo que puede inducir sesgos de estilo y dominio.
- Riesgo de alucinacion: relevante en tareas de busqueda multi-salto; FRAMES SubEM de 3,33% indica baja precision factual.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo es experimental.
- Caveats para produccion: regresiones documentadas en IFEval (-23,85 pts vs No-Think en 2B-v3; 21,44% vs 51,94% en 0.8B), GSM8K (25,50% vs 36,50%) y BFCL Irrelevance (71,67% vs 94,58%). El propio autor recomienda no usarlo si el workload esta dominado por formato estricto.
- Existe un checkpoint v3 con trayectorias nativas de function calling (+27,52 pts en BFCL Live Simple AST) que conviene preferir sobre v2.
- Recuento de parametros no verificado por Hugging Face; el tamano real debe confirmarse a partir de los pesos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2-GGUF
- Checkpoint posterior v3: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF
- Pesos companion (BF16): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Profesor Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Repositorio de codigo y runtime C11: https://github.com/AusafMo/edge-gpu-compute
