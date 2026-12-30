# FqU/GigaAM-v3-E2E-RNNT-OpenVINO-FP16

## Resumen

GigaAM-v3 E2E-RNNT-OpenVINO-FP16 es una conversion comunitaria a OpenVINO Intermediate Representation (IR) en precision FP16 del modelo ai-sage/GigaAM-v3 de SaluteDevelopers (Sber), tomado de la rama `e2e_rnnt`. El modelo resuelve reconocimiento automatico del habla (ASR) en ruso de extremo a extremo, generando transcripciones con puntuacion y normalizacion de texto mediante una arquitectura Conformer encoder junto con redes RNN-T de prediccion y conjuncion.

La relevancia de esta variante concreta es de despliegue: exportada con PyTorch 2.6.0 y OpenVINO 2026.5.1, ocupa unos 428 MiB en pesos FP16 repartidos en tres grafos (encoder ~422 MiB, decoder ~2.2 MiB, joint ~1.3 MiB) y se ejecuta directamente sobre el runtime de OpenVINO (API Python, C o Rust) en CPU o GPU Intel, sin necesidad de pipeline de Whisper de OpenVINO GenAI. Fue publicada por el usuario FqU el 30 de diciembre de 2026 para el proyecto BRT ArcVoice.

El modelo base GigaAM-v3 se describe en el articulo "GigaAM: Efficient Self-Supervised Learner for Speech Recognition" (Interspeech 2025, arXiv:2506.01192). El repositorio incluye el tokenizador SentencePiece original (1024 subtokens, `blank_id = 1024`), la configuracion del extractor de caracteristicas y sumas SHA-256 para verificar la integridad de los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder + RNN-T (red de prediccion LSTM y red conjunta) |
| Parametros totales | no disponible (pesos FP16 ~428 MiB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventanas de audio de hasta ~25 s antes de segmentar por pausas |
| Tipos de cuantizacion | FP16 (IR de OpenVINO); el modelo base soporta otras precisiones no detalladas aqui |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT (Copyright SaluteDevelopers / Sber / ai-sage) |
| Formato de pesos | OpenVINO IR (.xml / .bin); tokenizador SentencePiece (.model) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de GigaAM-v3: un encoder Conformer que transforma espectrogramas log-mel en representaciones de 768 dimensiones, acoplado a una red de prediccion RNN-T con estado LSTM de 320 dimensiones por capa y a una red conjunta que combina ambas salidas para decodificacion greedy. La entrada es audio mono a 16 kHz en float32, convertido a espectrograma log-mel HTK de 64 bins (`n_fft=320`, `win_length=320`, `hop_length=160`, `center=False`, ventana Hann), con layout `[1, 64, T]`.

El entrenamiento original de GigaAM-v3 se basa en aprendizaje autosupervisado para reconocimiento del habla en ruso, segun el articulo de Interspeech 2025 (arXiv:2506.01192); los detalles concretos de volumen de tokens, composicion del dataset y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada. La conversion a OpenVINO se realizo exportando primero a ONNX (`model.to_onnx`) y convirtiendo despues con `openvino.convert_model` y `openvino.save_model(..., compress_to_fp16=True)`. La verificacion reportada por el autor indica coincidencia exacta caracter por caracter con la referencia en PyTorch sobre una Intel Arc B580 con OpenVINO 2026.5.1 en Python y `openvino 0.11.2` en Rust.

## Capacidades

- Reconocimiento automatico del habla en ruso de extremo a extremo.
- Salida con puntuacion y normalizacion de texto, sin postprocesado adicional.
- Decodificacion RNN-T greedy con cache del estado del predictor LSTM.
- Procesamiento offline (sin dependencia de red) sobre runtime OpenVINO en CPU o GPU Intel.
- Integracion via API Python, C o Rust de OpenVINO.
- Compatible con segmentacion previa de audio largo (p. ej. Silero VAD) para grabaciones de mas de ~25 s.
- Capacidades multilingues: no, solo ruso.
- Tool calling, agentes, vision, audio generativo o modo thinking: no disponibles.

## Casos de uso

- Transcripcion de reuniones y llamadas en ruso: grabaciones segmentadas por VAD en tramos de hasta ~25 s se transcriben con puntuacion y normalizacion incluidas, lo que reduce el postprocesado necesario.
- Subtitulado y archivado de contenido audiovisual en ruso: el RTF medido de 0.0070 permite transcribir horas de audio en minutos sobre una GPU Arc B580.
- Asistentes de voz embebidos: los tres grafos (~428 MiB en FP16) pueden ejecutarse sobre OpenVINO en CPU o iGPU Intel sin GPU dedicada, lo que encaja en equipos de escritorio o mini-PC.
- Sistemas de atencion al cliente con grabaciones: transcripcion offline de llamadas para analitica y busqueda en texto, con la ventaja de no requerir acceso a servicios en la nube.
- Pipelines de investigacion en ASR: el modelo sirve como referencia reproducible para comparar arquitecturas Conformer/RNN-T con otros sistemas, gracias a la verificacion caracter a caracter frente a PyTorch y a las sumas SHA-256 incluidas.
- Integracion en aplicaciones Rust: la API de OpenVINO en Rust (probada con `openvino 0.11.2`, enlazado por `runtime-linking`) permite incrustar ASR ruso en binarios nativos.
- Documentacion accesible: dictado de notas y documentos en ruso en aplicaciones de escritorio con inferencia local y baja latencia (78.5 ms para un clip de 11.29 s y 78 tokens en el entorno de referencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (WER, MMLU, etc.) en la informacion disponible. La unica medicion reportada es de rendimiento de inferencia en el entorno de referencia del autor:

| Metrica | Valor |
|---|---|
| Hardware de prueba | Intel Arc B580 (12 GB VRAM), Debian 14 x86-64 |
| Runtime | OpenVINO 2026.5.1.0, Rust openvino 0.11.2 |
| Clip de audio | 11.29 s en ruso |
| Recarga en caliente (con CACHE_DIR) | 0.34 s |
| Inferencia del encoder | 9.2 ms |
| Inferencia extremo a extremo (greedy RNN-T, 78 tokens) | 78.5 ms |
| RTF | 0.0070 (~143x tiempo real) |

## Requisitos de hardware

- VRAM estimada: unos 428 MiB de pesos FP16 mas buffers de activaciones; cabe holgadamente en cualquier GPU Intel Arc y en iGPU compatibles.
- GPU recomendadas: Intel Arc B580 (verificado por el autor con 12 GB VRAM); cualquier GPU Intel Arc con soporte OpenVINO deberia ser suficiente.
- En GPU de consumo: el modelo esta disenado para OpenVINO, por lo que el uso principal es sobre CPU o GPU Intel (Arc o integradas); en GPUs NVIDIA/AMD no es el camino de despliegue previsto.
- Opciones de despliegue: runtime OpenVINO (Python `ov.Core`, API C o crate Rust `openvino`); no usa pipeline de Whisper de OpenVINO GenAI, sino ejecucion directa de los tres grafos; despliegue en llama.cpp, vLLM, Ollama o TGI no aplica a este formato.
- Latencia y throughput medidos: encoder 9.2 ms y extremo a extremo 78.5 ms para 11.29 s de audio, RTF 0.0070 (~143x tiempo real) en Arc B580.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos en la informacion disponible. Como referencia estructural, el resto de variantes oficiales de ai-sage/GigaAM-v3 y el modelo base sin cuantizar servirian como alternativas directas, pero no se dispone de metricas comparativas publicadas en esta fuente.

| Modelo | Tipo | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| FqU/GigaAM-v3-E2E-RNNT-OpenVINO-FP16 | Conformer + RNN-T, FP16 IR | Ruso | MIT | OpenVINO IR |
| ai-sage/GigaAM-v3 (base, rama `e2e_rnnt`) | Conformer + RNN-T, PyTorch | Ruso | MIT | original PyTorch |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ruso; no hay capacidades multilingues.
- Las grabaciones de mas de ~25 s deben segmentarse por pausas (por ejemplo con Silero VAD) antes de pasar el encoder; no gestiona audio largo de forma nativa en este export.
- Es una conversion comunitaria, no oficial: los pesos y grafos los produce FqU a partir de la rama `e2e_rnnt` en el commit pinneado `7655ad717f8122257385bb4b2f373db3697e8680`; conviene verificar las sumas SHA-256 con `sha256sum -c SHA256SUMS`.
- La decodificacion es greedy RNN-T con un limite de 10 iteraciones por paso de tiempo en el ejemplo; puede no ser la decodificacion optima para todos los dominios.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; el autor remite a la model card de ai-sage/GigaAM-v3 para benchmarks de dominio y limitaciones.
- La licencia MIT permite uso comercial con atribucion a SaluteDevelopers / Sber / ai-sage; el archivo LICENSE y la atribucion deben conservarse.
- El `encoded_len` del encoder es int32, mientras que la entrada `length` es int64; es un detalle de tipos a tener en cuenta al integrar.
- El formato de entrada exige exactamente el mismo preprocesado que el modelo original (16 kHz mono, 64 bins HTK, `center=False`, Hann); cualquier desviacion degrada la transcripcion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FqU/GigaAM-v3-E2E-RNNT-OpenVINO-FP16
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3/tree/e2e_rnnt
- Articulo: GigaAM: Efficient Self-Supervised Learner for Speech Recognition (Interspeech 2025): https://arxiv.org/abs/2506.01192
- Proyecto BRT ArcVoice: https://github.com/root-keeper/BRT-ArcVoice
