# jke-kang/showme-7b-v6-lora

## Resumen
ShowMe-7B-v6-LoRA es un adaptador LoRA (PEFT) de 7B desarrollado por jke-kang (Null Labs) sobre el modelo Qwen/Qwen2.5-Coder-7B-Instruct, orientado específicamente a la generación y reparación de fórmulas de hoja de cálculo (Excel/spreadsheet) dentro del sistema ShowMe. El adaptador implementa una función de reparación neuronal guiada por contraejemplos y generación de candidatos para el motor de reparación de ShowMe v0.4.

El adaptador se entrena con 8.000 ejemplos sintéticos procedimentales originales y 600 de validación, sin datos benchmark externos. Su relevancia actual radica en que demuestra una alternativa neuronal a la reparación local AST basada en CPU: en diagnósticos de desarrollo, el adaptador pasa de 27 a 42 aciertos sobre 52 casos WTQ-train dev, con una reducción significativa de falsos positivos (1 frente a 4 o 7 en variantes previas). Está pensado como fallback opcional de GPU de 12 GB o más mediante cuantización NF4, fuera del flujo por defecto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 32, alpha 64) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | ~7B en el modelo base; el adaptador LoRA es una fracción (tamaño del repo 0.3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2560 tokens (max_len usado en entrenamiento) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) probado; otros no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador LoRA se aplica sobre Qwen2.5-Coder-7B-Instruct (Apache-2.0, Alibaba Cloud), un transformer decoder-only de ~7B parámetros entrenado originalmente para código. La configuración LoRA es de rango 32 con alpha 64, con loss masking solo en tokens del asistente. Se entrenó en una A100-80GB durante 0,5 épocas de un schedule coseno de 1 época (checkpoint step_0247, val_loss 0,0131), con lr 1.5e-4, batch 4, grad-accum 4, seed 606 y max_len 2560, en el job_170.

Los datos de entrenamiento son 8.000 ejemplos sintéticos procedimentales originales (7.891 encodados dentro de 2560 tokens) y 600 de validación (591 encodados), generados por scripts/build_training_data_v6.py. La composición es 55 % propuestas multi-lectura iniciales, 35 % reparación multi-turno guiada por contraejemplo y 10 % abstención contrastiva OOS (out-of-scope) con salida []. Se usaron 24 dominios sintéticos de entrenamiento y 6 de validación. No se incluyó WikiTableQuestions, DataBench ni datos de benchmark externos en el fine-tuning; el preentrenamiento del modelo base podría incluir tablas públicas.

## Capacidades
- Generación de fórmulas de hoja de cálculo en el lenguaje JSON de ShowMe v0.3/v0.4.
- Reparación neuronal de fórmulas guiada por contraejemplos y previews de tabla.
- Generación de candidatos alternativos (k=6, 8 muestras, temperatura 0,8).
- Abstención explícita ([] ) ante preguntas fuera de alcance en categorías entrenadas.
- Integración como fallback opcional del motor de reparación de ShowMe (función make_neural_repair_fallback).
- Ejecución en GPU de 12 GB o más mediante cuantización NF4.

## Casos de uso
- Reparación de fórmulas Excel en producción: se usa como fallback cuando la reparación local AST (showme/repair.py) no logra recuperar la fórmula; el adaptador propone candidatos a partir de ejemplos y previews de tabla, con un coste de ~8 s por llamada en NF4.
- Generación inicial de fórmulas multi-lectura: dada una pregunta en lenguaje natural y una tabla, el adaptador genera varias lecturas candidatas para el motor de ShowMe, aprovechando el 55 % de datos de entrenamiento dedicado a propuestas iniciales.
- Detección de preguntas fuera de alcance: el adaptador declinó 27/28 (96,4 %) de preguntas OOS v0.3 en diagnósticos, útil como filtro previo a la ejecución de fórmulas.
- Pipelines de análisis de hojas de cálculo automatizados: para enrutar consultas de usuarios sobre tablas hacia una fórmula verificable, combinando el adaptador con el motor de previews de ShowMe.
- Validación asistida de fórmulas: como generador de candidatos contrastivos (10 % del set de entrenamiento) para descartar hipótesis erróneas antes de ejecutar sobre la tabla completa.
- Integración en servicios con GPU consumer: gracias a la cuantización NF4, se puede desplegar en una RTX 4070 Ti (12 GB) como servicio de reparación neuronal en un backend FastAPI o vLLM con PEFT.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks oficiales completos en la información disponible. Los diagnósticos de desarrollo (no son medidas held-out) reportan:

