# NbAiLab/nordlyd-asr-qwen0.6b-dec26preview

## Resumen

Nordlyd Qwen 0.6b (December 2026 preview) es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por la National Library of Norway (NB AiLab). Parte del checkpoint Qwen3-ASR-0.6B con un tokenizador personalizado y se ha sometido a un pipeline de post-entrenamiento en tres fases (SFT principal, continuación Gold y GRPO multiobjetivo) para especializarlo en noruego bokmål, noruego nynorsk e inglés. El modelo tiene 782 millones de parámetros reales según los pesos en safetensors.

La propuesta diferencial es cubrir las dos normas escritas del noruego (Bokmål y Nynorsk) con un único modelo, además de ofrecer traducción de voz noruega a inglés y una función experimental de transcripción que preserva los cambios de idioma noruego-inglés dentro de una misma frase. Incluye dos estilos de salida: uno optimizado para lectura (por defecto) y otro verbatim.

Se trata de una versión preview publicada en diciembre de 2026, pensada para investigación interna, experimentación y evaluación. El propio autor desaconseja explícitamente su uso en producción o en servicios comerciales de cara al público, y recomienda esperar a una versión estable. La licencia es Apache 2.0, por lo que legalmente no hay restricción, pero la advertencia es de tipo técnico: el modelo puede repetir texto, omitir palabras y confundir nombres propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento de voz), con tokenizador personalizado |
| Parametros totales | 782.426.112 (según safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el pipeline GRPO entrena con segmentos de hasta 65 s) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16 para inferencia) |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-ASR-0.6B con un tokenizador adaptado al noruego (NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer). Sobre esa base se aplica un post-entrenamiento en tres etapas: primero un SFT principal (denominado `cand1`), después una continuación sobre datos Gold (`gold-dec-v3`) y finalmente un GRPO multiobjetivo unificado (`dec-v3`) con segmentos de audio de hasta 65 segundos. El uso de GRPO (Group Relative Policy Optimization) sugiere un ajuste por refuerzo con múltiples objetivos de recompensa, orientado a mejorar la fidelidad de la transcripción más allá del simple ajuste supervisado.

El modelo incorpora prompts de control para seleccionar idioma y estilo de salida: estilo optimizado para lectura (por defecto), estilo verbatim mediante la etiqueta `verbatim`, y una función experimental de preservación de idioma con la etiqueta `notranslate` para transcribir cambios noruego-inglés sin traducir. La inferencia se realiza en bfloat16 sobre GPU CUDA, con soporte para transformers y para vLLM en modo offline a través de un helper proporcionado en el repositorio (`inference.py`). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de las referencias a NB Tale como audio de ejemplo.

## Capacidades

