# KovaML/GigaAM-v4-RNNT-ONNX-INT8

## Resumen

GigaAM-v4-RNNT-ONNX-INT8 es una exportación a ONNX con cuantización dinámica INT8 del encoder del modelo de reconocimiento automático del habla ai-sage/GigaAM-v4 (revisión `rnnt`), publicada por KovaML. El objetivo es ejecutar ASR local en CPU con bajo consumo de memoria sin depender de PyTorch ni de Transformers. El paquete incluye el encoder RNN-T de doble cabeza (`rnnt_encoder_int8.onnx`) y el módulo `rnnt_advance.onnx`, junto con los tokenizadores SentencePiece `e2e` y `raw`.

El modelo base es un RNN-T de contexto completo orientado a ruso e inglés. Frente a la versión original en PyTorch (486 MB de safetensors) y a la exportación ONNX FP32 (966 MB), esta build reduce el tamaño en disco a 254 MB, el pico de RAM de proceso de 1.499 MB a 820 MB y el tiempo de carga de 2,72 s a 0,43 s, con un coste de +0,10–0,20 puntos porcentuales de WER en ruso y prácticamente sin cambios en inglés.

Es relevante para despliegues en entornos sin GPU, contenedores ligeros o aplicaciones de escritorio donde el coste de instalar el stack de PyTorch no es viable. El repositorio ocupa 0,3 GB y declara licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) de doble cabeza, encoder exportado a ONNX con cuantización dinámica INT8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; inferencia de paso único hasta 30 s de audio (el runner divide grabaciones mayores de 26 s en pausas de RMS) |
| Tipos de cuantizacion | INT8 dinámico (ONNX Runtime `quantize_dynamic`; 138 capas `MatMul` del encoder convertidas a `DynamicQuantizeLinear` + `MatMulInteger`) |
| Idiomas soportados | ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`rnnt_encoder_int8.onnx`, `rnnt_advance.onnx`) |
| Modelo base | ai-sage/GigaAM-v4 (revisión `rnnt`) |
| Entrada de audio | WAV PCM16 a 16 kHz; espectrograma Log-Mel HTK de 64 bins calculado en NumPy |
| Tamaño del repositorio | 0,3 GB (peso en disco de la build: 254 MB) |

## Arquitectura y entrenamiento

La build es una conversión de inferencia, no un entrenamiento nuevo. Se parte de la revisión `rnnt` de ai-sage/GigaAM-v4, un modelo transducer con dos cabezas de salida: `e2e`, que produce texto con mayúsculas, puntuación y números en dígitos, y `raw`, que devuelve texto en minúsculas sin formato y con los números escritos como palabras. El encoder se exportó a ONNX y se cuantizó dinámicamente a INT8, mientras que `rnnt_advance.onnx` permanece en el grafo de avance del decodificador.

El runner `transcribe.py` calcula el espectrograma Log-Mel de 64 bins en NumPy, evita cargar `torch` y `transformers` en el proceso y desactiva el arena de memoria de ONNX Runtime en CPU (`enable_cpu_mem_arena=False`) para devolver los búferes temporales al sistema operativo tras cada transcripción. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en ruso e inglés con dos modos de salida: `e2e` (puntuado, con mayúsculas y números normalizados) y `raw` (texto plano en minúsculas con números como palabras).
- Transcripción de audio de hasta 30 s por pasada; el runner parte grabaciones de más de 26 s en silencios detectados por RMS.
- Inferencia solo en CPU, sin PyTorch ni Transformers, mediante ONNX Runtime.
- API de Python (`GigaAMOnnx`) y CLI (`transcribe.py`) con salida en texto o JSON y opción `--mode both`.
- Doble tokenizador SentencePiece (`e2e` y `raw`) incluido en el repositorio.
- No dispone de streaming (`future_context_ms`), VAD neuronal (`vad.safetensors`) ni marcas de tiempo a nivel de palabra: esas funciones del paquete PyTorch no están incluidas en los ficheros ONNX.
- Soporte de tool calling, agentes, visión, audio de otra naturaleza o razonamiento multilingüe ampliado: no disponible.

