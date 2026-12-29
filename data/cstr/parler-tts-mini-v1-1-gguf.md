# cstr/parler-tts-mini-v1.1-GGUF

## Resumen

Parler TTS Mini v1.1 en formato GGUF es una conversión cuantizada del modelo de síntesis de voz `parler-tts/parler-tts-mini-v1.1`, publicada por el usuario cstr para su uso con el runtime C++ CrispASR. El modelo base es un TTS condicionado por prompt: se describe la voz deseada en lenguaje natural y el sistema genera habla que coincide con esa descripción. Está desarrollado originalmente por Parler (equipo de Hugging Face y colaboradores) y aquí redistribuido bajo licencia Apache 2.0.

La arquitectura combina tres componentes en un único fichero GGUF: un encoder T5 (flan-t5-large, 24 capas, unos 335M de parámetros), un decoder causal estilo MusicGen (24 capas, 9 codebooks, unos 300M de parámetros) que genera tokens de audio DAC de forma autorregresiva, y un codec DAC a 44 kHz (unos 75M de parámetros) que sintetiza la forma de onda final. En total, aproximadamente 710M de parámetros.

La relevancia actual reside en que permite ejecutar un TTS de calidad en entornos C++ ligeros sin depender de PyTorch, con variantes que van desde 817 MB (Q4_K) hasta 1,8 GB (F16), lo que facilita el despliegue en hardware modesto. La model card documenta además un incidente de cuantización corregido el 28 de diciembre de 2026 y advierte sobre obligaciones de divulgación de voz sintética conforme al artículo 50(4) del Reglamento de IA de la UE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida TTS: encoder T5 (flan-t5-large) + decoder causal estilo MusicGen + codec DAC 44 kHz |
| Parametros totales | ~710M (encoder T5 ~335M, decoder ~300M, codec DAC ~75M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (generacion limitada a ~30 s de audio por pasada, 2580 pasos AR a 44,1 kHz / hop 512) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K (encoder en Q4_K, decoder en Q8_0, codec DAC en F16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / ggml (un unico fichero incluye los tres componentes) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de tres etapas. Primero, un encoder T5 derivado de flan-t5-large (dimensión 1024, 16 cabezas, 24 capas, FFN con gated-GELU y sesgo posicional relativo) codifica la descripción textual de la voz —el parámetro `--instruct`—. Segundo, un decoder causal de inspiración MusicGen (dimensión 1024, 16 cabezas, 24 capas, codificación posicional sinusoidal) genera de forma autorregresiva tokens de audio sobre 9 codebooks. Tercero, un codec DAC (Descript Audio Codec) a 44 kHz, también con 9 codebooks de 1024 entradas, activaciones Snake y sobremuestreo 512x, reconstruye la forma de onda final.

Según la model card, el modelo se entrenó sobre LibriTTS-R y MLS, ambos derivados de grabaciones de LibriVox realizadas por narradores voluntarios reales, y con 34 hablantes caracterizados por nombre (por ejemplo Jon, Lea, Gary, Jenna, Mike, Laura) para favorecer la consistencia de hablante. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica de esta publicación concreta es la conversión a GGUF con el tokenizador BPE embebido (`parler.tokenizer.is_bpe=true`), el almacenamiento del codec DAC siempre en F16 (por su sensibilidad a la cuantización) y el mantenimiento del decoder en Q8_0 incluso en los ficheros más pequeños, dado que en 4 bits el modelo deja de producir palabras inteligibles.

## Capacidades

- S�ntesis de voz en inglés condicionada por descripción de voz en lenguaje natural (género, edad, tono, velocidad, entorno acústico).
- Generación de audio a 44,1 kHz con codec DAC.
- Control de características del hablante mediante prompt textual (`--instruct`), incluyendo entorno, tono y ritmo.
- Ejecución en C++ puro mediante CrispASR, con CLI (`crispasr`) y descarga automática (`--auto-download`).
- Herramienta de verificación por etapas (`crispasr-diff` contra referencia F32 en PyTorch).
- Utilidad de cuantización propia (`crispasr-quantize`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta otros idiomas distintos del inglés.
- No dispone de soporte de streaming: el audio se genera en una sola pasada.

## Casos de uso

- Narración de audiolibros en inglés: el modelo permite generar capítulos completos en segmentos de hasta ~30 s con una voz descrita de forma consistente, integrándose en pipelines por lotes con la CLI de CrispASR sin dependencias de Python.
- Locuciones para vídeos y demostraciones: la descripción de voz en `--instruct` permite ajustar tono, edad percibida y entorno (por ejemplo, "studio" o "quiet environment") para adaptarse al contenido sin reentrenar.
- Sistemas embebidos y aplicaciones C++ sin PyTorch: al ofrecer un único fichero GGUF de 817 MB (Q4_K) o 979 MB (Q8_0), se puede distribuir con aplicaciones nativas en escritorio y dispositivos con recursos limitados.
- Prototipado de asistentes de voz offline: sustituye la necesidad de un servicio TTS en la nube para demos donde la privacidad o la falta de conectividad son críticas, ejecutándose en CPU o GPU modestas.
- Evaluación y benchmarking de codecs de audio: el fichero de referencia `parler-mini-v1.1-ref.gguf` (286 KB) permite ejecutar `crispasr-diff` para comparar paso a paso las salidas cuantizadas frente a la referencia F32 en PyTorch.
- Generación de conjuntos de datos sintéticos para ASR: con una voz controlable y un tokenizador BPE verificado, se pueden crear clips etiquetados para entrenar o evaluar reconocedores en inglés (la model card reporta 7-9 errores en 330 palabras al releer con Whisper small).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni métricas TTS como MOS) en la información disponible. La model card sí aporta un dato empírico de inteligibilidad: al transcribir el audio generado con Whisper small se obtuvieron 9 errores en 330 palabras con `parler-tts-mini-v1.1-q4_k.gguf` y 7 errores con `parler-tts-mini-v1.1-q8_0.gguf`.

| Variante | Palabras evaluadas | Errores (Whisper small) | Tamaño |
|---|---:|---:|---:|
| parle-tts-mini-v1.1-q4_k.gguf (reeditado 2026-12-28) | 330 | 9 | 817 MB |
| parler-tts-mini-v1.1-q8_0.gguf | 330 | 7 | 979 MB |
| parler-tts-mini-v1.1-f16.gguf | No disponible | No disponible | 1,8 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los tamaños de fichero (817 MB Q4_K, 979 MB Q8_0, 1,8 GB F16) más activaciones y buffers del codec DAC sitúan el consumo en el orden de 1-3 GB según variante.
- GPU recomendadas: no se especifican en la model card; el backend CrispASR está pensado para ejecución en C++ con y sin GPU, pero la información disponible no detalla GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, los tamaños de fichero y los requisitos de memoria estimados son compatibles con tarjetas de consumo actuales; no se documentan cifras exactas por modelo.
- Opciones de despliegue: CrispASR (CLI `crispasr --backend parler-tts`), con `--auto-download` para descarga automática y `crispasr-quantize` para generar variantes. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce que la generación es en una sola pasada (sin streaming) y que el límite es de ~30 s de audio por generación (2580 pasos autorregresivos a 44,1 kHz y hop 512).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| cstr/parler-tts-mini-v1.1-GGUF | ~710M | No disponible (~30 s audio) | en | Apache 2.0 | GGUF (CrispASR) | Objeto de esta ficha |
| parler-tts/parler-tts-mini-v1.1 (base) | ~710M | No disponible | en | Apache 2.0 | PyTorch/HF Transformers | Version original sin cuantizar |
| Otros TTS GGUF comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La decodificación voraz (temperatura 0) produce salidas degeneradas; debe usarse temperatura 1,0 (valor por defecto).
- El generador aleatorio de C++ (`std::mt19937`) difiere del de PyTorch, por lo que la misma semilla no produce el mismo audio.
- La calidad del resultado depende mucho de la descripción de voz: descripciones más específicas generan resultados mejores.
- No hay soporte de streaming; el audio se genera en una sola pasada.
- El límite es de aproximadamente 30 s de audio por generación (2580 pasos autorregresivos a 44,1 kHz / hop 512).
- La cuantización a 4 bits del decoder degrada la inteligibilidad (en 4 bits "no habla palabras"); Q6_K en los bloques del decoder puede truncar algunas tomas demasiado pronto. El codec DAC debe permanecer en F16.
- El fichero `parler-tts-mini-v1.1-q4_k.gguf` de 569 MB estaba defectuoso y producía ~30 s de ruido; fue sustituido el 28-12-2026 por la versión de 817 MB.
- Un conjunto duplicado de ficheros `parler-mini-v1.1-*.gguf` sin la clave `parler.tokenizer.is_bpe` (y por tanto con tokenizador Viterbi unigram en lugar de BPE) fue eliminado el 03-08-2026; si se descargó anteriormente, debe reemplazarse.
- El fichero `parler-mini-v1.1-ref.gguf` (286 KB) no es un modelo, sino una referencia de comparación.
- Licencia Apache 2.0: permisiva para uso comercial; no obstante, la model card advierte sobre el cumplimiento del artículo 50(4) del Reglamento de IA de la UE: los datos de entrenamiento provienen de narradores reales de LibriVox y el modelo puede reproducir voces identificables, por lo que CrispASR emite una divulgación hablada de uso de IA en cada salida.
- Modelo solo en inglés; no hay datos sobre sesgos específicos ni sobre riesgo cuantificado de alucinación, dado que la tarea es de síntesis de voz y no de generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/parler-tts-mini-v1.1-GGUF
- Modelo base: https://huggingface.co/parler-tts/parler-tts-mini-v1.1
- Repositorio CrispASR: https://github.com/CrispStrobe/CrispASR
