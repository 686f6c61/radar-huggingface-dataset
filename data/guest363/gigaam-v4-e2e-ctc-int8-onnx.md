# guest363/gigaam-v4-e2e-ctc-int8-onnx

## Resumen

GigaAM-v4 e2e CTC (ONNX INT8) es una compilación cuantizada del modelo de reconocimiento automático del habla `ai-sage/GigaAM-v4`, publicada por el usuario `guest363` como artefacto listo para inferencia local en CPU. El modelo original lo desarrolla el equipo de GigaAM (Sber) y esta variante conserva únicamente la cabeza `e2e` del decodificador CTC, exportada a ONNX con cuantización entera de 8 bits (QInt8, canal por canal) sobre las capas lineales. El resultado pesa 230,6 MB frente a los 907,8 MB de la versión FP32, es decir, una reducción de 3,9 veces.

La relevancia práctica de esta ficha reside en el binomio tamaño/velocidad: el modelo devuelve `log_probs` de forma `[batch, out_frames, 146]` en lugar de aplicar `argmax` dentro del grafo, lo que permite búsqueda por haz con vocabulario de términos, estimación de confianza por palabra y alineamiento de marcas temporales. La compilación está pensada para la aplicación Podtekst y es compatible con ONNX Runtime estándar en Linux, Windows, macOS y Android.

El modelo reconoce principalmente ruso (idioma de los corpus de evaluación: FLEURS-ru, Golos-farfield, Golos-crowd) y declara también inglés en sus metadatos, aunque no se aportan métricas para este segundo idioma. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Zapformer con cabeza CTC `e2e` (exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana dependiente del encoder) |
| Tipos de cuantizacion | QInt8 simetrico `per_channel=True` en capas lineales (MatMul, Gemm); convoluciones sin cuantizar |
| Idiomas soportados | Ruso (principal, con métricas); inglés declarado en metadatos sin evaluación publicada |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero `gigaam_ctc_q.onnx`, 230,6 MB / 241.822.980 bytes) |
| Vocabulario | 145 caracteres + token `<blk>` (clase 145) = 146 clases |
| Entrada de audio | mono, 16 kHz, `float32` |
| Salida | tensor `log_probs` `[batch, out_frames, 146]` |
| Preprocesado mel | `n_mels=64`, `n_fft=320`, `hop_length=160`, `mel_scale="htk"`, `center=False`, sin `preemphasis` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo base es GigaAM-v4, un sistema ASR con encoder de tipo Zapformer (arquitectura convolucional-recurrente con atención, según la nomenclatura del autor original) y decodificación CTC. La rama `revision="ctc"` del modelo original contiene dos cabezas, `e2e` y `raw`; esta compilación exporta únicamente la cabeza `e2e`, que produce texto con puntuación, mayúsculas, dígitos y la letra «ё». El export estándar `DualASRExport` aplica `argmax` dentro del grafo y descarta las probabilidades, por lo que el autor reescribió la exportación para conservar el tensor `log_probs`.

El proceso de cuantización aplicó primero `quant_pre_process` al grafo y después cuantizó solo las capas lineales. La elección de QInt8 simétrico con `per_channel=True` se justifica empíricamente: reduce el MAE de las log-probabilidades respecto a FP32 de 1,107 a 0,451 y además es más rápido que `QUInt8`. No se cuantizaron las nueve capas `Conv` porque el ahorro era de solo 0,4 MB y el MAE empeoraba hasta 1,130. Las optimizaciones de grafo (`DynamicQuantizeMatMul`, `QuickGelu`) se grabaron en el fichero con `ORT_ENABLE_EXTENDED`, lo que reduce el tiempo de carga de 2,39 s a 0,97 s. No hay nodos dependientes de hardware (`Nchwc`): los grafos resultantes de `ORT_ENABLE_EXTENDED` y `ORT_ENABLE_ALL` son idénticos byte a byte.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino supervisado en el modelo base.

## Capacidades

