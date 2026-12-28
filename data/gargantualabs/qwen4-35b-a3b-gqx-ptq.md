# GargantuaLabs/Qwen4-35B-A3B-GQX-PTQ

## Resumen
GargantuaLabs/Qwen4-35B-A3B-GQX-PTQ es una cuantizacion post-entrenamiento (PTQ) en precision mixta del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por Gargantua Labs mediante su pipeline GQX. El checkpoint combina NVFP4 (W4A4, grupo de 16) en 26 capas de expertos MoE con FP8 (E4M3) en las 14 capas de mayor sensibilidad, calibradas sobre 10,49 millones de tokens diversos. El objetivo es reducir la huella del modelo sin perder fidelidad respecto al original en BF16.

El resultado ocupa 51,81 GB en cuatro shards safetensors, lo que permite cargar el modelo con su contexto nativo de 1.048.576 tokens en una sola GPU Blackwell de 96 GB. La cuantizacion es compatible directamente con vLLM estandar (imagen oficial vllm/vllm-openai:qwen4), sin kernels personalizados. Es relevante ahora porque demuestra que un MoE multimodal de 35.000 millones de parametros puede servirse en una unica GPU manteniendo el rendimiento agente con perdida minima de calidad de logits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal tipo transformer; modelo base Qwen4-35B-A3B (qwen4_moe) |
| Parametros totales | aproximadamente 35.000 millones (segun nombre del modelo y modelo base); recuento sin verificar |
| Parametros activos | aproximadamente 3.000 millones (segun nombre del modelo); recuento sin verificar |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | PTQ de precision mixta: NVFP4 (W4A4, grupo 16) + FP8 (E4M3); formato ModelOpt MIXED_PRECISION |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt); 51,81 GB en 4 shards |

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, un MoE multimodal de aproximadamente 35.000 millones de parametros totales y alrededor de 3.000 millones activos por token, con capacidades de razonamiento, codigo, herramientas, contexto largo e idiomas. Sobre este base, Gargantua Labs aplico una calibracion PTQ sensitiva a la sensibilidad de cada capa: de las 40 capas MoE, 26 se cuantizaron a NVFP4 (W4A4, grupo de 16) y las 14 mas sensibles se mantuvieron en FP8 E4M3. La calibracion uso 10,49 millones de tokens de dominios diversos (codigo, razonamiento, uso de herramientas, contexto largo y multilingue), con una cobertura del 99,96 % de expertos.

El checkpoint es estrictamente PTQ (v1): el pipeline QAT/QAD y el motor nativo de inferencia de baja precision de Gargantua Labs no estan incluidos en esta version. El formado sale en formato estandar ModelOpt, lo que garantiza compatibilidad directa con vLLM sin flags especiales.

## Capacidades
- Generacion de texto y razonamiento complejo, entorno multimodal image-text-to-text.
- Generacion de codigo y uso de herramientas en contextos de agente (tool calling, JSON estructurado).
- Razonamiento agente multi-paso con ventana nativa de 1M tokens.
- Capacidades multilingues (el modelo evalua dominios como tailandes y multilingue en fidelidad de logits).
- Razonamiento de contexto largo con baja degradacion (KL de 0,06765 en contexto largo segun los datos del autor).
- Salida estable UTF-8 (0 errores U+FFFD reportados en la evaluacion).

## Casos de uso
- Agentes de programacion de gran contexto: el modelo puede mantener 1.048.576 tokens de contexto y ejecutar tareas de parches y terminal con alto pass@1, adecuado para pipelines de CI/CD y automatizacion de repositorios.
- Atencion al cliente multilingue: con licencia Apache 2.0 y contexto largo puede gestionar conversaciones multi-turno y recuperacion de informacion historica extensa.
- Razonamiento sobre documentos y codigo extensos: el contexto de 1M tokens permite analizar repositorios completos o informes largos en una sola pasada.
- Automatizacion de tareas de terminal (Terminal-Bench 2.1): util para agentes que resuelven problemas de sistema y scripting en entornos sandbox.
- Generacion de codigo en produccion: su compatibilidad con vLLM y salida JSON/estructurada lo hace apto para llamadas a funciones y orquestacion de herramientas.
- Procesamiento de imagenes con texto (pipeline image-text-to-text): clasificacion y descripcion de contenido visual combinado con razonamiento textual.
- Servicio en una sola GPU Blackwell: despliegue de inferencia de un MoE de 35B con contexto de 1M, util para laboratorios con un unico nodo de 96 GB.

