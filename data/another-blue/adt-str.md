# another-blue/adt-str

## Resumen

ADT_STR (Automatic Drum Transcription, variante STR) es un modelo de transcripción automática de batería desarrollado por el usuario de Hugging Face `another-blue` (la model card referencia el repositorio `Pierfrancesco/adt-str` en el código de ejemplo). Su función es convertir audio musical en representaciones simbólicas tipo MIDI de los eventos de batería, una tarea clásica dentro de la recuperación de información musical (MIR).

El modelo se distribuye como un paquete de código y pesos para `transformers` con tres variantes de umbral de detección (`setting-tau-0.4`, `setting-tau-0.6` y `setting-tau-0.8`), cada una con 69.000.824 parámetros. La versión `v1.1.0` incorpora caché KV en el decodificador transformer, lo que según la model card acelera la inferencia aproximadamente 4 veces en Apple Silicon MPS (rango medido de 3,2x a 4,5x en transcripción de pistas completas).

Es relevante para desarrolladores que necesitan transcripción de batería de forma local, sin depender de servicios en la nube, y para investigadores de MIR que quieran evaluar o ajustar un modelo de transcripción simbólica con distintos umbrales de sensibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificador y caché KV (según la model card) |
| Parametros totales | 69.000.824 por variante (72.279.800 reportados en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Variantes | `setting-tau-0.4`, `setting-tau-0.6`, `setting-tau-0.8` (por defecto `setting-tau-0.8`) |
| Tarea | Automatic Drum Transcription (audio a MIDI) |
| Libreria | transformers |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

La model card describe un modelo basado en transformer con un decodificador que admite caché KV (`use_kv_cache: true` por defecto en la versión `v1.1.0`). La caché KV se puede desactivar pasando `use_kv_cache=False` a `transcriber.transcribe(...)` o mediante `--no_kv_cache` en la CLI. No se detallan en la información disponible el número de capas, dimensiones ocultas, mecanismo de atención concreto ni la arquitectura del codificador de audio.

Tampoco se proporcionan datos sobre el conjunto de entrenamiento (número de tokens o horas de audio, composición del dataset, fuentes), ni sobre si se emplearon técnicas de ajuste como RLHF o DPO. Las tres variantes `setting-tau-*` parecen corresponder a distintos umbrales de decisión (tau) sobre la probabilidad de detección de eventos de batería, pero la model card no explicita el procedimiento de calibración ni el impacto de cada umbral en precisión y recall.

## Capacidades

- Transcripción automática de batería: convierte archivos de audio en representaciones MIDI de eventos de batería.
- Procesamiento por lotes: `transcribe` acepta una lista de rutas de audio o un tensor por lotes con padding, `sample_rate` y `lengths`.
- Reproducción de previsualización: el método `play` genera un WAV de previsualización a partir del MIDI transcrito.
- Caché KV opcional en el decodificador para acelerar la inferencia en secuencias largas.
- Selección de variante por umbral (`tau`) para ajustar sensibilidad de detección.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Transcripción de pistas de batería para producción musical: el modelo genera un MIDI editable a partir de una grabación de audio, útil para sustituir baterías acústicas por samples o para corregir interpretaciones en un DAW.
- Anotación automática de datasets de MIR: investigadores pueden transcribir grandes colecciones de audio para construir corpus etiquetados de eventos de batería sin anotación manual.
- Análisis rítmico y musicológico: extraer patrones de batería de grabaciones para estudiar estilo, tempo y estructura rítmica en corpus musicales.
- Sincronización y edición en vivo: con la caché KV habilitada, la inferencia es aproximadamente 4 veces más rápida en Apple Silicon MPS, lo que facilita flujos de trabajo interactivos en portátiles con chip M.
- Educación musical: generar partituras o representaciones MIDI de referencia para estudiantes que transcriben ritmos de oído.
- Sistemas de acompañamiento y jam: integrar la transcripción en pipelines que adaptan acompañamiento o generación musical en función de lo que toca la batería.
- Procesamiento por lotes en servidores: la API acepta listas de archivos y tensores con padding, adecuada para trabajos offline sobre catálogos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la aceleración de inferencia con caché KV: 3,2x a 4,5x en transcripción de pistas completas sobre Apple Silicon MPS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 69 millones de parámetros por variante y pesos en safetensors, el modelo es pequeño y cabe con holgura en GPUs de consumo (el repositorio completo ocupa 0,9 GB).
- GPU recomendadas: no se especifican; la model card solo menciona aceleración medida en Apple Silicon MPS.
- GPU de consumo: por el tamaño (69M de parámetros), es esperable que quepa en cualquier GPU consumer moderna (RTX 3060 o superior), aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: el modelo se carga mediante `ADTTranscriber.from_pretrained` desde el paquete descargado con `snapshot_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de texto).
- Latencia y throughput: no disponibles salvo la aceleración relativa de 3,2x–4,5x con caché KV en MPS.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card no incluye comparativas con otros sistemas de transcripción de batería (como ADTOF, omnizart o modelos basados en CRNN), ni métricas de precisión, recall o F1 que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia antes de integrarlo en producción.
- Sin métricas publicadas: no hay resultados de benchmarks (F1, precisión, recall) que permitan evaluar la calidad de la transcripción.
- Sin información sobre el entrenamiento: se desconocen los datos utilizados, su composición y posibles sesgos hacia géneros musicales, tipos de batería o calidades de grabación concretas.
- Sensibilidad al umbral: el comportamiento depende de la variante `tau` seleccionada, y la model card no documenta cómo elegirla ni su efecto sobre falsos positivos y negativos.
- Riesgo de alucinación de eventos: como todo modelo de transcripción, puede detectar golpes de batería inexistentes o omitir eventos en pasajes densos o con mezclas complejas; no hay datos que cuantifiquen este riesgo.
- Dependencia de código propio: el uso requiere insertar el directorio del repositorio en `sys.path` e importar `adt_transcriber`, lo que implica confiar en el código distribuido junto a los pesos.
- Documentación escasa: no se especifican requisitos de versión de `transformers`, dependencias de audio ni formatos de entrada admitidos más allá de WAV en los ejemplos.
- Idiomas: al ser un modelo de audio, la noción de idioma no aplica, pero no se documenta el rango de sample rates admitidos (el ejemplo usa 24000 Hz).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/another-blue/adt-str
- Repositorio referenciado en el código de ejemplo: https://huggingface.co/Pierfrancesco/adt-str
