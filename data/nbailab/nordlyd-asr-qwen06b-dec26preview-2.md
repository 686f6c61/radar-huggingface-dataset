# NbAiLab/nordlyd-asr-qwen06b-dec26preview

## Resumen

Nordlyd Qwen 0.6b (December 2026 preview) es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por la Biblioteca Nacional de Noruega (NbAiLab). Se construye mediante un ajuste fino del checkpoint Qwen3-ASR-0.6B con tokenizador personalizado, y está especializado en noruego (Bokmål y Nynorsk) e inglés, incluyendo transcripción con preservación de cambios de idioma noruego-inglés en una misma frase (code-switching).

El modelo resuelve dos tareas principales: transcripción de voz en noruego con dos estilos de salida (optimizado para lectura y verbatim) y traducción de voz noruega a inglés. Se entrena con un pipeline de post-entrenamiento en tres etapas: SFT principal, continuación sobre datos "gold" y GRPO multiobjetivo, una técnica de optimización por refuerzo que ajusta el modelo hacia métricas de calidad como WER.

Es relevante por su tamaño compacto (782 millones de parámetros reales según safetensors) y su licencia Apache 2.0, lo que facilita experimentación en hardware modesto. No obstante, se trata de una versión preview explícitamente no apta para producción según el autor, orientada a investigación interna y evaluación. El contexto de audio manejado por el pipeline llega hasta 65 segundos por segmento en la etapa de GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-ASR (modelo de voz a texto) |
| Parametros totales | 782.426.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentos de audio de hasta 65 s en entrenamiento GRPO) |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en bfloat16) |
| Idiomas soportados | Noruego Bokmål (nb), Noruego Nynorsk (nn), Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3-ASR-0.6B con tokenizador personalizado y se somete a un pipeline de post-entrenamiento en tres etapas: primero un SFT principal (denominado `cand1`), después una continuación sobre datos "gold" (`gold-dec-v3`) y finalmente un GRPO multiobjetivo unificado (`dec-v3`) con segmentos de audio de hasta 65 segundos. El GRPO (Group Relative Policy Optimization) es una variante de optimización por refuerzo que ajusta el modelo hacia objetivos medibles como la tasa de error de palabras (WER).

La arquitectura subyacente es un transformer de voz a texto del linaje Qwen3-ASR, con un tokenizador adaptado específicamente para las necesidades del noruego y del code-switching noruego-inglés. El modelo soporta prompts de control para seleccionar idioma, estilo de transcripción (lectura optimizada o verbatim mediante la etiqueta verbatim) y preservación de idioma original (etiqueta notranslate). La inferencia se realiza en bfloat16 sobre GPU CUDA, mediante Transformers o vLLM offline a través de un helper proporcionado en el repositorio.

## Capacidades

- Reconocimiento automático del habla en noruego Bokmål y Nynorsk.
- Traducción de voz noruega a inglés.
- Transcripción con preservación de cambios de idioma noruego-inglés dentro de una misma frase (experimental, etiqueta notranslate).
- Dos estilos de salida: optimizado para lectura (por defecto) y verbatim.
- Selección explícita de idioma de salida mediante prompts.
- Soporte de inferencia con Transformers y con vLLM offline mediante helper.
- Capacidad de procesar segmentos de audio de hasta 65 segundos en el pipeline de entrenamiento.
- Alineación temporal a nivel de palabra mediante un alineador forzado noruego externo (no integrado en el modelo).

## Casos de uso

- Transcripción de archivos audiovisuales de la Biblioteca Nacional de Noruega: el modelo está entrenado sobre datos de lectura de NB Tale y puede transcribir grabaciones en Bokmål y Nynorsk con estilos adaptados a lectura, útil para digitalización de fondos.
- Evaluación de sistemas ASR en noruego: sirve como referencia para comparar pipelines de reconocimiento de voz en las dos variantes escritas del noruego, con métricas WER.
- Investigación en code-switching: permite experimentar con transcripción que preserva cambios noruego-inglés en una misma frase mediante la etiqueta notranslate, un escenario poco cubierto por modelos ASR generalistas.
- Traducción de voz a inglés en entornos de investigación: útil para prototipos de subtitulado o análisis de contenido noruego dirigido a audiencias angloparlantes.
- Prototipado de asistentes de voz en noruego: con 0,6b de parámetros, puede desplegarse en GPUs de gama media para pruebas de concepto de dictado o transcripción de reuniones.
- Generación de transcripciones verbatim para análisis lingüístico: el estilo verbatim permite conservar disfluencias y formas exactas, útil en corpus de investigación.
- Alineación y anotación de corpus: combinado con un alineador forzado noruego externo, permite obtener marcas temporales de palabra para anotación de datos de habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la métrica WER como objetivo de evaluación y entrenamiento, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 782 millones de parámetros en bfloat16, el peso ronda 1,6 GB, por lo que la VRAM necesaria es moderada (orientativamente 4-8 GB incluyendo overhead, estimación no confirmada por el autor).
- GPU recomendadas: el autor indica una GPU NVIDIA con soporte CUDA y bfloat16; no especifica modelos concretos.
- Cabe en GPU de consumo: probable en tarjetas modernas con soporte bfloat16 (estimación no confirmada; el autor no establece compatibilidad con CPU ni Apple Silicon ni VRAM mínima).
- Opciones de despliegue: Transformers y vLLM offline mediante el helper `inference.py` del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nordlyd Qwen 0.6b (dec26preview) | 782 M | No disponible (segmentos hasta 65 s) | nb, nn, en | Apache 2.0 | Preview privada / HF |
| Nordlyd Qwen 1.7b (dec26preview) | 1,7 B | No disponible | nb, nn, en | Apache 2.0 | Preview (mismo autor) |
| Qwen3-ASR-0.6B (base) | ~0,6 B | No disponible | Multilingüe (según Qwen) | No disponible en esta ficha | HF |

La comparativa con modelos ASR de otros proveedores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Versión preview: el autor advierte explícitamente que no debe usarse en producción; puede repetir texto, omitir palabras y reconocer mal nombres propios.
- El cambio de idioma natural dentro de una frase sigue siendo experimental.
- El autor desaconseja publicar aplicaciones o desplegar servicios públicos o comerciales basados en esta preview, aunque la licencia Apache 2.0 no restringe legalmente esos usos.
- No se han publicado evaluaciones suficientes para uso en producción.
- Requiere GPU CUDA con bfloat16; no se establece compatibilidad con CPU ni Apple Silicon.
- Las marcas temporales de palabra requieren un alineador forzado noruego separado, no incluido en el modelo.
- Riesgo de sesgos y alucinaciones no cuantificado en la información disponible.
- Acceso descrito como repositorio preview privado para colaboradores autorizados, lo que condiciona la disponibilidad pública de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen06b-dec26preview
- Modelo base (tokenizador personalizado): https://huggingface.co/NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer
- Modelo hermano Nordlyd Qwen 1.7b: https://huggingface.co/NbAiLab/nordlyd-asr-qwen17b-dec26preview
- Demo interactiva: https://ai.nb.no/asr-demo
- Guía de entorno Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR#environment-setup
- PyTorch: https://pytorch.org/get-started/locally/
- NB Tale (Språkbanken): no disponible enlace directo en la información proporcionada