| Estrategia (WTQ-train dev, n=52) | Aciertos tabla completa (/52) | Equiv. probe (/52) | Falsos positivos (/52) | Neto |
|---|---:|---:|---:|---:|
| local_d1 solo (job_168, 7 ms CPU) | 27 | 19 | 4 | +23 |
| 7B-v5-LoRA reparación zero-shot (job_162, NF4, 8 s) | 33 | 30 | 7 | +26 |
| ShowMe-7B-v6-LoRA s247 solo (job_177, NF4, 8 s) | 42 | 38 | 1 | +41 |
| local_d1 -> 7B-v5-LoRA zero-shot (job_164) | 38 | 28 | 6 | +32 |
| local_d1 -> ShowMe-7B-v6-LoRA s247 (job_177) | 42 | 32 | 4 | +38 |

Diagnósticos OOS en categorías entrenadas:
- Trampas de reparación OOS (n=12): 0/12 propuestas espurias (frente a 3/12 de 7B-v5-LoRA zero-shot).
- Abstención inicial OOS (scope_blind_v02.json): 30/30 dentro de alcance y 1/1 date_math v0.3 propuestas; 27/28 (96,4 %) OOS v0.3 no ambiguas declinadas.

La evaluación ciega predeclarada (eval/repair, job_182) estaba en ejecución en el momento de redactar la model card y se registrará cuando finalice.

## Requisitos de hardware
- VRAM estimada: ~14 GB en FP16 para 7B (no probado en la card); en 4-bit NF4 el backend explicitado lo ejecuta con holgura en una RTX 4070 Ti de 12 GB.
- GPU recomendadas: A100-80GB (usada en entrenamiento), H100, RTX 4090, RTX 4070 Ti (12 GB) como mínimo probado en NF4.
- Cabe en GPU consumer: sí, con cuantización NF4 en tarjetas de 12 GB o más; en GPUs de menor VRAM no está probado.
- Opciones de despliegue: ShowMe HFBackend (integración nativa), bitsandbytes NF4; el backend detecta el adaptador PEFT y reduce el batch de muestras ante OOM. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: ~8 s por llamada de reparación (NF4, k=6, samples=8) en el diagnóstico job_177; en 12 GB con batching de 8 muestras puede haber reintentos por OOM con reducción a batch 4.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Función | Licencia | Notas |
|---|---|---|---|---|---|
| ShowMe-7B-v6-LoRA (este) | ~7B (LoRA sobre Qwen2.5-Coder-7B-Instruct) | 2560 | Reparación de fórmulas y propuestas en ShowMe | Apache-2.0 | 42/52 aciertos en WTQ-train dev; 1/52 falsos positivos |
| ShowMe-7B-v5-LoRA | ~7B (LoRA) | no disponible | Reparación de fórmulas ShowMe | no disponible | 33/52 aciertos; 7/52 falsos positivos; 3/12 trampas OOS |
| ShowMe-1.5B-v5 | 1,5B | no disponible | Modelo primario por defecto de ShowMe v0.4 | no disponible | 27/52 en WTQ-train dev; usado como baseline en el diagnóstico |
| Qwen2.5-Coder-7B-Instruct | 7B | 32K típico en la familia Qwen2.5 (no verificado aquí) | Modelo base general de código | Apache-2.0 | No especializado en el lenguaje JSON de fórmulas de ShowMe |

## Limitaciones y advertencias
- Entrenado específicamente para el lenguaje JSON de fórmulas v0.3/v0.4 de ShowMe y su formato de prompt; no es un modelo de chat o código general.
- La reparación guiada por contraejemplos puede devolver una fórmula que coincida por casualidad con el o los ejemplos aportados y falle en filas alteradas o futuras.
- La abstención OOS (0/12 en trampas de categorías entrenadas) no garantiza la abstención ante preguntas OOS arbitrarias no vistas.
- En GPUs de 12 GB con batching de 8 muestras en NF4 puede provocar reintentos por CUDA OOM; el backend reduce el batch a 4.
- Los datos de diagnóstico WTQ-train dev no son una evaluación held-out: P_ref procede de 7B-v5 y mide la recuperación desde un preview pequeño cuando 1.5B falló.
- Sesgos derivados de los datos sintéticos y del modelo base Qwen2.5-Coder-7B-Instruct; no cuantificados en la información disponible.
- Licencia Apache-2.0 permite uso comercial con atribución; copyright del modelo base 2024 Alibaba Cloud y del fine-tuning 2026 Null Labs.
- El adaptador está desactivado por defecto en ShowMe v0.4; su uso como fallback es opcional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-7b-v6-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Paper, blog, repo y demos: no disponibles en la información proporcionada.