- Reconocimiento de voz en ruso con salida que incluye puntuación, mayúsculas, dígitos y la letra «ё» (cabeza `e2e`).
- Salida de log-probabilidades por fotograma, apta para decodificación con búsqueda por haz y para reordenar hipótesis con un modelo de lenguaje externo o un vocabulario de términos.
- Estimación de confianza por token y por palabra, útil para filtrado de transcripciones y control de calidad.
- Alineamiento de marcas temporales a nivel de carácter o palabra a partir de la matriz CTC.
- Ejecución en CPU sin GPU mediante ONNX Runtime, con sesión precargada en menos de un segundo.
- Compatibilidad multiplataforma declarada: Linux, Windows, macOS y Android.
- Idioma inglés declarado en los metadatos del modelo, sin métricas publicadas.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de pódcasts y entrevistas en ruso: la aplicación Podtekst es el caso de referencia; el modelo devuelve log-probabilidades que permiten aplicar un vocabulario de términos del dominio y revisar la confianza por palabra antes de publicar.
- Subtitulado con marcas temporales: el alineamiento CTC sobre `log_probs` permite derivar tiempos por palabra o por carácter, necesario para generar ficheros SRT o VTT sincronizados.
- Búsqueda por palabras clave en archivos de audio: con un vocabulario de términos y búsqueda por haz sobre las log-probabilidades se puede forzar la detección de nombres propios, siglas o jerga técnica que un decodificador voraz perdería.
- Transcripción en dispositivo móvil: el tamaño de 230,6 MB y el soporte de ONNX Runtime en Android permiten integrar el modelo en aplicaciones sin conexión, sin depender de servicios en la nube.
- Procesamiento por lotes en servidores sin GPU: con un RTF de 0,0113 (unas 88 veces más rápido que el tiempo real en 8 hilos de CPU) es viable transcribir grandes volúmenes de audio en infraestructura de CPU convencional.
- Control de calidad de transcripciones: la confianza media por token (0,9790 en FLEURS-ru, 0,9672 en Golos-crowd) permite marcar segmentos de baja confianza para revisión humana en lugar de revisar todo el material.
- Análisis de audio en entornos ruidosos: los conjuntos Golos-farfield y Golos-crowd, con WER de 0,0553 y 0,1316 respectivamente, sirven de referencia para decidir si el modelo es suficiente en grabaciones de campo o de multitud.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todos los conjuntos son de ruso; la evaluación se hizo con `CPUExecutionProvider` y 8 hilos. El RTF se midió sobre 150 ficheros (813,5 s de audio) de FLEURS-ru y Golos-farfield.

| Variante | Tamano (MB) | Carga (s) | RTF | FLEURS-ru (50) WER / CER | Golos-farfield (100) WER / CER | Golos-crowd (300) WER / CER | MAE log_probs |
|---|---:|---:|---:|---:|---:|---:|---:|
| v4 FP32 (referencia) | 907,8 | 2,39 | 0,0232 (43x) | 0,0452 / 0,0148 | 0,0574 / 0,0141 | 0,1322 / 0,1025 | 0,000 |
| v4 QInt8 per_channel=True (esta compilacion) | 230,6 | 0,97 | 0,0113 (88x) | 0,0441 / 0,0141 | 0,0553 / 0,0138 | 0,1316 / 0,1011 | 0,451 |
| v4 QInt8 per_channel=False | 229,7 | 0,95 | 0,0124 (81x) | 0,0463 / 0,0151 | 0,0596 / 0,0148 | 0,1309 / 0,1001 | 1,107 |
| v4 QInt8 per_channel=False + Conv | 229,2 | 0,99 | 0,0125 (80x) | 0,0452 / 0,0151 | 0,0574 / 0,0145 | 0,1309 / 0,0998 | 1,130 |
| v4 QUInt8 per_channel=False | 229,7 | 0,99 | 0,0193 (52x) | 0,0452 / 0,0148 | 0,0574 / 0,0154 | 0,1309 / 0,1012 | 0,886 |
| v4 QUInt8 sin quant_pre_process | 229,9 | 0,94 | 0,0194 (51x) | 0,0463 / 0,0159 | 0,0596 / 0,0161 | 0,1329 / 0,1018 | 0,900 |
| v3 e2e CTC int8 (version anterior) | 214,5 | 0,78 | 0,0228 (44x) | 0,0542 / 0,0207 | 0,0681 / 0,0194 | 0,1625 / 0,1192 | no disponible |

