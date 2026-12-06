# bambocher/Qwen3.5-9B-oQ4e-mtp

## Resumen

Qwen3.5-9B-oQ4e-mtp es una cuantización mixta del modelo Qwen3.5-9B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado del Qwen3.5-9B original de Alibaba, convertido al formato MLX y cuantizado con la herramienta oQ (oMLX v0.7.3), que aplica precisión mixta por capas en lugar de una cuantización uniforme. El resultado es un checkpoint de 9.653 millones de parámetros lógicos que ocupa 6.081 GiB en disco, con una media efectiva de 5.411 bits por peso.

La relevancia de esta ficha reside en que demuestra el estado del arte de la cuantización selectiva para Apple Silicon: el 73,3 % de los pesos se almacenan en 4 bits, mientras que las capas más sensibles (atención, proyecciones críticas) se conservan en 5, 6 o incluso BF16. El modelo incluye además una cabeza MTP (multi-token prediction) de 243 millones de parámetros y un codificador visual de 456 millones, lo que confirma que el modelo base es multimodal. Está pensado para ejecutarse en hardware Apple mediante la librería MLX.

La información pública disponible es muy limitada: la model card solo documenta el proceso de cuantización y el desglose de almacenamiento, sin detallar arquitectura interna, datos de entrenamiento, benchmarks ni licencia. Esta ficha refleja fielmente esa escasez y marca como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), con cabeza MTP y torre visual; detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (9,653 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta oQ: affine 4-bit grupo 64 (7,079 B), affine 5-bit grupo 64 (1,016 B), affine 6-bit grupo 64 (1,067 B), BF16 (0,491 B); media efectiva 5,411 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.5-9B, un transformer multimodal de la familia Qwen. Según el desglose de almacenamiento publicado, la estructura consta de tres componentes: el modelo de lenguaje (8,954 B de pesos lógicos), una torre visual (0,456 B) y una cabeza MTP o multi-token prediction (0,243 B). La presencia de la cabeza MTP sugiere que el modelo base está diseñado para decodificación especulativa o predicción de múltiples tokens por paso, una técnica que acelera la generación al permitir validar varios tokens candidatos en una sola pasada del modelo principal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El proceso de cuantización sí está documentado: se aplicó oQ (oMLX v0.7.3), que asigna precisión por capas según su sensibilidad, manteniendo en BF16 el 5,08 % de los pesos (0,491 B) y en 6 bits el 11,06 % (1,067 B), mientras que el grueso (73,3 %) va en 4 bits con grupo de 64. La model card indica una actualización el 2026-11-13 con recuantización; los usuarios con copias anteriores deben volver a descargar.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas de Qwen3.5-9B, si bien no se documentan explícitamente en la model card.
- Procesamiento visual: la presencia de una torre visual de 0,456 B confirma soporte de entrada de imágenes, aunque no se detallan tareas concretas (VQA, OCR, captioning).
- Predicción multi-token: la cabeza MTP de 0,243 B habilita decodificación especulativa y generación acelerada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está en formato MLX y ocupa 6,081 GiB, por lo que puede ejecutarse en un Mac con 16 GB de memoria unificada, dejando margen para el contexto y el sistema. Adecuado para prototipado y uso personal en portátiles Apple.
- Asistente multimodal en local: la combinación de torre visual y modelo de lenguaje permite construir un asistente que procese capturas de pantalla o documentos escaneados sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Generación acelerada con MTP: la cabeza de predicción multi-token permite implementar decodificación especulativa en pipelines MLX, reduciendo la latencia por token en comparación con la decodificación autorregresiva estándar.
- Evaluación de técnicas de cuantización: el desglose por capas (4/5/6 bits y BF16) lo convierte en un caso de estudio útil para investigadores que comparan precisión mixta frente a cuantización uniforme en términos de calidad y tamaño.
- Desarrollo de aplicaciones MLX: sirve como checkpoint de referencia para probar la librería MLX y la herramienta oMLX en flujos de conversión y cuantización de modelos Qwen.
- Despliegue en estaciones de trabajo con memoria limitada: con 6,5 GB de almacenamiento, encaja en entornos donde un checkpoint BF16 de 9,6 B (unos 19 GB) sería inviable, permitiendo ejecutar un modelo multimodal en GPU de gama media o memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,081 GiB de pesos; con overhead de contexto y caché KV, se recomienda un mínimo de 8-10 GB de memoria unificada o VRAM para contextos cortos.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no se documenta soporte para CUDA.
- Cabe en consumer GPU: sí, en equipos Apple con 16 GB o más de memoria unificada; en Mac con 8 GB podría ser ajustado según la longitud de contexto.
- Opciones de despliegue: MLX y oMLX (herramienta de cuantización); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato es específico de MLX.
- Latencia y throughput: no disponibles; la presencia de la cabeza MTP sugiere mejoras de latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-oQ4e-mtp (este) | 9,653 B | no disponible | MLX safetensors | no disponible | Hugging Face, 71 descargas |
| Qwen3.5-9B (original) | ~9,6 B (estimado) | no disponible | safetensors | no disponible | Referenciado como base, datos no verificados |
| Otras cuantizaciones MLX de Qwen | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la información proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- La cuantización a 4 bits en el 73,3 % de los pesos puede degradar la calidad en tareas sensibles (matemáticas, código, razonamiento largo) frente al modelo BF16 original; no se publican evaluaciones que cuantifiquen esa pérdida.
- La licencia no está declarada en la model card, lo que impide confirmar si el uso comercial está permitido; debe consultarse la licencia del modelo base Qwen3.5-9B antes de cualquier despliegue en producción.
- El formato es exclusivo de MLX, por lo que no es portable a ecosistemas CUDA sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje de 9 B; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles; se heredan los del modelo base, no documentados aquí.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- El autor advierte que la versión actual (2026-11-13) sustituye a cuantizaciones anteriores; mezclar ficheros de distintas versiones puede corromper el checkpoint.
- Repositorio con 0 likes y 71 descargas: comunidad reducida, sin validación independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-9B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Qwen3.5-9B: no disponible en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
