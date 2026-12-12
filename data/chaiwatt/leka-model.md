# chaiwatt/LeKa-model

## Resumen

LeKa-model es un paquete de pesos en formato ONNX para reconocimiento automatico del habla (ASR) en tailandes con capacidad de streaming, empaquetado por el usuario chaiwatt para la aplicacion de escritorio LeKa de NPC Solution and Service. No se trata de un modelo entrenado desde cero: es una exportacion a ONNX Runtime del modelo `iapp/OpenThai2.0-ASR-Streaming`, un ajuste fino en tailandes realizado por iApp Technology sobre el modelo NVIDIA `nemotron-3.5-asr-streaming-0.6b`. Los pesos se mantienen sin cambios en FP32; unicamente cambia el formato de fichero para permitir inferencia local en CPU sin dependencias de NeMo.

El repositorio incluye, ademas del ASR, dos componentes auxiliares de NVIDIA exportados tambien a ONNX: TitaNet-Large para embeddings de hablante (192 dimensiones) y Nemotron-3-Diarization (Sortformer en streaming, hasta 8 hablantes) para diarizacion. El conjunto pesa 2,8 GB y esta pensado para ejecutarse integramente en el equipo del usuario, sin enviar audio a servidores externos.

Su relevancia radica en dos factores: por un lado, ofrece una via practica de desplegar ASR tailandes en streaming con baja latencia (560 ms) sobre ONNX Runtime, sin el ecosistema NeMo; por otro, la licencia OpenMDW 1.1 permite redistribucion y uso comercial bajo sus terminos, algo poco habitual en modelos ASR de este tipo. Es un modelo de nicho (solo tailandes) orientado a transcripcion en tiempo real y reunion multihablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder) + RNN-T (decoder LSTM de 2 capas + joint network) |
| Parametros totales | 0,6 B (aproximado, segun el modelo base nemotron-3.5-asr-streaming-0.6b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ASR en streaming); latencia de chunk de 560 ms, `att_context_size` [56, 6] |
| Tipos de cuantizacion | ASR en FP32; diarizador en INT8 dinamico (MatMul) para CPU |
| Idiomas soportados | tailandes (th) |
| Licencia | OpenMDW License Agreement 1.1 (ASR y diarizador); TitaNet-Large bajo CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joint.onnx`, `speaker.onnx`, `diar.onnx`) mas ficheros binarios auxiliares (`.data`, `.bin`, `.json`) |

## Arquitectura y entrenamiento

El componente ASR sigue la arquitectura FastConformer cache-aware de NVIDIA, con un encoder que procesa un unico paso de streaming por invocacion, incluyendo el prompt de idioma y la proyeccion conjunta del encoder. El decoder es una red de prediccion RNN-T basada en LSTM de dos capas, y la joint network produce logits sobre un vocabulario de 14.988 tokens mas el token blank. El front-end log-mel esta fijado en 128 mels, `n_fft` 512, hop 160 y pre-enfasis 0,97. La decodificacion es greedy, con un maximo de 2 simbolos por frame y un offset de blank aplicado en tiempo de decodificacion (−2,0 en modo conversacion, −1,0 en modo estandar).

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus tailandes ni si se aplicaron tecnicas de RLHF o ajuste supervisado mas alla del fine-tuning sobre el modelo base. El autor indica que los pesos son identicos a los del modelo original y que la exportacion se valido contra el decoder de NeMo, obteniendo texto identico en todos los clips de prueba. El componente de diarizacion sustituye FlexAttention por atencion plana equivalente para permitir la exportacion, con verificacion frente a la ejecucion en streaming de NeMo (mismas decisiones de hablante en FP32, 99,9 % en INT8).

## Capacidades

- Transcripcion de voz a texto en tailandes en tiempo real con latencia de 560 ms.
- Streaming por chunks con cache de atencion, adecuado para audio continuo sin cortes.
- Decodificacion greedy determinista con control de offset de blank para contextos conversacionales o estandar.
- Extraccion de embeddings de hablante de 192 dimensiones mediante TitaNet-Large.
- Diarizacion en streaming de hasta 8 hablantes con Sortformer (Nemotron-3-Diarization).
- Ejecucion local en CPU mediante ONNX Runtime, sin envio de audio a servicios externos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingue limitada al tailandes; no se documenta soporte de otros idiomas.

## Casos de uso

- Transcripcion de reuniones en sala: combinando el ASR con el diarizador Sortformer, la aplicacion LeKa puede etiquetar quien habla en cada momento (hasta 8 hablantes) y generar actas con atribucion de intervenciones, todo en local.
- Subtitulado en directo de eventos o clases en tailandes: la latencia de 560 ms y el modo streaming permiten generar subtitulos casi en tiempo real sin infraestructura en la nube.
- Asistentes de voz para aplicaciones de escritorio: el paquete ONNX se integra en ONNX Runtime y permite dictado por voz en herramientas ofimaticas o editores, manteniendo el audio en el equipo del usuario.
- Cumplimiento y privacidad en entornos sensibles: al no salir el audio del ordenador, encaja en despachos legales, clinicas o administraciones con requisitos de confidencialidad estrictos.
- Analisis de grabaciones de atencion al cliente: transcripcion por lotes de llamadas en tailandes con separacion de agente y cliente mediante los embeddings de hablante.
- Investigacion en ASR tailandes: al ser una exportacion fiel del modelo de iApp, sirve como referencia reproducible para comparar pipelines NeMo frente a ONNX Runtime.
- Integracion en aplicaciones de terceros: la licencia OpenMDW 1.1 permite redistribuir los pesos dentro de productos propios siempre que se respeten sus condiciones de atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, CER, MMLU u otros) en la informacion disponible. El autor unicamente documenta verificaciones de equivalencia: texto identico frente al decoder de NeMo en todos los clips de prueba para el ASR, y coincidencia del 99,9 % en las decisiones de hablante del diarizador en INT8 respecto a FP32.

## Requisitos de hardware

- VRAM/RAM estimada: al ejecutarse en ONNX Runtime sobre CPU, no requiere GPU; el conjunto completo ocupa 2,8 GB en disco, y el ASR en FP32 necesita del orden de 1-2 GB de RAM en ejecucion.
- GPU recomendadas: no se especifican; el diseno esta orientado a CPU. Cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) podria acelerar la inferencia, pero no se documentan requisitos.
- Compatibilidad con GPU de consumo: si, el modelo esta pensado para equipos de escritorio convencionales sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (unica via documentada); no se proporcionan pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un modelo ASR de este tipo.
- Latencia y throughput: latencia de chunk de 560 ms en el ASR y 2,32 s en el diarizador (chunk de 25 frames mas 4 de contexto derecho); no se documenta throughput en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/latencia | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LeKa-model (este) | 0,6 B | 560 ms streaming | Tailandes | OpenMDW 1.1 | ONNX |
| iapp/OpenThai2.0-ASR-Streaming | 0,6 B | streaming (NeMo) | Tailandes | OpenMDW 1.1 | NeMo |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6 B | streaming | Multilingue (segun modelo base) | no disponible en la informacion | NeMo |
| Whisper (variantes) | 39 M - 1,55 B | no streaming nativo | Multilingue | MIT | safetensors, GGUF, etc. |

La comparacion con Whisper es orientativa: Whisper no ofrece streaming nativo con cache de atencion y su rendimiento en tailandes no se ha verificado en la informacion disponible. Frente al modelo original de iApp, la unica diferencia es el formato (ONNX frente a NeMo), con pesos identicos.

## Limitaciones y advertencias

- Solo soporta tailandes; no es util para otros idiomas sin reentrenamiento.
- Es un modelo ASR puro: no genera texto libre, no razona y no soporta tool calling ni agentes.
- Riesgo de errores de transcripcion en audio con ruido, acentos regionales o vocabulario tecnico no cubierto por el corpus de entrenamiento; no se publican tasas de error.
- La diarizacion esta limitada a 8 hablantes y sufre una perdida de precision del 0,1 % al usar INT8 frente a FP32.
- La licencia OpenMDW 1.1 impone condiciones de atribucion y uso; es necesario revisar el fichero LICENSE antes de un despliegue comercial, especialmente por la combinacion con TitaNet-Large (CC-BY-4.0).
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No se documentan sesgos especificos, pero al estar entrenado sobre un fine-tuning tailandes, puede presentar sesgos dialectales o de dominio no declarados.
- El modelo base indicado en los tags (`OpenThai2.1-ASR-Streaming-20261202`) difiere del indicado en la model card (`OpenThai2.0-ASR-Streaming`); conviene verificar cual es la version efectiva antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chaiwatt/LeKa-model
- Modelo base en Hugging Face: https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming
- Modelo NVIDIA de origen: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- TitaNet-Large (hablante): https://huggingface.co/nvidia/speakerverification_en_titanet_large
- Nemotron-3-Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Aplicacion LeKa: https://npcsolutionandservice.com/products/leka
- Sitio del desarrollador: https://npcsolutionandservice.com/
