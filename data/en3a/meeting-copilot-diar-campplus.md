# En3a/meeting-copilot-diar-campplus

## Resumen

`En3a/meeting-copilot-diar-campplus` es una conversión a ONNX verificada y reproducible del modelo de embeddings de locutor CAM++ de la familia 3D-Speaker (repositorio original en ModelScope `iic/speech_campplus_sv_zh_en_16k-common_advanced`). No es un modelo generativo ni un LLM: es un extractor de embeddings de voz de 192 dimensiones que se utiliza como bloque de verificación de locutor y diarización dentro de un pipeline de transcripción de reuniones (`meeting-copilot`).

El artefacto convierte los pesos originales de PyTorch (`campplus_cn_en_common.pt`, 28.044.640 bytes) a un único fichero ONNX de 28.281.377 bytes, con opset 13 y sin `onnx-simplifier`. La conversión reproduce la salida del modelo original con diferencias máximas del orden de 1e-7 y similitud coseno de 0.999999940 en secuencias de 1,5 s, lo que la hace apta para inferencia local offline en CPU con `onnxruntime`.

Su relevancia práctica es acotada pero clara: permite añadir diarización de hablantes a aplicaciones de reuniones sin depender de servicios en la nube, con pesos auditables mediante SHA256 y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (3D-Speaker), red de embeddings de locutor (modelo de audio, no generativo) |
| Parametros totales | 28.044.640 bytes en el checkpoint original en PyTorch; recuento de parametros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de secuencia `T` dinamica (ventanas de audio) |
| Tipos de cuantizacion | no disponible (artefacto en float32) |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 13); checkpoint original en PyTorch `.pt` |

## Arquitectura y entrenamiento

El modelo es CAM++ de 3D-Speaker, una red neuronal para verificación e identificación de locutor que produce un embedding de 192 dimensiones por ventana de audio. La entrada no es audio crudo, sino características de 80 dimensiones tipo log mel filterbank compatibles con Kaldi: frames de 25 ms con desplazamiento de 10 ms, ventana Povey, pre-énfasis 0.97, eliminación de componente continua, FFT de 512 puntos, `low_freq = 20 Hz`, `high_freq = 8000 Hz`, `dither = 0`, `snip_edges = true` y `use_energy = false`. Tras la extracción se aplica normalización CMN por ventana (`feat - feat.mean(axis=0)`), sin normalización de varianza.

La conversión a ONNX se realizó con el exportador de referencia de `k2-fsa/sherpa-onnx` (`scripts/3dspeaker/export-onnx.py`), usando `torch 2.16.0` y `onnx 1.24.0`, con `dynamo=False`. Se aplicó un parche en `CAMLayer.seg_pooling` para usar `F.avg_pool1d(..., ceil_mode=True, count_include_pad=False)`, alineado con el issue #4201 de sherpa-onnx. La carga de pesos usa `torch.load(..., map_location="cpu", weights_only=True)`. No se empleó `onnx-simplifier`.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens o de horas de audio, ni sobre el uso de técnicas de ajuste fino o pérdidas específicas. La model card solo documenta la procedencia del checkpoint, el procedimiento de exportación y la verificación numérica.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio de 16 kHz mono.
- Verificación de locutor mediante similitud coseno entre embeddings (requiere normalización L2 previa, ya que la salida ONNX es sin normalizar).
- Diarización de hablantes cuando se combina con segmentación temporal y agrupamiento (clustering) en un pipeline externo.
- Entrada con longitud de secuencia dinámica (`T` variable), lo que permite procesar ventanas de distinta duración.
- Ejecución local offline con `onnxruntime` en CPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es un modelo de audio puro.

## Casos de uso

