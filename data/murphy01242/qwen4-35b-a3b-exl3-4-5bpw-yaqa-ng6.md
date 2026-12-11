# murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6

## Resumen

Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6 es una cuantización de alta precisión del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario murphy01242. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba Cloud, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, contexto nativo de 1 millón de tokens, capacidades multimodales (visión) y embeddings N-gram PLE de 20,5.000 millones de parámetros, además de decodificación especulativa MTP.

Esta ficha describe la variante cuantizada en formato EXL3 (ExLlamaV3) a 4,54 bits por peso de media, calibrada con un conjunto bilingüe inglés/chino de 300 muestras de 2048 tokens mediante el método YAQA con Hessian real. El objetivo es permitir la ejecución del modelo en hardware con memoria unificada o VRAM limitada manteniendo una fidelidad alta respecto al original, algo relevante para desarrolladores que quieren desplegar un MoE multimodal de gran contexto sin infraestructura de centro de datos.

La relevancia actual radica en que combina tres tendencias: cuantización avanzada con calibración consciente de la Hessiana, decodificación especulativa con un drafter MTP complementario que promete aceleraciones del 24 al 42 por ciento sin pérdida, y soporte multimodal de imagen-texto en un único artefacto de 38,7 GB. El número de descargas (84) y la ausencia de likes indican que se trata de una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con MTP y embeddings N-gram PLE |
| Parametros totales | 11.446.263.424 (según safetensors del repo cuantizado); modelo base declarado como 35B |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | EXL3 a 4,54 bpw de media (head_bits=8, vision_bits=8, mtp_bits=6, codebook=mul1, out_scales=auto) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de tipo Mixture of Experts con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por paso de decodificación respecto a un modelo denso del mismo tamaño. Incorpora un contexto nativo de 1 millón de tokens, capacidades de visión (pipeline image-text-to-text) y un mecanismo de embeddings N-gram PLE de 20,5.000 millones de parámetros que amplía la representación léxica. También incluye MTP (Multi-Token Prediction), que actúa como cabecera de decodificación especulativa.

Esta variante cuantizada se generó con ExLlamaV3 1.6.7 aplicando el método YAQA con Hessian real sobre un conjunto de calibración bilingüe inglés/chino de 300 muestras de 2048 tokens. Se preservan las cabeceras a 8 bits (head y visión) y el módulo MTP a 6 bits, mientras que los pesos del cuerpo se comprimen a una media de 4,54 bpw. El resultado es un artefacto de 38,7 GB que incluye el fichero `ngram_embedding.safetensors` con los embeddings PLE. No se dispone de información sobre el número exacto de tokens de entrenamiento del modelo base ni sobre la composición detallada del dataset o el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino, con soporte multilingüe adicional.
- Razonamiento matemático y de sentido común, con modo de esfuerzo configurable (`effort=low` documentado en las pruebas).
- Generación de código en Python, con verificación de ejecución (`EXEC_PASS`) reportada en las pruebas del autor.
- Comprensión de imágenes (pipeline image-text-to-text), heredada del modelo base multimodal.
- Salida estructurada en JSON, útil para integración con APIs y pipelines.
- Manejo de contexto largo (probado a 4K y 12K tokens, con contexto nativo declarado de 1M).
- Decodificación especulativa mediante el drafter MTP complementario, con verificación exacta sin pérdida.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.

## Casos de uso

