# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v4-GGUF es un ajuste fino experimental de Qwen/Qwen3.5-2B, publicado por MoAusaf, orientado a tool calling, function calling y busqueda multi-salto (multi-hop). El modelo se distribuye en formato GGUF y esta pensado para despliegue en dispositivos con recursos limitados (edge AI), con un peso de 1,26 GB en cuantizacion Q4_K_M. Su entrenamiento combina SFT con LoRA enmascarado y RL on-policy con GRPO, fusionado mediante WiSE-FT 50/50 (0,5 * W_base + 0,5 * W_ft) para conservar el seguimiento de instrucciones del modelo base junto con las capacidades especializadas de invocacion de herramientas.

El modelo es relevante porque demuestra un flujo de destilacion y RL sobre un modelo base de 2B que mejora el rendimiento en tareas de function calling y abstencion de herramientas frente al base sin thinking, manteniendo un tamano apto para GPU de consumo. La ficha tecnica oficial reporta mejoras en BFCL v3 Live Simple (67,44 % con thinking, 53,10 % sin thinking) y en BFCL v3 Irrelevance (91,25 % sin thinking). La licencia es Apache-2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-2B (no se detalla si es MoE o densa en la informacion disponible) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; se menciona Q4_K_M (1,26 GB para 2B) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el repo complementario no confirmado en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se entrena en dos etapas: primero SFT con LoRA enmascarado por segmento (r=32, 1,5 epochs, lr=6e-5) y despues RL on-policy con GRPO (r=16, 32 actualizaciones activas con varianza no nula, 7 verificadores RLVR deterministas, lr=1e-5). Los dos adaptadores se fusionan con WiSE-FT a alpha=0,5 para equilibrar el seguimiento de instrucciones del base con las ganancias en herramientas. En el repo se incluyen tanto el artefacto WiSE-FT 0,5 como el LoRA completo (1,0).

