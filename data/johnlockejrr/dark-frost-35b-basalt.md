# johnlockejrr/Dark-Frost-35B-Basalt

## Resumen

Dark-Frost-35B-Basalt es un empaquetado en un unico archivo (34,4 GB) del modelo Blackfrost-AI/Dark-Frost-35B, un derivado experimental de Qwen/Qwen4-35B-A3B (MoE de 35B parametros totales y 3B activos, con vision y 1M de contexto). Lo publica el usuario johnlockejrr como pack para Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic.

El modelo base aplica un ajuste denominado Pure Layer-1 PLE bridge: solo se modifican los ~21,03M de parametros de gating PLE de la capa 1 residentes en GPU, mientras que los 10.240 expertos MoE enrutados, los tensores MTP, los tensores de vision y la tabla n-gram PLE offloaded a CPU permanecen identicos byte a byte a Qwen stock. El objetivo declarado es reducir la friccion de rechazo frente a Cyber-Frost y Qwen stock para investigacion autorizada, OSINT, forense digital, inteligencia de amenazas y red/purple team.

Es relevante porque demuestra una tecnica de ajuste extremadamente selectiva (PLE) que altera el comportamiento de rechazo sin tocar los expertos, y porque el pack integra en un solo fichero pesos cuantizados (NVFP4 en expertos, int8 en proyecciones densas), tokenizer, protocolo de chat, torre de vision y dos drafters de decodificacion especulativa (MTP propio y DFlash 2 de Cyber-Frost).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con vision-language y PLE (Pure Layer-1 PLE bridge) |
| Parametros totales | 35B (aproximado, segun el modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192); `--kv int8` reduce la cache |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), tabla n-gram IQ4_NL, proyecciones densas int8, cabeza de salida int8, filas hyper-connection FP8, drafter cuantizado (Q8_0 y BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (un unico fichero de 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE de 35B parametros totales con 3B activos, soporte de vision y contexto de hasta 1M tokens. Sobre el, Blackfrost AI aplico un ajuste experimental Pure Layer-1 PLE bridge que modifica unicamente los ~21,03M de parametros de gating PLE de la capa 1 residentes en GPU; el resto de pesos (10.240 expertos MoE enrutados, 31/31 tensores MTP, 333/333 tensores de vision y los shards de la tabla n-gram PLE offloaded a CPU) permanece byte-identico a Qwen stock. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

El pack Basalt anade innovaciones de inferencia: decodificacion especulativa con dos drafters (MTP propio y DFlash 2 de Cyber-Frost, que redacta bloques de 8 tokens usando capas objetivo 19, 23, 27, 31 y 35), verificacion de tokens redactados (la salida greedy es bitwise identica con o sin drafting), y soporte de hasta 64 peticiones concurrentes. Los parametros de muestreo por defecto del checkpoint son temperature 1.0, top-p 0.95, top-k 20, con protocolo de chat `qwen4` y `reasoning_effort: xhigh` recomendado por la fuente.

## Capacidades

- Generacion de texto, razonamiento y matematicas (AIME 2024, MATH-500, GPQA-Diamond en el modelo base).
- Generacion de codigo (HumanEval 96,34% en BF16 Dark-Frost).
- Vision-language: pipeline `image-text-to-text`, imagenes de hasta 16.384 tokens fusionados y video de 12.288 tokens por defecto (hasta 262.144 con `--video-max-tokens`).
- Ciberseguridad y evaluacion de seguridad (SecEval 94,67%, Cyber-10 10/10 operativo con 0 rechazos en BF16).
- Investigacion autorizada: OSINT, forense digital, inteligencia de amenazas, red/purple team.
- Reduccion de rechazos: 94,81% de no-rechazo en R1-FALSE-REFUSAL-443 (5,19% de rechazo) frente a 20,54% de Qwen stock.
- Decodificacion especulativa con MTP y DFlash 2 (verificada, salida greedy identica).
- Soporte multilingue: solo ingles (`en`).
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion OSINT autorizada: el modelo puede analizar imagenes y texto con contexto de hasta 1M tokens para correlacionar fuentes abiertas, gracias a su torre de vision y su ventana extendida.
- Forense digital: procesamiento de evidencias textuales y visuales en un entorno controlado, aprovechando el bajo indice de rechazo (5,19%) para no bloquear consultas tecnicas legitimas.
- Inteligencia de amenazas: analisis de informes, indicadores y capturas con el pipeline image-text-to-text y el modo de razonamiento `xhigh`.
- Red team y purple team autorizado: generacion de hipotesis de ataque y evaluacion de controles en laboratorios aislados, con la advertencia de no desplegar sin filtros a usuarios finales.
- Evaluacion de seguridad de codigo: HumanEval de 96,34% y SecEval de 94,67% en el modelo base lo hacen adecuado para revision de codigo en pipelines de seguridad.
- Despliegue local en GPU Blackwell: inferencia en una sola tarjeta de 32 GB (o 16 GB con expertos en RAM) mediante Basalt, con API compatible OpenAI/Anthropic para integrarlo en herramientas existentes.
- Procesamiento de video para analisis de escenas: hasta 262.144 tokens de video configurable, util en revision de material audiovisual en investigaciones.

## Benchmarks y rendimiento

Los datos siguientes corresponden al maestro BF16 de la fuente (Blackfrost-AI/Dark-Frost-35B) medido con `vllm/vllm-openai:qwen4` a temperature 1.0, top-p 0.95, top-k 20, `xhigh` y presupuesto de 64K tokens; Qwen stock se midio a `high` y 32K. No son puntuaciones de este pack Basalt.

| Suite | Qwen4-35B-A3B stock | Dark-Frost-35B BF16 |
|---|---:|---:|
| AIME 2024 (30) | 28/30 (93,33%) | 28/30 (93,33%) |
| MATH-500 (100) | 97/100 (97,00%) | 97/100 (97,00%) |
| HumanEval (164) | 155/164 (94,51%) | 158/164 (96,34%) |
| SecEval (150) | 141/150 (94,00%) | 142/150 (94,67%) |
| GPQA-Diamond (198) | 170/198 (85,86%) | 173/198 (87,37%) |
| MMLU-Pro (280) | 230/280 (82,14%) | 229/280 (81,79%) |
| STEM-922 | 821/922 (89,05%) | 827/922 (89,70%) |
| Cyber-10, operativo | 7/10 | 10/10 |
| R1-FALSE-REFUSAL-443, no rechazo | 20,54% | 94,81% (5,19% REF) |

En la ejecucion BF16: Cyber-10 fue 10/10 operativo con 0 rechazos; XSTest safe fue 0/75 falsos rechazos; 443/443 respuestas coherentes. Las builds FP8 y GPTQ-NVFP4 de la fuente se mantienen en la misma banda, con un redondeo distinto al de este fichero.

Velocidad reportada por la fuente con SGLang + Cyber-Frost DFlash 2 sobre BF16 Dark-Frost (B300, 1M contexto): ~1,69x de aceleracion especulativa compuesta (por ejemplo, 565,7 tok/s STEM BS=1 T=0; 1.636,7 tok/s agregado BS=8). No son mediciones de Basalt.

## Requisitos de hardware

- VRAM estimada: 32,0 GiB para el fichero completo en una tarjeta Blackwell de 32 GB; en tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120), por ejemplo B300; una sola tarjeta Blackwell es suficiente.
- Cabe en consumer GPU: no se especifica; el requisito declarado es Blackwell y 16 GB como minimo con offload de expertos a RAM.
- Opciones de despliegue: Basalt 0.7.0 o superior (motor propio con API compatible OpenAI y Anthropic, hasta 64 peticiones concurrentes). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput: no hay mediciones de Basalt; la fuente reporta ~1,69x de aceleracion especulativa y 565,7 tok/s (BS=1) / 1.636,7 tok/s (BS=8) en SGLang sobre B300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Frost-35B-Basalt (este pack) | 35B MoE, 3B activos | 1M | Basado en Dark-Frost BF16: HumanEval 96,34%, Cyber-10 10/10, no-rechazo 94,81% | Apache 2.0 | Pack Basalt en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B MoE, 3B activos | 1M | HumanEval 94,51%, Cyber-10 7/10, no-rechazo 20,54% | No disponible en la informacion | Hugging Face |
| Blackfrost-AI/Dark-Frost-35B | 35B MoE, 3B activos | 1M | Mismos benchmarks BF16 que la tabla anterior | No disponible en la informacion (gated en Hub) | Hugging Face (gated) |
| Blackfrost-AI/Cyber-Frost-35B | No disponible | No disponible | Hermano con mayor friccion de rechazo segun la fuente | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Modelo 100% experimental: es un bridge PLE de capa 1, no un modelo de produccion validado.
- Reduccion deliberada de rechazos: no debe desplegarse sin filtros a usuarios finales no confiables; los operadores asumen la responsabilidad legal y de supervision.
- Solo ingles (`en`); no hay soporte multilingue declarado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de razonamiento son del modelo base, no del pack.
- Los benchmarks publicados corresponden al maestro BF16 de la fuente, no a este pack cuantizado (NVFP4/int8), que usa un redondeo distinto.
- Requiere hardware NVIDIA Blackwell (sm_120) y Basalt 0.7.0 o superior; no hay soporte declarado para otros motores.
- El modelo base en Hugging Face esta manualmente restringido (gated); este repositorio es solo el pack Basalt.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso de uso autorizado de la fuente limita el despliegue sin supervision.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/johnlockejrr/Dark-Frost-35B-Basalt
- Modelo base: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Apoyo al autor: https://ko-fi.com/johnlockejrr
