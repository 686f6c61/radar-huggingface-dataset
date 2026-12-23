# JiaZihan1/SoccerNarrate-7B

## Resumen

SoccerNarrate-7B es un modelo multimodal de generación de comentarios deportivos en tiempo real especializado en fútbol, desarrollado por JiaZihan1 (con afiliación al grupo MCG-NJU). Se construye mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen2.5-VL-7B-Instruct con el dataset SoccerNarrate-Data, seguido de una etapa de alineación de preferencias denominada Macro-Window Preference Alignment (MWPA) basada en DPO. Está asociado a la publicación NeurIPS 2026 "SoccerNarrate: Event-Grounded Streaming Soccer Commentary with Macro-Window Preference Alignment" (arXiv:2611.32153).

El modelo resuelve el problema de generar narración deportiva continua, anclada a eventos y con baja latencia a partir de vídeo sin recortar de partidos completos. Su relevancia radica en que mantiene inferencia en streaming a 2 FPS con latencia inferior a 0,3 s por respuesta sobre una NVIDIA H100, algo poco habitual en modelos de visión-lenguaje de 7B orientados a vídeo largo.

Cuenta con 8.292.166.656 parámetros (aproximadamente 8,3B), se distribuye en formato safetensors bajo licencia MIT y está orientado exclusivamente al idioma inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (base Qwen2.5-VL-7B-Instruct) |
| Parámetros totales | 8.292.166.656 (~8,3B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo publica safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa entradas de imagen/vídeo y texto. Sobre esa base se aplica un ajuste fino supervisado (SFT) con el dataset SoccerNarrate-Data para la tarea de comentario de fútbol en streaming. Posteriormente se realiza una etapa de alineación de preferencias mediante Macro-Window Preference Alignment (MWPA), una variante de DPO que opera sobre ventanas macro de eventos, usando probabilidades logarítmicas de preferencia sin normalizar y un ancla NLL (NLL_WEIGHT=0.5) para estabilizar el entrenamiento.

El checkpoint `main` es una versión reentrenada que corrige el solapamiento del cursor de palabras en los límites de turno del SFT, el plegado del historial de la caché KV en streaming y limita la penalización por repetición al turno actual. Se entrenó sobre el split limpio `dpo_cross_event_15s.jsonl`. La innovación técnica destacable es la preservación de inferencia en streaming a 2 FPS con latencia inferior a 0,3 s por respuesta en una H100, gracias a la gestión de caché KV en flujo continuo.

## Capacidades

- Generación de comentario deportivo en streaming a partir de vídeo de partidos completos sin recortar.
- Comprensión de vídeo de larga duración con procesamiento a 2 FPS.
- Anclaje a eventos (event-grounded) con 14 clases de eventos evaluadas en SoccerNarrate-Eval.
- Generación de subtítulos en formato VTT mediante el pipeline de inferencia oficial.
- Procesamiento multimodal imagen-texto y vídeo-texto (pipeline `video-text-to-text`).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Narración automática de partidos en directo: el modelo procesa vídeo sin recortar y genera comentario continuo a 2 FPS con latencia inferior a 0,3 s, adecuado para retransmisiones en directo o generación de subtítulos accesibles.
- Generación de subtítulos VTT para archivos de partidos: el pipeline oficial emite directamente un archivo `.vtt` a partir de un `.mkv`/`.mp4` completo, útil para archivos deportivos y plataformas de vídeo.
- Análisis post-partido asistido: al cubrir partidos completos sin recortar, permite revisar eventos y generar resúmenes narrados de encuentros almacenados.
- Accesibilidad para personas con discapacidad auditiva: la narración en inglés con anclaje a eventos puede alimentar servicios de subtitulado automático en plataformas deportivas.
- Investigación en vídeo-lenguaje de larga duración: como checkpoint de referencia NeurIPS 2026 con dataset y código públicos, sirve de base para experimentos de streaming y alineación de preferencias.
- Integración en pipelines de producción de contenido deportivo: la licencia MIT y el formato safetensors con transformers facilitan su despliegue en infraestructura propia para generación de clips narrados.

## Benchmarks y rendimiento

Resultados en SoccerNarrate-Eval (45 partidos completos, 14 clases, juez Qwen3-235B):

| Modelo | Class Recall | Overall Recall | Class Precision | Overall Precision | Class F1 | Overall F1 |
|---|---|---|---|---|---|---|
| SoccerNarrate-7B-SFT | 34,6 | 30,3 | 31,5 | 42,3 | 30,0 | 35,3 |
| SoccerNarrate-7B (v1.0-original) | 71,8 | 61,3 | 38,5 | 48,8 | 46,9 | 54,4 |
| SoccerNarrate-7B (Retrained, `main`) | 69,6 | 64,6 | 34,9 | 48,7 | 42,5 | 55,5 |

Métricas adicionales del checkpoint reentrenado frente al original:

| Versión | Adj. Word Repeat | Missing-Space Collapses |
|---|---|---|
| v1.0-original | 90,5% | 13 / 90 mitades |
| Retrained (`main`) | 0,07% | 0 / 90 mitades |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~8,3B parámetros en safetensors (repo de 33,2 GB, probablemente por múltiples revisiones), la inferencia en fp16 requiere del orden de 16-17 GB de VRAM más memoria para el procesamiento de vídeo.
- GPU recomendadas: NVIDIA H100 (latencia documentada inferior a 0,3 s por respuesta a 2 FPS).
- Cabe en GPU de consumo: no confirmado; en fp16 un modelo de ~8,3B con procesamiento de vídeo probablemente excede los 24 GB de una RTX 4090, por lo que se requeriría cuantización no documentada.
- Opciones de despliegue: transformers con el pipeline de streaming del repositorio GitHub oficial (`streaming-vlm/streaming_vlm/inference/inference.py`); compatible con text-generation-inference y endpoints según los tags del Hub. No se documentan soportes para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: inferior a 0,3 s por respuesta a 2 FPS en 1× NVIDIA H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoccerNarrate-7B | ~8,3B | no disponible | Overall F1 55,5 en SoccerNarrate-Eval | MIT | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | ~8,3B | no disponible | no disponible en SoccerNarrate-Eval | no disponible en la información | Hugging Face |
| SoccerNarrate-7B-SFT | ~8,3B | no disponible | Overall F1 35,3 en SoccerNarrate-Eval | MIT | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- Especializado exclusivamente en fútbol; su rendimiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación en la descripción de eventos no presentes en el vídeo; la precisión de clase (34,9 en el checkpoint reentrenado) es notablemente inferior al recall, lo que indica falsos positivos en la detección de eventos.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con vídeos de duración arbitraria.
- No se documentan tipos de cuantización ni soporte para motores de inferencia alternativos (vLLM, llama.cpp, Ollama), lo que limita opciones de despliegue en hardware de consumo.
- El checkpoint `main` difiere del camera-ready de NeurIPS 2026 (archivado en la revisión `v1.0-original`); conviene fijar la revisión en producción para reproducibilidad.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/JiaZihan1/SoccerNarrate-7B
- Paper: https://arxiv.org/abs/2611.32153
- Project Page: https://mcg-nju.github.io/SoccerNarrate/
- Código: https://github.com/MCG-NJU/SoccerNarrate
- Dataset: https://huggingface.co/datasets/JiaZihan1/SoccerNarrate-Data
- Collection: https://huggingface.co/collections/MCG-NJU/soccernarrate-6b03e5ec4b39ad06088131d2
- SFT Checkpoint: https://huggingface.co/JiaZihan1/SoccerNarrate-7B-SFT
- Revisión v1.0-original: https://huggingface.co/JiaZihan1/SoccerNarrate-7B/tree/v1.0-original
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
