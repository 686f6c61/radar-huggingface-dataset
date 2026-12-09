# NbAiLab/nordlyd-asr-qwen17B-dec26preview

## Resumen

Nordlyd Qwen 1.7B (December 2026 preview) es un modelo de reconocimiento automático del habla (ASR) desarrollado por la National Library of Norway (Biblioteca Nacional de Noruega) dentro de la familia Nordlyd. Se construye mediante fine-tuning sobre el checkpoint Qwen3-ASR-1.7B con tokenizador personalizado, y resuelve la transcripción de voz en noruego en sus dos estándares escritos (Bokmål y Nynorsk), además de la traducción de voz noruega a inglés y una transcripción experimental que preserva cambios de idioma noruego-inglés.

El modelo emplea una arquitectura derivada de Qwen3-ASR (basada en transformer, con encoder acústico y decoder de lenguaje) y cuenta con 2.038.052.480 parámetros totales (aproximadamente 1.7B según la nomenclatura comercial del autor). Se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 4.1 GB.

Es relevante ahora porque introduce un pipeline de post-entrenamiento en tres etapas (SFT principal, continuación Gold y GRPO multiobjetivo) orientado a mejorar la fidelidad de transcripción y el manejo de cambios de código lingüístico, un fenómeno frecuente en el habla real noruega. No obstante, el autor lo etiqueta explícitamente como preview de investigación, no apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR (transformer con encoder acústico y decoder de lenguaje); arquitectura exacta no disponible |
| Parametros totales | 2.038.052.480 (aprox. 1.7B según nomenclatura del autor) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona carga en bfloat16; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | Noruego Bokmål (nb), Noruego Nynorsk (nn), Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3-ASR-1.7B con tokenizador personalizado y se somete a un pipeline de post-entrenamiento en tres etapas: Main SFT (identificada como `cand1`), Gold Continuation (`gold-dec-v3`) y un GRPO multiobjetivo unificado (`dec-v3`) con ventanas de hasta 65 segundos. La etapa GRPO (Group Relative Policy Optimization) es una técnica de optimización por refuerzo que, en este caso, se aplica de forma multiobjetivo, presumiblemente para equilibrar métricas de fidelidad, estilo de transcripción y preservación de idioma.

La arquitectura subyacente es la de Qwen3-ASR, que combina un encoder acústico con un decoder de lenguaje de tipo transformer. El modelo soporta dos estilos de salida: optimizado para lectura (por defecto) y verbatim (etiqueta `<verbatim>`), además de una función experimental de transcripción que preserva el idioma original mediante la etiqueta `<notranslate>`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como DPO adicionales.

## Capacidades

- Reconocimiento automático del habla en noruego Bokmål y Nynorsk.
- Traducción de voz noruega a inglés (speech translation).
- Transcripción experimental que preserva cambios de idioma noruego-inglés mediante la etiqueta `<notranslate>`.
- Dos estilos de transcripción: optimizado para lectura (por defecto) y verbatim (etiqueta `<verbatim>`).
- Manejo experimental de code-switching (cambio de idioma dentro de una misma frase), aunque el autor lo marca como experimental.
- Inferencia mediante Transformers o vLLM offline a través del helper `inference.py` proporcionado.
- Soporte de marcas de tiempo a nivel de palabra, aunque requiere un alineador forzado noruego separado (no incluido).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de archivos audiovisuales del patrimonio cultural noruego: la Biblioteca Nacional de Noruega puede usar el modelo para transcribir grabaciones históricas en Bokmål y Nynorsk, aprovechando el estilo optimizado para lectura.
- Subtitulado de contenido en noruego: el modelo puede generar transcripciones verbatim (etiqueta `<verbatim>`) para subtítulos que reflejen el habla real, incluyendo repeticiones y muletillas.
- Traducción de entrevistas orales al inglés: mediante la capacidad de speech translation, se pueden generar versiones en inglés de entrevistas o discursos en noruego para audiencias internacionales.
- Investigación lingüística sobre code-switching: el modo `<notranslate>` permite estudiar cómo los hablantes noruegos alternan entre noruego e inglés dentro de una misma frase, preservando la mezcla de idiomas en la transcripción.
- Evaluación comparativa de modelos ASR en lenguas nórdicas: investigadores pueden usar este preview como referencia para medir WER en Bokmål y Nynorsk frente a otros sistemas.
- Prototipado de asistentes de voz en noruego: equipos de I+D pueden integrar el modelo en entornos controlados para validar flujos de dictado o atención al cliente, siempre sin desplegarlo en producción.
- Generación de datos etiquetados para entrenamiento: las transcripciones con marcas de tiempo (usando un alineador externo) pueden servir para crear corpus alineados a nivel de palabra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la métrica WER (word error rate) como etiqueta, pero no incluye cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 2.038 millones de parámetros en bfloat16, el peso de los pesos ronda los 4 GB, por lo que se requiere al menos una GPU con capacidad suficiente para pesos más activaciones y audio de entrada.
- GPU recomendadas: el autor indica una GPU NVIDIA con soporte CUDA y bfloat16 (por ejemplo, A100, H100 o RTX 4090; no se especifica una lista concreta).
- Cabe en GPU de consumidor: probablemente sí en GPUs con bfloat16 y VRAM suficiente (RTX 3090, 4090, etc.), aunque el autor no confirma un mínimo de memoria.
- Opciones de despliegue: Transformers (helper `inference.py`) o vLLM offline. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el autor no establece compatibilidad con CPU ni Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nordlyd Qwen 1.7B (dec26preview) | 2.038.052.480 | no disponible | nb, nn, en | Apache 2.0 | Preview privado (colaboradores autorizados) |
| Nordlyd Qwen 0.6B (dec26preview) | 0.6B | no disponible | nb, nn, en | Apache 2.0 | Preview (NbAiLab) |
| Qwen3-ASR-1.7B (base) | aprox. 1.7B | no disponible | no disponible | no disponible en la informacion | Hugging Face (NbAiLab) |

No se dispone de datos de rendimiento comparativo (WER) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo preview: el autor indica explícitamente que es para investigación interna, experimentación y evaluación, y que nunca debe usarse en producción.
- Puede repetir texto, omitir palabras y reconocer mal nombres propios.
- El cambio de idioma natural dentro de una frase sigue siendo experimental.
- El repositorio es un preview privado; requiere autenticación con Hugging Face para descargar archivos.
- El autor desaconseja publicar aplicaciones o desplegar servicios públicos o comerciales basados en este preview, aunque la licencia Apache 2.0 no restringe legalmente esos derechos.
- No se documentan sesgos específicos, pero al estar entrenado principalmente con datos noruegos, su rendimiento fuera de nb/nn/en es incierto.
- Riesgo de alucinación inherente a modelos de lenguaje: puede generar texto no presente en el audio.
- Las marcas de tiempo requieren un alineador forzado noruego externo no incluido.
- No se confirma compatibilidad con CPU ni Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen17B-dec26preview
- Modelo base: https://huggingface.co/NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer
- Modelo hermano 0.6B: https://huggingface.co/NbAiLab/nordlyd-asr-qwen06B-dec26preview
- Demo interactiva: https://ai.nb.no/asr-demo
- Repositorio Qwen3-ASR (setup): https://github.com/QwenLM/Qwen3-ASR
