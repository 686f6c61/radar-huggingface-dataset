# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

Gemma 4 12B IT Abliterated 4-bit MLX (text-only) es una conversión comunitaria de `google/gemma-4-12B-it`, el modelo de 12.000 millones de parámetros de Google, realizada por el usuario divinetribe. La variante aplica una cuantización de 4 bits en formato MLX junto con una "abliteration" (suavizado de las direcciones de rechazo en los pesos) y elimina las torres multimodales de visión y audio para dejar únicamente el decodificador de texto.

Su principal relevancia técnica es práctica: `google/gemma-4-12B-it` se distribuye con `model_type: gemma4_unified`, y las versiones de `mlx-lm` publicadas en PyPI (0.31.3, la última disponible) no incluyen un cargador para ese tipo, por lo que fallan con `Model type gemma4_unified not supported`. Este repositorio reetiqueta el modelo como `gemma4` y elimina los tensores de visión y audio, de modo que carga directamente con `pip install mlx-lm` sin parches.

El resultado está pensado para ejecución local en Apple Silicon: el autor indica un peso aproximado de 7 GB en 4 bits y un uso cómodo en Macs de 24-32 GB de memoria unificada. No se trata de un modelo oficial de Google, sino de una derivación de terceros con licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, `model_type: gemma4` tras reetiquetado; el original era `gemma4_unified`) |
| Parametros totales | 12B (según nombre del modelo; recuento sin verificar según la plataforma) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX); tamaños de grupo y método exactos no disponibles |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | Gemma (términos de la licencia de Google) |
| Formato de pesos | MLX (`safetensors` con cuantización MLX); no se distribuye GGUF |
| Tamano del repositorio | 11,0 GB |
| Biblioteca | `mlx-lm` |
| Modelo base | `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, `google/gemma-4-12B-it` |
| Descargas | 1.615 |
| Creado / actualizado | 2026-06-05 / 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 en su variante de 12.000 millones de parámetros, un transformer decoder-only de Google. El checkpoint original de Google es multimodal (`gemma4_unified`), con torres de texto, visión y audio integradas; este repositorio elimina los tensores `vision_embedder`, `embed_vision`, `embed_audio` y similares, conservando solo los `language_model.*`, y cambia el `model_type` a `gemma4` para que el cargador estándar de `mlx-lm` lo acepte. Según el autor, los pesos abliterados en 4 bits se conservan byte a byte, sin recuantizar.

El proceso de alineación original de Gemma 4 (RLHF/DPO, datos de entrenamiento, número de tokens) no se detalla en la información disponible. Lo que sí se documenta es la modificación de "abliteration" sobre la versión instruct, aplicada en el modelo intermedio `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, que busca reducir los comportamientos de rechazo mediante modificación de pesos. No hay información sobre la metodología concreta de la abliteración ni sobre el impacto medido en capacidades.

