# flintglass/PrismCode-35B-A3B-v2

## Resumen

PrismCode-35B-A3B-v2 es un ajuste fino especializado en generación de código Python desarrollado por flintglass, construido sobre el modelo base Qwen/Qwen3.6-35B-A3B. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.951.822.704 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que le permite ofrecer un rendimiento de codificación elevado con un coste computacional de inferencia reducido.

El modelo resuelve el problema de la generación de código Python verificado mediante ejecución: se ha entrenado exclusivamente con RLVR (Reinforcement Learning with Verifiable Rewards) on-policy, empleando PPO-Clipped GRPO contra pruebas unitarias de Python ejecutadas en sandbox, sin usar SFT sintético ni destilación de modelos propietarios. El corpus de entrenamiento es flintglass/PrismCode-Hard-Corpus, y el modelo base es de licencia Apache-2.0.

Su relevancia radica en que, con solo 3B de parámetros activos, supera al modelo base en las tres benchmarks de codificación evaluadas (HumanEval+, MBPP+ y PrismCode-Hard), alcanzando un 84,98% de media macro en EvalPlus Strict y un 87,50% en PrismCode-Hard, con reducciones de tokens de hasta el 23%. El modelo se distribuye bajo licencia Apache-2.0 y está disponible en formato safetensors para transformers, con cuantizaciones GGUF Q4_K_M y Q5_K_M publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, familia Qwen3.5 (tag `qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (indicado como "3B active parameters") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M (repo separado); bfloat16 en safetensors |
| Idiomas soportados | en (ingles; unico idioma declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (repo `flintglass/PrismCode-35B-A3B-v2-GGUF`) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen3.5, con 35.951.822.704 parámetros totales y aproximadamente 3.000 millones activos por token. Se carga mediante `AutoModelForImageTextToText`, lo que sugiere que el modelo base incorpora capacidades de entrada imagen-texto, aunque la model card no detalla dichas capacidades ni su uso. El pipeline declarado es `text-generation` y la librería es `transformers`.

El entrenamiento es puramente RLVR on-policy con PPO-Clipped GRPO, verificado contra pruebas unitarias de Python ejecutadas en sandbox en vivo, sobre el corpus flintglass/PrismCode-Hard-Corpus. No se empleó SFT sintético ni destilación de modelos propietarios. La model card indica que las mezclas de entrenamiento que usan nvidia/OpenCodeInstruct están sujetas a atribución CC BY 4.0 (crédito a NVIDIA OpenCodeInstruct). La evaluación se realizó con decodificación greedy (`temperature=0.0`, `enable_thinking=False`). El modelo admite etiquetas think en la plantilla de chat (parámetro `enable_thinking`), aunque los resultados publicados se obtuvieron con el modo de razonamiento desactivado.

## Capacidades

- Generación de código Python: especialización principal, orientada a funciones y algoritmos con verificación por ejecución.
- Razonamiento algorítmico: resolución de problemas de complejidad algorítmica (DP, grafos, cadenas) evaluados en PrismCode-Hard.
- Modo de razonamiento configurable mediante etiquetas think (parámetro `enable_thinking` en la plantilla de chat).
- Entrada imagen-texto: el modelo se carga con `AutoModelForImageTextToText`, lo que indica soporte de entrada multimodal heredado del modelo base, aunque no se detalla en la model card.
- Formato de salida controlable mediante system prompt (por ejemplo, forzar salida solo de bloque de código Python).
- Conversacional: pipeline `text-generation` con plantilla de chat.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Generación de funciones Python en producción: el modelo produce directamente bloques de código Python verificables, adecuado para integrarse en pipelines que generan utilidades o funciones algorítmicas y las validan con tests unitarios.
- Asistente de resolución de problemas algorítmicos: con un 87,50% en PrismCode-Hard (368 tareas algorítmicas complejas), es adecuado para entornos de práctica de algoritmia y generación de soluciones con DP, grafos y manipulación de cadenas.
- Generación de código con restricción de formato: mediante system prompt se puede forzar la salida exclusiva de un bloque de código, lo que facilita el parseo automático en pipelines de CI/CD.
- Evaluación y benchmarking interno de modelos de código: sirve como referencia de un modelo MoE de 3B activos con RLVR para comparar coste/rendimiento frente a modelos densos mayores.
- Despliegue con recursos limitados: al tener ~3B parámetros activos, puede servirse en GPUs de gama alta de consumo con cuantización GGUF (Q4_K_M, Q5_K_M) mediante llama.cpp u Ollama, reduciendo el coste frente a modelos densos de 27B o 31B.
- Generación de tests y datos de entrenamiento verificado: dado su entrenamiento contra pruebas unitarias en sandbox, puede emplearse para generar soluciones candidatas que luego se filtran por ejecución en pipelines de RLVR o data generation.
- Sustitución de modelos densos en tareas de código: con un 90,85% en HumanEval+ Strict y un 79,10% en MBPP+ Strict, puede reemplazar a modelos densos de mayor tamaño en tareas de generación de funciones Python con menor coste de inferencia.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con decodificación greedy (`temperature=0.0`, `enable_thinking=False`):

| Benchmark | Tareas | Qwen3.6-35B-A3B (base) | PrismCode-35B-A3B-v2 | Delta | Tokens medios (base -> v2) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus Strict) | 164 | 89,02% (146/164) | 90,85% (149/164) | +1,83 pts | 273,1 -> 274,5 |
| MBPP+ (EvalPlus Strict) | 378 | 78,31% (296/378) | 79,10% (299/378) | +0,79 pts | 183,7 -> 156,7 (-15%) |
| EvalPlus Strict Macro Avg | 542 | 83,67% | 84,98% | +1,31 pts | — |
| PrismCode-Hard (OOD algorítmico) | 368 | 82,34% (303/368) | 87,50% (322/368) | +5,16 pts | 690,2 -> 530,4 (-23%) |
| Media macro de 3 benchmarks | 910 | 83,22% | 85,82% | +2,60 pts | — |

El autor advierte que las tareas de test de PrismCode-Hard comparten el mismo pipeline generador sintético open-weight que el split de entrenamiento (problemas disjuntos, no OOD humano independiente), y que la selección de checkpoint usó monitorización de validación/benchmark. Las baselines verificadas en `leaderboard.json` sobre PrismCode-Hard son: Gemma-4-31B-IT 90,76%, GPT-OSS-120B 89,95%, DeepSeek-V3.2 83,15%, Qwen3.6-35B-A3B 83,15% y Qwen3.8-27B 81,25% (los modelos marcados con † en la model card original).

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 72 GB para los pesos completos (tamaño del repo 71,9 GB), por lo que requiere múltiples GPUs o una GPU de 80 GB con margen limitado.
- VRAM estimada con cuantización GGUF Q4_K_M: en torno a 20-22 GB (estimación orientativa según 35,9B parámetros totales; el autor no publica cifras exactas).
- VRAM estimada con cuantización GGUF Q5_K_M: en torno a 24-26 GB (estimación orientativa).
- GPUs recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) viable con Q4_K_M; GPUs con 24-32 GB para Q5_K_M.
- Cabe en GPU de consumo: sí, con cuantización GGUF Q4_K_M en RTX 4090 o similar; en bfloat16 no cabe en GPUs de consumo.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF Q4_K_M/Q5_K_M). vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | PrismCode-Hard | HumanEval+ Strict | Licencia |
|---|---|---:|---|---:|---:|---|
| PrismCode-35B-A3B-v2 | 35,9B | ~3B | no disponible | 87,50% | 90,85% | Apache-2.0 |
| Qwen3.6-35B-A3B (base) | 35,9B | ~3B | no disponible | 82,34% | 89,02% | Apache-2.0 |
| Qwen3.8-27B | 27B (denso) | 27B | no disponible | 81,25% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B (denso) | 31B | no disponible | 90,76% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible | 83,15% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | no disponible | 89,95% | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: el entrenamiento se centra en Python y en verificación por ejecución; el rendimiento en otros lenguajes de programación no está documentado.
- Idioma: la model card declara únicamente inglés (`en`); el soporte multilingüe no está garantizado.
- Riesgo de sobreajuste a benchmarks: el autor reconoce que las tareas de test de PrismCode-Hard comparten pipeline generador con el split de entrenamiento y que la selección de checkpoint usó monitorización de benchmark, por lo que las cifras pueden estar infladas respecto a un OOD humano real.
- Alucinación: como modelo generativo de código, puede producir código sintácticamente válido pero semánticamente incorrecto; se recomienda validación por ejecución en producción.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero las mezclas de entrenamiento que usan nvidia/OpenCodeInstruct requieren atribución CC BY 4.0 (crédito a NVIDIA OpenCodeInstruct).
- Capacidades multimodales heredadas del modelo base no documentadas: la carga como `AutoModelForImageTextToText` sugiere entrada imagen-texto, pero no se especifica su alcance ni calidad.
- Contexto: la longitud de contexto no está disponible en la información proporcionada, lo que impide evaluar su idoneidad para tareas de repositorio completo.
- Tool calling y uso como agente: no documentados; no se debe asumir su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Dataset NVIDIA OpenCodeInstruct (atribución CC BY 4.0): https://huggingface.co/datasets/nvidia/OpenCodeInstruct