Datos adicionales: la confianza media de los tokens reconocidos es de 0,9790 en FLEURS-ru, 0,9797 en Golos-farfield y 0,9672 en Golos-crowd (FP32: 0,9790 / 0,9818 / 0,9677). Con `ORT_ENABLE_ALL` la carga sube a 1,02 s y el RTF baja a 0,0117 (unas 85 veces más rápido que el tiempo real). Respecto a GigaAM-v3 int8, la mejora es de 1,0 a 3,1 puntos porcentuales de WER en los tres conjuntos y el doble de velocidad. La discrepancia máxima entre la salida FP32 de ONNX y la de PyTorch es de 6,0e-5 sobre 313 fotogramas.

## Requisitos de hardware

- Inferencia en CPU: es el modo previsto. El modelo está cuantizado para CPU y no requiere GPU.
- VRAM estimada: no aplica en el escenario objetivo; para una hipotética ejecución en GPU mediante `CUDAExecutionProvider` no se publican cifras.
- GPU recomendadas: no disponible; el autor no documenta despliegue en GPU.
- Cabida en GPU de consumo: el fichero de 230,6 MB cabría en cualquier GPU con más de 1 GB de memoria, pero no se han publicado pruebas en ese entorno.
- Memoria del sistema: no se especifica un mínimo; el tamaño del fichero y la carga en menos de un segundo sugieren requisitos modestos, aunque no hay cifra oficial.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`) con `ORT_ENABLE_EXTENDED` o `ORT_ENABLE_ALL`; el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: RTF de 0,0113 con 8 hilos de CPU, equivalente a unas 88 veces el tiempo real; carga de sesión de 0,97 s (1,02 s con `ORT_ENABLE_ALL`).
- Dependencias del ejemplo: Python 3.10 o superior, `numpy`, `onnxruntime`, `soundfile`, `torch`, `torchaudio`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER FLEURS-ru | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM-v4 e2e CTC ONNX INT8 (esta ficha) | no disponible | no disponible | 0,0441 | MIT | ONNX INT8, 230,6 MB |
| GigaAM-v4 FP32 (referencia) | no disponible | no disponible | 0,0452 | MIT | ONNX FP32, 907,8 MB |
| GigaAM-v3 e2e CTC int8 | no disponible | no disponible | 0,0542 | no disponible en la informacion | ONNX INT8, 214,5 MB |

No se dispone de datos de otros sistemas ASR comparables (por ejemplo Whisper) en la información proporcionada, por lo que la comparación se limita a las variantes del propio GigaAM documentadas por el autor.

## Limitaciones y advertencias

- El modelo está evaluado solo en ruso; el inglés figura en los metadatos sin métricas, por lo que su rendimiento en ese idioma es desconocido.
- Es una compilación de un tercero (`guest363`), no una publicación oficial de ai-sage; la reproducibilidad depende de los scripts del autor, que no se detallan en la model card.
- La cuantización introduce un MAE de 0,451 en las log-probabilidades frente a FP32; aunque el WER no empeora, los umbrales de confianza calibrados sobre FP32 pueden requerir reajuste.
- El vocabulario es posicional y no contiene el símbolo `▁`; la primera entrada es un espacio normal, por lo que el parseo debe hacerse con `rsplit(" ", 1)` y no con `split()`, un error fácil de cometer.
- El preprocesado mel es estricto: sin `preemphasis`, con `center=False`, `n_mels=64`, `n_fft=320`, `hop_length=160` y `mel_scale="htk"`; desviarse de estos parámetros degrada la transcripción.
- La entrada debe ser mono a 16 kHz en `float32`; no se documenta el comportamiento con otras frecuencias ni con audio multicanal.
- Solo se exporta la cabeza `e2e`; la cabeza `raw` del modelo original no está disponible en esta compilación.
- Riesgo de alucinación y de errores en nombres propios, siglas y términos técnicos, mitigable con búsqueda por haz y vocabulario, pero no eliminable.
- El WER en Golos-crowd (0,1316) es notablemente superior al de FLEURS-ru (0,0441), lo que indica degradación en audio con solapamiento de voces o ruido de multitud.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del repositorio original de GigaAM antes de redistribuir.
- No hay información sobre sesgos demográficos, acentos regionales ni variedades del ruso distintas de las presentes en los corpus de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guest363/gigaam-v4-e2e-ctc-int8-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Aplicación Podtekst: https://guest363.github.io/Podtekst/
- Repositorio GitHub de Podtekst: https://github.com/guest363/Podtekst