Un detalle relevante de ingeniería: el autor señala que un pull request de `mlx-lm` (#1349, fusionado el 2026-06-05) remapea `gemma4_unified` al cargador `gemma4` y elimina las torres en `sanitize()`. Cuando esa corrección llegue a PyPI, las builds estándar de `mlx-community` cargarán sin problemas y la ventaja de este repositorio se reducirá a la abliteración.

## Capacidades

- Generación de texto conversacional en inglés, en formato instruct.
- Razonamiento y matemáticas: capacidades genéricas heredadas de Gemma 4 12B, sin cuantificación específica documentada.
- Generación de código: capacidad esperable del modelo base, aunque no se documenta en la model card.
- Sin capacidades de visión ni audio: las torres multimodales están eliminadas.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el autor lo menciona indirectamente al referirse a un leaderboard de agentes locales, pero no se documentan capacidades concretas.
- Multilingüe: limitado al inglés según la etiqueta `language: en`.
- Comportamiento "uncensored": la abliteración reduce los rechazos, aunque no hay evaluación cuantitativa publicada.
- Ejecución en Apple Silicon mediante `mlx-lm` (API de Python o servidor MLX).

## Casos de uso

- Ejecución local en Mac: cargar el modelo con `mlx-lm` sin parches para prototipos de generación de texto en un portátil Apple Silicon de 24-32 GB, aprovechando el formato MLX nativo.
- Servidor local compatible con la API de Anthropic: el autor lo integra en el proyecto Claude Code Local, que expone un servidor MLX que habla el protocolo de Anthropic para ejecutar agentes de código en local.
- Investigación sobre abliteration: comparar el comportamiento del modelo con y sin el proceso de abliteración en tareas de política de contenido, mediante prompts controlados.
- Asistentes conversacionales sin restricciones de contenido para evaluación de seguridad: útil en laboratorios que analizan cómo responden modelos sin alineación de rechazo ante prompts sensibles.
- Desarrollo offline sin conexión: el modelo corre completamente en el dispositivo, adecuado para entornos con requisitos de privacidad donde el texto no puede salir de la máquina.
- Benchmarking de inferencia en MLX: punto de partida para medir latencia y throughput en Apple Silicon de Gemma 4 12B en 4 bits, en comparación con otras builds.
- Generación de texto en scripts y pipelines locales: integración mediante la API de Python de `mlx-lm` para tareas de resumen, extracción o redacción en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor no aporta métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas. Tampoco hay datos sobre la degradación de calidad tras la cuantización o la abliteración. El único dato de rendimiento indirecto es la referencia a un leaderboard externo de agentes locales ("Agent-12"), sin cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM/memoria unificada: el autor indica aproximadamente 7 GB de pesos en 4 bits, con nota de "11 GB, 24 GB Mac" y uso cómodo en Mac de 32 GB.
- GPUs recomendadas: Apple Silicon con memoria unificada de 24-32 GB; el formato MLX no está pensado para NVIDIA CUDA.
- Viabilidad en hardware de consumo: sí, en Mac con al menos 24 GB (el autor lo describe como funcional en 24 GB y cómodo en 32 GB).
- Opciones de despliegue: `mlx-lm` (API de Python o servidor MLX con `MLX_MODEL=...`), y el servidor MLX de Claude Code Local. No hay soporte de vLLM, TGI, llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text | 12B | MLX 4-bit, solo texto | no disponible | Gemma | Hugging Face, 1.615 descargas |
| google/gemma-4-12B-it | 12B | safetensors multimodal (`gemma4_unified`) | no disponible | Gemma | Oficial de Google |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | 12B | safetensors (sin cuantizar) | no disponible | Gemma | Hugging Face |
| builds `mlx-community` de Gemma 4 12B | 12B | MLX 4-bit/8-bit/bf16 | no disponible | Gemma | Hugging Face; fallan en mlx-lm 0.31.3 por `gemma4_unified` |

La diferencia clave frente a las builds `mlx-community` es la compatibilidad inmediata con `mlx-lm` en PyPI y la abliteración; el coste es la pérdida de las capacidades de visión y audio.

## Limitaciones y advertencias

- Riesgo de alucinación: sin benchmarks ni evaluación publicada, no hay datos sobre fiabilidad factual tras la abliteración y la cuantización a 4 bits.
- Sesgos: la abliteración reduce las capas de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado en contextos sin filtros adicionales.
- Idioma: solo inglés etiquetado; el rendimiento en castellano u otros idiomas no está documentado.
- Multimodalidad eliminada: no procesa imágenes ni audio; si se necesita eso, hay que usar el checkpoint oficial de Google.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google, que imponen obligaciones adicionales (por ejemplo, respecto a políticas de uso prohibido). Conviene revisar los términos antes de desplegar en producción.
- Origen comunitario: no es un modelo oficial de Google; la cuantización, la abliteración y el reetiquetado no están validados por el fabricante.
- Obsolescencia del parche: el PR #1349 de `mlx-lm` está fusionado en `main` pero no publicado en PyPI a la fecha del repositorio (2026-08-12); cuando llegue a PyPI, este arreglo dejará de ser necesario.
- Sin datos de benchmarks: no hay evidencia cuantitativa de la calidad del modelo en tareas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Modelo base intermedio: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo base oficial: https://huggingface.co/google/gemma-4-12B-it
- Build hermana de 31B: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Pull request de mlx-lm #1349: https://github.com/ml-explore/mlx-lm/pull/1349
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
