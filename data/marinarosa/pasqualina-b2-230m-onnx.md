# marinarosa/pasqualina-b2-230m-ONNX

## Resumen

Pasqualina B2 230M ONNX es una exportación en formato ONNX del modelo Pasqualina B2 230M, un ajuste fino de LiquidAI/LFM2.5-230M (230 millones de parámetros) especializado en corrección de errores gramaticales en inglés americano con edición mínima y en la eliminación de calcos del portugués al inglés. Lo desarrolla la autora marinarosa y está pensado para su uso con `onnxruntime-genai`, lo que facilita su despliegue en entornos de inferencia locales y en GPU.

El modelo resuelve una tarea muy concreta: reescribir texto con el menor número de cambios posible para que suene natural en inglés americano, sin reescribir de más ni introducir contenido nuevo. Es relevante porque los modelos grandes tienden a "sobre-corregir" o parafrasear en exceso; aquí el objetivo declarado es la edición mínima, con métricas publicadas en CoNLL-14 y en un conjunto propio de calcos portugués-inglés.

Al tratarse de un modelo pequeño (230M) y con licencia solo de investigación, su interés es fundamentalmente académico y de prototipado. La exportación ONNX incluye variantes fp16, q8, q4 y q4f32, con el archivo q8 como opción por defecto en la configuración de `onnxruntime-genai`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI/LFM2.5-230M), transformer; detalles internos no disponibles |
| Parametros totales | 230M |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8, q4, q4f32 (exportaciones ONNX); también existen exportaciones GGUF en el repo hermano |
| Idiomas soportados | en, pt |
| Licencia | research-only (licencia base LFM Open License v1.0) |
| Formato de pesos | ONNX (onnxruntime-genai); safetensors en el modelo base BF16; GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de LiquidAI/LFM2.5-230M, un modelo de 230 millones de parámetros de la familia LFM2 de Liquid AI. No se dispone en la información proporcionada de detalles sobre la arquitectura interna (número de capas, atención, etc.) ni sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicó RLHF o DPO.

Sí se indica que el entrenamiento incluyó los corpus W&I+LOCNESS y FCE, lo que explica la licencia research-only. La tarea de ajuste es la corrección gramatical en inglés americano con edición mínima y la corrección de calcos portugués-inglés. La exportación ONNX se realizó con el exportador oficial `Liquid4All/onnx-export` para `onnxruntime-genai`, y la configuración por defecto usa `onnx/model_q8.onnx` con `do_sample: false` y `repetition_penalty: 1.0`.

## Capacidades

- Generación de texto orientada a la corrección gramatical en inglés americano.
- Edición mínima: reescribe solo lo necesario y devuelve el texto tal cual si no requiere cambios.
- Corrección de calcos del portugués al inglés (PT-EN calques).
- Soporte de conversación mediante plantilla de chat (etiquetas de rol system/user).
- Multilingüe limitado a inglés y portugués.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Corrección de textos académicos en inglés: el modelo reescribe frases con errores gramaticales manteniendo el contenido original gracias a su enfoque de edición mínima, adecuado para revisar ensayos o artículos sin alterar el estilo del autor.
- Limpieza de traducciones portugués-inglés: detecta y corrige calcos léxicos y sintácticos en textos traducidos, un problema frecuente en documentación técnica producida por hablantes de portugués.
- Preprocesado en pipelines de NLP: como paso previo a un análisis posterior, normaliza texto informal o con errores sin reescribirlo en exceso, reduciendo la deriva semántica.
- Revisión de correos y comunicaciones profesionales: integrado en un asistente de escritura, sugiere correcciones mínimas en inglés americano con baja latencia (77-199 ms P50 en T4 según precisión).
- Filtrado de calidad en datasets: puede usarse para detectar y corregir oraciones con errores en corpus de entrenamiento o evaluación de inglés americano.
- Prototipado de investigación en corrección gramatical: sirve como línea base reproducible con métricas CoNLL-14 publicadas y comparables con modelos más grandes.

## Benchmarks y rendimiento

Resultados verificados con `onnxruntime-genai-cuda 0.20.0` en GPU T4 sobre 2.702 oraciones:

