# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

Gemma 4 12B IT Abliterated 4-bit MLX (text-only) es una conversión de `google/gemma-4-12B-it` realizada por el usuario `divinetribe`, que parte a su vez de una versión "abliterated" (sin censura en las capas de rechazo) publicada por `OpenYourMind`. El modelo conserva los pesos cuantizados a 4 bits del checkpoint original y elimina las torres multimodales (visión y audio) para dejar únicamente el modelo de lenguaje, con el objetivo de que cargue directamente en la versión estable de `mlx-lm` para Apple Silicon.

El problema que resuelve es concreto: Google publica `gemma-4-12B-it` con `model_type: gemma4_unified`, mientras que `mlx-lm` 0.31.3 (la última en PyPI) solo tiene loader para `gemma4`. Cualquier build MLX estándar del modelo de 12B falla con `ValueError: Model type gemma4_unified not supported`. Esta conversión reetiqueta el modelo como `gemma4` y elimina los tensores de visión y audio, de modo que carga sin parches en `mlx_lm`.

El resultado es un modelo de aproximadamente 11,9 mil millones de parámetros, cuantizado a 4 bits (unos 7 GB de pesos), pensado para ejecutarse en Macs con Apple Silicon de 24-32 GB de memoria unificada. Está orientado a generación de texto en inglés y a su uso como modelo local sin censura en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, `model_type: gemma4` tras reetiquetado; multimodal original recortado a text-only) |
| Parametros totales | 11.907.350.320 (~11,9 B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor indica que no se recuantiza, se preservan los pesos 4-bit del checkpoint base |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (MLX), librería `mlx`; repo de 11,0 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un transformer de la familia Gemma 4 en su variante "unified", que integra torres de texto, visión y audio en un único checkpoint con `model_type: gemma4_unified`. La conversión de `divinetribe` elimina los tensores `vision_embedder`, `embed_vision`, `embed_audio` y similares, dejando solo los pesos bajo `language_model.*`, y reetiqueta el tipo de modelo a `gemma4` para que el loader de `mlx-lm` lo reconozca. Los pesos abliterated en 4 bits se conservan byte a byte; no hay recuantización ni reentrenamiento en esta conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original, más allá de lo que pueda figurar en la model card de Google. La "abliteration" es una técnica de edición de pesos que proyecta fuera las direcciones de activación asociadas a rechazos, aplicada por `OpenYourMind` sobre el checkpoint instruct original; esta conversión solo hereda ese resultado y lo adapta al formato MLX text-only.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a instrucciones (modelo "IT", instruction-tuned).
- Generación de código y matemáticas (capacidad heredada del modelo base Gemma 4; no verificada con benchmarks en esta ficha).
- Modo "uncensored": la abliteration reduce los rechazos automáticos del modelo original.
- Capacidades multimodales (visión y audio) eliminadas en esta conversión: el modelo es estrictamente text-only.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes multi-paso: no confirmado explícitamente, aunque el autor lo promociona como "fighter" en su proyecto Claude Code Local, orientado a agentes.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Inferencia local en Mac: cargar el modelo con `mlx_lm.load()` y generar texto en un MacBook con 24-32 GB de memoria unificada, aprovechando que los pesos 4-bit ocupan unos 7 GB y caben en memoria sin swap.
- Servidor local compatible con la API de Anthropic: el autor lo integra en su proyecto Claude Code Local, que expone un servidor MLX nativo con API de Anthropic para ejecutar Claude Code 100% en local.
- Agentes de código en local: usar el modelo como backend de un agente de programación en Apple Silicon, donde la ventana de contexto y el tool calling dependerán del soporte efectivo del modelo base (no verificado aquí).
- Prototipado de aplicaciones sin conexión: desarrollo de chatbots o asistentes que deben funcionar sin enviar datos a la nube, con la ventaja de que el modelo carga en `pip install mlx-lm` sin parches.
- Experimentación con modelos sin censura: investigación sobre comportamiento de modelos abliterated y evaluación de rechazos, en un entorno controlado y local.
- Evaluación comparativa de modelos locales: el autor mantiene un leaderboard de agentes locales (Agent-12) donde este modelo compite con otros; útil para quien quiera reproducir esas pruebas en su propio hardware.
- Sustitución de builds MLX rotos: si un pipeline ya usaba `mlx-community` para el 12B y fallaba con `gemma4_unified not supported`, este repo es un reemplazo directo que carga en la versión estable de PyPI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: ~7 GB de pesos en 4 bits; el autor recomienda un Mac con 32 GB de memoria unificada y confirma que funciona en 24 GB.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no está pensado para CUDA.
- ¿Cabe en GPU consumer? Sí, en Macs con memoria unificada de 24 GB o más; no aplica a GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: `mlx-lm` (librería Python), servidor MLX del autor (Claude Code Local), cualquier servidor compatible con MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión previa a otro formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text | ~11,9 B | no disponible | MLX 4-bit | gemma | Text-only, carga en mlx-lm 0.31.3 |
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx | ~11,9 B | no disponible | MLX 4-bit | gemma | Misma abliteration, con torres multimodales; requiere parche o versión futura de mlx-lm |
| mlx-community/gemma-4-12B-it (4-bit/8-bit/bf16) | ~11,9 B | no disponible | MLX | gemma | Builds estándar que fallan con `gemma4_unified not supported` en mlx-lm 0.31.3 |
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | ~31 B | no disponible | MLX 4-bit | gemma | Versión mayor del mismo autor; requiere más memoria |

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado las capas de rechazo, por lo que puede generar contenido que el modelo original rechazaría. No es apto para despliegues públicos sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta conversión.
- Idioma: solo inglés según la model card; el rendimiento en castellano no está verificado.
- Contexto: no se especifica la longitud de contexto soportada; conviene consultar la model card de `google/gemma-4-12B-it`.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que incluyen restricciones de uso aceptable y obligaciones de atribución; revisar antes de producción.
- Formato MLX: no es portable a CUDA ni a ecosistemas GGUF/Ollama sin conversión; el despliegue queda limitado a Apple Silicon.
- Text-only: se han eliminado visión y audio; no sirve para tareas multimodales.
- Dependencia de la versión de `mlx-lm`: la ventaja de este repo desaparecerá cuando se publique en PyPI el PR #1349 de mlx-lm, que remapea `gemma4_unified` al loader `gemma4`; a partir de entonces solo quedará la abliteration como diferenciador.
- El autor indica que los pesos no se recuantizan, pero no se aportan hashes ni verificación independiente de la integridad byte a byte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Modelo base abliterated: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Conversión MLX con torres multimodales: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Versión 31B del mismo autor: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Colección "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- PR de mlx-lm que corrige el loader: https://github.com/ml-explore/mlx-lm/pull/1349
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