- Asistencia conversacional bilingüe inglés-chino: el modelo puede mantener diálogos multi-turno con contexto largo gracias a su ventana nativa de 1M tokens, adecuado para atención al cliente en mercados asiáticos y anglosajones.
- Generación de código en producción: las pruebas del autor reportan entre 96,8 y 122,1 tok/s en tareas de código Python con verificación de ejecución, lo que lo hace viable para autocompletado y generación de scripts en pipelines de CI/CD.
- Razonamiento matemático asistido: con modo de esfuerzo bajo alcanza entre 125,1 y 155,0 tok/s, útil para tutores automáticos o verificación de cálculos en herramientas educativas.
- Extracción de datos estructurados: la capacidad de generar JSON con velocidades de 92,3 a 157,3 tok/s permite integrarlo en pipelines de parsing de documentos y formularios.
- Análisis de documentos con imágenes: al ser multimodal, puede procesar capturas, diagramas o documentos escaneados junto con texto, por ejemplo en digitalización de archivos o revisión de contratos.
- Procesamiento de contexto largo: con 1M tokens nativos puede resumir o consultar repositorios completos, expedientes legales extensos o historiales de conversación largos.
- Despliegue en hardware de memoria unificada: las pruebas del autor se realizaron en una NVIDIA DGX Spark GB10 con 273 GB/s de memoria unificada, lo que demuestra viabilidad en estaciones de trabajo compactas.

## Benchmarks y rendimiento

El autor publica velocidades de decodificación medidas en una NVIDIA DGX Spark GB10 (273 GB/s de memoria unificada, KV en FP16) usando ExLlamaV3 junto con el drafter MTP-1208-v4 (4 bpw, num_draft_tokens=8, draft_confidence=0.45, verificación exacta sin pérdida):

| Carga de trabajo | Velocidad de decodificación (tok/s) |
|---|---:|
| Chat en chino (ChatCN) | 64,2 – 66,7 |
| Chat en inglés (ChatEN) | 73,0 |
| Código Python (CodePy, EXEC_PASS) | 96,8 – 122,1 |
| Razonamiento matemático (MathLo, effort=low) | 125,1 – 155,0 |
| JSON estructurado (JSON6) | 92,3 – 157,3 |
| Contexto largo (4K / 12K) | 66,0 / 68,7 |
| Media de 8 tareas | 92,8 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son exclusivamente de throughput, no de precisión.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 38,7 GB en disco; la inferencia requiere al menos esa cantidad de memoria (unificada o VRAM) más overhead de KV cache, por lo que se recomienda un mínimo de 48 GB.
- GPU recomendadas: NVIDIA DGX Spark GB10 (validada por el autor con 273 GB/s de memoria unificada); GPUs con 48 GB o más de VRAM como A6000, L40S, A100 80GB o H100.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) a 4,5 bpw. Sería necesario recurrir a variantes de menor precisión no incluidas en este repo.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato EXL3); no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles en la información disponible.
- Latencia y throughput: media de 92,8 tok/s en 8 tareas con el drafter MTP activado; sin drafter, la velocidad sería inferior (el autor reporta aceleraciones del 24 al 42 por ciento con el drafter).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6 (este) | 35B totales / ~3B activos | 1M | Apache 2.0 | safetensors EXL3 | Cuantización 4,54 bpw, multimodal, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | Apache 2.0 | safetensors | Pesos originales sin cuantizar, mayor huella de memoria |
| Qwen4-35B-A3B-MTP-1208-v4-EXL3 (drafter) | No disponible | No disponible | Apache 2.0 | safetensors EXL3 | Drafter especulativo complementario, no es un modelo completo |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base de Qwen, es previsible que arrastre los sesgos de sus datos de entrenamiento, pero no hay confirmación explícita.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos largos.
- Limitaciones de idioma: el conjunto de calibración es bilingüe inglés/chino, por lo que el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al equipo Qwen de Alibaba Cloud; las modificaciones de cuantización son del autor murphy01242.
- Caveat de producción: el formato EXL3 solo es compatible con ExLlamaV3; no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI según la información disponible.
- La cuantización a 4,54 bpw introduce una pérdida de precisión respecto al modelo original; el autor no publica métricas de degradación de calidad.
- El rendimiento reportado depende de usar el drafter MTP complementario; sin él, las velocidades serían menores.
- El número de descargas (84) y la ausencia de likes sugieren poca validación comunitaria; conviene verificar el comportamiento en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo complementario: https://huggingface.co/murphy01242/Qwen4-35B-A3B-MTP-1208-v4-EXL3
