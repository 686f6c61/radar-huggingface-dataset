# Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake

## Resumen

Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Morrowmake. El modelo base es un MoE híbrido de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de atención completa, 256 expertos enrutados por capa con top-8 activos, un experto compartido y una torre de visión de 27 capas. La cuantización emplea el formato FITQ (trellis empaquetado de 2-6 bpw más planos de 8 bits), con asignación de bits guiada por sensibilidad medida por experto.

El objetivo de esta variante es hacer viable el modelo completo en una única GPU de 24 GB (RTX 3090 o 4090), incluyendo la caché KV int8 de 256K tokens (~3,38 GiB), el drafter DFlash2 (522,6 MB) y el espacio de trabajo del motor. Para ello, los pesos de texto en GPU se reducen a 13,922 GiB, mientras que la tabla n-gram PLE de 20,48B parámetros (unos 20,5 GB del archivo) permanece en RAM del host y se transmite bajo demanda. El checkpoint completo ocupa 36,21 GB en disco.

La relevancia de esta ficha radica en que demuestra una ruta práctica para desplegar un MoE multimodal de gran tamaño con contexto de 256K en hardware de consumo, a costa de una pérdida de fidelidad medida y documentada por el autor (Δ PPL +0,82 % frente al BF16 en la suite eval_v4). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido multimodal: 40 capas (30 Gated DeltaNet + 10 full-attention), 256 expertos enrutados por capa con top-8 activos, experto compartido, mixers de hiperconexión de 4 flujos, torre de visión de 27 capas |
| Parametros totales | 35B en el nombre del modelo base; tabla n-gram PLE de 20,48B parámetros separada (no disponible el desglose exacto de parámetros del trunk) |
| Parametros activos | Top-8 de 256 expertos enrutados por capa más experto compartido (no disponible el total exacto de parámetros activos) |
| Longitud de contexto | 256K tokens (caché KV int8 de ~3,38 GiB en las 10 capas de atención completa) |
| Tipos de cuantizacion | FITQ trellis empaquetado 2-6 bpw (expertos enrutados), plain8 8 bpw (166 tensores de atención, Gated DeltaNet, mixers, lm_head), exacto bf16/fp16/fp32 (842 tensores: expertos compartidos, normas, routers, SSM), int8row (embeddings, tabla n-gram, pesos 2D de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (archivo único .fitq de 36.214.632.832 bytes, 32.357 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que sustituye la mayoría de capas de atención por Gated DeltaNet (30 de 40 capas), manteniendo solo 10 capas de atención completa. Cada capa contiene 256 expertos enrutados con activación top-8 y un experto compartido, además de mixers de hiperconexión de 4 flujos. Incorpora una tabla n-gram PLE de 20,48B parámetros que actúa como memoria de n-gramas transmitida desde RAM, y una torre de visión de 27 capas para entrada image-text-to-text. El modelo base incluye capas MTP (multi-token prediction) que esta cuantización omite deliberadamente.

Esta variante no entrena ni ajusta pesos: es una cuantización post-entrenamiento. El proceso usa calibración Hessiana secuencial por capa sobre un conjunto limpio de respuestas generadas por el modelo BF16 en seis dominios (chat, código, matemáticas, multilingüe, salida estructurada y uso de herramientas), sin solapamiento con los conjuntos de evaluación. La asignación de bits por experto se deriva de la sensibilidad KL medida: los expertos profundos de baja sensibilidad bajan a 2-2,5 bpw, las capas iniciales críticas conservan 4-5 bpw y atención/DeltaNet se mantienen en 6-8 bpw. La decodificación FITQ produce directamente INT8 para ejecución nativa en tensor cores sin tablas de búsqueda. La versión v1.0.2 re-cuantiza con fitq v1.0.2 y reduce la KL forward un 43,63 % (0,082501 → 0,046506) sobre 84 documentos retenidos (72×4K + 12×16K), con Top-1 del 91,18 % al 93,26 % y flips de alta confianza de 424 a 178.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 256K tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión de 27 capas.
- Codificación y matemáticas, según los dominios incluidos en el conjunto de calibración del autor.
- Salida estructurada (JSON y formatos similares), incluida en el conjunto de calibración.
- Uso de herramientas y function calling, incluido en el conjunto de calibración.
- Capacidades multilingües, presentes en el conjunto de calibración (idiomas concretos no disponibles).
- Decodificación especulativa mediante el drafter DFlash2 externo (522,6 MB en 8,00 bpw), compatible con el recetario de servicio.
- Compatibilidad con tensor parallelism TP=1 y TP=2 (--tp-safe 2).

## Casos de uso

- Despliegue en una única RTX 3090 o 4090: el recetario Dockerizado del autor (TensorFold 1.3.10) permite servir el modelo con 256K de contexto int8 y el drafter DFlash2 en 24 GB de VRAM, útil para laboratorios con hardware de consumo.
- Asistente conversacional de contexto largo: la ventana de 256K permite mantener conversaciones multi-turno o analizar documentos extensos sin truncar, con la caché KV int8 ocupando solo ~3,38 GiB.
- Análisis de documentos con imágenes: la torre de visión y el pipeline image-text-to-text permiten extraer información de capturas, diagramas o páginas escaneadas combinadas con texto.
- Generación de código asistida: el soporte de salida estructurada y tool calling facilita integrar el modelo en pipelines de CI/CD o en editores con llamadas a funciones.
- Agentes multi-paso: la combinación de contexto largo, uso de herramientas y decodificación especulativa con DFlash2 reduce la latencia en bucles de razonamiento con varias llamadas.
- Prototipado e investigación en cuantización: el formato FITQ, el conversor y el decodificador de referencia C99 publicados permiten estudiar el impacto de la asignación de bits por experto en la fidelidad del modelo.
- Servicio con tensor parallelism en dos GPUs: con --tp 2 los pesos de texto bajan a ~7,1 GiB por tarjeta, lo que permite desplegar en dos GPUs de 12-16 GB o en configuraciones con mayor margen para el resto del stack.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al BF16 en la suite eval_v4 (84 documentos retenidos: 72×4K + 12×16K, activaciones INT8), no benchmarks de tareas estándar como MMLU o HumanEval.

| Metrica | v1.0.1 | v1.0.2 |
|---|---|---|
| KL forward | 0,082501 | 0,046506 (-43,63 %) |
| Top-1 agreement | 91,18 % | 93,26 % |
| Flips de alta confianza | 424 | 178 |
| Δ PPL | +2,25 % | +0,82 % |
| Pesos de texto en GPU | no disponible | 13,922 GiB (-11,55 MB) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 13,922 GiB de pesos de texto en GPU; ~7,1 GiB por tarjeta con --tp 2. La tabla n-gram PLE (~20,5 GB) reside en RAM del host y no ocupa VRAM.
- Caché KV: ~3,38 GiB para 256K tokens en int8 sobre las 10 capas de atención completa.
- Drafter: 522,6 MB adicionales para DFlash2 en 8,00 bpw (existe variante de 6,00 bpw).
- GPU objetivo: 1× RTX 3090 o 4090 de 24 GB, con margen para caché KV completa, drafter y scratch del motor.
- Despliegue: recetario Dockerizado TensorFold 1.3.10 para RTX 3090; el formato FITQ decodifica a INT8 para tensor cores. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Almacenamiento: 36,21 GB para el archivo .fitq único.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos en GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-3.20bpw (este) | 35B (MoE, top-8) | 256K | 13,922 GiB + PLE en RAM | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FITQ-5.00bpw | 35B (MoE, top-8) | 256K | 21,35 GiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (MoE, top-8) | 256K | no disponible (BF16 completo) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva: los expertos enrutados bajan hasta 2 bpw; la pérdida medida es Δ PPL +0,82 % y Top-1 del 93,26 % frente al BF16, con un 6,74 % de discrepancias en la siguiente token.
- Las métricas de fidelidad provienen del propio autor y de una suite interna (eval_v4); no hay validación independiente ni benchmarks de tareas publicados.
- La tabla n-gram PLE de ~20,5 GB requiere RAM suficiente en el host; un host con poca memoria degradará el rendimiento o impedirá la carga.
- Las capas MTP integradas en el modelo base se omiten; la decodificación especulativa depende del drafter DFlash2 externo.
- El formato FITQ requiere el motor TensorFold y el decodificador de referencia; no es compatible directamente con stacks estándar como llama.cpp o vLLM según la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Riesgo de alucinación y sesgos heredados del modelo base, no evaluados en esta cuantización.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las dependencias del motor de servicio.

## Enlaces

- Hugging Face: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión anterior v1.0.1: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake/tree/v1.0.1
- Variante 5.00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake
- Drafter DFlash2 8.00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
- Drafter DFlash2 6.00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake
- Especificación del formato y decodificador de referencia: https://github.com/Morrowmake/fitq
- Recetario de servicio en RTX 3090: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold
