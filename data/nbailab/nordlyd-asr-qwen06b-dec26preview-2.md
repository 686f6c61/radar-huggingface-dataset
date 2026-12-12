# NbAiLab/nordlyd-asr-qwen06b-dec26preview

## Resumen

Nordlyd Qwen 0.6b (dec26preview) es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz desarrollado por la Biblioteca Nacional de Noruega (NbAiLab). Se construye sobre el checkpoint Qwen3-ASR-0.6b con un tokenizador personalizado y se ha sometido a un pipeline de post-entrenamiento de tres etapas: SFT principal, continuacion sobre datos "gold" y GRPO multiobjetivo. El resultado es un modelo especializado en noruego (Bokmål y Nynorsk) y en la traduccion de voz noruega a ingles, con una funcion experimental de transcripcion que preserva los cambios de idioma noruego-ingles.

El modelo cuenta con 782 millones de parametros totales (etiquetado como "0.6b" por convencion de la familia) y se distribuye en formato safetensors bajo licencia Apache 2.0. Es relevante ahora porque representa un paso intermedio en la familia Nordlyd, una linea de modelos de voz de la Biblioteca Nacional de Noruega, y porque incorpora tecnicas de RL (GRPO) aplicadas a ASR, algo poco comun en modelos de este tamano.

No obstante, se trata de una version "preview" de diciembre de 2026, explicitamente orientada a investigacion interna y evaluacion. El propio autor desaconseja su uso en produccion o en servicios publicos y comerciales, y advierte de que puede repetir texto, omitir palabras y reconocer mal los nombres propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para voz, con tokenizador personalizado) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento GRPO hasta 65 s de audio) |
| Tipos de cuantizacion | no disponible (carga por defecto en bfloat16) |
| Idiomas soportados | Noruego Bokmål (nb), Noruego Nynorsk (nn), Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer, una adaptacion del modelo Qwen3-ASR de Alibaba con un tokenizador especifico para noruego. Sobre esa base se aplica un pipeline de post-entrenamiento en tres fases: primero un SFT principal (etapa "cand1"), despues una continuacion sobre datos "gold" (etapa "gold-dec-v3") y finalmente un GRPO multiobjetivo unificado (etapa "dec-v3"), con secuencias de audio de hasta 65 segundos. El uso de GRPO (Group Relative Policy Optimization) para optimizar directamente metricas de reconocimiento es la innovacion tecnica mas destacable frente a un SFT convencional.

El modelo soporta dos estilos de transcripcion: uno optimizado para lectura (por defecto) y uno literal o verbatim, seleccionable mediante la etiqueta correspondiente en el prompt. Tambien incluye una funcion experimental para preservar los cambios de idioma noruego-ingles en la transcripcion, tambien controlada por etiqueta. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, aunque se menciona el corpus NB Tale como fuente de ejemplos de habla leida.

## Capacidades

- Reconocimiento automatico del habla en noruego Bokmål y Nynorsk.
- Traduccion de voz noruega a texto en ingles.
- Transcripcion con preservacion de cambios de idioma noruego-ingles (experimental, etiqueta notranslate).
- Dos estilos de salida: optimizado para lectura y verbatim.
- Soporte de marcas de tiempo a nivel de palabra mediante un alineador forzado noruego externo.
- Inferencia via Transformers o vLLM offline mediante el helper proporcionado.
- Procesamiento de audio de hasta 65 segundos por secuencia en la etapa GRPO.
- No se documenta soporte de tool calling, agentes ni vision; es un modelo exclusivamente de voz.

## Casos de uso

