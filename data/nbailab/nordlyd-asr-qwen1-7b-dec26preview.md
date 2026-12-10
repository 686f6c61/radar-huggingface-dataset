# NbAiLab/nordlyd-asr-qwen1.7b-dec26preview

## Resumen

Nordlyd Qwen 1.7b (December 2026 preview) es un modelo de reconocimiento automático del habla (ASR) desarrollado por la National Library of Norway (Biblioteca Nacional de Noruega) como parte de la familia Nordlyd de modelos de voz. Se construye sobre el checkpoint Qwen3-ASR-1.7B con un tokenizador personalizado y se somete a un pipeline de post-entrenamiento en tres etapas (SFT principal, continuación Gold y GRPO multiobjetivo). El modelo aborda la transcripción de voz en noruego (Bokmål y Nynorsk), la traducción de voz noruega a inglés y una transcripción experimental que preserva el cambio de idioma noruego-inglés.

La relevancia de este modelo radica en su enfoque específico hacia el noruego, un idioma con menos recursos que el inglés, y en su soporte para code-switching dentro de una misma frase, una capacidad poco común en sistemas ASR. Con 2.038 millones de parámetros (aproximadamente 1.7b según la nomenclatura del autor), se posiciona como un modelo de tamaño medio que busca equilibrar calidad y eficiencia computacional.

Se trata de una versión preview destinada explícitamente a investigación interna, experimentación y evaluación, no a producción. El autor advierte que el modelo puede repetir texto, omitir palabras y reconocer incorrectamente nombres, y recomienda esperar a una versión estable para despliegues comerciales o públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-ASR (modelo de voz a texto con tokenizador personalizado) |
| Parametros totales | 2.038.052.480 (aproximadamente 1.7b según nomenclatura del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el helper de inferencia usa bfloat16 por defecto) |
| Idiomas soportados | Noruego Bokmål (nb), Noruego Nynorsk (nn), Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-ASR, un transformer diseñado para tareas de voz a texto, sobre el checkpoint NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer. El pipeline de post-entrenamiento consta de tres etapas: una etapa principal de SFT (supervised fine-tuning) denominada `cand1`, una continuación Gold (`gold-dec-v3`) y un GRPO multiobjetivo unificado (`dec-v3`) con ventanas de hasta 65 segundos. Esta combinación de SFT y GRPO (Group Relative Policy Optimization) sugiere un ajuste fino orientado a métricas de calidad ASR, como la tasa de error de palabras (WER).

El modelo soporta dos estilos de transcripción: optimizado para lectura (por defecto) y verbatim (etiqueta `<verbatim>`). Además, incluye una funcionalidad experimental de transcripción que preserva el cambio de idioma noruego-inglés mediante la etiqueta `<notranslate>`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre el uso de RLHF/DPO más allá del GRPO mencionado.

## Capacidades

- Reconocimiento automático del habla en noruego Bokmål y Nynorsk.
- Traducción de voz noruega a inglés.
- Transcripción experimental que preserva el cambio de idioma noruego-inglés dentro de una misma frase (etiqueta `<notranslate>`).
- Dos estilos de salida: optimizado para lectura (por defecto) y verbatim (etiqueta `<verbatim>`).
- Soporte de inferencia mediante Transformers o vLLM offline a través del helper proporcionado.
- Procesamiento de audio local con conversión a mono a 16 kHz mediante el helper `inference.py`.
- No se mencionan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a noruego (nb, nn) e inglés (en).

## Casos de uso

- Transcripción de archivos de audio en noruego para investigación lingüística: el modelo puede procesar grabaciones de habla leída y generar transcripciones en Bokmål o Nynorsk, útil para proyectos de documentación de la lengua en la Biblioteca Nacional de Noruega.
- Evaluación comparativa de sistemas ASR para noruego: al ser un preview, sirve como referencia para medir el rendimiento de modelos ASR en noruego frente a alternativas, usando la métrica WER.
- Traducción de voz noruega a inglés en entornos controlados: el modelo permite generar traducciones de audio noruego a texto en inglés, adecuado para prototipos de subtitulado o análisis de contenido audiovisual.
- Experimentación con code-switching noruego-inglés: la etiqueta `<notranslate>` permite probar la preservación de cambios de idioma dentro de una frase, un escenario común en contextos bilingües noruegos.
- Prototipado de asistentes de voz para noruego: aunque no se recomienda para producción, el modelo puede integrarse en pruebas de concepto de asistentes que requieran transcripción de voz en noruego con estilos verbatim u optimizado para lectura.
- Análisis de grabaciones de corpus orales: con el helper de inferencia y soporte para vLLM, se puede procesar lotes de audio de corpus como NB Tale para extraer transcripciones y analizar patrones lingüísticos.
- Desarrollo de pipelines de evaluación ASR: el modelo puede servir como componente en pipelines internos de evaluación de calidad de transcripción, comparando estilos y etiquetas en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el helper carga el modelo en bfloat16 en `cuda:0`, lo que requiere una GPU NVIDIA compatible con bfloat16.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU CUDA-capable con soporte para bfloat16.
- Si cabe en consumer GPU: no disponible; no se establece un requisito mínimo de memoria GPU en la información proporcionada.
- Opciones de despliegue: Transformers (helper `inference.py`) o vLLM offline a través del helper suministrado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nordlyd Qwen 1.7b (dec26preview) | 2.038.052.480 | No disponible | nb, nn, en | Apache 2.0 | Preview público en HF |
| Nordlyd Qwen 0.6b (dec26preview) | 0.6b (según autor) | No disponible | nb, nn, en | Apache 2.0 | Preview público en HF |
| Qwen3-ASR-1.7B-custom-tokenizer (base) | No disponible | No disponible | No disponible | No disponible | Checkpoint base en HF |

No se dispone de datos de rendimiento comparativo (WER u otras métricas) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo preview: destinado exclusivamente a investigación interna, experimentación y evaluación; no debe usarse en producción.
- Puede repetir texto, omitir palabras y reconocer incorrectamente nombres propios.
- El cambio de idioma natural dentro de una frase (code-switching) es experimental y puede no funcionar de forma fiable.
- No se han publicado evaluaciones suficientes para uso en producción; el autor recomienda esperar a una versión estable.
- Se desaconseja publicar aplicaciones o desplegar servicios públicos o comerciales basados en este preview, aunque la licencia Apache 2.0 no restringe legalmente esos derechos.
- No se especifican sesgos conocidos en la información disponible.
- Riesgo de alucinación en transcripciones no cuantificado en la información disponible.
- Limitaciones de contexto o idioma: solo noruego (nb, nn) e inglés (en); no se especifica la longitud máxima de audio soportada.
- Las marcas de tiempo por palabra requieren un alineador forzado noruego separado, no incluido en el modelo.
- No se establece compatibilidad con CPU ni Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen1.7b-dec26preview
- Modelo base: https://huggingface.co/NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer
- Modelo hermano 0.6b: https://huggingface.co/NbAiLab/nordlyd-asr-qwen0.6b-dec26preview
- Demo interactiva: https://ai.nb.no/asr-demo
- Guía de entorno Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR#environment-setup
- NB Tale en Språkbanken: https://www.nb.no/sprakbanken/ressurskatalog/oai-nb-no-sbr-31/
- PyTorch: https://pytorch.org/get-started/locally/
