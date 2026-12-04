# cooler8/Gemma-4-yejintuning3

## Resumen

Gemma-4-yejintuning3 es un modelo de lenguaje multimodal (texto e imagen) de 29.901.352.796 parámetros (29,90B) publicado por el usuario cooler8 en Hugging Face. Se construye a partir de tres modelos base —VIDraft/JGOS-31B-VID, FINAL-Bench/Darwin-31B-Opus y google/gemma-4-31B-it— mediante un proceso de post-entrenamiento denominado Yejin Post-Training v3 Pipeline. El modelo está orientado a razonamiento en coreano, preparación de exámenes de licencias profesionales (45 especialidades) y disciplinas STEM de nivel de posgrado.

La relevancia del modelo radica en su enfoque de destilación y ajuste fino sobre una base Gemma 4 de 31B, preservando las 60 capas del transformer original mediante una técnica de compensación Ridge-Cholesky en float64, y combinando twins LoRA con inicialización compartida, DPO anclado on-policy y cuantización FP8 dinámica. El resultado es un checkpoint de 31,4 GB distribuido en formato safetensors y compatible con compressed-tensors.

El modelo declara soporte para coreano e inglés, licencia Apache-2.0 y pipeline image-text-to-text, lo que indica capacidades multimodales heredadas de la base Gemma 4. La información pública disponible es limitada: no se han publicado resultados de benchmarks ni detalles completos sobre el dataset de entrenamiento más allá de las referencias a la descontaminación de 13 gramos y las trazas de razonamiento multi-marcador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4), 60 capas, intermediate_size 20.608 |
| Parámetros totales | 29.901.352.796 (29,90B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso configura max_model_len=8192) |
| Tipos de cuantización | FP8 dinámica (FP8_DYNAMIC) mediante compressed-tensors; safetensors en fp8 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer decoder-only de 60 capas con un tamaño de capa intermedia de 20.608, heredada de la familia Gemma 4. El pipeline de post-entrenamiento Yejin v3 aplica una compensación Multi-Ridge Cholesky-Wanda en float64 sobre activaciones coreanas balanceadas por licencia, con el objetivo de preservar intactas todas las capas y bloques de atención durante la compresión. Posteriormente se aplica una fase de inoculación de formato multi-marcador (etiquetas ①–⑤, A–E, 1–5) y destilación dura de STEM, con un dataset descontaminado a nivel de 13 gramos (0% de solapamiento declarado con los benchmarks de evaluación).

La tercera fase combina twins LoRA de inicialización compartida de alta coseno (cos = 0,4273) mediante restauración de norma de Frobenius del task-vector (restore = 0,88), un ajuste suave WiSE-FT y DPO anclado on-policy acumulativo. El checkpoint final se distribuye en FP8 dinámico con un tamaño de repositorio de 31,4 GB. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las referencias a licencias profesionales y STEM.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con énfasis en trazas de razonamiento multi-marcador.
- Resolución de problemas STEM de nivel de posgrado (matemáticas, ciencias, ingeniería).
- Preparación de exámenes de licencias profesionales en 45 especialidades.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de la base Gemma 4.
- Conversación multi-turno con plantilla de chat (apply_chat_template).
- Compatibilidad con endpoints y despliegue en vLLM.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.
- No se documenta modo thinking explícito más allá de las trazas de razonamiento incluidas en el entrenamiento.

## Casos de uso

- Preparación de exámenes de licencias profesionales en Corea: el modelo se ha ajustado específicamente sobre 45 especialidades de licenciatura profesional, por lo que puede generar preguntas de práctica, explicaciones y correcciones con terminología específica del dominio.
- Tutoría STEM de nivel universitario: adecuado para resolver y explicar problemas de matemáticas, física o ingeniería gracias a la destilación dura de trazas STEM de posgrado.
- Asistente conversacional en coreano: su ventana de contexto (configurable a 8192 tokens en el ejemplo) permite gestionar conversaciones multi-turno con historial extenso.
- Análisis de documentos técnicos con imagen: al ser un modelo image-text-to-text, puede procesar figuras, diagramas o capturas junto con texto para tareas de comprensión documental.
- Generación de material didáctico bilingüe coreano-inglés: útil para instituciones que preparan contenido en ambos idiomas.
- Despliegue en producción con vLLM: el checkpoint FP8 y la compatibilidad con compressed-tensors permiten servirlo con menor huella de memoria que un modelo de 30B en BF16.
- Evaluación de razonamiento estructurado: el formato multi-marcador (①–⑤, A–E, 1–5) facilita la extracción programática de respuestas en pipelines de evaluación automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 30 GB solo para pesos, más overhead de KV cache; se recomienda al menos 40-48 GB para contexto moderado.
- En BF16 (si se de-cuantiza): aproximadamente 60 GB solo para pesos.
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB para FP8; en consumer GPU, RTX 4090 24GB no es suficiente para el checkpoint completo en FP8 sin offloading.
- Opciones de despliegue: vLLM (documentado en la model card), Transformers; compatibilidad declarada con endpoints. No se documenta soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Gemma-4-yejintuning3 | 29,90B | no disponible | Apache-2.0 | ko, en | Ajuste coreano/STEM, FP8 |
| google/gemma-4-31B-it | 31B (aprox.) | no disponible | Apache-2.0 | multilingüe | Base instruct original |
| FINAL-Bench/Darwin-31B-Opus | 31B (aprox.) | no disponible | no disponible | no disponible | Modelo base de razonamiento |
| VIDraft/JGOS-31B-VID | 31B (aprox.) | no disponible | no disponible | no disponible | Modelo base coreano |

Los datos de contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en coreano e inglés; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- No se han publicado benchmarks, por lo que no es posible verificar las afirmaciones de rendimiento de la model card.
- Riesgo de alucinación inherente a modelos de 30B ajustados; las trazas de razonamiento multi-marcador pueden producir respuestas formalmente correctas pero factualmente erróneas.
- El proceso de cuantización FP8 y la compensación Ridge-Cholesky pueden introducir degradaciones no documentadas respecto a la base original.
- La licencia Apache-2.0 se hereda de los modelos base, pero el autor indica explícitamente que no está avalado por los autores originales; conviene revisar las licencias de cada modelo base por separado.
- El número de descargas (21) y likes (0) sugiere un modelo reciente y poco validado por la comunidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines agénticos.
- El tamaño del repositorio (31,4 GB) y la falta de versiones GGUF complican el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning3
- Modelo base: https://huggingface.co/VIDraft/JGOS-31B-VID
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