- Reconocimiento de voz en noruego bokmål y nynorsk, con salida en la norma escrita correspondiente.
- Traducción de voz: transcribe audio en noruego y genera la salida en inglés.
- Transcripción verbatim opcional (etiqueta `verbatim`), útil para fidelidad literal del habla.
- Transcripción experimental que preserva los cambios de idioma noruego-inglés dentro de una frase (etiqueta `notranslate`).
- Manejo de audio de entrada con conversión automática a mono a 16 kHz mediante el helper incluido.
- Soporte de marcas de tiempo a nivel de palabra, aunque requiere un alineador forzado noruego externo (no incluido en el modelo).
- Despliegue mediante transformers o vLLM offline.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de archivos audiovisuales de la National Library of Norway: el modelo está entrenado específicamente para las dos normas del noruego y encaja en flujos de digitalización y catalogación de fondos sonoros.
- Subtitulado de contenido en noruego bokmål o nynorsk: la salida optimizada para lectura (por defecto) está pensada para generar subtítulos legibles, y la opción verbatim permite ajustar la fidelidad cuando se necesita transcripción literal.
- Traducción de entrevistas o discursos noruegos a inglés: la capacidad de speech translation permite generar versiones en inglés de audio noruego sin pipeline separado de ASR más traducción.
- Investigación lingüística sobre code-switching noruego-inglés: la función experimental `notranslate` permite estudiar cómo se alternan idiomas dentro de una misma frase conservando el idioma original de cada segmento.
- Evaluación comparativa de ASR en lenguas escandinavas: sirve como referencia de 0,6B parámetros para comparar con modelos mayores (por ejemplo, la variante Nordlyd Qwen 1.7b del mismo autor) en tareas de WER.
- Prototipado interno de asistentes de voz en noruego: al ser un modelo pequeño (782M parámetros) y con licencia Apache 2.0, es adecuado para pruebas de concepto y experimentación en entornos de investigación, no para servicios públicos.
- Generación de transcripciones alineadas con marcas de tiempo: combinado con un alineador forzado noruego externo, permite obtener timestamps por palabra para herramientas de edición o búsqueda sobre audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la métrica WER (word error rate) en las etiquetas y una sección de evaluación, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 782M parámetros en bfloat16, el peso de los parámetros ronda 1,6 GB, por lo que la VRAM necesaria será moderada, pero la model card no establece un mínimo oficial.
- GPU recomendadas: se indica una GPU NVIDIA con soporte CUDA y compatibilidad con bfloat16 (por ejemplo, arquitecturas Ampere o posteriores). No se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con soporte bfloat16 y VRAM suficiente para pesos más activaciones y audio, aunque el autor no lo confirma.
- Opciones de despliegue: transformers (helper `inference.py` incluido) y vLLM offline mediante el helper suministrado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Compatibilidad con CPU o Apple Silicon: no establecida según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto / audio | Licencia | Estado |
|---|---|---|---|---|---|
| Nordlyd Qwen 0.6b (dec26preview) | 782M | nb, nn, en | Segmentos de hasta 65 s en entrenamiento | Apache 2.0 | Preview, no producción |
| Nordlyd Qwen 1.7b (dec26preview) | 1,7B | nb, nn, en | No disponible | Apache 2.0 | Preview, no producción |
| Qwen3-ASR-0.6B (base) | ~0,6B | No disponible en la información | No disponible | No disponible en la información | Checkpoint base |

La comparativa se limita a los modelos citados en la información disponible. No se dispone de datos de benchmarks que permitan comparar el rendimiento (WER) entre estas variantes.

## Limitaciones y advertencias

- Versión preview: el autor desaconseja explícitamente su uso en producción, en aplicaciones públicas o en servicios comerciales; recomienda esperar a una versión estable.
- Puede repetir texto, omitir palabras y confundir nombres propios.
- El cambio de idioma natural dentro de una frase (code-switching) sigue siendo experimental y no está suficientemente evaluado.
- No se han publicado resultados de benchmarks ni cifras de WER en la información disponible, lo que impide cuantificar su calidad frente a alternativas.
- El modelo cubre únicamente noruego (bokmål y nynorsk) e inglés; no se documenta soporte para otras lenguas.
- Las marcas de tiempo por palabra requieren un alineador forzado noruego externo; no vienen integradas.
- No se especifican sesgos conocidos ni el impacto de la composición del dataset de entrenamiento.
- Aunque la licencia Apache 2.0 no restringe el uso comercial, la advertencia del autor sobre la falta de evaluación para producción debe tenerse en cuenta en cualquier decisión de despliegue.
- No se confirma compatibilidad con CPU, Apple Silicon ni cuantizaciones de baja precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen0.6b-dec26preview
- Modelo base (Qwen3-ASR-0.6B con tokenizador personalizado): https://huggingface.co/NbAiLab/Qwen3-ASR-0.6b-custom-tokenizer
- Variante Nordlyd Qwen 1.7b (dec26preview): https://huggingface.co/NbAiLab/nordlyd-asr-qwen1.7b-dec26preview
- Demo interactiva de Nordlyd (National Library of Norway): https://ai.nb.no/asr-demo
- Repositorio Qwen3-ASR (guía de entorno e instalación): https://github.com/QwenLM/Qwen3-ASR
- NB Tale en Språkbanken (audio de ejemplo): https://www.nb.no/sprakbanken/ressurskatalog/oai-nb-no-sbr-31/
- PyTorch (instalación): https://pytorch.org/get-started/locally/
