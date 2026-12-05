# clickup/parakeet-tdt_ctc-110m-onnx

## Resumen

Parakeet TDT-CTC 110M en ONNX es una exportación a formato ONNX en cuantización int8 del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt_ctc-110m` de NVIDIA. El repositorio lo publica la organización ClickUp bajo el identificador `clickup/parakeet-tdt_ctc-110m-onnx`, pero no introduce ningún cambio técnico: los ficheros son copia byte a byte de la exportación original de OpenVoiceOS (`OpenVoiceOS/nvidia-parakeet-tdt_ctc-110m-onnx`), republicada para que las subtitulaciones en navegador de su producto Creative Studio no dependan de un repositorio ajeno.

El modelo resuelve transcripción de voz a texto en inglés con marcas de tiempo por palabra, gracias a un decodificador híbrido TDT (Token-and-Duration Transducer) y CTC sobre una arquitectura FastConformer. Con unos 110 millones de parámetros y un tamaño de repositorio de 0,1 GB, está pensado para inferencia ligera, incluida la ejecución en el navegador mediante ONNX Runtime Web.

Su relevancia práctica es doble: por un lado, ofrece un ASR de calidad razonable con un coste computacional muy bajo; por otro, el formato ONNX int8 y el layout compatible con `onnx-asr` facilitan el despliegue en entornos sin GPU, en el edge y en aplicaciones web. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + LSTM prediction network + joint TDT/CTC (NeMo Conformer-TDT) |
| Parámetros totales | 110 M (aproximado, según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada en la información proporcionada) |
| Tipos de cuantización | int8 (exportación ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX int8 (`encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`) + vocabulario SentencePiece (`vocab.txt`) + `config.json` |

## Arquitectura y entrenamiento

El modelo base es un Conformer-TDT de NVIDIA con encoder FastConformer, una red de predicción LSTM y un joint que combina puntuaciones de token y de duración (Token-and-Duration Transducer), además de una cabeza CTC. La exportación ONNX conserva esa estructura en dos grafos: el encoder recibe `audio_signal` (features log-mel) y `length`, y devuelve `outputs` y `encoded_lengths`; el decoder-joint recibe `encoder_outputs`, `targets`, `target_length` y dos estados LSTM, y devuelve puntuaciones de token, puntuaciones de duración y los siguientes estados. El vocabulario es SentencePiece en `vocab.txt`, con `<blk>` como token en blanco.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens de audio, la composición de los datos ni si hubo etapas de ajuste fino con RLHF o DPO; esos detalles corresponden a la model card original de NVIDIA, que no se incluye en la información proporcionada. La innovación técnica destacable es el decodificador TDT, que predice conjuntamente el siguiente token y su duración, lo que permite emitir marcas de tiempo por palabra de forma nativa y reduce el número de pasos de decodificación frente a un transducer clásico. La exportación a ONNX int8 busca minimizar el tamaño (unos 131 MB para el encoder y 5,4 MB para el decoder-joint) y habilitar inferencia en CPU y en navegador.

## Capacidades

- Transcripción de voz a texto en inglés con marcas de tiempo a nivel de palabra.
- Decodificación TDT y CTC sobre el mismo encoder (el nombre del modelo base indica ambas cabezas).
- Ejecución en navegador mediante ONNX Runtime Web, según el caso de uso declarado por ClickUp (subtitulación en Creative Studio).
- Inferencia en CPU sin GPU dedicada, gracias a la cuantización int8.
- Integración con la librería `onnx-asr`, que lee el layout de los grafos exportados por NeMo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.
- Capacidad multilingüe limitada al inglés; no se indica soporte de otros idiomas.

## Casos de uso

- Subtitulación en navegador: el modelo se ejecuta en el cliente vía ONNX Runtime Web y genera marcas de tiempo por palabra, lo que permite sincronizar subtítulos con vídeo sin enviar el audio a un servidor. Es el escenario declarado por ClickUp para su plugin de transcripción.
- Transcripción de reuniones y notas de voz: con 110 M de parámetros y pesos int8, puede correr en CPU de portátiles y estaciones de trabajo, transcribiendo audio en inglés con timestamps para segmentar intervenciones.
- Indexación y búsqueda de contenido audiovisual: las marcas de tiempo por palabra permiten construir índices alineados con el audio, útiles para buscar fragmentos concretos en archivos de vídeo o pódcast.
- Preprocesado en pipelines de datos: al ser un modelo pequeño y ONNX, encaja como etapa de ASR en procesos batch que generan transcripciones para entrenamiento de otros modelos o para análisis de contenido.
- Asistentes de voz en el edge: aplicaciones de dictado o comandos por voz en dispositivos con recursos limitados, donde no es viable un modelo ASR grande.
- Prototipado rápido de productos de voz: la licencia CC-BY-4.0 y el formato ONNX permiten integrar el modelo en demos y MVPs con atribución a NVIDIA y OpenVoiceOS.
- Accesibilidad: generación automática de subtítulos para contenido en inglés en aplicaciones web, con despliegue local que evita dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio no incluye métricas de WER, latencia ni throughput, y los resultados de búsqueda web no aportan datos técnicos del modelo.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el modelo está cuantizado a int8 y pensado para CPU. El encoder ocupa unos 131 MB y el decoder-joint unos 5,4 MB en disco, por lo que la memoria en tiempo de ejecución es del orden de cientos de MB.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutarlo, pero el modelo está dimensionado para CPU.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), `onnx-asr`, y cualquier runtime compatible con ONNX. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| clickup/parakeet-tdt_ctc-110m-onnx | 110 M | no disponible | en | CC-BY-4.0 | ONNX int8 |
| nvidia/parakeet-tdt_ctc-110m | 110 M | no disponible | en | CC-BY-4.0 | NeMo (pesos originales) |
| OpenVoiceOS/nvidia-parakeet-tdt_ctc-110m-onnx | 110 M | no disponible | en | CC-BY-4.0 | ONNX int8 |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento ni especificaciones de alternativas de otros autores. No se dispone de métricas para comparar WER, latencia o throughput con otros sistemas ASR.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura de otros idiomas.
- No se han publicado métricas de calidad (WER) en la información disponible, por lo que el rendimiento real en dominios concretos (acentos, ruido, jerga) no está verificado.
- El modelo puede producir transcripciones erróneas en audio con ruido, solapamiento de hablantes o vocabulario especializado; como todo ASR, no debe tratarse como transcripción garantizada.
- La licencia CC-BY-4.0 exige atribución a NVIDIA (modelo) y a OpenVoiceOS (exportación ONNX); ClickUp solo republica los ficheros sin cambios.
- El repositorio no incluye la model card original de NVIDIA, por lo que faltan detalles sobre datos de entrenamiento, sesgos y evaluación.
- Los ficheros son inmutables según el autor: una nueva exportación se publicaría con otro nombre, lo que complica el versionado si se depende de este repositorio.
- Al ser una copia de terceros, la trazabilidad y el mantenimiento dependen de ClickUp; para producción conviene valorar el repositorio original de OpenVoiceOS o el modelo de NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clickup/parakeet-tdt_ctc-110m-onnx
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Exportación ONNX original: https://huggingface.co/OpenVoiceOS/nvidia-parakeet-tdt_ctc-110m-onnx
- Librería `onnx-asr`: https://github.com/istupakov/onnx-asr
- Web de ClickUp: https://clickup.com/
