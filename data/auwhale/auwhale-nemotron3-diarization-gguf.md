# AuWhale/auwhale-nemotron3-diarization-gguf

## Resumen

AuWhale Nemotron-3-Diarization GGUF es una conversión al formato GGUF (cuantización Q8_0) del modelo NVIDIA Nemotron-3-Diarization, orientada a la diarización de hablantes local con aceleración Metal en macOS. Lo publica el usuario AuWhale dentro del ecosistema de su propia aplicación de transcripción, y su función es asignar segmentos de audio a hablantes individuales (hasta 8 simultáneos) sin depender de servicios en la nube.

El modelo es un clasificador de audio de aproximadamente 99,26 millones de parámetros (según los pesos safetensors de referencia), lo que lo sitúa en la gama ligera y permite ejecutarlo en hardware de consumo, en particular en equipos Apple Silicon mediante Metal. No es un modelo generativo de texto: su pipeline es `audio-classification` y su salida es la etiqueta de hablante por tramo temporal, no transcripción literal.

Su relevancia actual radica en la demanda de pipelines de reuniones y transcripción totalmente locales y privados. Al estar empaquetado en GGUF Q8_0, se integra en herramientas tipo llama.cpp o en el propio runtime de AuWhale, y ofrece una alternativa cuantizada a los pesos originales de NVIDIA bajo la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de diarización de hablantes de NVIDIA, convertido a GGUF) |
| Parametros totales | 99.260.363 (~99,26 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única publicada en el repo) |
| Idiomas soportados | no disponible (la diarización es independiente del idioma en la práctica, pero no se documenta) |
| Licencia | other (NVIDIA Open Model License, según atribución de la model card) |
| Formato de pesos | GGUF (`Nemotron-3-Diarization.q8_0.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original de NVIDIA. Se sabe que es un modelo de diarización de hablantes (speaker diarization), tarea que combina segmentación de audio y agrupación de segmentos por identidad de hablante, con soporte de hasta 8 hablantes según la model card. El recuento de parámetros (~99 M) es coherente con un modelo acústico compacto tipo encoder de embeddings de hablante más un módulo de clustering, aunque esta composición no se confirma en la documentación.

No se han publicado en la información proporcionada datos sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni si hubo ajuste fino con RLHF o DPO (poco habitual en tareas de diarización). La conversión a GGUF Q8_0 la realiza AuWhale a partir de los pesos originales de NVIDIA, sin que se documenten cambios en el entrenamiento. El runtime de referencia es `nemo-speech` con backend Metal.

## Capacidades

- Diarización de hablantes: asigna tramos de audio a identidades de hablante, con soporte de hasta 8 hablantes.
- Procesamiento local en macOS con aceleración Metal sobre Apple Silicon.
- Integración en el pipeline de AuWhale para transcripción con etiquetado de hablante.
- Clasificación de audio (pipeline `audio-classification`).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidades multilingües: no documentadas explícitamente.

## Casos de uso

- Actas de reuniones en local: el modelo separa las intervenciones de hasta 8 participantes para que la transcripción resultante quede atribuida a cada persona, ejecutándose en un Mac sin enviar audio a la nube.
- Entrevistas y grupos focales: permite distinguir entrevistador y entrevistados en grabaciones de investigación, manteniendo la confidencialidad de los sujetos al procesar todo en el equipo.
- Subtitulado con etiqueta de hablante: en pipelines de vídeo, la diarización alimenta la generación de subtítulos del tipo "Hablante 1: ..." para podcasts o clases grabadas.
- Análisis de llamadas de atención al cliente: separa agente y cliente para métricas de tiempo de habla, solapamientos y turnos, sin salir del entorno local.
- Investigación en ciencias sociales y lingüística: segmentación de corpus orales multihablante en Apple Silicon, con coste cero de API y sin restricciones de cuota.
- Prototipado de aplicaciones de voz: integración en apps macOS mediante el runtime de AuWhale o llama.cpp-compatible para validar la diarización antes de escalar a infraestructura GPU.
- Archivística y transcripción de medios: etiquetado de fondos de audio históricos o periodísticos para búsqueda por hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: al tratarse de un modelo de ~99 M de parámetros en Q8_0, el peso ronda los 100 MB; la memoria necesaria es mínima (del orden de cientos de MB incluyendo buffers de audio).
- GPU recomendadas: no se documentan; el objetivo declarado es Apple Silicon (Metal). Cualquier GPU con soporte Metal (M1 en adelante) es el escenario previsto.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060/4060 o superiores) si el runtime lo soporta, aunque no se documenta compatibilidad CUDA.
- Opciones de despliegue: `nemo-speech` con backend Metal en macOS; el formato GGUF abre la puerta a runtimes compatibles, pero no se detallan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuWhale Nemotron-3-Diarization GGUF (este) | ~99,26 M | no disponible | Diarización de hablantes | NVIDIA Open Model License | GGUF en HF |
| NVIDIA Nemotron-3-Diarization (original) | ~99,26 M (referencia) | no disponible | Diarización de hablantes | NVIDIA Open Model License | Pesos originales en NVIDIA/HF |
| pyannote/speaker-diarization-3.1 | no disponible en la información | no disponible | Diarización de hablantes | no disponible en la información | HF |
| Whisper large-v3 (con diarización externa) | ~1,55 B | no disponible | Transcripción (no diarización nativa) | MIT/Apache según variante | HF |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia "other": se rige por la NVIDIA Open Model License, con posibles condiciones de uso comercial y de atribución que deben revisarse antes de desplegar en producción.
- Modelo de diarización, no de transcripción: no genera texto; requiere un ASR separado para obtener transcripciones.
- Límite de 8 hablantes documentado; el rendimiento con más hablantes o solapamientos fuertes no está validado.
- Solo se publica cuantización Q8_0; no hay variantes Q4/Q5 que reduzcan más el peso ni FP16 para comparar precisión.
- Repo con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Riesgo de confusión de hablantes en audio ruidoso, voces similares o cambios de turno rápidos (comportamiento esperable en diarización, no cuantificado aquí).
- Idiomas y sesgos: no documentados; no se puede afirmar robustez multilingüe.
- Fecha de creación del repo (2026-12-10) y ausencia de documentación técnica detallada: tratar con cautela en entornos críticos.
- No hay información sobre latencia ni throughput, lo que impide estimar costes de despliegue a escala.

## Enlaces

- Hugging Face: https://huggingface.co/AuWhale/auwhale-nemotron3-diarization-gguf
- Modelo original de referencia: NVIDIA Nemotron-3-Diarization (sin URL directa en la información proporcionada)
- Runtime mencionado: `nemo-speech` (sin URL en la información proporcionada)
- Licencia: NVIDIA Open Model License (sin URL en la información proporcionada)
