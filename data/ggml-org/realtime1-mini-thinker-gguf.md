# ggml-org/Realtime1-Mini-Thinker-GGUF

## Resumen

Realtime1-Mini-Thinker-GGUF es la conversión a formato GGUF del modelo fishaudio/realtime1-mini-thinker, un modelo de tipo "thinker" con arquitectura MoE (mixture of experts) de aproximadamente 34.700 millones de parámetros totales y unos 3.000 millones activos, diseñado para recibir audio en streaming y generar texto. La conversión la mantiene ggml-org, el mismo equipo detrás de llama.cpp, y está pensada para ejecutarse directamente con `llama-server` mediante el endpoint WebSocket `/v1/realtime`.

El modelo resuelve el problema de la comprensión de audio en tiempo real con un coste computacional reducido gracias a su naturaleza MoE: solo activa una fracción pequeña de parámetros por token, lo que facilita el despliegue en entornos de producción con latencia baja. El audio de entrada se codifica en bloques de 1 segundo en PCM16 mono a 16 kHz, y el modelo produce únicamente texto (no genera audio).

Es relevante ahora porque combina tres piezas habituales en pipelines de voz modernos: un "thinker" MoE eficiente, una torre de audio causal (mmproj) y una cabeza MTP (multi-token prediction) para decodificación especulativa. La licencia Fish Audio Community License 1.1 restringe servicios alojados y uso comercial por encima de un umbral de ingresos, lo que condiciona su adopción en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de audio causal y cabeza MTP; detalles internos no disponibles |
| Parámetros totales | 34.676.863.616 (~34,7B) |
| Parámetros activos | ~3B (según la model card: "35B total / 3B active MoE thinker") |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (Q4_K_M disponible; Q4_K_M mantiene output, shared expert, attention y SSM en Q8_0); resto de cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Fish Audio Community License 1.1 (restrictiva para servicios alojados y uso comercial sobre umbral de ingresos) |
| Formato de pesos | GGUF (safetensors del modelo base en fishaudio/realtime1-mini-thinker) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "35B total / 3B active MoE thinker" con streaming de audio de entrada y texto de salida. La arquitectura combina una torre de audio causal (almacenada en el archivo mmproj, que debe usarse junto al modelo principal) con un backbone MoE. La mención en la descripción de cuantización a "output, shared expert, attention and SSM tensors" sugiere la presencia de capas SSM (state space model) además de atención, lo que apunta a una arquitectura híbrida, aunque la model card no detalla la proporción ni el diseño exacto.

El audio se codifica en bloques de 1 segundo en PCM16 mono a 16 kHz y se sirve a través del endpoint WebSocket `/v1/realtime` de `llama-server`. El repositorio incluye archivos `mtp-*.gguf` que contienen una cabeza MTP de 1 capa para decodificación especulativa, separada del modelo principal (se excluye con `--no-mtp`). No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. El modelo base es fishaudio/realtime1-mini-thinker, y la conversión a GGUF se realiza automáticamente con ggml-org/convert.

## Capacidades

- Comprensión de audio en streaming (audio-text-to-text): recibe PCM16 mono a 16 kHz en bloques de 1 segundo y produce texto.
- Generación de texto conversacional (tag "conversational").
- Decodificación especulativa mediante cabeza MTP de 1 capa incluida en archivos `mtp-*.gguf`.
- Integración con el endpoint `/v1/realtime` de `llama-server` (compatible con endpoints).
- No genera audio: el modelo es solo "thinker"; el detector de turnos (fishaudio/realtime1-mini-atd) y el modelo TTS en streaming son piezas separadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "thinking" explícito: no disponible (el nombre "Thinker" indica su rol en el pipeline, no un modo de razonamiento documentado).

## Casos de uso

- Transcripción y comprensión de voz en tiempo real: el modelo recibe audio en bloques de 1 segundo a través del WebSocket `/v1/realtime`, lo que permite transcribir y comprender conversaciones con latencia baja en aplicaciones de subtitulado o asistentes de voz.
- Asistentes conversacionales por voz: combinado con un detector de turnos (realtime1-mini-atd) y un TTS en streaming, forma el "cerebro" de un asistente que escucha, razona y responde; la eficiencia MoE (3B activos) reduce el coste por token.
- Atención al cliente telefónica: el modelo puede procesar llamadas en streaming y generar respuestas de texto que un TTS convierte en voz, con la ventaja de que el MoE mantiene el coste de inferencia contenido en despliegues con muchas llamadas concurrentes.
- Análisis de reuniones y notas en directo: el streaming en bloques de 1 segundo permite generar resúmenes o extraer acciones mientras transcurre la reunión, sin necesidad de esperar a la grabación completa.
- Pipelines de accesibilidad: generación de subtítulos o descripciones textuales en directo para personas con discapacidad auditiva, usando `llama-server` como backend y el endpoint realtime.
- Investigación en modelos de voz: la disponibilidad de GGUF cuantizado (Q4_K_M con tensores críticos en Q8_0) y de la cabeza MTP permite experimentar con decodificación especulativa y comparar latencias en hardware de consumo.
- Moderación de contenido en audio: clasificación y comprensión de audio en streaming para detectar contenido inapropiado en plataformas de voz, aprovechando la ventana de 1 segundo por bloque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 135,7 GB, pero incluye múltiples cuantizaciones y archivos MTP; la variante Q4_K_M de un modelo de ~34,7B parámetros suele situarse en torno a 20 GB, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; con Q4_K_M y ~20 GB estimados sería viable en GPUs de 24 GB (RTX 3090/4090) si la estimación se confirma, pero no hay dato oficial.
- Opciones de despliegue: `llama-server -hf ggml-org/Realtime1-Mini-Thinker-GGUF` (requiere una build de llama.cpp que incluya el PR https://github.com/ggml-org/llama.cpp/pull/34738). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (audio-text-to-text en streaming con MoE) ni datos de rendimiento para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Licencia Fish Audio Community License 1.1: restringe servicios alojados y uso comercial por encima de un umbral de ingresos; revisar el enlace de licencia antes de usar en producción.
- El modelo no genera audio: requiere un TTS en streaming separado y un detector de turnos (fishaudio/realtime1-mini-atd) para un pipeline de voz completo.
- Requiere una build específica de llama.cpp con el PR 34738; versiones anteriores no funcionarán.
- El archivo mmproj (torre de audio causal) debe usarse junto al modelo principal; no es opcional.
- Los archivos `mtp-*.gguf` son la cabeza MTP de 1 capa para decodificación especulativa y deben excluirse del modelo principal con `--no-mtp`.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación ni longitud de contexto; en producción conviene validar estos aspectos empíricamente.
- Modelo recién creado (0 descargas, 0 likes en el momento de la consulta): ecosistema y documentación limitados.
- El nombre "Thinker" indica su rol en el pipeline, no un modo de razonamiento documentado; no asumir capacidades de reasoning extendido.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ggml-org/Realtime1-Mini-Thinker-GGUF
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- Detector de turnos companion: https://huggingface.co/fishaudio/realtime1-mini-atd
- Herramienta de conversión: https://github.com/ggml-org/convert
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/34738