| Precisión | Archivo | Tamaño | CoNLL-14 AmE F0.5 (P / R) | CoNLL-14 Full | PT-EN Calque F0.5 | Clean FPR (1.200) | T4 P50 / P95 |
|---|---|---:|---:|---:|---:|---:|---:|
| fp16 | onnx/model_fp16.onnx | 453,8 MiB | 52,66 (65,4 / 29,6) | 52,46 | 88,86 | 4,17% (50) | 77,3 / 133,1 ms |
| q8 (por defecto) | onnx/model_q8.onnx | 284,8 MiB | 52,64 (65,3 / 29,6) | 52,55 | 88,86 | 4,17% (50) | 199,4 / 376,4 ms |
| q4 | onnx/model_q4.onnx | 214,7 MiB | 52,16 (62,9 / 31,0) | 51,87 | 86,57 | 5,33% (64) | 199,8 / 379,7 ms |
| q4f32 | onnx/model_q4f32.onnx | 384,5 MiB | 50,68 (59,2 / 32,2) | 50,38 | 84,92 | 5,42% (65) | 215,0 / 398,6 ms |
| BF16 vLLM referencia (L4) | safetensors | 439,0 MiB | 52,36 (64,1 / 30,2) | 52,14 | 89,34 | 4,83% (58) | 83,3 / 136,7 ms |

## Requisitos de hardware

- VRAM estimada: entre ~215 MiB (q4) y ~454 MiB (fp16) para los pesos; el consumo total en inferencia es bajo y cabe en cualquier GPU consumer.
- GPU recomendadas: T4 (datos publicados), L4 (referencia BF16 con vLLM); funciona en RTX 4090 y GPUs consumer con pocos GB de VRAM.
- Cabe en GPU consumer sin problema, dado el tamaño del modelo (230M parámetros).
- Opciones de despliegue: `onnxruntime-genai` (librería oficial con la que se exporta), vLLM para el modelo BF16 en safetensors, y llama.cpp/Ollama mediante las exportaciones GGUF del repo hermano.
- Latencia en T4: P50 de 77,3 ms (fp16) a 215,0 ms (q4f32); P95 entre 133,1 ms y 398,6 ms. El archivo fp16 es el más rápido en GPU (~2,6x menor latencia que q8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina B2 230M ONNX | 230M | no disponible | CoNLL-14 AmE F0.5 52,66 (fp16) | research-only | ONNX, GGUF, safetensors |
| LiquidAI/LFM2.5-230M (base) | 230M | no disponible | no disponible | LFM Open License v1.0 | safetensors |
| Modelos de corrección gramatical tipo GECToR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos con otros modelos de corrección gramatical de tamaño similar.

## Limitaciones y advertencias

- Licencia research-only: el uso comercial está restringido; el entrenamiento incluyó W&I+LOCNESS y FCE, lo que condiciona la distribución.
- La licencia base LFM Open License v1.0 permite uso comercial solo por debajo de 10 millones de USD de ingresos anuales, pero la licencia del ajuste es solo de investigación.
- Riesgo de alucinación y de sobre-corrección: aunque el objetivo es la edición mínima, el modelo puede introducir cambios no solicitados; se recomienda usar `do_sample: false` y `repetition_penalty: 1.0` como en la configuración por defecto.
- El archivo q4f32 degrada la precisión de corrección de calcos y el restraint en texto limpio (FPR 5,42% frente a 4,17%); se desaconseja si importan esas métricas.
- Cobertura lingüística limitada a inglés americano y portugués; no está pensado para otros idiomas ni para inglés británico.
- Longitud de contexto no documentada; conviene limitar las entradas a fragmentos cortos.
- Sesgos no documentados en la información disponible.

## Enlaces

- [marinarosa/pasqualina-b2-230m-ONNX en Hugging Face](https://huggingface.co/marinarosa/pasqualina-b2-230m-ONNX)
- [Modelo base BF16: marinarosa/pasqualina-b2-230m](https://huggingface.co/marinarosa/pasqualina-b2-230m)
- [Exportaciones GGUF: marinarosa/pasqualina-b2-230m-GGUF](https://huggingface.co/marinarosa/pasqualina-b2-230m-GGUF)
- [Código y reportes: amphetamarina/pasqualina-b2](https://github.com/amphetamarina/pasqualina-b2)
- [Exportador oficial: Liquid4All/onnx-export](https://github.com/Liquid4All/onnx-export)
- [Modelo base original: LiquidAI/LFM2.5-230M](https://huggingface.co/LiquidAI/LFM2.5-230M)
