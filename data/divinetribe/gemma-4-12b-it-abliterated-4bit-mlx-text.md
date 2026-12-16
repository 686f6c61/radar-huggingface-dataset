# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

`divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text` es una conversión a MLX en 4 bits de Gemma 4 12B Instruct, con la capa de rechazo (abliteration) eliminada y el componente multimodal suprimido para dejar únicamente la torre de texto. Lo publica el usuario de Hugging Face `divinetribe` (Matt Macosko) y deriva de `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, que a su vez parte de `google/gemma-4-12B-it`. El objetivo es ofrecer un Gemma 4 12B sin censura que cargue directamente con `mlx_lm` en Apple Silicon.

El problema que resuelve es de compatibilidad: Google distribuye `google/gemma-4-12B-it` con `model_type: gemma4_unified` (texto, visión y audio en un mismo checkpoint), mientras que `mlx_lm` 0.31.3 —la versión publicada en PyPI en el momento de la ficha— carece de loader para ese tipo y aborta con `ValueError: Model type gemma4_unified not supported`. Este repo elimina las torres multimodales (`vision_embedder`, `embed_vision`, `embed_audio`, etc.), reetiqueta el modelo como `gemma4` y conserva los pesos abliterados en 4 bits sin recuantizar.

Es relevante para desarrolladores que quieran ejecutar un modelo de 12B en local en un Mac de 24-32 GB de memoria unificada, sin parches ni forks de `mlx_lm`, y con la censura desactivada. El repo ocupa 11,0 GB y acumula 1.593 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, `model_type: gemma4` tras el reetiquetado; originalmente `gemma4_unified` con torres de visión y audio eliminadas) |
| Parametros totales | 12B (según nombre del modelo y model card; no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); no se indica si hay grupo de cuantización ni método exacto |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | MLX / safetensors (librería `mlx`, `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 12B Instruct de Google, un transformer denso de 12.000 millones de parámetros. La versión original se distribuye como checkpoint unificado con torres de visión y audio (`gemma4_unified`), pero esta conversión las elimina por completo: solo se conservan los tensores `language_model.*` y se cambia el `model_type` a `gemma4` para que `mlx_lm` lo reconozca con su loader estándar.

El proceso de abliteration (eliminación de la dirección de rechazo en los pesos) se realizó en el modelo base `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`; esta versión no lo repite, solo cuantiza a 4 bits y recorta las torres multimodales. La model card indica que los pesos abliterados en 4 bits se preservan byte a byte, sin recuantización adicional. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Como innovación técnica destacable, el repo aplica un workaround de compatibilidad: el PR #1349 de `mlx-lm` (fusionado el 2026-06-05) añade el remapeo de `gemma4_unified` a `gemma4` y elimina las torres en `sanitize()`, pero en el momento de la ficha no se había publicado en PyPI, por lo que este repo adelanta ese comportamiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y matemáticas (capacidades heredadas de Gemma 4 12B Instruct; no se detallan benchmarks).
- Generación de código (heredada del modelo base; no verificada en esta conversión).
- Modo sin censura (abliterated): el modelo no aplica la capa de rechazo estándar de Gemma.
- Sin capacidades de visión ni audio: las torres multimodales están eliminadas explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo se integra en el proyecto Claude Code Local, que ejecuta agentes sobre MLX, pero no se documentan capacidades de agente específicas del modelo.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Asistente local en MacBook: cargar el modelo con `mlx_lm` en un Mac de 24-32 GB de memoria unificada y usarlo como chatbot de texto sin depender de la nube, aprovechando que los pesos en 4 bits ocupan aproximadamente 7 GB.
- Agente de código en local: integrarlo en Claude Code Local (el proyecto del mismo autor) como uno de los "fighters" que ejecutan tareas de agente sobre Apple Silicon a través de un servidor MLX compatible con la API de Anthropic.
- Generación de texto sin restricciones de contenido: escenarios de investigación, redacción creativa o evaluación de modelos donde la capa de rechazo de Gemma supone un obstáculo, gracias a la abliteration.
- Servidor MLX local: apuntar un servidor MLX al repo mediante `MLX_MODEL=divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text` para servir peticiones de texto en red local.
- Prototipado de pipelines de texto en Apple Silicon: usar el modelo como base para experimentos de generación con `mlx_lm.generate` sin necesidad de parchear la librería.
- Evaluación comparativa de modelos abliterados: el repo forma parte de una colección de 11 modelos sin censura convertidos a MLX (desde Gemma 4 12B hasta Llama 3.3 70B), útil para comparar comportamiento entre tamaños en el mismo hardware.
- Inferencia on-device en entornos sin GPU NVIDIA: alternativa a despliegues con vLLM o TGI cuando solo se dispone de un Mac con chip de la serie M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 7 GB de pesos en 4 bits según la model card; el repo completo ocupa 11,0 GB (incluye otros ficheros).
- Hardware recomendado: Mac con Apple Silicon y al menos 24 GB de memoria unificada (la model card indica "11 GB, 24 GB Mac" y "runs comfortably on a 32 GB Apple-Silicon Mac").
- GPU NVIDIA: no aplica; el formato MLX está pensado para Apple Silicon. No hay conversión GGUF ni safetensors estándar en este repo.
- Opciones de despliegue: `mlx_lm` (carga directa con `load()` y `generate()`), servidor MLX (`MLX_MODEL=...`), e integración con Claude Code Local mediante su servidor MLX nativo de API Anthropic.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text` | 12B | No disponible | MLX 4-bit | Gemma | Texto solo, abliterado, carga en `mlx_lm` 0.31.3 |
| `divinetribe/gemma-4-12B-it-abliterated-4bit-mlx` | 12B | No disponible | MLX 4-bit | Gemma | Misma abliteration, conserva torres multimodales; falla en `mlx_lm` 0.31.3 |
| `mlx-community` Gemma 4 12B (4-bit/8-bit/bf16) | 12B | No disponible | MLX | Gemma | Builds estándar; fallan con `gemma4_unified not supported` en `mlx_lm` 0.31.3 |
| `divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` | 31B | No disponible | MLX 4-bit | Gemma | Hermano mayor de la misma colección; el 31B ya usa `model_type: gemma4` |

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara únicamente `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Sin multimodalidad: las torres de visión y audio están eliminadas; el modelo no procesa imágenes ni audio.
- Abliteration: la eliminación de la capa de rechazo implica que el modelo puede generar contenido que Gemma rechazaría por defecto; requiere revisión y filtros propios en producción.
- Riesgo de alucinación: inherente a un modelo de 12B en 4 bits; no hay benchmarks publicados que cuantifiquen su precisión.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google, que incluyen condiciones de uso aceptable y obligaciones de atribución; conviene revisarla antes de desplegar.
- Compatibilidad frágil: el repo depende de un workaround (reetiquetado de `model_type` y eliminación de torres); cuando `mlx-lm` publique el PR #1349 en PyPI, la ventaja de compatibilidad desaparece y solo queda la abliteration.
- Cuantización 4-bit: no se documenta el método exacto (grupo, calibración), por lo que la pérdida de calidad frente al bf16 no está cuantificada.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones largas sin verificarla en el config del modelo.
- Repo de 11,0 GB: el espacio en disco necesario es mayor que el de los pesos en 4 bits (~7 GB) por los ficheros adicionales.
- Sin resultados de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni tareas de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Modelo base abliterado: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Hermano multimodal 4-bit MLX: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Hermano 31B: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- PR de mlx-lm que añade el loader de `gemma4_unified`: https://github.com/ml-explore/mlx-lm/pull/1349
