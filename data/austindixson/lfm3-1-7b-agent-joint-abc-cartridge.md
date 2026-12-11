# austindixson/lfm3-1.7b-agent-joint-abc-cartridge

## Resumen

El modelo `austindixson/lfm3-1.7b-agent-joint-abc-cartridge` es un ajuste fino derivado de `LiquidAI/LFM3-1.7B`, publicado por el usuario austindixson en Hugging Face. Se trata de un experimento de *deletion tuning*: en lugar de entrenar pesos nuevos, se aplica una máscara dispersa (sparse mask) que elimina una fracción muy pequeña de los parámetros del modelo base (1.787.239 parámetros, un 0,4735 % del total) para inducir comportamiento de agente. El resultado se empaqueta como un *skill cartridge* en formato MLX, pensado para ejecutarse en hardware Apple Silicon.

El ajuste se entrena de forma conjunta sobre tres tareas de agente balanceadas (400 ejemplos de enrutamiento de herramientas, 400 de satisfacción de restricciones y 400 de calibración de confianza), con 200 pasos de entrenamiento. Su interés radica en que demuestra que una intervención mínima sobre los pesos puede mejorar el rendimiento en un benchmark de agente de tres etapas sin degradar apenas las capacidades generales del modelo base.

El modelo base LFM3-1.7B es un transformer de 1.700 millones de parámetros de Liquid AI, con licencia LFM Open License v1.0. Este cartucho hereda esa licencia y está pensado para experimentación con agentes y *tool calling* en entornos MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM3-1.7B); ajuste mediante máscara dispersa de deletion tuning |
| Parametros totales | 1.700 millones (modelo base); 1.787.239 parámetros eliminados por la máscara (0,4735 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato MLX y safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura del LFM3-1.7B de Liquid AI y aplica una única máscara de *deletion tuning* entrenada de forma conjunta sobre tres conjuntos balanceados de 400 ejemplos cada uno: enrutamiento de herramientas (*tool routing*), satisfacción de restricciones (*constraint satisfaction*) y calibración de confianza (*confidence calibration*). El entrenamiento consta de 200 pasos y elimina 1.787.239 parámetros, lo que representa un 0,4735 % del total del modelo base. La innovación principal es que no se reentrenan pesos completos, sino que se aprende una máscara dispersa que desactiva selectivamente conexiones para inducir el comportamiento de agente.

El resultado se distribuye como un *skill cartridge* en formato MLX, lo que implica que está orientado a inferencia en Apple Silicon (frameworks MLX). No se documentan detalles sobre el dataset de preentrenamiento original, el número de tokens de entrenamiento del ajuste ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Enrutamiento de herramientas (*tool routing*): selección de la herramienta adecuada entre un conjunto de opciones en escenarios de agente.
- Satisfacción de restricciones: cumplimiento de condiciones explícitas en la respuesta o en la llamada a herramientas.
- Calibración de confianza: estimación de la propia certeza en las respuestas, útil para decidir cuándo escalar o abstenerse.
- Razonamiento multi-paso en un benchmark de agente de tres etapas (96/120 escenarios resueltos de extremo a extremo).
- Soporte de *tool calling* / *function calling*: implícito en la tarea de enrutamiento de herramientas entrenada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de calibración de confianza; no se documentan visión ni audio.

## Casos de uso

- Orquestación de agentes con enrutamiento de herramientas: el modelo puede seleccionar la función o API correcta en un pipeline de agente multi-paso, gracias a su entrenamiento específico en *tool routing* (140/200 aciertos en el test de esa tarea).
- Asistentes que deben respetar restricciones estrictas: útil en flujos donde la respuesta debe cumplir condiciones de formato o negocio (157/200 en satisfacción de restricciones), como validación de formularios o generación de consultas con límites.
- Sistemas con umbral de confianza: la calibración entrenada (193/240) permite decidir cuándo derivar a un humano o a un modelo mayor, reduciendo respuestas inseguras.
- Prototipado en Apple Silicon: al distribuirse en formato MLX, encaja en flujos de desarrollo local en Mac para experimentar con agentes sin GPU dedicada.
- Investigación en *deletion tuning*: sirve como referencia reproducible para estudiar cómo una máscara mínima (0,47 % de parámetros) altera el comportamiento de agente de un modelo base.
- Evaluación comparativa de cartuchos: permite comparar frente a variantes como `union_ABC` o *sequential* en benchmarks de agente de tres etapas, al estar publicado el conjunto de resultados.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Benchmark combinado de agente de 3 etapas (120 escenarios) | 96/120 (80,0 %) end-to-end |
| Comparación con base / union / sequential | 91/120 base; 88/120 union; 81/120 sequential |
| Media macro en test real de 3 tareas (640 ítems) | 76,31 % |
| Tool routing (test) | 140/200 |
| Constraint satisfaction (test) | 157/200 |
| Confidence calibration (test) | 193/240 |
| WikiText-2 (32×512) KL | 0,02347 nats/tok |
| WikiText-2 perplejidad | 31,574 → 31,683 (ratio 1,0035) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.700 millones de parámetros, en FP16 rondaría los 3,4 GB de pesos, pero el formato MLX y la ausencia de datos de cuantización impiden dar una cifra fiable.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (chips M-series) más que a GPU NVIDIA.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño (1.7B), pero no se documenta compatibilidad con CUDA ni con cuantizaciones GGUF.
- Opciones de despliegue: MLX (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento agente (120 escenarios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm3-1.7b-agent-joint-abc-cartridge | 1,7B (0,47 % eliminado) | no disponible | 96/120 (80,0 %) | LFM Open License v1.0 | Hugging Face (MLX) |
| LFM3-1.7B (base) | 1,7B | no disponible | 91/120 (75,8 %) | LFM Open License v1.0 | Hugging Face |
| Variante union_ABC (zero-retrain) | 1,7B | no disponible | 88/120 (73,3 %); 83,78 % macro en test | LFM Open License v1.0 | Referencia en la model card |
| Variante sequential | 1,7B | no disponible | 81/120 (67,5 %) | LFM Open License v1.0 | Referencia en la model card |

## Limitaciones y advertencias

- El rendimiento en los test sets completos de cada tarea individual es inferior al de la variante `union_ABC` sin reentrenamiento (76,31 % frente a 83,78 % de media macro); la mejora se observa sobre todo en el benchmark combinado de agente.
- El ajuste elimina parámetros de forma permanente mediante una máscara; no es un adaptador reversible como LoRA, lo que limita su composición con otros ajustes.
- Ligero coste en capacidad general: la perplejidad en WikiText-2 sube de 31,574 a 31,683 (ratio 1,0035), pequeña pero no nula.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe fiable.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de uso comercial, ya que no es una licencia permisiva estándar (MIT/Apache).
- Formato MLX: la portabilidad a otros runtimes (CUDA, GGUF) no está documentada.
- Riesgo de alucinación y sesgos: no documentados en la model card; al derivar de un modelo base de 1,7B, cabe esperar las limitaciones típicas de esa escala.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/austindixson/lfm3-1.7b-agent-joint-abc-cartridge
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
