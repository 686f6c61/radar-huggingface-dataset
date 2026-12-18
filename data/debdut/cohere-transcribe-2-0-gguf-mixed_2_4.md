# debdut/cohere-transcribe-2.0-gguf-mixed_2_4

## Resumen

`debdut/cohere-transcribe-2.0-gguf-mixed_2_4` es una conversión a formato GGUF del modelo de reconocimiento automático de voz (ASR) `CohereLabs/cohere-transcribe-2.0`, realizada por el usuario debdut. El artefacto emplea la arquitectura `cohere_v2` y una cuantización mixta identificada como `mixed_2_4`, con 2.125.937.680 parámetros en los pesos completos según los metadatos del Hub y un repositorio de 0,9 GB. El fichero GGUF principal, `cohere-transcribe-2.0-mixed_2_4.gguf`, ocupa 815,2 MB y contiene 1650 tensores.

El modelo resuelve transcripción de voz a texto multilingüe: la model card declara soporte para 14 idiomas más detección automática (`unklang`), una frontend integrada de log-mel de 128 bins a 16 kHz (`n_fft=512`, `win=400`, `hop=160`, `preemph=0.97`) y un tokenizador BPE embebido de 16.384 tokens con etiquetas de control para transcripción verbatim, salida limpia, puntuación y mayúsculas, e idioma desconocido.

Su relevancia es práctica: permite ejecutar un modelo ASR de Cohere en runtimes GGML/`transcribe.cpp` sin necesidad de infraestructura de GPU dedicada ni del stack original de PyTorch. No obstante, el repositorio no incluye información sobre licencia, benchmarks ni pipeline declarado, y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (modelo de reconocimiento automático de voz, encoder-decoder) |
| Parametros totales | 2.125.937.680 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta `mixed_2_4`: tensores en F32 (983), Q4_K (355) y Q2_K (312) |
| Idiomas soportados | 14 idiomas (`ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`) más detección automática (`unklang`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `cohere-transcribe-2.0-mixed_2_4.gguf`, 815,2 MB) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `cohere_v2`, que corresponde al modelo base `CohereLabs/cohere-transcribe-2.0` en su variante `mixed_2_4`. El GGUF contiene 1650 tensores distribuidos en tres precisiones: 983 en F32, 355 en Q4_K y 312 en Q2_K. Esta mezcla sugiere que las capas sensibles a la precisión (posiblemente embeddings, frontend y proyecciones críticas) se mantienen en F32 mientras que los bloques del transformer se cuantizan a 4 y 2 bits, reduciendo el tamaño del artefacto a 815,2 MB frente a los 2,13 mil millones de parámetros del modelo original.

