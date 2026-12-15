# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v2 es un ajuste fino experimental de Qwen/Qwen3.5-0.8B orientado a enrutamiento de herramientas (tool routing) y busqueda multi-salto, desarrollado por el usuario MoAusaf. El modelo se entrena en dos etapas: SFT con LoRA enmascarado sobre 499 trayectorias verificadas destiladas de Inkling-2-Mini (Thinking Machines Lab), seguido de GRPO on-policy con rollouts en vivo. El resultado es un checkpoint de 873 millones de parametros (aproximadamente 0,87B) con licencia Apache 2.0, pensado para despliegue en el borde (edge AI) con un peso de 522 MB en cuantizacion Q4_K_M GGUF.

Su relevancia radica en que demuestra que un modelo sub-1B puede mejorar de forma medible en tareas de busqueda multi-salto y llamada a funciones frente a la base sin thinking, a cambio de regresiones en formateo estricto y matematicas independientes. El autor publica evaluaciones comparativas con controles justos (modo No-Think) y advierte explicitamente de que existe un checkpoint posterior (v3) que anade trayectorias nativas de function calling con etiquetas tools y mejora en +27,52 puntos la precision AST en BFCL Live Simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 (~0,87B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q4_K_M GGUF (522 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y aplica un ajuste fino en dos fases. La primera es SFT enmascarado con LoRA de rango 64 y alpha 128 aplicado a las 186 matrices lineales, con `labels = -100` sobre los tramos de etiquetas tools y tool_response en 339 trazas multi-turno de busqueda/abstencion y 160 trazas de APIGen verificadas por AST mas irrelevancia de Hammer-2.1. La segunda fase es GRPO on-policy con LoRA de rango 32, cuatro rollouts en vivo por paso y KL de referencia sin VRAM extra mediante `disable_adapter()`. Ambas etapas LoRA (rango 96 combinado) se fusionan en BF16 y se exportan a GGUF Q4_K_M.

Las trayectorias de entrenamiento provienen de Inkling-2-Mini (mas DSpark) y se publican en el dataset Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 12.112 registros de evaluacion y 0 solapamientos 13-gram entre train y test sobre 2.655. El autor documenta que el ajuste de todas las capas lineales con lr = 2,8e-4 sobre solo 499 ejemplos, con etiquetas think activas en cada turno y sin replay de formateo tipo IFEval, provoca regresiones en tareas de formato estricto y matematicas independientes.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso con etiquetas think cortas (aproximadamente 150 a 250 tokens), utiles para planificacion de consultas y mapeo de argumentos.
- Llamada a funciones (function calling) con esquemas: BFCL v3 Live Simple AST del 50,00% en 0.8B-v3 y 65,12% en 2B-v3.
- Abstencion ante herramientas irrelevantes (BFCL v3 Irrelevance): 63,75% en 0.8B-v3 y 74,17% en 2B-v3.
- Busqueda multi-salto (Bamboogle SubEM: 10,40% en 0.8B-v3; 23,20% en 2B-v3).
- Razonamiento sobre documentos largos con multiples saltos (Google FRAMES Token F1: 7,39% en 0.8B-v3; 13,01% en 2B-v3).
- Soporte de tool calling y trayectorias de agente multi-turno segun la model card (etiquetas tools y tool_response).
- Capacidad multimodal declarada en los tags del Hub (image-text-to-text), aunque la model card no detalla vision.
- No se documenta soporte de audio ni de otros idiomas distintos del ingles.

## Casos de uso

- Orquestacion de agentes en el borde: el modelo cabe en 522 MB en Q4_K_M y puede ejecutarse en GPUs de consumo o dispositivos embebidos para decidir que herramienta invocar en cada turno, con abstencion razonable (63,75% en BFCL Irrelevance) cuando ninguna aplica.
- Busqueda multi-salto en asistentes de investigacion: con etiquetas think cortas (150-250 tokens) el modelo planifica consultas encadenadas y mapea argumentos, lo que mejora Bamboogle SubEM del 7,20% (base No-Think) al 10,40% en la variante 0.8B-v3.
- Enrutamiento de herramientas en pipelines de automatizacion: integrado como primer eslabon de un sistema mayor, decide que API llamar y con que argumentos; el AST del 50,00% en BFCL Live Simple lo hace viable para tareas de baja criticidad con validacion posterior.
- Prototipado rapido de function calling en entornos con VRAM limitada: al ser un modelo sub-1B con licencia Apache 2.0, permite iterar localmente en una RTX 4090 o incluso en GPUs de 8 GB sin infraestructura dedicada.
- Evaluacion de tecnicas de destilacion y GRPO: el autor publica trayectorias, logs de evaluacion (12.112 registros) y codigo del runtime C11 en edge-gpu-compute, lo que lo convierte en material de referencia para investigadores que replican pipelines de SFT + GRPO con LoRA enmascarado.
- Clasificacion y abstencion en asistentes conversacionales: el 71,67% de abstencion en BFCL v3 Irrelevance (v2) permite filtrar peticiones fuera de dominio antes de invocar herramientas costosas.
- Fine-tuning posterior como base: al estar bajo Apache 2.0 y con pesos en safetensors y GGUF, sirve como punto de partida para ajustes especificos de dominio en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`). La tabla compara el checkpoint v2/v3 frente a los controles de la base Qwen3.5-0.8B y 2B en modo Default think y No-Think (presupuesto iso-token, temperature 0.0, GGUF Q4_K_M en RTX PRO 4500 con 16 slots).

| Benchmark | 0.8B Default think | 0.8B No-Think | 0.8B-v3 | 2B Default think | 2B No-Think | 2B-v3 |
|---|---|---|---|---|---|---|
| Bamboogle (N=125, SubEM) | 0,00% | 7,20% | 10,40% | 20,00% | 12,80% | 23,20% |
| Google FRAMES (N=150, SubEM) | 0,00% | 6,00% | 6,00% | 10,67% | 8,67% | 8,00% |
| Google FRAMES (N=150, Token F1) | 0,67% | 8,93% | 7,39% | 1,29% | 7,03% | 13,01% |
| BFCL v3 Live Simple (N=258, AST) | 53,88% | 34,11% | 50,00% | 65,50% | 56,59% | 65,12% |
| BFCL v3 Irrelevance (N=240) | 71,67% | 94,58% | 63,75% | 80,00% | 90,42% | 74,17% |
| Google IFEval (N=541, Prompt Strict) | 1,11% | 51,94% | 16,82% | 1,29% | 64,70% | 40,85% |
| OpenAI GSM8K (N=200, EM) | 0,00% | 36,50% | 23,50% | 13,00% | 64,00% | 53,50% |
| Media no ponderada 6 benchmarks (N=1.514) | 21,11% | 38,39% | 28,41% | 31,74% | 49,53% | 44,14% |
| Tiempo de suite GPU (1.514 items) | 666,2 s | 481,9 s | 650,0 s | 712,4 s | 447,3 s | 759,9 s |

Resultados de la model card v2 (no verificados): Bamboogle Sub-Span EM 12,8; Google FRAMES Accuracy 3,33; BFCL v3 Irrelevance Abstention Accuracy 71,67; BFCL v3 Live Simple AST Accuracy 21,32; IFEval Prompt-Level Strict Accuracy 21,44; GSM8K Exact Match 25,5. El autor senala mejoras frente a No-Think Base en Bamboogle, FRAMES Token F1 y BFCL Live Simple, y regresiones en IFEval, GSM8K y abstencion de herramientas irrelevantes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB en Q4_K_M GGUF (522 MB de pesos) y alrededor de 1,8 GB en BF16 (tamano del repo).
- GPU recomendadas: el autor evalua sobre RTX PRO 4500 con 16 slots; por tamano, cualquier GPU con 2-4 GB de VRAM libre es suficiente en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con al menos 2 GB disponibles en Q4_K_M.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante GGUF; vLLM y TGI son compatibles por arquitectura pero no se documentan en la model card.
- Latencia y throughput: la suite de 1.514 items tarda 650,0 s en 0.8B-v3 y 481,9 s en 0.8B No-Think sobre RTX PRO 4500 con 16 slots concurrentes; no se publica throughput por token.
- Runtime alternativo: el autor mantiene un runtime C11 en edge-gpu-compute para despliegue en el borde.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v2 | 0,87B | no disponible | Apache 2.0 | Foco en tool routing y busqueda multi-salto; checkpoint v3 disponible |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache 2.0 | Control No-Think supera al fine-tune en IFEval (51,94% vs 16,82%) y GSM8K (36,50% vs 23,50%) |
| Inkling-2-Distill-Qwen3.5-2B-v3 | ~2B | no disponible | no disponible | Mismo pipeline a mayor escala; media 6 benchmarks 44,14% frente a 28,41% en 0.8B-v3 |
| Inkling-2-Distill-Qwen3.5-0.8B-v3 | 0,87B | no disponible | Apache 2.0 | Anade trayectorias nativas tools y +27,52 puntos en BFCL Live Simple AST |

## Limitaciones y advertencias

- Regresiones documentadas frente a la base No-Think: IFEval cae de 51,94% a 16,82% y GSM8K de 36,50% a 23,50% en 0.8B-v3. No es adecuado para tareas dominadas por formato estricto o matematicas independientes.
- Abstencion de herramientas irrelevantes degradada: 63,75% frente al 94,58% de la base No-Think en 0.8B-v3.
- Entrenado solo en ingles y con 499 trayectorias; el riesgo de sobreajuste al dominio de busqueda y tool routing es alto.
- Riesgo de alucinacion en busqueda multi-salto: los SubEM de Bamboogle (10,40%) y FRAMES (6,00%) son bajos en terminos absolutos.
- Etiquetas think activas en cada turno durante el entrenamiento sin replay de formateo; el autor recomienda usar la base si el caso de uso no es recuperacion multi-salto o llamada a funciones.
- Existe un checkpoint posterior (v3) que el propio autor recomienda; v2 puede considerarse obsoleto para produccion.
- Los benchmarks estan declarados por el autor con `verified: false`; no hay evaluacion independiente.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de las trayectorias destiladas de Inkling-2-Mini debe revisarse antes de produccion.
- Capacidad multimodal declarada en los tags del Hub sin documentacion en la model card; no asumir soporte de vision en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2
- Checkpoint v3: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3
- Pesos GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2-GGUF
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/edge-gpu-compute
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo destilado de referencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini
