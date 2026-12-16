# edwixx/realtime1-nano-0.9b-omni

## Resumen

Realtime1-Nano-0.9B-Omni es un modelo multimodal compacto de tipo "omni" (audio + vision + texto) desarrollado por el usuario edwixx sobre el backbone Qwen/Qwen3.5-0.8B. Está orientado a agentes de voz en tiempo real ejecutados en dispositivo (edge), incluyendo móviles con 8 GB de RAM como el iPhone 17. El modelo combina el backbone híbrido de Qwen3.5-0.8B con un encoder de audio causal en streaming y un detector de turno (turn detector) empaquetado aparte.

El modelo suma al backbone un encoder de audio causal de 44,35M de parámetros que procesa audio a 16 kHz en ventana deslizante de unos 20 segundos sin mirar al futuro, y un detector de fin de turno / barge-in de 45M de parámetros. El conjunto declara unos 900M de parámetros totales (852.985.920 en metadatos del Hub) y un peso aproximado de 500 MB en cuantización de 4 bits. Su relevancia radica en ser una propuesta de inferencia omni en streaming con huella mínima para dispositivos de consumo, aunque con muy poca validación pública (0 descargas, 0 likes) y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida lineal + atención completa (Qwen3.5-0.8B: 24 capas = 18 Gated DeltaNet + 6 full attention) con encoder de audio causal y detector de turno |
| Parametros totales | 852.985.920 (metadatos Hub); ~900M según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262k tokens (backbone Qwen3.5-0.8B); ventana de audio deslizante ~20 s |
| Tipos de cuantizacion | 4-bit (MLX / CoreML / GGUF) según model card; otros no disponibles |
| Idiomas soportados | no disponible |
| Licencia | fish-audio-community-license-1.1 (etiquetada como "other") |
| Formato de pesos | safetensors (repo 1,9 GB); GGUF/MLX/CoreML mencionados como destino de cuantización |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-0.8B con arquitectura híbrida de 24 capas: 18 capas Gated DeltaNet (atención lineal recurrente) y 6 capas de atención completa, con contexto declarado de 262k tokens. Se conservan intactos el encoder de visión (`model.visual`) y la cabeza de Multi-Token Prediction (MTP). Sobre ese backbone se añade un encoder de audio causal de 44,35M de parámetros con frontend log-mel de 128 bins a 16 kHz, que produce aproximadamente 12,5–13 tokens de audio por segundo, sin lookahead futuro y con ventana deslizante de solo pasado de unos 20 segundos para inferencia incremental en streaming.

Adicionalmente se distribuye un detector de turno causal (`realtime1_nano_atd.safetensors`, 45M de parámetros) para detección de fin de turno y barge-in en streaming. La model card no especifica número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF, DPO u otro método de alineamiento. Tampoco se detalla el procedimiento de adaptación del encoder de audio ni los datos usados para entrenar el detector de turno.

## Capacidades

- Generación de texto y razonamiento sobre el backbone Qwen3.5-0.8B.
- Comprensión de audio en streaming con encoder causal (audio-text-to-text como pipeline declarado).
- Capacidades de visión heredadas del encoder `model.visual` del backbone.
- Detección de fin de turno y barge-in en tiempo real mediante el módulo ATD de 45M.
- Inferencia incremental con ventana deslizante de ~20 s de audio.
- Soporte de Multi-Token Prediction (cabeza MTP preservada) para decodificación acelerada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de voz en dispositivo móvil: el modelo está diseñado para ejecutarse en iPhone 17 (8 GB de RAM) con ~500 MB en 4-bit, gestionando conversaciones de voz en tiempo real con detección de fin de turno integrada.
- Asistentes de voz con barge-in: el detector ATD de 45M permite interrumpir al asistente mientras habla, requisito habitual en interfaces conversacionales manos libres.
- Transcripción y comprensión de audio en streaming: el encoder causal con ~12,5–13 tokens/s y ventana de 20 s permite procesar flujo continuo sin esperar al final de la frase.
- Análisis multimodal en edge (audio + imagen + texto): el encoder de visión heredado permite tareas como descripción de escenas con comentario de voz en dispositivos sin GPU dedicada.
- Prototipado de pipelines de voz con contexto largo: el backbone soporta 262k tokens de contexto, útil para mantener historial extenso de conversación o documentos de referencia en el prompt.
- Investigación en decodificación especulativa con MTP: la cabeza Multi-Token Prediction preservada permite experimentar con decodificación acelerada en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~500 MB en cuantización de 4 bits según la model card; en precisión completa (safetensors, 1,9 GB de repo) se requiere aproximadamente 2 GB de memoria para pesos.
- GPU recomendadas: no disponibles; el modelo está orientado a dispositivos edge (iPhone 17 con 8 GB de RAM) más que a GPU de servidor.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2–4 GB de VRAM disponibles en cuantizaciones bajas.
- Opciones de despliegue: MLX, CoreML y GGUF son los formatos mencionados en la model card; no se mencionan vLLM, TGI, Ollama ni llama.cpp explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-0.8B (mismo backbone, sin encoder de audio ni detector de turno), pero no se han publicado métricas que permitan comparar rendimiento.

## Limitaciones y advertencias

- Licencia fish-audio-community-license-1.1: es una licencia comunitaria con restricciones; debe revisarse antes de cualquier uso comercial.
- Modelo con 0 descargas y 0 likes en el Hub: no hay evidencia pública de validación ni de uso en producción.
- No se han publicado benchmarks ni evaluación cuantitativa de calidad.
- Idiomas soportados no declarados: el comportamiento multilingüe es desconocido.
- Ventana de audio limitada a ~20 s en streaming: conversaciones más largas dependen del contexto del backbone, no del encoder.
- Riesgo de alucinación inherente a modelos de ~900M parámetros; no hay evaluación publicada de fidelidad.
- La model card no documenta datos de entrenamiento ni método de alineamiento, lo que dificulta evaluar sesgos.
- El detector de turno y el encoder de audio se distribuyen como archivos safetensors separados; su integración con el backbone no está documentada en detalle.

## Enlaces

- Hugging Face: https://huggingface.co/edwixx/realtime1-nano-0.9b-omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