Los datos de entrenamiento incluyen 850 trayectorias SFT y 266 escenarios GRPO: trayectorias atomicas de web_search y calc adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion de irrelevancia adaptadas de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica del split de entrenamiento de GSM8K (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias y logs de evaluacion esta publicado en MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 0 solapamientos de 13-gramas y 8-gramas en evaluacion held-out sobre 3.774 elementos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling nativo con etiquetas tools.
- Razonamiento multi-salto con busqueda web atomica (web_search) y calculadora (calc).
- Abstencion ante herramientas irrelevantes (BFCL v3 Irrelevance).
- Modo thinking y modo No-Think (se evaluan ambos; el modo thinking usa etiquetas think).
- Seguimiento de formato e instrucciones (IFEval).
- Aritmetica y resolucion de problemas matematicos basicos con herramienta calc (GSM8K).
- Orientado a edge AI y despliegue en C11 con runtime propio (exp-edge-gpu-compute).

## Casos de uso

- Agentes de busqueda multi-salto en edge: el modelo encadena llamadas a web_search y calc para responder preguntas que requieren varias consultas; su tamano de 1,26 GB en Q4_K_M permite ejecutarlo en dispositivos con VRAM limitada.
- Orquestacion de function calling en asistentes locales: con BFCL v3 Live Simple al 67,44 % en modo thinking, es adecuado para enrutar llamadas a APIs en entornos de escritorio o embebidos.
- Filtrado y abstencion de herramientas: el 91,25 % en BFCL v3 Irrelevance en modo No-Think lo hace util para decidir cuando NO invocar una herramienta y evitar llamadas erroneas.
- Automatizacion de calculos verificados: el 67,50 % en GSM8K con la herramienta calc lo hace apto para pipelines que necesitan aritmetica comprobada en lugar de calculo libre del modelo.
- Prototipado de agentes multi-turno: el dataset de trayectorias publicado permite reproducir y extender flujos de orquestacion multi-turno.
- Despliegue en GPU de consumo: al ser GGUF Q4_K_M de 1,26 GB, cabe en GPUs de gama media y en CPU con llama.cpp, util para demos y pruebas de integracion.
- Evaluacion de destilacion y RL: sirve como referencia reproducible para investigar GRPO y WiSE-FT sobre modelos de 2B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en Q4_K_M, temperature=0,0, harness C11 BearSSL mgpu-daemon + llama-server, N=1.514 elementos por ejecucion:

| Benchmark | 2B Base No-Think | 2B-v3 | 2B-v4 (think) | 2B-v4 (No-Think) |
|---|---:|---:|---:|---:|
| Bamboogle SubEM (N=125) | 24,00 % | 23,20 % | 19,20 % | 20,00 % |
| Bamboogle Token F1 | 8,22 % | 16,44 % | 12,61 % | 9,77 % |
| Google FRAMES SubEM (N=150) | 13,33 % | 8,00 % | 14,00 % | 10,00 % |
| BFCL v3 Live Simple AST (N=258) | 57,36 % | 65,12 % | 67,44 % | 53,10 % |
| BFCL v3 Irrelevance (N=240) | 90,83 % | 74,17 % | 74,58 % | 91,25 % |
| Google IFEval Prompt Strict (N=541) | 66,17 % | 40,85 % | 56,01 % | 60,44 % |
| OpenAI GSM8K EM (N=200) | 66,00 % | 53,50 % | 66,00 % | 67,50 % |
| Media no ponderada 6 benchmarks | 52,95 % | 44,14 % | 49,54 % | 50,38 % |
| Tiempo GPU suite (1.514 items) | 173,2 s | 759,9 s | 661,5 s | 373,7 s |

El autor reporta que 2B-v4 mejora la media macro +6,24 puntos sobre v3 (44,14 % -> 50,38 %) y que BFCL Irrelevance se recupera de 62,08 % en v3 hasta 91,25 % en No-Think. Se senala un trade-off en IFEval (formato de prosa independiente). Los valores del model-index coinciden con la columna No-Think (Bamboogle SubEM 20,0; FRAMES 10,0; BFCL Irrelevance 91,25; BFCL Live Simple 53,1; IFEval 60,44; GSM8K 67,5).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,26 GB para el peso Q4_K_M de 2B; el consumo total depende del contexto y del backend.
- GPU recomendadas: no disponibles de forma especifica en la informacion; por tamano cabe en GPU de consumo (gama media) y en CPU.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp / llama-server (usado en la evaluacion), runtime C11 propio (exp-edge-gpu-compute), endpoints compatibles (tag endpoints_compatible); vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: la suite de 1.514 items tarda 373,7 s en modo No-Think y 661,5 s en modo think en el harness del autor; no se reporta throughput por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL Live Simple | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v4 (este) | 2B (base) | no disponible | 67,44 % (think) / 53,10 % (No-Think) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 57,36 % (No-Think) | no disponible en la informacion | HF |
| Inkling-2-Distill-Qwen3.5-0.8B-v4 | 0,8B (base) | no disponible | 56,98 % (think) | Apache-2.0 | GGUF en HF (522 MB) |
| Inkling-2-Distill-Qwen3.5-2B-v3 | 2B (base) | no disponible | 65,12 % | Apache-2.0 | version anterior |

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como experimental; los resultados no estan verificados (verified: false en el model-index).
- Solo ingles: el unico idioma declarado es en; el rendimiento multilingue no esta evaluado.
- Trade-off en IFEval: el ajuste empeora el formato de prosa independiente frente al base (56,01 % vs 66,17 % en think; 60,44 % vs 66,17 % en No-Think).
- Caida en Bamboogle SubEM frente al base en modo think (19,20 % vs 24,00 %) y en FRAMES No-Think (10,00 % vs 13,33 %).
- Riesgo de alucinacion en busqueda multi-salto: los valores absolutos de SubEM en Bamboogle y FRAMES son bajos (10-20 %), por lo que no es fiable para respuestas factuales sin verificacion.
- La longitud de contexto no esta disponible; no se debe asumir una ventana concreta.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias diversas (CC-BY-4.0, ODC-BY, MIT, Apache-2.0) que conviene revisar.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4-GGUF
- Pesos complementarios: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
