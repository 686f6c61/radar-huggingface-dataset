# NbAiLab/nordlyd-asr-qwen17b-dec26preview

## Resumen

Nordlyd Qwen 1.7b (December 2026 preview) es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por la Biblioteca Nacional de Noruega (Nasjonalbiblioteket, NbAiLab). Se construye sobre el checkpoint Qwen3-ASR-1.7B con un tokenizador personalizado y se especializa en noruego (bokmål y nynorsk) y en la traducción de voz noruega a inglés. Forma parte de la familia Nordlyd, que incluye también una variante de 0,6b.

El modelo resuelve dos tareas principales: transcripción de voz noruega con estilos de salida configurables (optimizado para lectura o verbatim) y traducción de voz noruega a inglés. Incorpora además una función experimental de transcripción que preserva los cambios de idioma noruego-inglés dentro de una misma frase (etiqueta notranslate), lo que resulta relevante para contextos de code-switching habituales en entornos laborales y académicos noruegos.

Técnicamente es un modelo de 2.038.052.480 parámetros (etiqueta de 1,7b) con arquitectura derivada de Qwen3-ASR, entrenado mediante un pipeline de post-entrenamiento en tres etapas (SFT principal, continuación Gold y GRPO multiobjetivo). Esta es una versión preview: el autor desaconseja explícitamente su uso en producción y recomienda esperar a una versión estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR (qwen3_asr), transformer para reconocimiento de voz |
| Parametros totales | 2.038.052.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento GRPO con ventanas de hasta 65 s de audio) |
| Tipos de cuantizacion | No disponible (inferencia documentada en bfloat16) |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3-ASR-1.7B con tokenizador personalizado y se entrena mediante un pipeline de post-entrenamiento en tres etapas: primero un SFT principal (denominado cand1), después una continuación Gold (gold-dec-v3) y finalmente un GRPO multiobjetivo unificado (dec-v3) con ventanas de audio de hasta 65 segundos. El entrenamiento emplea GRPO (Group Relative Policy Optimization), una técnica de optimización por refuerzo, sobre la base de un modelo ASR preentrenado.

El modelo expone estilos de salida controlables mediante prompts: un estilo optimizado para lectura (por defecto) y un estilo verbatim (etiqueta verbatim). También admite la etiqueta notranslate para preservar los cambios de idioma noruego-inglés en la transcripción. La inferencia se documenta con transformers o con vLLM offline mediante un helper proporcionado (inference.py), que gestiona los prompts de idioma y estilo, lee audio local y lo convierte a mono a 16 kHz. Los pesos se cargan en bfloat16 sobre CUDA. No se detalla la composición exacta del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Reconocimiento automático del habla en noruego bokmål y nynorsk.
- Traducción de voz noruega a inglés.
- Transcripción con estilo optimizado para lectura (por defecto) o verbatim.
- Transcripción experimental que preserva cambios de idioma noruego-inglés dentro de una frase (etiqueta notranslate).
- Soporte de marcas de tiempo a nivel de palabra mediante un alineador forzado noruego externo.
- Procesamiento de grabaciones largas (con recomendaciones de manejo de audio extenso).
- Inferencia mediante transformers o vLLM offline a través del helper incluido.
- No se documentan capacidades de tool calling, agentes ni visión.

## Casos de uso

- Transcripción de archivos audiovisuales de la Biblioteca Nacional de Noruega: el modelo está diseñado para read-speech y grabaciones de archivo, con estilos de salida adaptables a la publicación de transcripciones legibles.
- Subtitulado de contenido en noruego: la generación de marcas de tiempo a nivel de palabra (con alineador externo) permite alinear subtítulos con precisión sobre audio en bokmål o nynorsk.
- Traducción de entrevistas o discursos noruegos a inglés: la tarea de speech translation permite generar texto en inglés directamente desde audio noruego, útil para difusión internacional de contenido.
- Documentación de reuniones con code-switching noruego-inglés: la etiqueta notranslate preserva los cambios de idioma en la transcripción, adecuada para entornos laborales bilingües.
- Investigación en ASR para lenguas nórdicas: el modelo sirve como base de evaluación y experimentación en reconocimiento de voz noruego dentro de entornos de investigación.
- Evaluación comparativa de estilos de transcripción: la posibilidad de alternar entre estilo lectura y verbatim permite estudiar el impacto del estilo en tareas posteriores de PLN.
- Prototipado interno de asistentes de voz para noruego: adecuado para pruebas de concepto en entornos controlados, nunca para servicios públicos según el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la métrica WER (word error rate) como métrica de evaluación, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.038.052.480 parámetros en bfloat16 (2 bytes por parámetro) se requieren aproximadamente 4 GB solo para los pesos, más memoria para activaciones y audio.
- GPU recomendadas: el autor indica una GPU NVIDIA con soporte CUDA y bfloat16; no especifica modelos concretos.
- Cabe en GPU de consumo: probable en GPUs con suficiente VRAM y soporte bfloat16, pero el autor no establece un requisito mínimo de memoria.
- Opciones de despliegue: transformers (helper inference.py) o vLLM offline mediante el helper suministrado.
- Latencia y throughput: no disponibles.
- No se establece compatibilidad con CPU ni Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nordlyd Qwen 1.7b (dec26preview) | 2.038.052.480 | nb, nn, en | ventanas GRPO hasta 65 s | Apache 2.0 | repo privado en preview |
| Nordlyd Qwen 0.6b (dec26preview) | 0.6b | nb, nn, en | no disponible | Apache 2.0 | repo NbAiLab |
| Qwen3-ASR-1.7B (base) | ~1.7b | multilingüe (no detallado) | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo (WER) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Versión preview: el autor indica explícitamente que no debe usarse en producción; puede repetir texto, omitir palabras y reconocer mal nombres propios.
- El cambio de idioma natural dentro de una frase es experimental y puede fallar.
- El autor desaconseja publicar aplicaciones o desplegar servicios públicos o comerciales basados en esta preview, aunque la licencia Apache 2.0 no restringe legalmente ese uso.
- No se han publicado evaluaciones suficientes para uso en producción.
- Riesgo de alucinación y errores en nombres propios y términos poco frecuentes.
- Las marcas de tiempo requieren un alineador forzado noruego externo.
- No se documentan sesgos específicos ni cobertura más allá de nb, nn y en.
- El repositorio es de acceso privado para colaboradores autorizados, lo que limita su disponibilidad pública.

## Enlaces

- Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen17b-dec26preview
- Modelo base: https://huggingface.co/NbAiLab/Qwen3-ASR-1.7b-custom-tokenizer
- Variante 0.6b: https://huggingface.co/NbAiLab/nordlyd-asr-qwen06b-dec26preview
- Demo interactiva: https://ai.nb.no/asr-demo
- Repositorio Qwen3-ASR (guía de entorno): https://github.com/QwenLM/Qwen3-ASR#environment-setup
- PyTorch (instalación): https://pytorch.org/get-started/locally/