## Casos de uso

- Transcripción de voz en aplicaciones de escritorio: el modelo ocupa 254 MB en disco y 820 MB de pico de RAM, por lo que puede integrarse en aplicaciones de escritorio sin GPU ni dependencias de PyTorch.
- Servicios de transcripción en contenedores ligeros: sirve para desplegar un endpoint de ASR en CPU con una imagen mínima que solo requiere `onnxruntime` y `huggingface_hub`, con 55,3× de tiempo real en 4 hilos.
- Procesamiento por lotes de grabaciones de atención al cliente en ruso o inglés: el runner divide audios largos en pausas de RMS y devuelve JSON, lo que facilita la ingestión en pipelines de análisis.
- Subtitulado y generación de actas internas: la salida `e2e` incluye mayúsculas, puntuación y números en dígitos, por lo que reduce el trabajo de edición posterior en documentos y notas.
- Normalización previa de voz a texto para pipelines de búsqueda o indexación: el modo `raw` entrega texto plano en minúsculas con números en palabras, adecuado para indexar sin reglas adicionales.
- Evaluación y benchmarking de ASR en entornos sin GPU: al compararse directamente con la build PyTorch sobre las mismas condiciones y permitir el mismo protocolo en CPU, sirve para validar degradación tras cuantización.
- Transcripción embebida en equipos con memoria limitada (por ejemplo, portátiles o dispositivos edge con Apple Silicon o CPU x86): la liberación de búferes deja la memoria física del proceso en 644 MB al finalizar el lote.

## Benchmarks y rendimiento

Rendimiento medido en un MacBook Pro con Apple M5 Pro (64 GB de memoria unificada, macOS 27.3, Python 3.12.10, `onnxruntime 1.32.0`), en procesos limpios con 4 hilos de CPU sobre 800 clips WAV PCM16 a 16 kHz (80,7 minutos de audio):

| Build (4 hilos de CPU) | Tamaño en disco | Tiempo de carga | RAM tras carga | Pico de RAM | Velocidad (80,7 min) |
|---|---:|---:|---:|---:|---:|
| PyTorch original (`ai-sage/GigaAM-v4`, `rnnt`) | 486 MB | 2,72 s | 1.228 MB | 1.499 MB | 36,8× (RTF 0,0272) |
| ONNX FP32 (sin PyTorch) | 966 MB | 0,54 s | 1.316 MB | 1.891 MB | 62,8× (RTF 0,0159) |
| ONNX INT8 (esta build) | 254 MB | 0,43 s | 406 MB | 820 MB | 55,3× (RTF 0,0181) |

Calidad de transcripción (400 clips de `SberDevices/Golos` y 400 clips de `LibriSpeech test-clean`):

| Build | RU Golos `e2e` WER | RU Golos `raw` WER | EN LibriSpeech `clean` `e2e` WER | EN LibriSpeech `clean` `raw` WER |
|---|---:|---:|---:|---:|
| PyTorch CPU | 4,44 % (90 / 2.029) | 3,99 % (81 / 2.029) | 2,58 % (225 / 8.710) | 2,20 % (192 / 8.710) |
| ONNX FP32 | 4,44 % (90 / 2.029) | 3,99 % (81 / 2.029) | 2,58 % (225 / 8.710) | 2,20 % (192 / 8.710) |
| ONNX INT8 | 4,63 % (94 / 2.029) | 4,09 % (83 / 2.029) | 2,51 % (219 / 8.710) | 2,19 % (191 / 8.710) |

Coincidencia entre builds: ONNX FP32 reproduce a PyTorch CPU en 800 de 800 clips (100 %) en ambos modos; ONNX INT8 coincide con PyTorch y ONNX FP32 en 755 de 800 clips (94,4 %) en modo `raw` y en 684 de 800 (85,5 %) en modo `e2e`, donde la mayoría de las diferencias son puntuación o mayúsculas.

