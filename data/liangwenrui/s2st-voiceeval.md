# liangwenrui/S2ST-VoiceEval

## Resumen

S2ST-VoiceEval es un modelo de clasificación de audio desarrollado por Wenrui Liang y colaboradores (equipo vinculado a QwenAudio/FunResearch) que evalúa la preservación de la voz del hablante en tareas de traducción de voz a voz (speech-to-speech translation, S2ST). El modelo estima la similitud entre la voz original y la voz traducida mediante una puntuación coseno, sin necesidad de disponer de una referencia en el idioma destino, lo que resuelve un problema habitual en la evaluación de sistemas S2ST: la falta de grabaciones de referencia del mismo hablante en el idioma de salida.

Está construido sobre WavLM-Large e implementa el método BIA+ALA+Rank descrito en el artículo "Cross-Lingual Voice-Preservation Evaluation in Speech-to-Speech Translation" (arXiv:2612.14337). Cuenta con aproximadamente 324 millones de parámetros en formato safetensors y está orientado a la evaluación automática de calidad de voz en pipelines de traducción simultánea o diferida. Su relevancia actual radica en que proporciona una métrica objetiva y reproducible para comparar sistemas S2ST en contextos multilingües (chino-inglés, principalmente), un área donde las métricas tradicionales como MOS requieren anotación humana costosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-Large (transformer encoder para audio) con cabecera de decisión BIA+ALA+Rank |
| Parametros totales | 323.879.961 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | cc-by-sa-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en WavLM-Large, un encoder transformer preentrenado para representaciones de audio con enmascaramiento predictivo y modelado de voz, adaptado aquí como extractor de embeddings de hablante. Sobre esas representaciones se aplica la metodología BIA+ALA+Rank (descrita en el paper asociado), que combina componentes de agregación de información biométrica y de hablante (BIA), agregación a nivel de audio (ALA) y una etapa de ranking para producir una puntuación de similitud coseno entre la voz de referencia y la voz candidata.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. El modelo deriva del modelo de verificación de hablante de Microsoft WavLM (UniSpeech), cuyos términos upstream se documentan en NOTICE.md y UPSTREAM_LICENSE del repositorio.

## Capacidades

- Evaluación de similitud de voz entre dos clips de audio (referencia y candidato) mediante puntuación coseno.
- Estimación de preservación de identidad del hablante en traducción de voz a voz sin referencia en el idioma destino.
- Clasificación de audio orientada a tareas de verificación de hablante.
- Soporte para audio en chino (zh) e inglés (en).
- Funciona como modelo de decisión (decision-model) dentro de un pipeline de evaluación, no como generador de texto ni de audio.
- Integración con el paquete complementario S2ST-VoiceEval mediante CLI (`s2st-voiceeval score`).
- No dispone de tool calling, capacidades de agente ni modo de razonamiento extendido.

## Casos de uso

- Evaluación automática de sistemas S2ST: el modelo permite puntuar la similitud de voz entre el audio fuente y el audio traducido en pipelines de traducción de voz, sustituyendo evaluaciones humanas costosas por una métrica coseno reproducible.
- Control de calidad en producción de doblaje automático: integrado en un pipeline de CI/CD, puede marcar automáticamente traducciones cuya voz resultante se aleje demasiado de la voz original y activar revisiones manuales.
- Comparación de modelos de traducción de voz: sirve para contrastar distintos sistemas S2ST (por ejemplo, variantes de modelos de voz a voz) usando una métrica objetiva común de preservación de hablante.
- Investigación en clonación de voz multilingüe: permite medir cuánto se preserva la identidad del hablante cuando se sintetiza su voz en otro idioma, un caso frecuente en estudios de transferencia de voz entre chino e inglés.
- Filtrado de datos de entrenamiento: en la construcción de datasets de voz traducida, el modelo puede descartar muestras donde la voz del hablante no se conserve adecuadamente.
- Monitorización de deriva en servicios de traducción simultánea: al puntuar continuamente pares de audio, permite detectar degradaciones en la calidad de preservación de voz a lo largo del tiempo.
- Benchmarking académico: como métrica complementaria a MOS o WER en publicaciones sobre S2ST, especialmente cuando no existen referencias en el idioma destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 324 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 1,3 GB solo para pesos; en fp16/bf16 alrededor de 650 MB, más el overhead de activaciones y del procesamiento de audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva para inferencia en fp16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales (RTX 20/30/40 series, incluso integradas con suficiente memoria).
- Opciones de despliegue: el modelo se distribuye como safetensors y se usa a través del paquete S2ST-VoiceEval; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje, no a este tipo de clasificador de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S2ST-VoiceEval | 323,9 M | no disponible | Similitud de hablante en S2ST | CC BY-SA 3.0 | Hugging Face |
| WavLM-Large (speaker verification, Microsoft) | ~317 M | no disponible | Verificación de hablante | Licencia upstream (ver UniSpeech) | GitHub UniSpeech |
| WavLM-Base+ | ~94 M | no disponible | Representaciones de audio / hablante | Licencia upstream | GitHub UniSpeech |

El modelo se diferencia de los WavLM estándar en que incorpora la metodología BIA+ALA+Rank específicamente diseñada para evaluar preservación de voz en traducción cruzada de idiomas, mientras que los WavLM de verificación de hablante están orientados a comparar voces dentro de un mismo idioma.

## Limitaciones y advertencias

- Modelo especializado en evaluación de similitud de voz: no genera texto ni audio, por lo que no debe emplearse como modelo generativo.
- Idiomas soportados limitados a chino e inglés según los metadatos; su comportamiento en otros idiomas no está documentado.
- Riesgo de sesgo derivado del modelo base WavLM y de los datos de entrenamiento no especificados en la información disponible.
- La puntuación coseno es una métrica proxy de preservación de voz; no captura otros aspectos de calidad como naturalidad, prosodia o inteligibilidad.
- Licencia CC BY-SA 3.0: permite uso comercial pero exige atribución y compartir derivados bajo la misma licencia; además, los términos upstream de WavLM (UniSpeech) pueden imponer condiciones adicionales que deben revisarse en NOTICE.md y UPSTREAM_LICENSE.
- El repositorio tiene pocas descargas (34) y un solo like en el momento de la consulta, lo que sugiere un modelo reciente y poco validado por la comunidad.
- No se documentan requisitos de longitud de audio ni comportamiento con clips muy cortos o con ruido.
- Al ser un modelo de evaluación, no debe usarse para tomar decisiones sobre personas ni para identificación biométrica en producción sin las salvaguardas correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/liangwenrui/S2ST-VoiceEval
- Paper (arXiv): https://arxiv.org/abs/2612.14337
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.14337
- Repositorio GitHub (FunResearch/S2ST-VoiceEval): https://github.com/QwenAudio/FunResearch/tree/main/S2ST-VoiceEval
- WavLM speaker model (Microsoft UniSpeech): https://github.com/microsoft/UniSpeech/tree/main/downstreams/speaker_verification
