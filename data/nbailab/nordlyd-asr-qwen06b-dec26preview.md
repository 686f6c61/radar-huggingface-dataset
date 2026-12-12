# NbAiLab/nordlyd-asr-qwen06B-dec26preview

## Resumen

Nordlyd Qwen 0.6b (December 2026 preview) es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz desarrollado por la Biblioteca Nacional de Noruega (NbAiLab). Se trata de un ajuste fino del checkpoint Qwen3-ASR-0.6B con tokenizador personalizado, entrenado mediante un pipeline de post-entrenamiento en tres etapas (SFT principal, continuacion con datos gold y GRPO multiobjetivo). El modelo esta especializado en noruego, tanto en Bokmal como en Nynorsk, e incorpora capacidades experimentales de transcripcion con preservacion de cambios de idioma noruego-ingles.

El modelo resuelve el problema de la transcripcion de voz en noruego con soporte para dos estandares escritos, ademas de traduccion de voz noruega a ingles. Con aproximadamente 782 millones de parametros reales (etiquetado comercialmente como 0.6b), se posiciona como una alternativa ligera frente a sistemas ASR propietarios, bajo licencia Apache 2.0.

Es relevante ahora porque representa un lanzamiento preview de una familia de modelos de voz institucional, con un pipeline de alineamiento por refuerzo (GRPO) aplicado a ASR, una tecnica poco comun en este dominio. No obstante, el propio autor advierte que es un preview para investigacion y evaluacion, no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para voz), ajuste fino sobre Qwen3-ASR-0.6B con tokenizador personalizado |
| Parametros totales | 782.426.112 (etiquetado como 0.6b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento GRPO hasta 65 s de audio) |
| Tipos de cuantizacion | no disponible (inferencia en bfloat16 recomendada) |
| Idiomas soportados | Noruego Bokmal (nb), Noruego Nynorsk (nn), Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3-ASR-0.6B con un tokenizador personalizado y se somete a un pipeline de post-entrenamiento en tres etapas: primero un SFT principal (denominado `cand1`), despues una continuacion con datos gold (`gold-dec-v3`) y finalmente un GRPO multiobjetivo unificado (`dec-v3`) con ventanas de audio de hasta 65 segundos. La aplicacion de GRPO (Group Relative Policy Optimization) a un sistema ASR es una innovacion destacable, ya que este algoritmo se emplea habitualmente en modelos de lenguaje y razonamiento, no en reconocimiento de voz.

El modelo soporta dos estilos de salida: uno optimizado para lectura (por defecto) y otro literal o verbatim, controlado mediante la etiqueta `<verbatim>`. Ademas incorpora una funcion experimental de transcripcion que preserva los cambios de idioma noruego-ingles mediante la etiqueta `<notranslate>`. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de que los ejemplos de audio provienen de NB Tale (modulo 1, distribuido por Sprakbanken).

## Capacidades

