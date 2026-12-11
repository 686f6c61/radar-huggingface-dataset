# Monster-Code/Jalapeno-ASR-preview

## Resumen

Jalapeno-ASR-preview es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por Monster-Code, disenado especificamente para inferencia en streaming de baja latencia. Con solo 56,88 millones de parámetros, emplea una arquitectura de transformer causal con CTC y embeddings posicionales rotatorios (RoPE), junto con un esquema de lookahead de 160 ms (4 frames) que permite transcripcion casi en tiempo real manteniendo una ventana de contexto limitada.

El modelo se entrena sobre una mezcla multidominio que cubre habla leida, conversacional, de reuniones y con acento, incluyendo LibriSpeech, AMI, People's Speech y VoxPopuli. Su propuesta de valor principal es el rendimiento: alcanza un promedio de 2.430x RTFx en GPU, lo que lo situa como una opcion extremadamente rapida para despliegues de alto throughput donde el coste computacional y la latencia son criticos.

Es relevante ahora porque ocupa un nicho poco cubierto: modelos ASR en streaming muy compactos con licencia Apache 2.0, que pueden ejecutarse en hardware modesto y servir como base para sistemas de transcripcion en vivo, subtitulado o asistentes de voz. No obstante, la precision reportada (WER medio del 37,95% en el suite de Open ASR Leaderboard) indica que es un modelo de preview orientado a velocidad mas que a exactitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal CTC con RoPE y subsampling convolucional 2D causal |
| Parametros totales | 56,88 M (~228 MB en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (streaming con lookahead de 160 ms / 4 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 109,9 GB; la model card muestra definicion en PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer causal para CTC. La entrada de audio pasa por un subsampling convolucional 2D causal que reduce la dimension temporal 4x, con un stride de frame de 40 ms. El encoder consta de 16 capas transformer con `d_model=512`, 8 cabezas de atencion, `dim_feedforward=2048` y RoPE sin parametros adicionales. La atencion es causal con un lookahead de 4 frames (160 ms), lo que permite emitir transcripciones de forma incremental sin esperar al final del audio.

El entrenamiento se realizo durante 284.000 pasos con perdida CTC sobre splits de entrenamiento sin fuga de datos: LibriSpeech (clean y other), AMI Meeting Corpus (ihm), People's Speech (clean) y VoxPopuli (en). No se menciona uso de RLHF, DPO ni decodificacion especulativa. La innovacion tecnica principal es la combinacion de causalidad estricta con RoPE y un lookahead corto, que habilita streaming real con coste computacional minimo.

## Capacidades

- Reconocimiento de voz en ingles en modo streaming con latencia de chunk de 160 ms.
- Transcripcion de habla leida, conversacional, de reuniones y con acento (segun los dominios de entrenamiento).
- Decodificacion CTC greedy con vocabulario de caracteres (minusculas, apostrofo, guion, coma y punto).
- Inferencia de alto throughput (hasta 4.049x RTFx en algunos benchmarks).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio mas alla del ASR.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Subtitulado en vivo de reuniones y videoconferencias: el lookahead de 160 ms y el bajo coste permiten generar subtitulos casi en tiempo real en el navegador o en servidores modestos, integrándose con herramientas como AMI o WebRTC.
- Transcripcion de alto volumen por lotes: con 2.430x RTFx de media, un solo GPU puede procesar miles de horas de audio al dia, adecuado para pipelines de mineria de datos o indexacion de archivos de audio.
- Asistentes de voz embebidos: sus 56,88 M de parametros (~228 MB en FP32) permiten desplegarlo en dispositivos edge o CPUs, sirviendo como capa ASR en asistentes locales sin conexion.
- Analitica de centros de contacto: transcripcion de llamadas para extraccion de palabras clave, cumplimiento y busqueda, aprovechando su rendimiento en habla conversacional (AMI, People's Speech).
- Prototipado rapido de productos de voz: al ser un modelo compacto con licencia Apache 2.0 y codigo de inferencia autocontenido, sirve como baseline para validar ideas antes de invertir en modelos mayores.
- Investigacion en ASR en streaming: su arquitectura causal con RoPE y lookahead configurable lo convierte en una base reproducible para experimentos academicos sobre latencia y precision.
- Transcripcion de audio con acentos y dominios diversos: entrenado con VoxPopuli y LibriSpeech other, puede usarse en entornos con variabilidad de hablantes, aunque con precision limitada.

## Benchmarks y rendimiento

Resultados reportados en la model card (WER normalizado con `EnglishTextNormalizer` de Whisper, 100 utterances por split, decodificacion CTC greedy, lookahead de 160 ms):

| Benchmark | Split | WER (%) | RTFx |
|---|---|---|---|
| URGENT24 (LibriSpeech Dev-Clean) | validation | 17,60 | 932,2x |
| Voice Arena (LibriSpeech Test-Clean) | test | 21,20 | 1.249,1x |
| SPGISpeech | test | 37,80 | 2.894,3x |
| GigaSpeech-Cleaned | test | 38,60 | 2.964,0x |
| VoxPopuli-AA-Cleaned | test | 40,80 | 4.049,7x |
| Monsoon (LibriSpeech Test-Other) | test | 41,60 | 812,7x |
| AMI-Cleaned | test | 43,70 | 2.742,7x |
| Earnings22-Cleaned-AA-chunked | test | 62,30 | 3.802,1x |
| Media de 8 tareas | — | 37,95 | 2.430,84x |

No se han publicado resultados de benchmarks adicionales fuera de los indicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~228 MB de pesos mas activaciones y buffers); en FP16 o cuantizacion seria aun menor, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna con CUDA es suficiente; se beneficia de tensor cores y `scaled_dot_product_attention`. Una RTX 4090, A100 o H100 ofreceran el maximo RTFx reportado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (incluso GTX 1050 o integradas), y tambien en CPU para uso no critico en latencia.
- Opciones de despliegue: el codigo de la model card es PyTorch puro; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI. Es desplegable mediante script propio con `torch`, `numpy`, `librosa` y `huggingface_hub`.
- Latencia y throughput estimados: ~0,41 ms de computo por segundo de audio a 16 kHz en GPU; RTFx entre 812,7x y 4.049,7x segun el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jalapeno-ASR-preview | 56,88 M | Streaming, lookahead 160 ms | 37,95% medio (8 tareas) | Apache 2.0 | Hugging Face |
| Whisper tiny | 39 M | No streaming nativo | No disponible en la informacion | MIT | Hugging Face / OpenAI |
| Whisper base | 74 M | No streaming nativo | No disponible en la informacion | MIT | Hugging Face / OpenAI |
| Wav2Vec2 base | ~95 M | No streaming nativo | No disponible en la informacion | MIT / Apache 2.0 segun variante | Hugging Face |

No se dispone de datos comparativos de WER homogeneos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Precision limitada: WER medio del 37,95% y hasta 62,30% en Earnings22, lo que lo hace inadecuado para transcripcion de alta fidelidad sin revision humana.
- Solo ingles: no soporta otros idiomas.
- Vocabulario restringido a caracteres en minusculas, apostrofo, guion, coma y punto; sin numeros, mayusculas ni puntuacion compleja.
- Riesgo de alucinacion y errores en audio ruidoso, con acentos fuertes o solapamiento de hablantes, especialmente en dominios no representados en entrenamiento.
- Es un modelo "preview": puede cambiar o retirarse sin aviso.
- Aunque la licencia es Apache 2.0, conviene verificar que los datasets de entrenamiento (LibriSpeech, AMI, People's Speech, VoxPopuli) no impongan restricciones adicionales para uso comercial.
- No se documentan cuantizaciones oficiales ni integracion con frameworks de serving estandar, lo que anade trabajo de ingenieria para produccion.
- El repo ocupa 109,9 GB, muy superior al tamano del modelo, lo que puede indicar artefactos adicionales no documentados; conviene revisar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Monster-Code/Jalapeno-ASR-preview
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales en la informacion disponible.
