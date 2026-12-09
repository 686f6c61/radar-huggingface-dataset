# NbAiLab/nordlyd-asr-qwen06B-dec26preview

## Resumen

Nordlyd Qwen 0.6B (dec26preview) es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por la Biblioteca Nacional de Noruega (Nasjonalbiblioteket / NbAiLab). Se trata de un ajuste fino del checkpoint Qwen3-ASR-0.6B con tokenizador personalizado, orientado específicamente a las dos variantes escritas del noruego (Bokmål y Nynorsk) y al inglés. El modelo forma parte de la familia Nordlyd, que incluye también una variante de 1.7B.

La relevancia de este lanzamiento radica en su pipeline de post-entrenamiento en tres etapas (SFT principal, continuación con datos "gold" y GRPO multiobjetivo), una combinación poco habitual en modelos ASR de código abierto. Además, incorpora funcionalidades experimentales como la transcripción que preserva cambios de idioma noruego-inglés dentro de una misma frase y un modo verbatim opcional, lo que lo sitúa más allá de un ASR convencional.

Se publica como *preview* de diciembre de 2026 con licencia Apache 2.0, pero el propio autor desaconseja explícitamente su uso en producción o en servicios comerciales hasta que exista una versión estable. El número real de parámetros en safetensors es de 782.426.112 (aproximadamente 0,78B, no 0,6B como sugiere el nombre).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento de voz), base NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer |
| Parámetros totales | 782.426.112 (según safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entradas de audio de hasta 65 s durante el entrenamiento GRPO) |
| Tipos de cuantización | No disponible en la información proporcionada (inferencia de referencia en bfloat16) |
| Idiomas soportados | Noruego Bokmål (nb), Noruego Nynorsk (nn), Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-ASR-0.6B con un tokenizador personalizado (NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer). La arquitectura subyacente es la de Qwen3-ASR, un modelo de secuencia a secuencia para reconocimiento de voz que acepta audio y emite texto, con prompts de control para seleccionar idioma (nob, nno, eng) y estilo de transcripción (lectura optimizada por defecto o verbatim mediante la etiqueta `<verbatim>`).

El post-entrenamiento sigue tres etapas: (1) SFT principal sobre el checkpoint `cand1`; (2) continuación "Gold" (`gold-dec-v3`); y (3) GRPO multiobjetivo unificado (`dec-v3`) con ventanas de audio de hasta 65 segundos. El uso de GRPO (Group Relative Policy Optimization) para ASR es una innovación destacable, ya que habitualmente se emplea en modelos de razonamiento; aquí se aplica para optimizar métricas de error de palabra (WER) y objetivos de estilo/idioma. No se detalla en la información disponible el volumen de tokens de audio ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Reconocimiento de voz en noruego Bokmål y Nynorsk, con salida en la variante seleccionada.
- Traducción de voz del noruego al inglés (speech translation).
- Transcripción experimental que preserva cambios de idioma noruego-inglés dentro de una frase mediante la etiqueta `<notranslate>`.
- Dos estilos de transcripción: optimizado para lectura (por defecto) y verbatim mediante la etiqueta `<verbatim>`.
- Selección explícita de idioma de salida mediante prompts (nob, nno, eng).
- Soporte de marcas de tiempo a nivel de palabra, aunque requiere un alineador forzado noruego separado.
- Inferencia mediante Transformers o vLLM offline a través del helper `inference.py` incluido en el repositorio.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de archivos audiovisuales del patrimonio cultural noruego: la Biblioteca Nacional puede procesar grabaciones históricas en Bokmål o Nynorsk con el modo lectura optimizada, aprovechando que el modelo está entrenado específicamente para ambas variantes escritas.
- Subtitulado automático de contenido en noruego: el modelo puede generar transcripciones con marcas de tiempo (usando un alineador externo) para plataformas de vídeo, aunque su carácter de preview lo limita a entornos de investigación.
- Traducción de entrevistas orales al inglés: gracias a la capacidad de speech translation, se pueden transcribir y traducir entrevistas en noruego directamente a inglés para difusión internacional.
- Investigación lingüística sobre code-switching noruego-inglés: la funcionalidad experimental `<notranslate>` permite estudiar cómo se preservan los cambios de idioma en habla real, útil para corpus lingüísticos.
- Evaluación comparativa de ASR para lenguas nórdicas: investigadores pueden usar el modelo como referencia en benchmarks de WER frente a otros sistemas, dado su pipeline GRPO documentado.
- Prototipado interno de asistentes de voz para noruego: equipos de I+D pueden integrar el modelo en demos controladas (como el demo oficial en ai.nb.no) para validar flujos antes de una versión estable.
- Generación de transcripciones verbatim para análisis de discurso: el modo `<verbatim>` permite capturar repeticiones y disfluencias, útil en estudios de habla espontánea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la métrica WER y una sección de evaluación, pero no se incluyen cifras numéricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 782M parámetros en bfloat16 los pesos ocupan aproximadamente 1,6 GB, por lo que se espera que quepa en GPUs consumer con al menos 4-6 GB, aunque el autor no confirma un mínimo.
- GPU recomendadas: el helper carga el modelo en bfloat16 sobre `cuda:0`; se requiere una GPU NVIDIA con soporte de bfloat16 (Ampere o superior, como A100, H100, RTX 3090/4090).
- Cabe en GPU consumer: probablemente sí en RTX 3090/4090 y GPUs con soporte bf16, pero no está confirmado oficialmente.
- Opciones de despliegue: Transformers (helper `inference.py`) o vLLM offline; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el autor no establece compatibilidad con CPU ni Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nordlyd Qwen 0.6B (dec26preview) | 782M | No disponible (audio hasta 65 s en GRPO) | nb, nn, en | Apache 2.0 | Preview privado (colaboradores) |
| Nordlyd Qwen 1.7B (dec26preview) | 1.7B | No disponible | nb, nn, en | Apache 2.0 | Preview (NbAiLab) |
| Qwen3-ASR-0.6B (base) | ~0.6B | No disponible | Multilingüe (según Qwen) | No disponible en esta ficha | Público |

No se dispone de datos de rendimiento comparativo (WER) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo preview: el autor indica explícitamente que no debe usarse en producción ni en servicios públicos o comerciales; puede repetir texto, omitir palabras y confundir nombres propios.
- El cambio de idioma natural dentro de una frase es experimental y puede fallar.
- No se han publicado evaluaciones suficientes para uso en producción.
- Riesgo de alucinación y errores en nombres propios y términos poco frecuentes.
- Sesgos no documentados en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, la recomendación del autor es esperar a una versión estable.
- El repositorio es un preview privado para colaboradores autorizados, lo que limita el acceso.
- Las marcas de tiempo requieren un alineador forzado noruego externo.
- No se documenta compatibilidad con CPU ni Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen06B-dec26preview
- Modelo base (tokenizador personalizado): https://huggingface.co/NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer
- Variante 1.7B: https://huggingface.co/NbAiLab/nordlyd-asr-qwen17B-dec26preview
- Demo interactivo: https://ai.nb.no/asr-demo
- Guía de entorno Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR#environment-setup
- PyTorch: https://pytorch.org/get-started/locally/
