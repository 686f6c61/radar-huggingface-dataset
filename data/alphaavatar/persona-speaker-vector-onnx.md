# AlphaAvatar/persona-speaker-vector-onnx

## Resumen

AlphaAvatar Persona - Speaker Vector es un modelo de extraccion de embeddings de hablante (speaker verification) exportado a ONNX por el proyecto AlphaAvatar. Convierte una secuencia de filterbank Kaldi de 80 bins en un vector de 192 dimensiones que representa la identidad vocal del hablante. No genera texto ni audio: es un componente de infraestructura para pipelines de reconocimiento biométrico de voz.

El modelo deriva del checkpoint CAM++ `iic/speech_campplus_sv_zh_en_16k-common_advanced` publicado en ModelScope, de 6.907.680 parametros (27,6 MiB en ONNX, opset 13). Soporta chino e ingles a 16 kHz y esta pensado para integrarse en el plugin `alphaavatar.persona.speaker.vector` del ecosistema AlphaAvatar.

Su relevancia tecnica esta en la correccion del pooling: el export estandar de CAM++ (incluido el de sherpa-onnx) usa `AveragePool(ceil_mode=1, count_include_pad=1)`, que diverge del checkpoint PyTorch cuando la longitud agrupada no es multiplo de 100 (coseno minimo 0,845). AlphaAvatar sustituye `seg_pooling` por un pooling exacto y logra coseno minimo 0,99999999998 en todos los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (speaker embedding, CNN con segment pooling) |
| Parametros totales | 6.907.680 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; acepta cualquier numero de frames T (entrada `[N, T, 80]`) |
| Tipos de cuantizacion | no disponible (solo se distribuye FP32 en ONNX) |
| Idiomas soportados | chino e ingles (16 kHz) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (IR 7, opset 13), 27,6 MiB |

## Arquitectura y entrenamiento

CAM++ es una red convolucional para verificacion de hablante que procesa features acusticas y aplica segment pooling sobre la dimension temporal para producir un embedding fijo de 192 dimensiones. La entrada es un filterbank log-mel estilo Kaldi de 80 bins a 16 kHz, con normalizacion de media por dimension a lo largo del tiempo. El grafo acepta longitudes variables de frames sin padding fijo.

El checkpoint upstream (`campplus_cn_en_common.pt`) fue entrenado por el equipo de ModelScope sobre corpus chino-ingles; no se detalla en la informacion disponible el volumen de datos, la composicion del dataset ni si hubo tecnicas de aumento o discriminacion angular. La innovacion del artefacto de AlphaAvatar es de exportacion: reemplaza `CAMLayer.seg_pooling` por `exact_seg_pooling`, que calcula la media de cada segmento dividiendo por los frames reales en lugar de por 100. La verificacion cubre 66 conteos de frames (20 a 2001) con diferencia absoluta maxima de 1,5e-05, y 24 clips reales ASCEND (0,50-11,85 s) con diferencia maxima de 2,0e-05. El script de exportacion reproduce el `model.onnx` byte a byte con las versiones fijadas en `export/requirements.txt`.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificacion de hablante (1:1) mediante similitud coseno tras normalizacion L2.
- Identificacion de hablante (1:N) por comparacion contra un conjunto de embeddings de referencia.
- Procesamiento de audio de duracion variable sin longitud de entrada fija.
- Soporte bilingue chino-ingles.
- Integracion en el plugin `alphaavatar.persona.speaker.vector`.
- No realiza generacion de texto, codigo, vision ni tool calling.
- No dispone de modo de razonamiento ni capacidades de agente.

## Casos de uso

- Verificacion biometrica en autenticacion por voz: se extrae el embedding de una locucion y se compara por coseno contra el vector de referencia del usuario; el umbral upstream de 0,33 sirve como punto de partida.
- Diarizacion de reuniones: segmentar el audio por turnos y agrupar los embeddings resultantes para asignar hablantes en transcripciones multilingues chino-ingles.
- Control de acceso en asistentes personales: el plugin AlphaAvatar Persona puede validar que quien habla coincide con el perfil registrado antes de ejecutar acciones sensibles.
- Deteccion de suplantacion en call centers: comparar el embedding de la llamada con el del cliente registrado para marcar discrepancias y derivar a verificacion adicional.
- Indexacion y busqueda por voz en archivos de audio: almacenar embeddings normalizados y recuperar fragmentos de un mismo hablante en grandes archivos mediante busqueda vectorial.
- Personalizacion de experiencias conversacionales: identificar al interlocutor para cargar su perfil y preferencias en un asistente de voz sin requerir login explicito.
- Filtrado de calidad en pipelines de grabacion: descartar o etiquetar clips cuyo embedding se aleja del hablante esperado por ruido o cambio de microfono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (como EER sobre VoxCeleb) en la informacion disponible. Los unicos datos de evaluacion son de fidelidad del export y de la prueba de respuesta conocida:

