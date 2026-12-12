# NbAiLab/nordlyd-asr-qwen17b-dec26preview

## Resumen

Nordlyd Qwen 1.7b (December 2026 preview) es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por la National Library of Norway (Nasjonalbiblioteket). Se trata de un ajuste fino del checkpoint Qwen3-ASR-1.7B con tokenizador personalizado, especializado en noruego (bokmål y nynorsk) e inglés, con soporte experimental para alternancia de lenguas dentro de una misma frase.

El modelo forma parte de la familia Nordlyd y se ha entrenado mediante un pipeline de post-entrenamiento en tres etapas: un SFT principal, una continuación sobre datos "gold" y un ajuste con GRPO multiobjetivo. Además de la transcripción, permite traducir voz noruega a inglés y ofrece un modo experimental de transcripción que preserva los cambios de lengua noruego-inglés sin traducirlos.

Con 2.038 millones de parámetros (aproximadamente 1.7B según la nomenclatura del autor) y licencia Apache 2.0, es relevante por su enfoque específico en lenguas nórdicas y por el uso de RL (GRPO) en un modelo ASR. No obstante, el autor lo publica como preview para investigación interna y desaconseja explícitamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (basada en transformer, con tokenizador personalizado) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (GRPO hasta 65 s de audio) |
| Tipos de cuantizacion | no disponible (el helper carga en bfloat16) |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3-ASR-1.7B con tokenizador personalizado y se entrena en tres etapas: un SFT principal (denominado `cand1`), una continuación sobre datos "gold" (`gold-dec-v3`) y un ajuste final con GRPO multiobjetivo (`dec-v3` Unified GRPO) con ventanas de audio de hasta 65 segundos. La inclusión de GRPO (Group Relative Policy Optimization) en un modelo ASR es la innovación técnica destacable, orientada a optimizar directamente la métrica WER junto con otros objetivos.

El modelo admite dos estilos de salida: uno optimizado para lectura (por defecto) y otro literal o verbatim mediante la etiqueta `<verbatim>`. También incorpora una función experimental de transcripción que preserva la lengua original en cambios noruego-inglés mediante la etiqueta `<notranslate>`. Los detalles sobre número de tokens de entrenamiento y composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en noruego bokmål y nynorsk.
- Traducción de voz noruega a inglés (speech translation).
- Transcripción con estilo optimizado para lectura (por defecto) o literal mediante etiqueta `<verbatim>`.
- Transcripción experimental que preserva cambios de lengua noruego-inglés mediante etiqueta `<notranslate>`.
- Alternancia de lenguas (code-switching) dentro de una frase, en fase experimental.
- Soporte de marcas de tiempo por palabra, requiriendo un alineador forzado noruego externo.
- Inferencia mediante Transformers o vLLM offline a través del helper incluido.
- No se documentan capacidades de tool calling, agentes ni visión.

## Casos de uso

- Transcripción de archivos de audio en noruego para proyectos de investigación lingüística: el modelo admite bokmål y nynorsk y estilos verbatim, útil para corpus académicos.
- Traducción de entrevistas o grabaciones noruegas a inglés: permite generar subtítulos en inglés a partir de audio noruego sin pipeline separado.
- Evaluación comparativa de sistemas ASR para lenguas nórdicas: sirve como referencia en experimentos internos frente a otros modelos.
- Prototipado de aplicaciones de dictado en noruego: con la advertencia de que no debe desplegarse en producción hasta la versión estable.
- Análisis de conversaciones bilingües noruego-inglés: el modo `<notranslate>` permite conservar la lengua original en contextos de code-switching, aunque de forma experimental.
- Generación de transcripciones con marcas de tiempo para alineación de subtítulos: combinando el modelo con un alineador forzado noruego externo.
- Investigación sobre RL aplicado a ASR: el pipeline con GRPO multiobjetivo sirve como caso de estudio reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la métrica WER y una sección de evaluación, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el helper carga el modelo en bfloat16 en `cuda:0`, lo que orientativamente requiere varios GB de VRAM para un modelo de 2.038 millones de parámetros.
- GPU recomendadas: se requiere una GPU NVIDIA con soporte CUDA y bfloat16; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada; la model card no establece un mínimo de memoria GPU ni compatibilidad con CPU o Apple Silicon.
- Opciones de despliegue: Transformers (helper `inference.py`) o vLLM offline mediante el helper suministrado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Nordlyd Qwen 1.7b (dec26preview) | 2.038 M | no disponible | nb, nn, en | Apache 2.0 | Preview |
| Nordlyd Qwen 0.6b (dec26preview) | 0.6B | no disponible | nb, nn, en | Apache 2.0 | Preview |
| Qwen3-ASR-1.7B (base) | ~1.7B | no disponible | no disponible | no disponible | Base |

La comparativa se limita a los modelos de la propia familia Nordlyd y al checkpoint base, ya que no se dispone de datos de rendimiento de alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Modelo preview: el autor indica que no debe usarse en producción bajo ninguna circunstancia.
- Puede repetir texto, omitir palabras y reconocer incorrectamente nombres propios.
- La alternancia de lenguas dentro de una frase es experimental y poco fiable.
- La traducción de voz y el modo `<notranslate>` son funciones experimentales.
- No se han publicado evaluaciones suficientes para uso comercial o servicios públicos.
- No se especifican sesgos conocidos ni limitaciones de contexto más allá de las ventanas de 65 s usadas en GRPO.
- La licencia Apache 2.0 no restringe legalmente el uso comercial, pero la recomendación del autor es esperar a una versión estable.
- Las marcas de tiempo requieren un alineador forzado noruego externo, lo que añade complejidad al pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen1.7b-dec26preview
- Modelo base: https://huggingface.co/NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer
- Modelo hermano 0.6b: https://huggingface.co/NbAiLab/nordlyd-asr-qwen0.6b-dec26preview
- Demo interactiva: https://ai.nb.no/asr-demo
- Guía de entorno de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR#environment-setup
- NB Tale en Språkbanken: https://www.nb.no/sprakbanken/ressurskatalog/oai-nb-no-sbr-31/
- PyTorch: https://pytorch.org/get-started/locally/