- Diarización de reuniones offline: el modelo genera embeddings por segmento de voz que un módulo de clustering agrupa para etiquetar quién habla en cada tramo, sin enviar audio a servicios externos.
- Verificación de identidad de locutor en aplicaciones de acceso o control: se compara el embedding de una muestra con el de referencia mediante similitud coseno tras normalización L2.
- Transcripción etiquetada por hablante: integrado con un ASR, permite asociar cada frase transcrita a un locutor concreto en actas de reunión.
- Análisis de grabaciones multilingües zh/en/ja: el modelo está declarado para esos tres idiomas, útil en entornos de reuniones internacionales.
- Segmentación de llamadas de atención al cliente: separar agente y cliente para métricas de tiempo de habla y análisis de conversación.
- Pipelines de investigación en procesamiento de voz: obtención de embeddings reproducibles y con hash verificable para experimentos comparables entre ejecuciones.
- Despliegue en entornos con recursos limitados: al ser un ONNX de unos 28 MB en float32, cabe en CPU sin GPU y se integra en aplicaciones de escritorio o servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación numérica documentada es la equivalencia entre la versión ONNX y la de PyTorch:

| Longitud de secuencia `T` | Diferencia absoluta máxima vs PyTorch | Similitud coseno vs PyTorch |
|---|---|---|
| 150 (1,5 s) | 3,87e-07 | 0,999999940 |
| 500 (5,0 s) | 2,61e-07 | 1,000000000 |

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; el fichero ONNX ocupa 28.281.377 bytes en float32.
- GPU recomendadas: no disponible; el artefacto está orientado a `onnxruntime` en CPU.
- Cabe en GPU consumer: sí, por tamaño, aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: `onnxruntime` (CPU), integración en `sherpa-onnx` y en el proyecto `meeting-copilot`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| En3a/meeting-copilot-diar-campplus | CAM++ 3D-Speaker en ONNX | 192 dim | zh, en, ja | Apache 2.0 | Hugging Face, ONNX |
| iic/speech_campplus_sv_zh_en_16k-common_advanced | CAM++ 3D-Speaker original en PyTorch | 192 dim | zh, en | Apache 2.0 | ModelScope |
| sherpa-onnx 3D-Speaker CAM++ | Exportación ONNX de referencia | 192 dim | zh, en | Apache 2.0 | GitHub k2-fsa/sherpa-onnx |

La diferencia principal frente al original de ModelScope es el formato: este repositorio ofrece un ONNX verificado con hashes y script de reproducción, mientras que el original requiere PyTorch. Frente a la exportación de sherpa-onnx, este artefacto añade el parche de pooling documentado y la verificación numérica publicada. No se dispone de comparativas de precisión (EER, tasa de error de diarización) frente a otros modelos de embeddings de locutor.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde instrucciones; cualquier uso como "copiloto" requiere un pipeline externo de ASR y clustering.
- La salida ONNX no está normalizada; si se omite la normalización L2, la similitud coseno no es válida.
- El preprocesado debe replicar exactamente las características Kaldi documentadas (80-dim log mel, ventana Povey, CMN por ventana); cualquier desviación degrada los embeddings.
- Cobertura de idiomas declarada limitada a zh, en y ja; el rendimiento fuera de esos idiomas no está documentado.
- No hay datos publicados de precisión (EER, DER) ni de sesgos por género, edad o acento.
- Riesgo de confusión entre locutores con voces similares o en condiciones de ruido; no se documentan umbrales recomendados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de atribución de `NOTICE` y `LICENSE`.

## Enlaces

- Hugging Face: https://huggingface.co/En3a/meeting-copilot-diar-campplus
- Modelo original en ModelScope: `iic/speech_campplus_sv_zh_en_16k-common_advanced` (revisión `73001f7ab0bbf7a18739f6e0a48bc1bc74f7a271`)
- Código de arquitectura 3D-Speaker: `modelscope/3D-Speaker` (commit `065629c313eaf1a01c65c640c46d77e61e9607b4`)
- Exportador de referencia sherpa-onnx: `k2-fsa/sherpa-onnx`, `scripts/3dspeaker/export-onnx.py` (commit `bf08db5e635a17e2b16fb44fddc115a0c7b87dff`)
- Issue de sherpa-onnx #4201 (parche de pooling): no disponible como URL en la información proporcionada