- Reconocimiento automatico del habla en noruego Bokmal y Nynorsk, con salida en el estandar escrito seleccionado.
- Traduccion de voz noruega a texto en ingles.
- Transcripcion con preservacion de cambios de idioma noruego-ingles (experimental, etiqueta `<notranslate>`).
- Dos estilos de transcripcion: optimizado para lectura (por defecto) y verbatim (etiqueta `<verbatim>`).
- Soporte de marcas de tiempo a nivel de palabra mediante un alineador forzado noruego externo.
- Inferencia mediante Transformers o vLLM offline a traves del helper `inference.py` incluido.
- Manejo de grabaciones largas con recomendaciones de segmentacion (ver seccion de solucion de problemas de la model card).
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de archivos audiovisuales del patrimonio cultural noruego: el modelo permite convertir grabaciones historicas o emisiones en texto en Bokmal o Nynorsk, con la opcion de estilo verbatim para preservar fielmente lo dicho en entrevistas y documentos orales.
- Subtitulado de contenido en noruego: gracias a las marcas de tiempo por palabra (con alineador externo) y al estilo optimizado para lectura, es adecuado para generar subtitulos legibles en plataformas de video.
- Traduccion de voz noruega a ingles para difusion internacional: el modelo puede transcribir directamente al ingles, util para medios publicos o instituciones que quieran publicar contenido noruego en ingles.
- Investigacion linguistica y sociolinguistica: el modo verbatim y la preservacion de cambios de codigo noruego-ingles permiten estudiar el habla real, incluyendo code-switching, en corpus academicos.
- Evaluacion y benchmarking de ASR en lenguas nordicas: al ser un preview abierto con pesos y helper de inferencia, sirve como linea base reproducible para comparar sistemas ASR en noruego.
- Prototipado interno de asistentes de voz en noruego: equipos de investigacion pueden integrar el modelo en entornos controlados para experimentar con dictado o busqueda por voz, siempre sin exponerlo a produccion.
- Generacion de transcripciones para accesibilidad: conversion de audio institucional a texto para cumplir requisitos de accesibilidad, con la advertencia de revision humana por tratarse de un preview.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la metrica WER (word error rate) como metrica declarada y remite a una seccion de evaluacion, pero no se incluyen cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 782 millones de parametros en bfloat16 el peso de los pesos ronda 1,6 GB, por lo que la VRAM necesaria sera moderada pero depende del runtime y del audio.
- GPU recomendadas: se indica una GPU NVIDIA con soporte CUDA y bfloat16; el helper carga el modelo en `cuda:0` por defecto. No se especifican modelos concretos (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no confirmada oficialmente; la model card no establece un minimo de memoria ni garantiza compatibilidad con CPU o Apple Silicon.
- Opciones de despliegue: Transformers (recomendado con el helper `inference.py`) y vLLM offline mediante el helper suministrado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nordlyd Qwen 0.6b (dec26preview) | 782 M | no disponible (audio hasta 65 s en GRPO) | nb, nn, en | Apache 2.0 | Preview, no apto para produccion |
| Nordlyd Qwen 1.7b (dec26preview) | 1,7 b (segun model card) | no disponible | nb, nn, en | Apache 2.0 | Version mayor de la misma familia |
| Qwen3-ASR-0.6B (base) | ~0,6 b | no disponible | no disponible | no disponible en la informacion | Checkpoint base del que deriva |

No se dispone de datos de rendimiento comparativo (WER) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo preview: el autor indica explicitamente que no debe usarse en produccion ni en servicios publicos o comerciales; puede repetir texto, omitir palabras y reconocer mal nombres propios.
- El cambio de idioma natural dentro de una frase sigue siendo experimental y puede fallar.
- No se han publicado evaluaciones suficientes para uso en produccion, segun la propia model card.
- No se especifican sesgos conocidos ni el impacto de acentos o dialectos no representados en los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial desde el punto de vista legal, pero la recomendacion del autor es esperar a una version estable.
- Requiere GPU NVIDIA con CUDA y bfloat16; no se garantiza funcionamiento en CPU ni Apple Silicon.
- Las marcas de tiempo por palabra requieren un alineador forzado noruego externo, no incluido en el modelo.
- No se detalla la cobertura de audio largo mas alla de la ventana de 65 s usada en GRPO; las grabaciones largas requieren segmentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen06B-dec26preview
- Modelo base (tokenizador personalizado): https://huggingface.co/NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer
- Version 1.7b de la familia: https://huggingface.co/NbAiLab/nordlyd-asr-qwen1.7b-dec26preview
- Demo interactiva: https://ai.nb.no/asr-demo
- Guia de entorno de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR#environment-setup
- NB Tale en Sprakbanken: https://www.nb.no/sprakbanken/ressurskatalog/oai-nb-no-sbr-31/
- PyTorch (instalacion): https://pytorch.org/get-started/locally/