| Prueba | Resultado |
|---|---|
| Fidelidad export vs. PyTorch (66 conteos de frames) | diferencia absoluta max. 1,5e-05; coseno min. 0,99999999999 |
| Fidelidad en audio real (24 clips ASCEND) | diferencia absoluta max. 2,0e-05; coseno min. 0,99999988 |
| Pooling estandar, longitudes no multiplo de 100 | coseno min. 0,845 (37 entradas) |
| Pooling exacto, longitudes no multiplo de 100 | coseno min. 0,99999999998 (37 entradas) |
| Respuesta conocida: mismo hablante | 0,667 |
| Respuesta conocida: hablantes distintos | 0,067 y 0,057 |

## Requisitos de hardware

- VRAM estimada: inferior a 200 MB en FP32; el modelo pesa 27,6 MiB y opera sobre tensores de tamaño proporcional a la duracion del audio.
- Inferencia en CPU viable con onnxruntime para cargas moderadas; GPU solo aporta ventaja en procesamiento por lotes.
- Cabe en cualquier GPU consumer (GTX 1050 en adelante) e incluso en dispositivos embebidos.
- Despliegue via onnxruntime (Python, C++, C#), con soporte de ejecucion en CPU, CUDA o DirectML.
- Latencia y throughput no publicados; por el tamaño del grafo, la latencia por locucion de pocos segundos es del orden de milisegundos en CPU moderna.
- Requiere preprocesado externo (torchaudio `kaldi.fbank`) y normalizacion L2 posterior, que no estan incluidas en el grafo ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Embedding | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AlphaAvatar persona-speaker-vector-onnx | 6,9 M | 192 | zh, en | Apache-2.0 | Pooling exacto; fidelidad alta a PyTorch |
| sherpa-onnx `3dspeaker_speech_campplus_sv_zh_en_16k-common_advanced.onnx` | ~6,9 M | 192 | zh, en | Apache-2.0 | Mismo checkpoint, pooling estandar; diverge en longitudes no multiplo de 100 |
| ERes2NetV2 (revisiones anteriores del mismo repo) | no disponible | no disponible | zh, en | Apache-2.0 | Version previa del repo; vectores no comparables con CAM++ |
| WeSpeaker ResNet34 (referencia de la categoria) | ~6,3 M | 256 | multi | Apache-2.0 | No evaluado en la informacion disponible |

## Limitaciones y advertencias

- Solo soporta chino e ingles; el rendimiento en otras lenguas no esta documentado.
- El grafo no incluye preprocesado ni normalizacion L2; olvidar la normalizacion invalida la similitud coseno.
- Los embeddings no son comparables con los de ERes2NetV2 ni con los de otros modelos CAM++ exportados con pooling estandar.
- El umbral de 0,33 es el del upstream; AlphaAvatar usa su propio `SPEAKER_MATCH_THRESHOLD`, que no forma parte del artefacto.
- Riesgo de confusion entre hablantes con voces similares o en audio con ruido, reverberacion o canales telefonicos; no se han publicado tasas de EER.
- Posibles sesgos por idioma, acento, edad y genero heredados del corpus de entrenamiento upstream, no documentados.
- Uso biometrico: requiere consentimiento, base legal y cumplimiento de RGPD; un embedding de voz es un dato personal.
- El modelo no verifica vivacidad (anti-spoofing); debe combinarse con deteccion de reproduccion o sintesis para evitar ataques.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del checkpoint upstream de ModelScope.

## Enlaces

- Hugging Face: https://huggingface.co/AlphaAvatar/persona-speaker-vector-onnx
- Modelo upstream en ModelScope: `iic/speech_campplus_sv_zh_en_16k-common_advanced` (tag v1.0.0)
- Repositorio AlphaAvatar (plugin `alphaavatar.persona.speaker.vector`): no disponible en la informacion proporcionada
- Export de sherpa-onnx comparado: `3dspeaker_speech_campplus_sv_zh_en_16k-common_advanced.onnx`
- Paper de CAM++: no disponible en la informacion proporcionada
