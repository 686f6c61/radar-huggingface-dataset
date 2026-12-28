# marinarosa/pasqualina-b2-230m-ONNX

## Resumen

Pasqualina B2 230M ONNX es la exportación en formato ONNX Runtime GenAI del modelo base marinarosa/pasqualina-b2-230m, un modelo de generación de texto de 230 millones de parámetros derivado de LiquidAI/LFM2.5-230M. Lo desarrolla Marina Rosa (usuario marinarosa en Hugging Face) con el objetivo de realizar corrección gramatical en inglés americano con edición mínima, así como la detección de calcos estructurales entre portugués e inglés.

El modelo resuelve un problema muy concreto: ayudar a escritores brasileños a producir inglés americano natural sin reescribir en exceso sus textos. Está orientado a tareas de corrección gramatical (GEC) y restraint sobre texto limpio, con una ventana de salida corta (el ejemplo de uso fija 192 tokens adicionales sobre el prompt). Su relevancia actual radica en que ofrece una alternativa ligera, cuantizable y desplegable en GPU de gama media (verificado en T4 y L4) mediante onnxruntime-genai, con resultados de regresión publicados sobre 2.702 frases.

La versión ONNX incluye cuatro precisiones (fp16, q8, q4 y q4f32), y la configuración por defecto selecciona onnx/model_q8.onnx con do_sample desactivado y repetition_penalty 1.0. Existe una versión más reciente del proyecto (pasqualina-1.2) que el autor recomienda como sucesora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LiquidAI/LFM2.5-230M (detalles específicos de capas no disponibles) |
| Parametros totales | 230M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso reserva 192 tokens de generación sobre el prompt) |
| Tipos de cuantizacion | fp16, q8 (por defecto), q4, q4f32 |
| Idiomas soportados | inglés (en) y portugués (pt) |
| Licencia | research-only (licencia propia "other"); el modelo base LFM2.5-230M usa LFM Open License v1.0 |
| Formato de pesos | ONNX (onnxruntime-genai); el modelo base también está en safetensors y GGUF |

Otros datos de la ficha: pipeline text-generation, librería onnxruntime-genai, tamaño del repositorio 1,4 GB, 23 descargas, 0 likes, creado el 2026-12-19 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo LiquidAI/LFM2.5-230M, un transformer de 230 millones de parámetros del que no se detallan en la información disponible el número de capas, la dimensión de atención ni innovaciones concretas. La exportación a ONNX se realizó con el exportador oficial Liquid4All/onnx-export para onnxruntime-genai, generando variantes fp16, q8, q4 y q4f32 del mismo modelo.

El ajuste del modelo está orientado a corrección gramatical en inglés americano con edición mínima y a la identificación de calcos portugués-inglés. Según la model card, el entrenamiento incluyó los corpus W&I+LOCNESS y FCE, lo que motiva la licencia research-only. No se especifican el número de tokens de entrenamiento, la composición completa del dataset ni si se emplearon RLHF o DPO en esta versión; la versión posterior (pasqualina-1.2) sí menciona Pedagogical RL, Surprisal-Gated SFT y Off-Policy Weight Grafting, pero esos detalles corresponden a la versión 1.2 y no a esta b2.

## Capacidades

- Generación de texto conversacional con plantilla de chat (etiquetas de rol system/user y token de fin de turno).
- Corrección gramatical en inglés americano con edición mínima: reescribe solo lo necesario y devuelve el texto intacto cuando no hay errores.
- Detección y corrección de calcos estructurales portugués-inglés (PT-EN calques).
- Restraint sobre texto limpio: capacidad de no introducir cambios en frases ya correctas (tasa de falsos positivos medida).
- Soporte de dos idiomas: inglés y portugués.
- Inferencia determinista configurada por defecto (do_sample false, repetition_penalty 1.0).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección de textos académicos de escritores brasileños: el modelo aplica cambios mínimos sobre inglés americano y evita reescrituras que alteren el estilo del autor, lo que encaja con tareas de revisión de artículos y trabajos.
- Preprocesado de documentación técnica antes de publicación: integrado como paso previo en un pipeline de redacción en inglés, corrige gramática y calcos del portugués sin modificar terminología técnica.
- Detección de calcos en localización de software: al estar entrenado con calcos PT-EN, puede revisar cadenas traducidas del portugués al inglés y señalar formulaciones poco naturales en inglés americano.
- Filtrado de calidad en corpus de aprendizaje de inglés: en un sistema educativo, el modelo puede ofrecer una versión corregida de la redacción del estudiante con cambios quirúrgicos y trazables.
- Despliegue en entornos con recursos limitados: las variantes q8 (284,8 MiB) y q4 (214,7 MiB) permiten ejecutar el modelo en CPU o en GPU de gama media para servicios de corrección a baja escala.
- Evaluación de sistemas GEC en investigación: al publicar el autor métricas de regresión sobre 2.702 frases (CoNLL-14 y rate de falsos positivos en texto limpio), sirve como referencia reproducible para comparar pipelines de corrección gramatical.
- Asistente de edición para revisión de correos y textos cortos: con generación determinista y baja latencia en GPU (77,3 ms de mediana en T4 con fp16), es apto para sugerencias interactivas en editores de texto.

## Benchmarks y rendimiento

Resultados de regresión verificados por el autor con onnxruntime-genai-cuda 0.20.0 sobre GPU T4 y el conjunto completo de 2.702 frases:

