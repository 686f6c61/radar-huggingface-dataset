# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v2-GGUF es un ajuste fino experimental de Qwen/Qwen3.5-2B orientado a enrutamiento de herramientas (tool routing) y busqueda multi-salto (multi-hop search), distribuido en formato GGUF. Lo desarrolla el usuario MoAusaf y se entrena en dos etapas: SFT con LoRA enmascarado y GRPO on-policy sobre 499 trayectorias verificadas muestreadas de Inkling-2-Mini de Thinking Machines Lab.

El modelo esta pensado para entornos edge y moviles con presupuestos de tokens reducidos (512 a 1.280 tokens por turno), donde el modo de razonamiento por defecto de Qwen3.5 agota el presupuesto a mitad de pensamiento. La propuesta es mantener etiquetas think cortas (150 a 250 tokens) para mejorar la planificacion de consultas y el mapeo de argumentos en llamadas a funciones, a costa de degradar el formato estricto y las matematicas independientes.

Es relevante ahora porque ejemplifica una tendencia de destilacion ligera con RL sobre modelos base pequenos para agentes y function calling, con artefactos reproducibles (GGUF Q4_K_M de 1,26 GB, runtime en C11 y dataset de trayectorias publicados). Existe un checkpoint posterior, v3, que anade trayectorias nativas de function calling con etiquetas tools.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-2B), ajuste fino con LoRA + GRPO |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,26 GB); pesos BF16 fusionados en el repo complementario |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal), safetensors (checkpoint complementario) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only, y se ajusta con dos etapas de LoRA. La primera es SFT enmascarado con r=64 y alpha=128 sobre las 186 matrices lineales, aplicando labels = -100 a los tramos de etiquetas tools y tool_response para que el modelo aprenda a emitir llamadas y a leer respuestas sin memorizar el contenido recuperado. El conjunto de SFT combina 339 trazas multi-turno de busqueda y abstencion con 160 trazas de irrelevancia verificadas por AST procedentes de APIGen y Hammer-2.1.

La segunda etapa es GRPO on-policy con r=32, G=4 rollouts en vivo por paso y KL de referencia sin VRAM extra mediante disable_adapter(). Ambas etapas LoRA se fusionan (rango 96) en BF16 y se cuantizan a Q4_K_M GGUF. El dataset de trayectorias y 12.112 registros de evaluacion se publican en MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 0 solapamientos de 13-gramas entre train y test sobre 2.655 muestras.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento (etiquetas think) configurable.
- Function calling y tool routing con esquemas JSON, evaluado en BFCL v3 Live Simple.
- Abstencion ante herramientas irrelevantes (BFCL v3 Irrelevance).
- Razonamiento multi-salto con busqueda encadenada (Bamboogle, Google FRAMES).
- Planificacion de consultas y mapeo de argumentos con cadenas de pensamiento cortas (150 a 250 tokens).
- Ejecucion en edge con runtime propio en C11 (edge-gpu-compute) y despliegue GGUF.
- Sin capacidades de vision, audio ni multilingues declaradas.

## Casos de uso

- Agentes de busqueda multi-salto en movil: el modelo encadena consultas intermedias y sintetiza respuestas con presupuesto de 512 a 1.280 tokens por turno, donde el base con thinking por defecto se queda sin tokens.
- Enrutamiento de herramientas en asistentes edge: con BFCL Live Simple AST de 65,12% en 2B, es adecuado para seleccionar funciones en pipelines con pocas herramientas y esquemas bien definidos.
- Abstencion controlada en agentes: el 74,17% en BFCL Irrelevance permite rechazar llamadas cuando la herramienta no aplica, aunque por debajo del base sin thinking (90,42%).
- Orquestacion multi-turno con respuestas de herramienta enmascaradas: el entrenamiento con labels = -100 en tool_response evita que el modelo parafrasee datos recuperados y favorece su uso como router en cadenas de agentes.
- Prototipado en GPU de consumo: el GGUF Q4_K_M de 1,26 GB cabe en RTX 4090 o GPUs integradas y permite iterar sin infraestructura dedicada.
- Evaluacion reproducible de destilacion con RL: el dataset de trayectorias y los 12.112 logs permiten replicar el pipeline SFT + GRPO en modelos de 0,8B a 2B.
- Clasificacion y filtrado de consultas en pipelines RAG: el modelo decide si recuperar o responder directamente, util como primera etapa antes de un modelo mayor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). Evaluacion con limite de tokens movil (512 a 1.280 por turno), temperature = 0.0, GGUF Q4_K_M en RTX PRO 4500 con 16 slots.

