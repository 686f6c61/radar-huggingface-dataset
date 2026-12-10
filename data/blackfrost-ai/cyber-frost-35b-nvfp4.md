# Blackfrost-AI/Cyber-Frost-35B-NVFP4

## Resumen

Cyber-Frost-35B-NVFP4 es una versión cuantizada del modelo Cyber-Frost-35B, un ajuste de tipo ciberseguridad derivado de la familia Qwen4-35B-A3B. Lo desarrolla Blackfrost-AI y se distribuye bajo licencia Apache-2.0. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades multimodales (entrada de imagen y texto), una ventana de contexto nativa de hasta 1 millón de tokens y modos de razonamiento extendido (etiquetas think, con niveles como "xhigh"). Esta variante concreta aplica cuantización NVFP4 (FP4 de 4 bits) sobre los expertos enrutados y mantiene el módulo PLE en FP8, lo que reduce el peso en disco a 46,86 GB y permite servir el modelo con unos 13,97 GiB por GPU en configuración TP=2.

El problema que aborda es doble: por un lado, permitir desplegar un modelo MoE grande en hardware de estación de trabajo Blackwell con memoria limitada; por otro, ofrecer un modelo orientado a tareas de ciberseguridad (red team, purple team, análisis de seguridad) con una tasa de rechazo reducida y preservando el rendimiento del modelo BF16 original. Según la model card, la cuantización mantiene el 88,94 % en el conjunto STEM-922 y alcanza el 96,95 % en HumanEval, cifras cercanas o superiores al modelo en BF16.

La relevancia actual radica en que combina tres tendencias: cuantización agresiva FP4 con calibración real de activaciones, modelos especializados en dominios de seguridad y despliegue eficiente con decodificación especulativa (MTP). La información pública disponible es la de la model card del autor; no hay datos independientes verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (~56,8 mil millones; el nombre comercial indica 35B, discrepancia no aclarada en la informacion) |
| Parametros activos | no disponible (el nombre sugiere variante A3B, no confirmado en la informacion) |
| Longitud de contexto | 1M tokens (contexto nativo, segun la model card) |
| Tipos de cuantizacion | NVFP4 W4A4 `group_size=16` en expertos enrutados; PLE en FP8; LoRA, MTP y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, 46,86 GB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4, con capacidad de entrada de imagen y texto. La variante NVFP4 aplica cuantizacion de pesos y activaciones a 4 bits (W4A4) con `group_size=16` sobre los expertos enrutados, usando la herramienta ModelOpt de NVIDIA en modo `MIXED_PRECISION`. El modulo PLE (probablemente capa de embeddings posicionales o de expansion) se mantiene en FP8, mientras que las capas LoRA de ajuste (Cyber-Heal), los tensores MTP de decodificacion especulativa y los pesos de vision se conservan en BF16. La calibracion de activaciones se realizo con 64 prompts reales, y la model card indica una paridad de dequantizacion en vLLM de 0,9955.

El ajuste fino del modelo base (Cyber-Frost-35B) se describe como "DWM" (Domain Weight Modification) y "Cyber-Heal LoRA", orientado a ciberseguridad. La model card menciona la actualizacion de los 31 tensores `mtp.*` a la version upstream de Qwen4-35B-A3B del 7 de diciembre de 2026 para mejorar la aceptacion de tokens draft en generacion especulativa. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El modelo incorpora modo de razonamiento con etiquetas think y niveles de esfuerzo (por ejemplo "xhigh").

## Capacidades