| Precision | Fichero | Tamano | CoNLL-14 AmE F0.5 (P / R) | CoNLL-14 Full | PT-EN Calque F0.5 | Clean FPR (1.200) | T4 P50 / P95 |
|---|---|---:|---:|---:|---:|---:|---:|
| fp16 (mas rapido en GPU) | onnx/model_fp16.onnx | 453,8 MiB | 52,66 (65,4 / 29,6) | 52,46 | 88,86 | 4,17% (50) | 77,3 / 133,1 ms |
| q8 (por defecto) | onnx/model_q8.onnx | 284,8 MiB | 52,64 (65,3 / 29,6) | 52,55 | 88,86 | 4,17% (50) | 199,4 / 376,4 ms |
| q4 | onnx/model_q4.onnx | 214,7 MiB | 52,16 (62,9 / 31,0) | 51,87 | 86,57 | 5,33% (64) | 199,8 / 379,7 ms |
| q4f32 | onnx/model_q4f32.onnx | 384,5 MiB | 50,68 (59,2 / 32,2) | 50,38 | 84,92 | 5,42% (65) | 215,0 / 398,6 ms |
| BF16 vLLM referencia (L4) | safetensors | 439,0 MiB | 52,36 (64,1 / 30,2) | 52,14 | 89,34 | 4,83% (58) | 83,3 / 136,7 ms |

Observaciones: fp16 y q8 obtienen resultados casi idénticos en CoNLL-14 AmE y en calque F0.5; q8 es el menor tamaño sin pérdida apreciable. q4 y q4f32 degradan notablemente el rendimiento y aumentan los falsos positivos en texto limpio, por lo que el autor desaconseja q4f32 si importan la precisión en calcos y el restraint.

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 215 MiB (q4) y 454 MiB (fp16) de pesos, más el overhead de latentes y contexto; el modelo cabe holgadamente en cualquier GPU moderna.
- GPU medidas por el autor: T4 (inferencia con onnxruntime-genai-cuda) y L4 (referencia BF16 con vLLM).
- Compatible con GPU de consumo: sí; por el tamaño de los pesos (por debajo de 0,5 GB en todas las variantes) cabe en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: onnxruntime-genai (CPU y CUDA), y el modelo base está disponible en formato safetensors (vLLM) y GGUF (llama.cpp, Ollama).
- Latencia medida en T4: fp16 con mediana de 77,3 ms y p95 de 133,1 ms; q8 con mediana de 199,4 ms y p95 de 376,4 ms; q4 y q4f32 en torno a 199,8-215,0 ms de mediana. Con fp16 se obtiene aproximadamente 2,6 veces menor latencia que con la configuración por defecto.
- Throughput no disponible de forma explícita.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros modelos de corrección gramatical. Como alternativas de la misma categoría (GEC en inglés con modelos pequeños) podrían considerarse modelos tipo Flan-T5 o T5 fine-tuned en CoNLL-14, pero no hay datos de rendimiento en la información proporcionada. La comparativa disponible es interna al propio proyecto:

| Aspecto | Pasqualina b2 (ONNX) | Pasqualina 1.2 | LFM2.5-230M base |
|---|---|---|---|
| Parametros | 230M | no disponible en esta ficha | 230M |
| Tarea | GEC AmE + calcos PT-EN | sucesor con RL pedagógico, Surprisal-Gated SFT y Off-Policy Weight Grafting | generación de texto general |
| Licencia | research-only | no disponible en esta ficha | LFM Open License v1.0 |
| Formatos | ONNX | safetensors y GGUF | safetensors, GGUF, ONNX |
| Rendimiento | CoNLL-14 AmE F0.5 52,66 (fp16) | no disponible en esta ficha | n/a para tarea GEC |

## Limitaciones y advertencias

- Licencia research-only: el entrenamiento incluyó W&I+LOCNESS y FCE, por lo que el uso comercial de este modelo no está permitido aunque el modelo base LFM2.5-230M tenga una licencia más permisiva (gratuita para investigación y uso comercial con ingresos anuales inferiores a 10 millones de USD).
- El modelo es específico de inglés americano y de corrección de calcos portugués-inglés; no es un modelo generalista y no está pensado para otros idiomas o tareas abiertas.
- Riesgo de falsos positivos en texto limpio: entre 4,17% (fp16/q8) y 5,42% (q4f32) de las frases correctas reciben modificaciones, según las métricas del autor.
- La precisión del recall es baja (29,6% en CoNLL-14 AmE con fp16), de modo que la corrección es conservadora y puede dejar pasar errores.
- El uso de q4 y q4f32 degrada la calidad; el autor recomienda explícitamente evitar q4f32 si importan los calcos y el restraint.
- La configuración por defecto es determinista y con repetition_penalty 1.0; cualquier cambio de muestreo altera el comportamiento y no está cubierto por las métricas publicadas.
- No hay información sobre sesgos del modelo, más allá de los derivados de sus corpus de entrenamiento.
- Existe una versión más reciente (pasqualina-1.2) que el autor recomienda; esta versión b2 puede considerarse obsoleta para nuevos proyectos.
- Solo 23 descargas y 0 likes en el momento de la consulta: la validación externa es escasa, aceptable en contexto de investigación pero insuficiente como garantía en producción.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/marinarosa/pasqualina-b2-230m-ONNX
- Modelo base BF16: https://huggingface.co/marinarosa/pasqualina-b2-230m
- Exportaciones GGUF: https://huggingface.co/marinarosa/pasqualina-b2-230m-GGUF
- Versión más reciente: https://huggingface.co/marinarosa/pasqualina-1.2
- GGUF de la versión más reciente: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-230M
- Repositorio de código y reportes: https://github.com/amphetamarina/pasqualina-b2
- Exportador oficial de ONNX: https://github.com/Liquid4All/onnx-export
- Citación del proyecto: https://github.com/amphetamarina/pasqualina-1