## Benchmarks y rendimiento

| Modelo | Motor | Precision | Tamano | DeepSWE (113 tareas) | Terminal-Bench 2.1 (88 tareas) | Indice v0.1 |
|---|---|---|---:|---:|---:|---:|
| GargantuaLabs/Qwen4-35B-A3B-GQX-PTQ (pre-eval) | vLLM | ModelOpt NVFP4+FP8 | 51,81 GB | 58,93 % (66/112) | 75,00 % (66/88) | 66,96 |
| nvidia/Qwen4-35B-NVFP4 | vLLM | ModelOpt NVFP4 | 46,92 GB | 57,6 % | 72,7 % | 65,15 |
| Qwen4 ThinkingCap NVFP4 | vLLM | ModelOpt NVFP4 | ~47 GB | 53,2 % | 73,9 % | 63,55 |
| Qwen4 FP8 (API oficial) | API | FP8 | no disponible | 53,8 % | 68,2 % | 61,00 |

Fidelidad de logits en 6 dominios frente a BF16 (7.725 tokens evaluados):

| Modelo | KL total | Coding | Tool/JSON | Razonamiento | Contexto largo | Tailandes | Multilingue | Top-1 | UTF-8 U+FFFD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GQX-PTQ | 0,08265 (-20,5 %) | 0,04285 | 0,03497 | 0,02680 | 0,06765 | 0,11607 | 0,12805 | 87,81 % | 0 |
| nvidia/Qwen4-35B-NVFP4 | 0,10397 | 0,06266 | 0,04405 | 0,04583 | 0,08485 | 0,16830 | 0,13082 | 86,17 % | 0 |

Nota: los resultados de GQX-PTQ son autoevaluados antes de verificacion oficial de OpenEvals; los de competidores se citan del leaderboard OpenEvals (2026-12-25).

## Requisitos de hardware
- VRAM estimada: checkpoint de 51,81 GB; en inferencia necesita ademas KV cache. Con contexto de 1M tokens el autor recomienda una GPU de 96 GB para margen.
- GPU recomendadas: NVIDIA Blackwell SM100 como RTX PRO 6000 96 GB, B200 o B300. La cuantizacion NVFP4/FP8 esta pensada para Blackwell.
- Cabe en consumer GPU: no en GPUs de 24 GB por el tamano del checkpoint; requiere GPU profesional de 80-96 GB o multi-GPU.
- Despliegue: vLLM estandar (imagen vllm/vllm-openai:qwen4), sin flags de cuantizacion personalizados; compatible con ModelOpt.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (indice v0.1) | Licencia | Disponibilidad |
|---|---|---|---|---|
| GargantuaLabs/Qwen4-35B-A3B-GQX-PTQ | ~35B (MoE) | 1.048.576 | 66,96 (pre-eval) | Apache 2.0 | Hugging Face, vLLM |
| nvidia/Qwen4-35B-NVFP4 | ~35B (MoE) | no disponible | 65,15 | no disponible | Hugging Face, vLLM |
| Qwen4 ThinkingCap NVFP4 | ~35B (MoE) | no disponible | 63,55 | no disponible | Hugging Face, vLLM |
| Qwen4 FP8 API oficial | ~35B (MoE) | no disponible | 61,00 | no disponible | API |

## Limitaciones y advertencias
- Resultados de benchmark autoevaluados (Repeat 1, 201 tareas); no verificados por OpenEvals en el momento de la ficha.
- La cuantizacion PTQ puede introducir degradacion en dominios no cubiertos por la calibracion, aunque se reporta 0 errores UTF-8.
- Requiere GPU Blackwell para aprovechar NVFP4/FP8; no es un checkpoint general para GPUs antiguas.
- La calibracion solo cubre 10,49 millones de tokens; idiomas no incluidos en la calibracion pueden degradarse.
- Es una version PTQ v1; no incluye el pipeline QAT/QAD ni el motor nativo de Gargantua Labs.
- Riesgo de alucinacion habitual en modelos generativos; no se reporta mitigacion especifica.
- Licencia Apache 2.0 permite uso comercial, pero el autor no detalla obligaciones adicionales de atribucion mas alla de la licencia.
- El contexto nativo de 1M exige memoria KV significativa; el margen en 96 GB depende del batch y la longitud real.

## Enlaces
- Hugging Face: https://huggingface.co/GargantuaLabs/Qwen4-35B-A3B-GQX-PTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- vLLM: https://github.com/vllm-project/vllm
- NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Leaderboard OpenEvals: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
