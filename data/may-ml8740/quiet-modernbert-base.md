# may-ml8740/quiet-ModernBERT-base

## Resumen

`may-ml8740/quiet-ModernBERT-base` es una revisión (fork) del modelo encoder `answerdotai/ModernBERT-base` publicado por Answer.AI, distribuida por el usuario de Hugging Face `may-ml8740`. ModernBERT es una arquitectura de tipo encoder-only basada en transformer que moderniza la familia BERT con mecanismos de atención rotatoria (RoPE), activación GeGLU, normalización RMSNorm y una longitud de contexto ampliada. El repositorio se presenta como una copia del modelo base en una revisión concreta, sin que la model card documente cambios en pesos, entrenamiento o comportamiento respecto al original.

El modelo original está pensado para tareas de comprensión de lenguaje natural (clasificación, extracción de información, recuperación semántica, enmascarado de tokens) y no para generación autoregresiva. Con 149.655.232 parámetros (aproximadamente 149,7 millones) según los metadatos del Hub, se sitúa en la categoría de encoders compactos que pueden ejecutarse en GPU de consumo y en CPU para tareas de inferencia de baja latencia.

La relevancia de esta ficha radica en que permite catalogar el repositorio como una variante de ModernBERT-base bajo licencia Apache 2.0, pero conviene señalar que no se dispone de información sobre los cambios realizados respecto al modelo original ni sobre resultados de evaluación propios.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only transformer (family ModernBERT, base answerdotai/ModernBERT-base) |
| Parametros totales | 149.655.232 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors y ONNX; no se documenta cuantización específica) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

La arquitectura subyacente es `answerdotai/ModernBERT-base`, un encoder transformer modernizado que sustituye las posiciones absolutas de BERT por atención rotatoria (RoPE), emplea activación GeGLU en las capas feed-forward, RMSNorm y una implementación de atención optimizada. El modelo base tiene 149 millones de parámetros y está diseñado para ser una alternativa rápida y de contexto largo a encoders clásicos como BERT o DeBERTa. El autor de este fork indica únicamente que se trata de una copia del modelo base en la revisión `8949b909ec900327062f0ebf497f51aef5e6f0c8`, sin descripción de entrenamiento adicional, datos de preentrenamiento o ajuste posterior.

No hay información en la model card sobre el dataset de entrenamiento, número de tokens, composición, técnicas de alineación (RLHF/DPO) ni innovaciones específicas introducidas en este fork. La única información técnica propia del repo es que incluye artefactos en safetensors, ONNX y PyTorch, lo que sugiere que se ha exportado o reempaquetado el modelo base.

## Capacidades

- Comprensión de lenguaje natural: clasificación de secuencias, etiquetado de tokens, respuesta a preguntas extractiva y análisis de sentimiento, propias de un encoder.
- Representaciones semánticas y recuperación de información: el modelo puede generar embeddings de secuencias o de tokens para búsqueda y clustering.
- Enmascarado de tokens (masked language modeling): útil como base para ajuste fino en tareas downstream.
- Soporte de tool calling / function calling: no disponible (modelo encoder-only, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la información no especifica idiomas.
- Capacidades especiales: no se documentan thinking mode, visión ni audio.

## Casos de uso

- Clasificación de texto en producción: usar el checkpoint como base para ajuste fino en categorización de contenido, detección de spam o moderación, aprovechando su tamaño compacto y la licencia permisiva.
- Extracción de entidades y etiquetado de tokens: ajustar el encoder para reconocimiento de entidades nombradas en documentos administrativos o legales, con inferencia rápida en CPU.
- Búsqueda semántica y reranking: generar embeddings de documentos y consultas para un sistema de recuperación, sustituyendo encoders más antiguos con un coste computacional similar.
- Análisis de sentimiento en reseñas o tickets: ajustar una cabeza de clasificación sobre el encoder para tablas de sentimiento a nivel de document o de frase.
- Preguntas y respuestas extractivas: integrar el modelo como componente de QA sobre pasajes cortos en un pipeline de documentación técnica.
- Experimentación académica con ModernBERT: partir de este fork como revisión fija del modelo base para reproducir experimentos o comparar variantes de entrenamiento.
- Preprocesado ONNX en entornos sin PyTorch: desplegar la versión ONNX para clasificación de bajo coste en servicios Linux con ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del fork no reporta métricas propias ni evalúa el efecto de los cambios respecto a `answerdotai/ModernBERT-base`.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 0,3-0,4 GB para pesos, más activaciones; en la práctica, unos 1-2 GB de memoria disponible para lotes pequeños.
- VRAM estimada en int8 o cuantización dinámica: por debajo de 0,5 GB, apta para GPU de consumo.
- GPUs recomendadas: cualquier GPU moderna con al menos 4 GB, como RTX 3060, RTX 4060 o RTX 4090; también es viable en CPU para clasificación a pequeña escala.
- Cabe en GPU de consumo: sí, de forma holgada, incluidas NVIDIA GTX 16xx y equipos con memoria unificada tipo Apple Silicon.
- Opciones de despliegue: PyTorch, TorchServe, ONNX Runtime (incluye artefactos ONNX en el repo), Hugging Face Inference Endpoints, Transformers con pipeline de clasificación; no se documenta soporte nativo en vLLM, llama.cpp ni Ollama por ser un encoder-only.
- Latencia y throughput estimados: no disponible en la información proporcionada; el rendimiento real dependerá del hardware y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `may-ml8740/quiet-ModernBERT-base` | 149,7 M | No disponible en la ficha | Apache 2.0 | Hugging Face, safetensors/ONNX | Fork de ModernBERT-base sin cambios documentados |
| `answerdotai/ModernBERT-base` | ~149 M | Hasta 8.192 tokens según documentación pública del modelo base (no confirmado en la información proporcionada) | Apache 2.0 | Hugging Face | Modelo original, con model card y evaluación publicadas |
| `bert-base-uncased` | ~110 M | 512 tokens | Apache 2.0 | Hugging Face | Encoder clásico, sin RoPE, ampliamente soportado |
| `google-bert/bert-base-multilingual-cased` | ~178 M | 512 tokens | Apache 2.0 | Hugging Face | Multilingüe, útil si se requiere cobertura de idiomas |

## Limitaciones y advertencias

- No hay documentación sobre los cambios respecto al modelo base: no se puede saber si el fork modifica pesos, tokenizer o configuración.
- No se proporcionan datos de evaluación ni de sesgos; el comportamiento del fork puede diferir del modelo original.
- Al ser un encoder-only, no es capaz de generar texto libre ni de ejecutar bucles de razonamiento o uso de herramientas.
- La longitud de contexto, idiomas soportados y cuantizaciones específicas no están disponibles en la información proporcionada y deben verificarse antes de usar en producción.
- Riesgo de alucinación y sesgos: no evaluado; los encoders heredan los sesgos del corpus de preentrenamiento del modelo base.
- El repo ocupa 3,0 GB, lo que puede dificultar su descarga y almacenamiento en entornos con límites estrictos.
- Licencia Apache 2.0: permite uso comercial, pero conviene citar la atribución al modelo base y verificar la licencia y condiciones de `answerdotai/ModernBERT-base`.
- La fecha de creación del repositorio (2026-12-25) y la ausencia de descargas y likes sugieren un uso experimental o personal, no un modelo validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/may-ml8740/quiet-ModernBERT-base
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Revisión de referencia citada en la model card: `8949b909ec900327062f0ebf497f51aef5e6f0c8` (no hay URL directa en la información proporcionada)