El modelo incorpora la frontend de extracción de características dentro del propio grafo: log-mel de 128 bins a 16 kHz con `n_fft=512`, ventana de 400 muestras, salto de 160 y preénfasis de 0,97. El tokenizador BPE de 16.384 tokens está embebido en el fichero, junto con tokens especiales que controlan el modo de transcripción (`<|verbatim|>`, `<|clean|>`, `<|pnc|>`, `<|unklang|>`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio GGUF no los detalla y no se ha proporcionado la del modelo original.

## Capacidades

- Reconocimiento automático de voz multilingüe en 14 idiomas (`ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`).
- Detección automática del idioma de entrada mediante el token `<|unklang|>`.
- Modos de salida controlables: transcripción verbatim (`<|verbatim|>`), transcripción limpia (`<|clean|>`) y con puntuación y mayúsculas (`<|pnc|>`).
- Extracción de características de audio integrada (log-mel 128 bins, 16 kHz) sin dependencias externas de frontend.
- Tokenizador BPE embebido de 16.384 tokens, lo que permite decodificación autocontenida en el runtime.
- Compatibilidad con runtimes GGML/`transcribe.cpp` que implementen la arquitectura `cohere_v2`.
- Inspección programática de tensores mediante la librería `gguf` de Python.

No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la propia transcripción.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo puede ejecutarse en un runtime GGML/`transcribe.cpp` sobre CPU o GPU de consumo, transcribiendo audio de 16 kHz en 14 idiomas sin enviar datos a la nube.
- Subtitulado multilingüe de vídeo: con los modos `<|pnc|>` y `<|clean|>` se puede generar texto con puntuación y mayúsculas listo para publicar, y con `<|verbatim|>` obtener transcripciones literales para auditoría o accesibilidad.
- Procesado por lotes de archivos de audio en pipelines de datos: al ser un único fichero GGUF de 815,2 MB, encaja en contenedores ligeros y se puede integrar en flujos ETL que transcriban horas de audio sin GPU dedicada.
- Atención al cliente y centros de contacto: la detección automática de idioma (`unklang`) permite enrutar llamadas entrantes sin configurar manualmente el idioma, y la transcripción resultante alimenta sistemas de análisis de calidad o búsqueda.
- Generación de actas y resúmenes a partir de audio: el texto producido por el modelo sirve como entrada a un LLM posterior para resumir reuniones o extraer acciones, aprovechando la salida limpia con puntuación.
- Investigación en ASR comparativo: el formato GGUF con cuantización mixta `2_4` permite medir el impacto de cuantizar a Q4_K/Q2_K frente al modelo original en F32 sobre la precisión de transcripción, idioma por idioma.
- Aplicaciones de accesibilidad en tiempo real: la frontend log-mel embebida y el tamaño reducido permiten desplegar transcripción en dispositivos con recursos limitados, como mini-PC o portátiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye métricas de WER/CER, comparativas ni datos de latencia.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero GGUF ocupa 815,2 MB, por lo que la inferencia requiere aproximadamente 1 GB de memoria si se cargan todos los tensores en memoria; el overhead adicional depende del runtime y del buffer de audio.
- GPU recomendadas: no disponibles en la información proporcionada. El tamaño reducido permite ejecución en GPU de consumo, pero no se especifican modelos concretos.
- Cabida en GPU de consumo: por el tamaño del artefacto (815,2 MB) es plausible su ejecución en GPUs de consumo con 2-4 GB de VRAM, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: runtimes GGML/`transcribe.cpp` compatibles con la arquitectura `cohere_v2`; inspección de tensores con `gguf` de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| debdut/cohere-transcribe-2.0-gguf-mixed_2_4 | 2.125.937.680 | no disponible | 14 + auto | no disponible | GGUF (mixed_2_4) |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible | no disponible | Safetensors (original) |
| Whisper large-v3 (OpenAI) | 1.550 millones | 30 s por ventana | ~99 idiomas | MIT | Safetensors, GGUF, CTranslate2 |
| Whisper large-v2 (OpenAI) | 1.550 millones | 30 s por ventana | ~99 idiomas | MIT | Safetensors, GGUF, CTranslate2 |

La comparativa se limita a alternativas conocidas de la misma categoría (ASR multilingüe). No se dispone de datos de rendimiento (WER/CER) del modelo Cohere en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con Whisper.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial del modelo o de esta conversión GGUF está permitido. Es imprescindible verificar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0` antes de desplegarlo en producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria sobre la calidad de la conversión.
- Cuantización agresiva: 312 tensores en Q2_K y 355 en Q4_K pueden degradar la precisión de transcripción frente al modelo original en F32; no se han publicado mediciones de WER que cuantifiquen esta pérdida.
- Sin benchmarks: no hay datos de WER/CER por idioma ni comparativas con otros modelos ASR, lo que dificulta evaluar su idoneidad frente a Whisper u otras alternativas.
- Soporte de runtime limitado: requiere un runtime que implemente la arquitectura `cohere_v2` (`transcribe.cpp`/GGML); no es compatible con llama.cpp, vLLM u Ollama de forma directa.
- Cobertura lingüística limitada a 14 idiomas, inferior a la de modelos como Whisper.
- Longitud de contexto no documentada: se desconoce la duración máxima de audio procesable por ventana, un parámetro crítico para transcripciones largas.
- Riesgo de alucinación en segmentos de silencio o ruido, comportamiento habitual en modelos ASR, sin datos específicos para este modelo.
- Metadatos incompletos en el Hub: pipeline, idiomas y licencia figuran como no disponibles en la ficha del repositorio, aunque la model card sí enumera los idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-gguf-mixed_2_4
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Librería `gguf` de Python (referenciada en la model card; sin URL explícita en la información proporcionada): https://github.com/ggml-org/ggml/tree/master/gguf-py
- Runtime `transcribe.cpp` (mencionado en la model card; sin URL explícita en la información proporcionada): no disponible