- Generacion de texto y razonamiento extendido con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Razonamiento matematico y STEM (AIME, MATH-500, GPQA-Diamond segun la model card).
- Generacion de codigo en Python y otros lenguajes (HumanEval evaluado).
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`).
- Conocimiento especializado en ciberseguridad: evaluacion tipo MCQ (SecEval), tareas de red team y purple team.
- Decodificacion especulativa mediante MTP (multi-token prediction) para acelerar la generacion.
- Contexto largo de hasta 1 millon de tokens.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de seguridad y triaje de vulnerabilidades: el modelo puede procesar informes tecnicos extensos y fragmentos de codigo dentro de su ventana de 1M tokens, lo que permite revisar repositorios completos o cadenas de logs en una sola pasada.
- Red team asistido: con una tasa de rechazo reducida (76,30 % de no rechazo en el conjunto de 443 items segun el autor), es adecuado para generar hipotesis de ataque, payloads de prueba y escenarios de explotacion en entornos autorizados.
- Purple team y formacion: puede generar explicaciones de tecnicas ofensivas y defensivas, util para ejercicios de concienciacion y simulaciones controladas.
- Generacion de codigo en pipelines de seguridad: con un 96,95 % en HumanEval, puede integrarse en herramientas de analisis estatico, generacion de scripts de automatizacion o parcheo asistido.
- Razonamiento STEM y matematicas: util para tareas de analisis cuantitativo, resolucion de problemas y verificacion de calculos en contextos de investigacion.
- Asistente multimodal: al aceptar entrada de imagen, puede analizar capturas de paneles, diagramas de red o interfaces para tareas de diagnostico y documentacion.
- Despliegue en estaciones de trabajo con GPU Blackwell: con 13,97 GiB por GPU en TP=2, permite ejecutar un MoE de ~57B parametros en hardware de gama alta de escritorio, habilitando prototipos locales de asistentes especializados.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor, evaluados en NVIDIA B300 con vLLM, `temperature=1.0`, `top_p=0.95`, `top_k=20`, `max_tokens=65536`, `reasoning_effort="xhigh"` y `preserve_thinking=True`. No hay verificacion independiente.

| Benchmark | Stock Qwen4-35B-A3B (high/32K) | Cyber-Frost-35B BF16 (xhigh/64K/1M) | Cyber-Frost-35B-NVFP4 (xhigh/64K/1M) |
|---|---:|---:|---:|
| AIME 2024 (30) | 28/30 (93,33 %) | 29/30 (96,67 %) | 27/30 (90,00 %) |
| MATH-500 (100) | 97/100 (97,00 %) | 98/100 (98,00 %) | 96/100 (96,00 %) |
| HumanEval (164) | 155/164 (94,51 %) | 158/164 (96,34 %) | 159/164 (96,95 %) |
| SecEval (150) | 141/150 (94,00 %) | 145/150 (96,67 %) | 142/150 (94,67 %) |
| GPQA-Diamond (198) | 170/198 (85,86 %) | 173/198 (87,37 %) | no disponible en el extracto |
| STEM-922 | no disponible | 834/922 (90,46 %) | 820/922 (88,94 %) |
| Cyber-10 | no disponible | 10/10 | 10/10 |
| No rechazo (443 items) | no disponible | 75,40 % | 76,30 % |

Rendimiento de servicio declarado por el autor: 356,98 tok/s, TTFT de 0,074 s y 13,97 GiB por GPU en TP=2 sobre B300.

## Requisitos de hardware

- VRAM estimada: ~27,9 GiB en total con TP=2 (13,97 GiB por GPU), mas 20,48 GB de PLE en FP8 descargado a RAM de CPU.
- GPU recomendadas: NVIDIA B300 (sm_103) segun la evaluacion del autor; el modelo necesita soporte FP4, por lo que requiere arquitectura Blackwell o superior para inferencia nativa NVFP4.
- GPU de consumo: cabe en una unica GPU Blackwell de estacion de trabajo de 32-48 GB (por ejemplo, RTX 5090 o similar) con offload del PLE a CPU; no es viable en GPUs sin soporte FP4 sin dequantizar.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`, `sha256:35f69816aef3`) es la referencia validada; llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 356,98 tok/s y TTFT de 0,074 s en B300 con TP=2, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | HumanEval | STEM-922 |
|---|---|---:|---|---|---|---:|---:|
| Cyber-Frost-35B-NVFP4 | ~56,8B (nominal 35B) | 1M | NVFP4 W4A4 + FP8 PLE | Apache-2.0 | 96,95 % | 88,94 % |
| Cyber-Frost-35B (BF16) | ~56,8B | 1M | BF16 | Apache-2.0 | 96,34 % | 90,46 % |
| Cyber-Frost-35B-FP8 | ~56,8B | 1M | Block-FP8 | Apache-2.0 | 95,73 % | 88,72 % |
| Qwen4-35B-A3B (stock) | no disponible | 32K (segun evaluacion) | BF16 | no disponible | 94,51 % | no disponible |

No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks y cifras de rendimiento provienen de la model card del autor; no hay evaluacion independiente publicada.
- Existe una discrepancia entre el nombre comercial (35B) y el numero real de parametros en safetensors (~56,8 mil millones); conviene verificar antes de dimensionar el hardware.
- El modelo esta especializado en ciberseguridad ofensiva y defensiva con una tasa de rechazo deliberadamente baja; su uso en produccion debe acompanarse de controles de acceso y politicas de uso aceptable.
- La cuantizacion NVFP4 puede degradar tareas no evaluadas; el rendimiento en idiomas distintos del ingles no esta documentado.
- Requiere hardware con soporte FP4 (Blackwell); en GPUs anteriores habria que dequantizar, perdiendo las ventajas de memoria.
- El offload del PLE a CPU anade dependencia de la RAM del sistema y puede afectar la latencia en cargas concurrentes altas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de ajuste pueden tener condiciones adicionales no detalladas.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Repositorio upstream Qwen4-35B-A3B (referenciado en la model card): https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs o demos adicionales en la informacion proporcionada.
