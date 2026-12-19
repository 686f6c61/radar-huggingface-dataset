# ishekkhal/flinch

## Resumen

Flinch v9 es un modelo visual de privacidad de código abierto desarrollado por Abhishek Khanra (usuario `ishekkhal` en Hugging Face) que detecta y localiza secretos en pantalla en tiempo real. Se distribuye como un pipeline de tres etapas en formato ONNX: un detector de texto y códigos QR, un motor OCR basado en CNN pura con CTC y un transformer de privacidad sobre layout 2D. El conjunto suma 2.698.373 parámetros (10,31 MB en FP32), lo que permite ejecutarlo en hardware de consumo sin APIs en la nube, sin motores OCR externos y sin LLM.

El modelo resuelve un problema concreto: redactar información sensible (contraseñas, claves, datos personales, cadenas de conexión) que aparece en capturas de pantalla, vídeos o interfaces de escritorio antes de que se comparta o se registre. Su relevancia radica en que combina detección, OCR y clasificación de PII en un único pipeline ligero, con latencias medias de 15-21 ms en un Apple MacBook Pro M4 Pro y una huella de memoria mínima.

La versión v9 se entrenó en una única NVIDIA RTX 4060 de 8 GB con AMP en bf16, y se evaluó con el benchmark StreamBench 1.1 en tres pistas separadas (Classic, Street y Clean). La licencia Apache 2.0 permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 etapas: detector CNN (texto y QR), OCR CNN pura con CTC y transformer de layout 2D |
| Parametros totales | 2.698.373 (detector: 829.954; OCR: 942.401; layout: 926.018) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | MAX_CHARS = 128 caracteres por línea en la etapa de layout |
| Tipos de cuantizacion | FP32 ONNX (10,31 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Solo ASCII (97 clases en el OCR); no cubre texto no latino |
| Licencia | Apache 2.0 (Copyright 2026 Abhishek Khanra) |
| Formato de pesos | ONNX (`det_v8.onnx`, `ocr_v7_b32.onnx`, `layout_v9.onnx`) |

## Arquitectura y entrenamiento

El pipeline encadena tres modelos independientes. La primera etapa (`det_v8.onnx`, 829.954 parámetros, 3,16 MB) es un detector de texto y códigos QR que recibe imágenes BGR de 640x640 y produce mapas de 320x320 con 2 canales. La segunda (`ocr_v7_b32.onnx`, 942.401 parámetros, 3,59 MB) es un OCR de línea basado en CNN pura con decodificación CTC y batch estático B=32, con 97 clases ASCII. La tercera (`layout_v9.onnx`, 926.018 parámetros, 3,56 MB) es un transformer de privacidad sobre layout 2D que consume `char_ids` y características geométricas (`geom`) con `MAX_CHARS=128` para clasificar qué fragmentos son sensibles.

El entrenamiento se realizó en tres fases. La etapa 1 aplicó destilación offline sobre 3.429 fotos de COCO val2017 (CC-BY 4.0) usando `PaddlePaddle/PP-OCRv6_tiny_det_onnx` (Apache 2.0) como profesor; no se incluyen pesos ni código de Paddle. La etapa 3 combinó generadores sintéticos propios de escritorio, UI y logs con los conjuntos `nvidia/Nemotron-PII` (CC-BY 4.0) y `piimb/privy` (MIT). El autor declara cero filtración del benchmark: StreamBench 1.1 se usó solo como evaluación aislada de solo lectura. El entrenamiento se ejecutó en una RTX 4060 de 8 GB con AMP en bf16.

## Capacidades

- Detección de texto y códigos QR en imágenes y fotogramas de vídeo.
- OCR de líneas en ASCII (97 clases) con decodificación CTC.
- Clasificación de PII y secretos sobre layout 2D mediante transformer con características geométricas.
- Redacción en tiempo real de secretos en pantalla (el pipeline está orientado a `redaction`).
- Procesamiento local sin dependencias de nube, OCR externo ni LLM.
- Ejecución con ONNX Runtime usando Execution Providers CoreML (macOS) y CPU.
- Optimización para flujos de vídeo: diferencia de fotogramas a 320x180 con umbral `diff.max() <= 3` y `HOLD_FRAMES = 2`.
- No dispone de tool calling, capacidades de agente, multimodalidad de audio ni modo de razonamiento extendido.

## Casos de uso

- Redacción automática de capturas de pantalla antes de compartirlas: el pipeline detecta texto, ejecuta OCR y clasifica fragmentos sensibles, permitiendo enmascarar contraseñas, tokens o datos personales en herramientas de soporte o tickets.
- Protección de grabaciones de pantalla en soporte remoto: al procesar fotogramas con diferencia de imagen y `HOLD_FRAMES = 2`, el modelo puede redactar secretos en tiempo real durante sesiones compartidas con latencias medias de 15-21 ms.
- Cumplimiento de privacidad en pipelines de datos: integrado en un paso previo de ingesta, filtra PII de imágenes y capturas antes de almacenarlas o enviarlas a sistemas de análisis.
- Monitorización de escritorios corporativos: al ejecutarse localmente con ONNX Runtime y sin nube, permite auditar pantallas en equipos con requisitos de soberanía de datos.
- Enmascarado de logs visuales y paneles de administración: la etapa de layout 2D clasifica cadenas de conexión, credenciales y campos de formulario antes de exportar capturas a documentación.
- Filtrado de datos en aplicaciones de mensajería o edición de imágenes: el modelo puede actuar como red de seguridad en tiempo real antes de que el usuario publique una imagen con información sensible.
- Evaluación de privacidad en dispositivos de borde: su tamaño de 10,31 MB y su ejecución en CPU o CoreML lo hacen apto para portátiles y equipos de consumo sin GPU dedicada.

## Benchmarks y rendimiento

Resultados oficiales de StreamBench 1.1, evaluados en un Apple MacBook Pro M4 Pro (24 GB) con ONNX Runtime CoreML EP + CPU EP, `BOX_THRESH = 0.35`, `MAX_CHARS = 128`, `HOLD_FRAMES = 2` y diferencia de fotogramas 320x180 (`diff.max() <= 3`):

| Pista | Datos | Puntuacion | Latencia media | p95 | Max |
|---|---|---|---|---|---|
| Classic | 400 vídeos, 13.034 apariciones de secretos | 39,37 / 100 (IC 95%: 38,16-41,13) | 21,07 ms | 33,66 ms | 292,78 ms |
| Street | 60 vídeos, 1.506 apariciones de secretos | 11,61 / 100 | 15,49 ms | 23,61 ms | 190,10 ms |
| Clean | 100 sesiones, 18.000 fotogramas | 0,742% de pérdida de palabras (9,77% de fotogramas interrumpidos) | no disponible | no disponible | no disponible |

El conjunto completo se ejecutó en 2 h 58 min 27 s sin fallos. StreamBench 1.1 puntúa cada pista por separado y no publica una media combinada.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 10,31 MB en FP32 ONNX, por lo que cabe holgadamente en cualquier GPU de consumo; no se documenta consumo de VRAM en ejecución más allá del entrenamiento (RTX 4060 de 8 GB con AMP en bf16).
- GPU recomendadas: no se especifican; el autor reporta ejecución en Apple MacBook Pro M4 Pro (24 GB) con CoreML EP y CPU EP.
- Cabe en GPU de consumo: sí, dado el tamaño de 10,31 MB; también funciona en CPU.
- Opciones de despliegue: ONNX Runtime con Execution Providers CoreML (macOS) y CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21,07 ms de media (p95 33,66 ms) en Classic y 15,49 ms de media (p95 23,61 ms) en Street sobre M4 Pro; throughput no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de detección de PII visual u OCR ligero. Los modelos citados en la model card (`PaddlePaddle/PP-OCRv6_tiny_det_onnx`, `nvidia/Nemotron-PII`, `piimb/privy`) se usaron como profesor o como fuentes de datos de entrenamiento, no como alternativas evaluadas frente a Flinch.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flinch v9 | 2,70 M | 128 caracteres por línea | StreamBench 1.1: 39,37 Classic / 11,61 Street | Apache 2.0 | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- OCR solo ASCII (97 clases): no cubre texto no latino (ruso, japonés, coreano, chino, kazajo) ni intercomunicadores o números de portal muy pequeños (0-11 px), lo que explica el 11,61 / 100 en la pista Street.
- Fugas conocidas en v9: frases semilla BIP-39 de varias palabras (100,00% de fuga), valores de contraseña dependientes de contexto (93,41%), `cvc` (93,27%), `expiry` (91,93%), `dob` (91,87%), `widget` (87,18%) y `connstr` (80,61%). Estos son los objetivos declarados para v10.
- El autor lo define como una red de seguridad de privacidad en tiempo real, no como una garantía de seguridad al 100%.
- La puntuación Classic de 39,37 / 100 indica una cobertura parcial de los secretos evaluados; no debe asumirse redacción completa.
- La pista Clean reporta un 0,742% de pérdida de palabras y un 9,77% de fotogramas interrumpidos, lo que implica cierto impacto en la legibilidad del contenido no sensible.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución (Copyright 2026 Abhishek Khanra); no se documentan restricciones adicionales.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0,0 GB, por lo que la disponibilidad de los pesos debe verificarse en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ishekkhal/flinch
- Repositorio GitHub: https://github.com/IshekKhal/flinch
- Profesor de destilación citado: `PaddlePaddle/PP-OCRv6_tiny_det_onnx` (Apache 2.0)
- Conjuntos de datos citados: `nvidia/Nemotron-PII` (CC-BY 4.0), `piimb/privy` (MIT), COCO val2017 (CC-BY 4.0)
- Benchmark citado: StreamBench 1.1 (sin enlace disponible en la información proporcionada)