| Benchmark | 2B Default think | 2B No-Think (fair) | 2B-v2/v3 | Delta vs No-Think |
|---|---|---|---|---|
| Bamboogle (N=125, SubEM) | 20,00% | 12,80% | 23,20% | +10,40 pts |
| Google FRAMES (N=150, SubEM) | 10,67% | 8,67% | 8,00% | -0,67 pts |
| Google FRAMES (N=150, Token F1) | 1,29% | 7,03% | 13,01% | +5,98 pts |
| BFCL v3 Live Simple (N=258, AST) | 65,50% | 56,59% | 65,12% | +8,53 pts |
| BFCL v3 Irrelevance (N=240) | 80,00% | 90,42% | 74,17% | -16,25 pts |
| IFEval (N=541, Prompt Strict) | 1,29% | 64,70% | 40,85% | -23,85 pts |
| GSM8K (N=200, Exact Match) | 13,00% | 64,00% | 53,50% | -10,50 pts |
| Media no ponderada 6 benchmarks (N=1.514) | 31,74% | 49,53% | 44,14% | -5,39 pts |
| Tiempo de pared GPU (1.514 items) | 712,4 s | 447,3 s | 759,9 s | - |

La model-index del repo declara ademas 23,2 en Bamboogle Sub-Span EM, 8,0 en FRAMES accuracy, 82,92 en BFCL v3 Irrelevance abstention accuracy, 37,6 en BFCL v3 Live Simple AST accuracy, 36,6 en IFEval prompt-level strict accuracy y 57,5 en GSM8K exact match; estos valores no coinciden con la tabla de la model card y no estan verificados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 a 2 GB para el GGUF Q4_K_M de 1,26 GB, mas overhead de contexto.
- GPU recomendadas: RTX PRO 4500 (entorno de evaluacion del autor, 16 slots concurrentes), RTX 4090, A100 o H100 para lotes mayores.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y GPUs integradas con al menos 4 GB.
- Despliegue: llama.cpp, Ollama y runtimes GGUF compatibles; el autor publica un runtime C11 en AusafMo/edge-gpu-compute. vLLM y TGI no estan declarados como soportados para este artefacto GGUF.
- Latencia y throughput: el autor reporta 759,9 s de tiempo de pared GPU para 1.514 items en 16 slots (aproximadamente 0,5 s por item en paralelo) con Q4_K_M en RTX PRO 4500.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fortaleza | Licencia | Estado |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v2 | No disponible | No disponible | Multi-hop y function calling en edge | Apache 2.0 | Disponible |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Formato estricto, matematicas, abstencion | Apache 2.0 | Disponible |
| Inkling-2-Distill-Qwen3.5-2B-v3 | No disponible | No disponible | +27,52 pts en BFCL Live Simple AST con etiquetas tools | Apache 2.0 | Disponible |
| Inkling-2-Distill-Qwen3.5-0.8B-v3 | No disponible | No disponible | Version reducida para edge | Apache 2.0 | Disponible |

El base Qwen3.5-2B supera a este ajuste en IFEval (64,70% vs 40,85%), GSM8K (64,00% vs 53,50%) y BFCL Irrelevance (90,42% vs 74,17%), mientras que el ajuste gana en Bamboogle (23,20% vs 12,80%), FRAMES Token F1 (13,01% vs 7,03%) y BFCL Live Simple (65,12% vs 56,59%). La v3 anade trayectorias nativas de function calling con etiquetas tools.

## Limitaciones y advertencias

- Regresion severa en formato estricto: IFEval cae 23,85 puntos frente al base sin thinking, por falta de replay de tareas de formato.
- Regresion en matematicas independientes: GSM8K baja 10,50 puntos frente al base sin thinking.
- Peor abstencion: BFCL Irrelevance cae 16,25 puntos, con riesgo de invocar herramientas cuando no procede.
- Entrenado sobre 499 ejemplos con lr = 2,8e-4 y thinking activado en cada turno; el sobreajuste al dominio de busqueda y tool use es probable.
- Solo ingles; no hay soporte multilingue declarado.
- Licencia Apache 2.0 permite uso comercial, pero los resultados de benchmarks no estan verificados y los valores de la model-index discrepan de la tabla de la model card.
- El checkpoint v2 esta superado por v3; para nuevas integraciones conviene evaluar v3.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos del mismo.

## Enlaces

- Repo Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2-GGUF
- Checkpoint complementario BF16/safetensors: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2
- Checkpoint posterior v3: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3-GGUF
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/edge-gpu-compute
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo destilado de origen: https://huggingface.co/thinkingmachines/Inkling-2-Mini
