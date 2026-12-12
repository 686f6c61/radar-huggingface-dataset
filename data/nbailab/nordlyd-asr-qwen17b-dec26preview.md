# NbAiLab/nordlyd-asr-qwen17B-dec26preview

## Resumen

Nordlyd Qwen 1.7b (preview de diciembre de 2026) es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por la Biblioteca Nacional de Noruega (Nasjonalbiblioteket, NbAiLab). Se construye sobre el checkpoint Qwen3-ASR-1.7b con un tokenizador personalizado y se ha sometido a un pipeline de post-entrenamiento en tres etapas sobre datos noruegos. El modelo cubre noruego bokmål, noruego nynorsk e inglés, e incorpora funciones experimentales como la transcripción que preserva el cambio de código noruego-inglés.

La arquitectura subyacente es la de Qwen3-ASR, un transformer multimodal que procesa audio y genera texto, con 2.038.052.480 parámetros totales según los pesos en safetensors. El modelo se distribuye con licencia Apache 2.0 y está pensado explícitamente como preview para investigación y evaluación interna, no para producción. Su relevancia radica en que cubre un nicho poco atendido (ASR de alta calidad para las dos normas escritas del noruego) y en que documenta un pipeline de post-entrenamiento con GRPO multiobjetivo aplicado a un modelo de voz.

Es importante señalar que el propio autor desaconseja su despliegue en servicios públicos o comerciales hasta que exista una versión estable, y advierte de que puede repetir texto, omitir palabras y confundir nombres propios. La liberación incluye un helper de inferencia, integración con vLLM y un demo alojado por la Biblioteca Nacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio a texto (familia Qwen3-ASR) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el helper carga en bfloat16) |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer, una variante del Qwen3-ASR de 1.7B con tokenizador adaptado. Sobre esa base se aplica un pipeline de post-entrenamiento en tres etapas: primero un SFT principal (denominado `cand1`), después una continuación sobre datos "gold" (`gold-dec-v3`) y finalmente un GRPO multiobjetivo unificado (`dec-v3`) con ventanas de audio de hasta 65 segundos. El uso de GRPO (Group Relative Policy Optimization) con múltiples objetivos sugiere una optimización directa sobre métricas de reconocimiento (como WER) en lugar de solo imitación supervisada.

El modelo admite dos estilos de salida: uno optimizado para lectura (por defecto) y otro verbatim mediante la etiqueta `<verbatim>`. También incluye una función experimental de transcripción que preserva el cambio de código noruego-inglés mediante la etiqueta `<notranslate>`. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, más allá de que se apoya en datos noruegos y en el corpus de lectura NB Tale para los ejemplos. Las marcas de tiempo por palabra requieren un alineador forzado noruego externo.

## Capacidades

- Reconocimiento automático del habla en noruego bokmål y nynorsk, con salida optimizada para lectura o verbatim.
- Traducción de voz del noruego al inglés.
- Transcripción experimental que preserva cambios de código noruego-inglés dentro de una misma frase (etiqueta `<notranslate>`).
- Selección explícita de idioma y estilo de transcripción mediante prompts gestionados por el helper `inference.py`.
- Procesamiento de audio local convertido a mono a 16 kHz.
- Inferencia con Transformers o con vLLM offline a través del helper suministrado.
- Marcas de tiempo por palabra mediante un alineador forzado externo (no integrado).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de archivos audiovisuales del patrimonio noruego: la Biblioteca Nacional puede procesar grabaciones históricas en bokmål y nynorsk con el estilo verbatim para preservar fielmente el habla original, aprovechando que el modelo está entrenado sobre datos noruegos.
- Subtitulado automático de contenido en noruego: el modelo genera transcripciones que, combinadas con un alineador forzado externo, permiten obtener marcas de tiempo por palabra para sincronizar subtítulos.
- Investigación lingüística sobre cambio de código: la función `<notranslate>` permite estudiar cómo alternan noruego e inglés los hablantes bilingües sin que el sistema traduzca ni normalice la mezcla.
- Traducción de voz noruego-inglés en entornos de investigación: útil para prototipos de accesibilidad o análisis de contenido multilingüe, siempre en fase de evaluación interna.
- Evaluación comparativa de ASR para lenguas nórdicas: sirve como referencia para medir WER frente a modelos multilingües genéricos en bokmål y nynorsk.
- Docencia y experimentación con post-entrenamiento GRPO: el pipeline documentado (SFT → gold → GRPO) es un caso de estudio reproducible para investigadores que quieran aplicar RL a modelos de voz.
- Procesamiento por lotes offline con vLLM: el helper permite transcribir grandes volúmenes de audio en un servidor con GPU, adecuado para proyectos de digitalización internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la métrica WER en los tags y remite a una sección de evaluación, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 2.038 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 4 GB, por lo que se necesita margen adicional para activaciones y audio.
- El helper carga el modelo en bfloat16 en `cuda:0`, por lo que la GPU debe soportar ese tipo de dato.
- GPU recomendadas: se indica una GPU NVIDIA con CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada por el autor; no se establece un mínimo de memoria GPU.
- Compatibilidad con CPU y Apple Silicon: no establecida según la model card.
- Despliegue: Transformers o vLLM offline mediante el helper `inference.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Nordlyd Qwen 1.7b (dec26preview) | 2.038 M | nb, nn, en | no disponible | Apache 2.0 | Preview, ASR y traducción de voz |
| Nordlyd Qwen 0.6b (dec26preview) | 0.6b | nb, nn, en | no disponible | Apache 2.0 | Versión menor de la misma familia |
| Qwen3-ASR-1.7B (base) | 1.7b | multilingüe (no detallado) | no disponible | no disponible en la información | Checkpoint base sin el post-entrenamiento noruego |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo preview: el autor desaconseja explícitamente su uso en producción, en servicios públicos o en aplicaciones comerciales hasta que haya una versión estable.
- Puede repetir texto, omitir palabras y reconocer mal nombres propios.
- El cambio de código natural dentro de una frase sigue siendo experimental.
- No se han publicado evaluaciones suficientes para uso en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación en la transcripción: reconocido implícitamente por las advertencias sobre repeticiones y omisiones.
- Limitaciones de contexto e idioma: solo cubre nb, nn y en; no se detalla la longitud máxima de audio más allá de las ventanas de 65 s usadas en entrenamiento.
- Las marcas de tiempo requieren un alineador forzado externo.
- La licencia Apache 2.0 permite uso comercial, pero la recomendación del autor es no desplegarlo en producción; esta recomendación es advisory y no restringe los derechos de la licencia.
- No se establece compatibilidad con CPU ni Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen17B-dec26preview
- Modelo base (tokenizador personalizado): https://huggingface.co/NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer
- Versión 0.6b de la familia: https://huggingface.co/NbAiLab/nordlyd-asr-qwen0.6b-dec26preview
- Demo interactivo: https://ai.nb.no/asr-demo
- Guía de entorno de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR#environment-setup
- NB Tale en Språkbanken: https://www.nb.no/sprakbanken/ressurskatalog/oai-nb-no-sbr-31/
- PyTorch (instalación): https://pytorch.org/get-started/locally/
