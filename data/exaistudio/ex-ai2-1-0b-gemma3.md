# EXAiStudio/EX-Ai2-1.0B-Gemma3

## Resumen

EX-Ai2-1.0B-Gemma3 es un ajuste fino mediante LoRA del modelo google/gemma-3-1b-it, desarrollado por EXAiStudio. Se trata de un modelo de lenguaje causal (transformer decoder-only con GQA y RoPE) de aproximadamente 1.000 millones de parámetros, pensado para tareas de generación de texto y seguimiento de instrucciones, con un foco explícito en la reducción de alucinaciones y en el rendimiento en persa (farsi) manteniendo capacidades multilingües.

El modelo se entrenó sobre un conjunto de datos propietario de 2.300 muestras de alta calidad ("golden") no publicado, con un entrenamiento de aproximadamente una hora sobre una NVIDIA Tesla T4 de 16 GB. Su relevancia radica en que ofrece una alternativa ligera y desplegable localmente (formato GGUF Q4_K_M) para asistentes conversacionales y tareas estructuradas en persa e inglés, aunque con garantías limitadas y sin benchmarks publicados.

La ficha se basa únicamente en la información disponible en Hugging Face; los datos no documentados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con GQA y RoPE |
| Parametros totales | ~1.0B (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M únicamente |
| Idiomas soportados | Persa (fa), inglés (en), chino (zh), ruso (ru), francés (fr), español (es), árabe (ar) |
| Licencia | Gemma Terms of Use (licencia "other") |
| Formato de pesos | GGUF (Q4_K_M); el repositorio declara librería transformers, pero el formato distribuido es GGUF |
| Modelo base | google/gemma-3-1b-it |
| Metodo de ajuste | LoRA |
| Tamano del repositorio | 0.8 GB |
| Version | V1.0 |
| Fecha de publicacion | 1 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 1B Instruct: un transformer decoder-only con atención de consultas agrupadas (GQA) y codificación posicional rotatoria (RoPE), con una ventana de contexto de 32.000 tokens. Sobre esta base se aplicó un ajuste fino con adaptadores LoRA, sin que se hayan divulgado el rango, el alpha, la tasa de aprendizaje ni el número de épocas.

El entrenamiento utilizó un dataset propietario de 2.300 muestras de alta calidad desarrollado por EXAiStudio, no liberado. Los objetivos declarados del ajuste son mejorar el seguimiento de instrucciones, la continuación y finalización de instrucciones, la reducción de alucinaciones y el rendimiento en persa, preservando habilidades multilingües. El cómputo empleado fue una NVIDIA Tesla T4 de 16 GB durante aproximadamente una hora. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno en persa, inglés y otros idiomas declarados.
- Seguimiento de instrucciones estructuradas (preguntas y respuestas, resúmenes, reescritura).
- Continuación y finalización de instrucciones.
- Reducción de alucinaciones como objetivo de entrenamiento (no garantizada).
- Capacidades multilingües limitadas a los idiomas declarados, con calidad variable.
- No se documenta soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta capacidad de código ni de matemáticas avanzadas; la model card excluye explícitamente las matemáticas avanzadas sin verificación adicional.

## Casos de uso

- Asistente conversacional en persa: el modelo puede gestionar diálogos multi-turno en farsi gracias a su ventana de 32.000 tokens y al ajuste específico en ese idioma, aunque la calidad debe validarse por caso de uso.
- Generación y reescritura de contenido en persa: adecuado para redacción, resumen y reformulación de textos en farsi, con verificación humana de los resultados.
- Tareas de seguimiento de instrucciones estructuradas: preguntas y respuestas, resúmenes y reescritura en entornos donde la instrucción es explícita y acotada.
- Continuación y completado de instrucciones: útil en flujos donde se requiere completar plantillas o instrucciones parciales de forma coherente.
- Despliegue local y offline: al distribuirse en GGUF Q4_K_M, puede ejecutarse con Ollama, llama.cpp o LM Studio en equipos sin GPU dedicada o con GPU de consumo.
- Escenarios sensibles a alucinaciones con verificación independiente: el ajuste busca reducir alucinaciones, por lo que puede emplearse en tareas informativas siempre que las respuestas se contrasten con fuentes verificadas.
- Prototipado multilingüe ligero: para experimentos con varios de los idiomas declarados (en, zh, ru, fr, es, ar) en entornos con recursos limitados, asumiendo calidad desigual entre idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0.8 GB y el único formato distribuido es GGUF Q4_K_M, lo que sugiere un peso en disco inferior a 1 GB y una huella de memoria en inferencia del orden de 1-2 GB, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: no documentadas por el autor. El entrenamiento se realizó en una NVIDIA Tesla T4 de 16 GB, lo que indica que el ajuste cabe en GPU de gama media.
- GPU de consumo: por el tamaño del modelo y la cuantización Q4_K_M, es plausible su ejecución en GPU de consumo con 4-8 GB de VRAM, pero no hay confirmación oficial.
- Opciones de despliegue: Ollama (`ollama run hf.co/EXAiStudio/EX-AI-1.0B-Gemma3:Q4_K_M`), llama.cpp (`llama serve -hf EXAiStudio/EX-AI-1.0B-Gemma3:Q4_K_M`) y LM Studio, según la model card. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EX-Ai2-1.0B-Gemma3 | ~1.0B | 32.000 | Gemma Terms of Use | GGUF Q4_K_M | Ajuste LoRA sobre Gemma 3 1B, foco en persa y reducción de alucinaciones |
| google/gemma-3-1b-it | ~1.0B | 32.000 | Gemma Terms of Use | safetensors, GGUF | Modelo base oficial; multilingüe general, sin foco específico en persa |
| Otros modelos de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de benchmarks que permitan comparar el rendimiento de EX-Ai2-1.0B-Gemma3 frente a su modelo base ni frente a alternativas de tamaño similar.

## Limitaciones y advertencias

- La reducción de alucinaciones es un objetivo de entrenamiento, no una garantía; el modelo no está libre de alucinaciones y sus respuestas no son necesariamente correctas.
- La calidad varía entre idiomas; no se garantiza la misma calidad en todos los idiomas declarados.
- El dataset de entrenamiento (2.300 muestras) es propietario y no se ha liberado, lo que impide auditar su composición y posibles sesgos.
- No se han divulgado los hiperparámetros de entrenamiento (rango LoRA, alpha, tasa de aprendizaje, épocas).
- La model card excluye explícitamente el uso para matemáticas avanzadas sin verificación, asesoramiento sensible (médico, legal, financiero, psicológico), toma de decisiones automatizada de alto riesgo y sistemas críticos de seguridad.
- La licencia Gemma Terms of Use impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo en producción.
- El único formato distribuido es GGUF Q4_K_M; no se ofrecen pesos en safetensors ni otras cuantizaciones.
- No se documenta soporte de tool calling, agentes ni visión, lo que limita su uso en pipelines de automatización complejos.
- El recuento de parámetros no está verificado por la plataforma y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-Ai2-1.0B-Gemma3
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