- Investigacion en ASR para noruego: evaluacion comparativa de tecnicas de RL (GRPO) aplicadas al reconocimiento del habla, usando el modelo como referencia en experimentos academicos.
- Transcripcion de archivos audiovisuales de la Biblioteca Nacional de Noruega: el modelo esta pensado para material en noruego y puede procesar grabaciones de habla leida del corpus NB Tale.
- Prototipado de subtitulado en noruego: generacion de transcripciones con marcas de tiempo por palabra (usando alineador externo) para pruebas internas de herramientas de subtitulado.
- Traduccion de voz noruega a ingles en entornos de investigacion: util para evaluar pipelines de speech translation sin necesidad de un sistema separado de ASR + MT.
- Experimentacion con code-switching noruego-ingles: la funcion notranslate permite estudiar el comportamiento del modelo ante cambios de idioma dentro de una misma frase.
- Evaluacion de modelos ASR pequenos en hardware modesto: con 782 M de parametros y bfloat16, sirve como banco de pruebas para comparar con modelos mayores de la misma familia.
- Demostraciones internas y docencia: el demo interactivo alojado por la Biblioteca Nacional permite probar el modelo sin instalacion local.

## Benchmarks y rendimiento

La model card menciona la metrica WER (word error rate) como metrica de evaluacion y hace referencia a una seccion de evaluacion, pero no se han incluido en la informacion proporcionada los valores numericos concretos de WER ni comparaciones con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 782 M de parametros en bfloat16, el peso de los pesos ronda 1,6 GB, por lo que la VRAM necesaria para inferencia es moderada (del orden de pocos GB, aunque el autor no fija un minimo).
- GPU recomendadas: el helper carga el modelo en bfloat16 sobre cuda:0, por lo que se requiere una GPU NVIDIA con soporte de bfloat16 (Ampere o superior, p. ej. A100, H100, RTX 3090/4090).
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con soporte bfloat16 y VRAM suficiente; el autor no confirma compatibilidad con CPU ni Apple Silicon.
- Opciones de despliegue: Transformers y vLLM offline mediante el helper inference.py del repositorio; el entorno recomendado es Python 3.12 con el paquete qwen-asr.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Nordlyd Qwen 0.6b (dec26preview) | 782 M | nb, nn, en | Apache 2.0 | Preview, no apto para produccion |
| Nordlyd Qwen 1.7b (dec26preview) | 1,7 B | nb, nn, en | Apache 2.0 | Version mayor de la misma familia |
| Qwen3-ASR-0.6B (base) | ~0,6 B | multilingue | no disponible en la informacion | Checkpoint base sin el post-entrenamiento Nordlyd |

La informacion disponible no incluye datos de rendimiento comparativo (WER) entre estas variantes, por lo que la comparacion se limita a parametros, idiomas y licencia.

## Limitaciones y advertencias

- Version preview: el autor indica explicitamente que no debe usarse en produccion ni en servicios publicos o comerciales; se recomienda esperar a una version estable.
- Puede repetir texto, omitir palabras y reconocer mal nombres propios.
- El cambio de idioma natural dentro de una frase sigue siendo experimental.
- No se han publicado resultados de WER en la informacion disponible, lo que dificulta evaluar su calidad objetiva.
- No se documenta compatibilidad con CPU ni Apple Silicon; el helper asume GPU NVIDIA con bfloat16.
- Las marcas de tiempo por palabra requieren un alineador forzado noruego externo.
- Riesgo de sesgos: al entrenarse principalmente con habla leida de NB Tale, puede tener un rendimiento inferior en habla espontanea, acentos o ruido.
- Aunque la licencia Apache 2.0 permite uso comercial, la recomendacion del autor es no desplegarlo en produccion en su estado actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen06b-dec26preview
- Modelo base: https://huggingface.co/NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer
- Version 1.7b de la familia: https://huggingface.co/NbAiLab/nordlyd-asr-qwen1.7b-dec26preview
- Demo interactivo: https://ai.nb.no/asr-demo
- Repositorio Qwen3-ASR (setup y guia): https://github.com/QwenLM/Qwen3-ASR
- Corpus NB Tale (Sprakbanken): https://www.nb.no/sprakbanken/ressurskatalog/oai-nb-no-sbr-31/
- PyTorch (instalacion): https://pytorch.org/get-started/locally/
