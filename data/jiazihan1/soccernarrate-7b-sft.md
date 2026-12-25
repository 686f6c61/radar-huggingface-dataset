# JiaZihan1/SoccerNarrate-7B-SFT

## Resumen

SoccerNarrate-7B-SFT es un checkpoint de ajuste supervisado (SFT) para la generación de comentarios de fútbol en streaming a partir de vídeo completo sin recortes. Lo desarrolla el grupo MCG-NJU (Universidad de Nankín) y forma parte del trabajo "SoccerNarrate: Event-Grounded Streaming Soccer Commentary with Macro-Window Preference Alignment", aceptado en NeurIPS 2026. El modelo se inicializa desde Qwen2.5-VL-7B-Instruct y se afina sobre el conjunto de datos SoccerNarrate-Data para emitir narración en inglés sincronizada con los eventos de un partido.

El modelo resuelve un problema concreto: la generación de comentarios de fútbol en tiempo real sobre vídeo largo, donde el modelo debe mantener un cursor de palabras y un estado de caché KV a lo largo de turnos de streaming, anclando cada fragmento narrativo a eventos del partido. Con 8.292.166.656 parámetros (aproximadamente 8,3 mil millones) y una ventana de contexto heredada de Qwen2.5-VL-7B-Instruct, está pensado para procesar partidos completos en formato `.mkv` o `.mp4`.