## Requisitos de hardware

- Inferencia solo en CPU: la build está cuantizada a INT8 para CPU y no se documenta ejecución en GPU en la información disponible.
- Pico de RAM de proceso de 820 MB y 406 MB inmediatamente tras la carga; al término del lote de 800 clips la memoria física del proceso baja a 644 MB.
- CPU de referencia con resultados publicados: Apple M5 Pro con 4 hilos activos; no se especifican requisitos mínimos de CPU ni de instrucciones (AVX2, AVX-512 o NEON).
- Despliegue: ONNX Runtime directo, el runner incluido `transcribe.py` (CLI o clase `GigaAMOnnx`) o integración manual con `onnxruntime`. No se carga mediante `AutoModel` de Transformers.
- Velocidad de referencia: 55,3× tiempo real (RTF 0,0181) en 4 hilos de CPU; la cuantización INT8 es aproximadamente un 12 % más lenta que la build ONNX FP32 (62,8×) por la cuantización dinámica de activaciones.
- No cabe plantear despliegue con vLLM, llama.cpp, Ollama o TGI: no son rutas de ejecución de este artefacto.
- Tiempo de carga medido: 0,43 s.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño en disco | Idiomas | Licencia | Observaciones |
|---|---|---:|---|---|---|
| GigaAM-v4-RNNT-ONNX-INT8 (esta build) | ONNX INT8 | 254 MB | ru, en | MIT | Pico de RAM de 820 MB, 55,3× tiempo real en 4 hilos de CPU |
| ai-sage/GigaAM-v4 (`rnnt`, PyTorch) | safetensors | 486 MB | ru, en | MIT | 1.499 MB de pico de RAM, 36,8× tiempo real, requiere PyTorch y Transformers |
| ONNX FP32 del mismo modelo | ONNX FP32 | 966 MB | ru, en | MIT | 1.891 MB de pico de RAM, 62,8× tiempo real; WER idéntico a PyTorch |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de alternativas adicionales en la información disponible |

## Limitaciones y advertencias

- Exportación solo de contexto completo en CPU: no incluye el modo streaming (`future_context_ms`), el VAD neuronal (`vad.safetensors`) ni las marcas de tiempo a nivel de palabra del paquete PyTorch.
- Inferencia de paso único limitada a 30 s; las grabaciones de más de 26 s se parten en pausas de RMS, no con detección neuronal de actividad vocal, lo que puede degradar la segmentación en audio con ruido o música de fondo.
- Idiomas: solo se ha evaluado en ruso e inglés, los idiomas objetivo de GigaAM-v4; el rendimiento en otros idiomas no está disponible.
- La cuantización INT8 introduce una degradación medida de +0,10–0,20 puntos porcentuales de WER en ruso y diferencias de formato (puntuación y mayúsculas) en el 14,5 % de los clips en modo `e2e`.
- No es compatible con `transformers.AutoModel`; la integración requiere ONNX Runtime o el runner incluido.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; conviene validar manualmente transcripciones de dominios especializados (nombres propios, jerga técnica, acentos no cubiertos por Golos o LibriSpeech).
- Licencia MIT declarada en el repositorio: no se documentan restricciones comerciales adicionales, pero la build hereda el comportamiento del modelo base y debe verificarse la licencia y las condiciones de `ai-sage/GigaAM-v4` antes de su uso en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria adicional de la build.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KovaML/GigaAM-v4-RNNT-ONNX-INT8
- Modelo base ai-sage/GigaAM-v4: https://huggingface.co/ai-sage/GigaAM-v4
- Documentación de uso, API de Python y licencias: USAGE.md dentro del repositorio anterior
- Dataset SberDevices/Golos (evaluación rusa): no se ha incluido enlace en la información disponible
- Dataset LibriSpeech test-clean (evaluación inglesa): no se ha incluido enlace en la información disponible
- Paper, blog o demo adicionales: no disponible