Su relevancia radica en que sirve como línea base SFT y checkpoint de referencia para el entrenamiento MWPA/DPO del modelo completo SoccerNarrate-7B, y en que publica una evaluación específica sobre 45 partidos completos (SoccerNarrate-Eval) con métricas de recall, precisión y F1 a nivel de clase y global. La versión `main` fue reentrenada para corregir solapamiento del cursor de palabras en los límites de turno, la propiedad de RoPE y el plegado del historial de caché KV en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2.5-VL) con streaming de vídeo |
| Parametros totales | 8.292.166.656 (~8,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal de visión-lenguaje, y se somete a un ajuste supervisado (SFT) sobre datos de comentario de fútbol en streaming. La innovación técnica principal del proyecto es el mecanismo de streaming: el modelo procesa vídeo largo manteniendo un cursor de palabras y un historial de caché KV que se pliega entre turnos, de modo que cada turno de generación continúa la narración anterior sin reiniciar el contexto. La versión `main` corrige tres defectos del checkpoint original: el solapamiento del cursor de palabras en los límites de turno, la propiedad de RoPE y el plegado del historial de caché KV.

El entrenamiento se realizó sobre el dataset JiaZihan1/SoccerNarrate-Data, con anotaciones ancladas a eventos del partido. El modelo no incluye Macro-Window Preference Alignment (MWPA); esa etapa de alineación por preferencias (DPO) se aplica en el checkpoint completo JiaZihan1/SoccerNarrate-7B. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas adicionales de RLHF.

## Capacidades

- Generación de texto descriptivo en inglés a partir de vídeo de fútbol en streaming.
- Comprensión de vídeo largo sin recortes (partidos completos en `.mkv` o `.mp4`).
- Narración anclada a eventos del partido (event-grounded commentary).
- Generación de subtítulos en formato WebVTT (`.vtt`) mediante el script de inferencia del repositorio.
- Procesamiento multimodal imagen-texto y vídeo-texto (pipeline `video-text-to-text`).
- Compatibilidad con `text-generation-inference` y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Narración automática de partidos completos: el modelo procesa un vídeo `.mkv` o `.mp4` sin recortar y genera un archivo `.vtt` con comentarios sincronizados, gracias al mecanismo de streaming con cursor de palabras y caché KV plegada entre turnos.
- Generación de subtítulos accesibles para retransmisiones: se puede integrar en un pipeline de postproducción para producir subtítulos descriptivos en inglés de partidos de fútbol.
- Análisis deportivo asistido: el modelo ancla la narración a eventos del partido, lo que permite extraer descripciones estructuradas de jugadas y momentos clave para herramientas de análisis táctico.
- Investigación en vídeo-lenguaje de largo horizonte: sirve como línea base SFT reproducible para comparar métodos de streaming y alineación por preferencias sobre SoccerNarrate-Eval.
- Entrenamiento de modelos derivados: al ser el checkpoint de referencia para MWPA/DPO, se usa como punto de partida para afinar el modelo completo SoccerNarrate-7B.
- Prototipado de comentaristas virtuales: integrado vía `text-generation-inference` o endpoints compatibles, puede alimentar demos de retransmisión con narración generada en inglés.
- Evaluación comparativa de modelos de vídeo-lenguaje: sus métricas publicadas sobre 45 partidos completos permiten comparar variantes de arquitectura o entrenamiento en la misma tarea.

## Benchmarks y rendimiento

Resultados publicados en SoccerNarrate-Eval (45 partidos completos):

| Modelo | Class Recall | Overall Recall | Class Precision | Overall Precision | Class F1 | Overall F1 |
|---|---|---|---|---|---|---|
| SoccerNarrate-7B-SFT | 34,6 | 30,3 | 31,5 | 42,3 | 30,0 | 35,3 |
| SoccerNarrate-7B (MWPA) | 71,8 | 61,3 | 38,5 | 48,8 | 46,9 | 54,4 |

La comparación muestra que la etapa MWPA/DPO del modelo completo mejora de forma sustancial todas las métricas respecto al checkpoint SFT, especialmente el recall de clase (de 34,6 a 71,8) y el F1 global (de 35,3 a 54,4). No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8,3 B de parámetros en precisión completa (fp16/bf16) se sitúa en torno a 16-17 GB de pesos, más el coste de procesar vídeo y la caché KV de streaming.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de 24 GB o superiores en fp16, y en GPUs de consumo de 12-16 GB con cuantización (aunque no se documentan tipos de cuantización).
- Cabe en GPU de consumo: no confirmado en la información disponible; depende de la cuantización y de la longitud del vídeo procesado.
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles; el repositorio de GitHub proporciona un script de inferencia de streaming (`streaming-vlm/streaming_vlm/inference/inference.py`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall F1 en SoccerNarrate-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoccerNarrate-7B-SFT | ~8,3 B | no disponible | 35,3 | MIT | Hugging Face |
| SoccerNarrate-7B (MWPA) | ~8,3 B | no disponible | 54,4 | MIT | Hugging Face |
| Qwen2.5-VL-7B-Instruct (modelo base) | ~8,3 B | no disponible | no evaluado en la informacion | no disponible en la informacion | Hugging Face |

La única comparación directa publicada es frente al checkpoint MWPA del mismo proyecto. No se dispone de comparativas con otros modelos de narración deportiva en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre datos de fútbol en inglés, puede reflejar sesgos del dataset SoccerNarrate-Data.
- Riesgo de alucinación: como modelo generativo de lenguaje, puede producir descripciones no sustentadas en el vídeo; las métricas de precisión de clase (31,5 en SFT) indican una tasa relevante de eventos mal identificados.
- Limitaciones de contexto o idioma: solo soporta inglés (`en`); la longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; debe verificarse el cumplimiento de las licencias de los datos de entrenamiento y del modelo base Qwen2.5-VL-7B-Instruct.
- Caveats para producción: el checkpoint SFT es una línea base y su rendimiento es notablemente inferior al del modelo MWPA (Overall F1 35,3 frente a 54,4); para despliegues reales conviene evaluar el checkpoint completo. La inferencia requiere el entorno y el script específicos del repositorio para el streaming de vídeo largo, y el repo ocupa 33,2 GB.
- El checkpoint `main` fue reentrenado respecto a la versión original de NeurIPS 2026 (archivada en la revisión `v1.0-original`); los resultados pueden diferir entre revisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JiaZihan1/SoccerNarrate-7B-SFT
- Checkpoint MWPA completo: https://huggingface.co/JiaZihan1/SoccerNarrate-7B
- Dataset: https://huggingface.co/datasets/JiaZihan1/SoccerNarrate-Data
- Paper (arXiv): https://arxiv.org/abs/2611.32153
- Página del proyecto: https://mcg-nju.github.io/SoccerNarrate/
- Código: https://github.com/MCG-NJU/SoccerNarrate
- Colección: https://huggingface.co/collections/MCG-NJU/soccernarrate-6b03e5ec4b39ad06088131d2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Revisión original del checkpoint: https://huggingface.co/JiaZihan1/SoccerNarrate-7B-SFT/tree/v1.0-original
