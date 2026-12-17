# AXERA-TECH/campplus.AXERA

## Resumen

campplus.AXERA es un paquete de despliegue del modelo de embeddings de hablante CAM++ (variante `speech_campplus_sv_zh_en_16k-common_advanced`) para los aceleradores NPU de AXERA (AX650 y AX8860). No es un modelo de lenguaje ni un modelo generativo: es un extractor de vectores de 192 dimensiones que representan la identidad de un hablante a partir de características FBank de 80 canales, pensado para verificación de hablante (1:1) y diarización o agrupamiento de hablantes.

El repositorio incluye los modelos cuantizados en formato propietario `.axmodel` (10,5 MB en AX650 con precisión U16+SmoothQuant y 10,7 MB en AX8860), ejecutables C++ precompilados para ambas plataformas, un SDK en Python sobre `axengine` y scripts de un solo comando. La relevancia práctica reside en que permite ejecutar reconocimiento de hablante en tiempo real en hardware embebido de bajo consumo: en AX650N la inferencia en NPU tarda 2,559 ms por fragmento y el pipeline C++ completo alcanza un RTF de 0,037 sobre un audio de 70,47 s.

El modelo mantiene una fidelidad numérica alta frente a la referencia ONNX (cosine de 0,9941 en el embedding C++ y 0,9950-0,9966 en Python), lo que lo hace utilizable en producción siempre que se fije un umbral de similitud calibrado para la plataforma concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (red de embeddings de hablante, familia 3D-Speaker); topología interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 360 frames x 80 canales FBank (1,5 s con solape de 0,75 s en el modo diarización) |
| Tipos de cuantizacion | U16 + SmoothQuant (compilado con Pulsar2 para NPU3 en AX650 y NPU4 en AX8860) |
| Idiomas soportados | no disponible (el identificador del checkpoint original es `zh_en`, es decir, chino e inglés, pero la model card no lo declara explícitamente) |
| Licencia | MIT |
| Formato de pesos | `.axmodel` (formato propietario AXERA); el checkpoint original se convierte desde ModelScope a ONNX y después a `.axmodel` |
| Entrada | feature `[1, 360, 80]` (FBank kaldi-native-fbank: snip_edges=true, dither=0, povey, mean_nor) |
| Salida | embedding `[1, 192]` en float32 |
| Tamano del modelo | 10,5 MB (AX650) / 10,7 MB (AX8860) |
| Plataformas | AX650 (NPU3) y AX8860 (NPU4, requiere Pulsar2 8.0) |
| Libreria | `axera` (axengine) |

## Arquitectura y entrenamiento

El modelo subyacente es CAM++, un extractor de embeddings de hablante de la familia 3D-Speaker de ModelScope, en su variante `speech_campplus_sv_zh_en_16k-common_advanced`. La información disponible no detalla el número de capas, el tipo de bloques ni el régimen de entrenamiento del checkpoint original (datos, número de tokens o épocas, funciones de pérdida); solo se documenta el pipeline de conversión y cuantización realizado por AXERA.

La innovación técnica del paquete es el pipeline de portabilidad: el checkpoint de ModelScope se exporta a ONNX (con `onnxsim`/`onnxslim`, alcanzando cosine 1,0 entre torch y ONNX), se calibra con FBank de audio real y se cuantiza con Pulsar2 en modo U16+SmoothQuant con una puerta de calidad de 0,99. El resultado son dos binarios `.axmodel` optimizados para NPU3 (AX650) y NPU4 (AX8860), con embeddings que conservan cosine 0,9957 y 0,9938 respectivamente frente a la referencia. La extracción de características en C++ (kaldi-native-fbank) está alineada punto a punto con la versión Python (torchaudio kaldi fbank): cosine 0,99999986 en host y 0,99999955 entre el embedding C++ de placa y el de Python.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante 1:1 mediante similitud coseno (referencia: misma persona ≈ 0,67, distinta persona ≈ 0,06).
- Diarización de hablantes mediante ventana deslizante de 1,5 s con solape de 0,75 s y agrupamiento por clustering espectral, con salida de segmentos por hablante.
- Ejecución en NPU AX650 (NPU3) y AX8860 (NPU4) con ejecutables C++ y SDK Python.
- Inferencia en tiempo real: RTF de 0,037 en C++ y 0,095 en Python sobre 70,47 s de audio.
- Procesamiento por lotes de fragmentos (93 chunks en el ejemplo de referencia).
- No soporta generación de texto, razonamiento, código, visión, tool calling ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Control de acceso por voz en dispositivos embebidos: se compara el embedding del audio capturado con el vector de referencia del usuario y se acepta o rechaza según un umbral de cosine calibrado (≈ 0,67 para la misma persona). El modelo cabe en 10,5 MB y se ejecuta en NPU con RTF 0,037, por lo que funciona en placas de bajo consumo sin GPU.
- Diarización de reuniones y transcripción etiquetada: el SDK aplica ventanas de 1,5 s con solape de 0,75 s y clustering espectral para asignar cada intervalo temporal a un hablante (`Speaker_0`, `Speaker_1`, ...), lo que permite etiquetar la salida de un sistema ASR.
- Verificación biométrica en kioscos o terminales de punto de venta: la verificación 1:1 en C++ tarda 28,2 ms por fragmento, suficiente para una comprobación interactiva dentro de un flujo de autenticación.
- Detección de locutor en grabaciones de call center: el pipeline procesa audio largo por lotes (93 chunks en 2,62 s con C++) y permite separar agentes y clientes en grabaciones de minutos.
- Indexación y búsqueda de voz en archivos: los embeddings de 192 dimensiones se almacenan en float32 (`meeting.embed.bin`) y se comparan por similitud coseno para recuperar fragmentos de un hablante concreto.
- Segmentación de hablantes previa a modelos ASR en pipelines de subtitulado: la salida de intervalos por hablante se pasa al transcriptor para generar subtítulos con atribución de voz.
- Autenticación multifactor en dispositivos IoT con NPU AX650: al no requerir GPU ni conexión a la nube, el modelo se integra en un flujo local de verificación de identidad combinado con PIN o tarjeta.

## Benchmarks y rendimiento

Rendimiento medido en hardware AXERA:

| Metrica | AX650N | AX8860 (NPU4) |
|---|---|---|
| Inferencia NPU `[1,360,80]` → `[1,192]` | 2,559 ms | 0,990 ms de media (min 0,970 / mediana 0,984 / p95 1,037 / max 1,357) |
| C++ extremo a extremo (fbank + NPU) | 28,2 ms/chunk | 28,2 ms/chunk |
| Python extremo a extremo (torchaudio + axengine) | 72,1 ms/chunk | no disponible |
| RTF C++ (vad_example.wav, 70,47 s, 93 chunks) | 2,620 s → 0,037 | 2,625 s → 0,037 |
| RTF Python (mismo audio) | 6,71 s → 0,095 | no disponible |

Precisión frente a la referencia ONNX:

| Ruta | Cosine |
|---|---|
| C++ embedding vs ONNX (93 chunks) | 0,9941 (mínimo por chunk 0,9912) |
| Python axengine vs ONNX | 0,9950 – 0,9966 |
| AX8860 placa vs ONNX (3 segmentos) | 0,9940 – 0,9969 |
| AX8860 C++ vs ONNX (93 chunks) | 0,9927 (mínimo por chunk 0,9875) |
| Verificación 1:1 misma persona (C++ / Python) | 0,6685 / 0,6668 (referencia ≈ 0,67) |
| Verificación 1:1 distinta persona (C++ / Python) | 0,0638 / no disponible (referencia ≈ 0,06) |
| AX8860 1:1 misma / distinta persona (C++) | 0,6740 / 0,0730 (ONNX 0,6666 / 0,0572) |

No se han publicado resultados de benchmarks estándar (como EER o DER sobre VoxCeleb o DIHARD) en la información disponible.

## Requisitos de hardware

- NPU AXERA AX650 (NPU3) o AX8860 (NPU4); el modelo no está pensado para ejecutarse en GPU convencional.
- Tamaño en memoria del modelo: 10,5 MB (AX650) y 10,7 MB (AX8860); en AX8860 la placa reporta 4 cores y 10.661.624 bytes de CMM.
- No requiere VRAM de GPU; el cómputo principal se ejecuta en la NPU del SoC.
- Despliegue mediante `axengine` (Python) o los binarios `bin/campplus_ax650` y `bin/campplus_ax8860` (C++), con scripts `run_ax650.sh` y `run_ax8860.sh`.
- Dependencias Python: `numpy`, `torch`, `torchaudio` y el wheel `axengine`.
- AX8860 requiere Pulsar2 8.0 para compilar el `.axmodel` y un BSP con Arm GNU 13.2 / arm64_glibc.
- Latencia: 2,559 ms de NPU por fragmento en AX650N y 0,990 ms en AX8860; extremo a extremo 28,2 ms/chunk en C++.
- Throughput: RTF 0,037 en C++, es decir, unas 27 veces más rápido que tiempo real sobre el audio de prueba.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| campplus.AXERA (este) | CAM++ cuantizado para NPU AXERA | 192 dims | AX650 / AX8860 | MIT | Hugging Face + GitHub de AXERA |
| speech_campplus_sv_zh_en_16k-common_advanced | CAM++ original (ModelScope / 3D-Speaker) | 192 dims | CPU / GPU genérica | Licencia del proyecto 3D-Speaker (no verificada aquí) | ModelScope |
| 3D-Speaker-MT.axera | Paquete AXERA relacionado de 3D-Speaker | no disponible | AXERA | no disponible | GitHub de AXERA |

La ventaja de campplus.AXERA frente al checkpoint original es la ejecución en NPU embebida con un binario de 10,5 MB y latencias de milisegundos; su limitación es la dependencia del hardware AXERA y del formato `.axmodel`. No se dispone de datos comparativos de precisión (EER) entre ambos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling; cualquier expectativa en ese sentido es incorrecta.
- Solo se distribuye en formato `.axmodel` para NPU AXERA; no hay pesos en safetensors ni GGUF y no se puede ejecutar en GPU o CPU sin volver a convertir desde el checkpoint original.
- El umbral de decisión no es universal: la documentación usa ≈ 0,67 para misma persona y ≈ 0,06 para distinta persona, pero el valor debe recalibrarse por plataforma y condición acústica (AX8860 da 0,0730 frente a 0,0572 de ONNX en el par de distinta persona).
- La cuantización introduce una pérdida de fidelidad medible: cosine 0,9927-0,9941 en C++ sobre 93 chunks, con mínimo por chunk de 0,9875 en AX8860.
- La ventana de entrada es fija (360 frames x 80 canales); audios más largos se procesan por fragmentos de 1,5 s con solape de 0,75 s, lo que puede degradar la diarización en turnos de habla muy cortos o con solapamiento de voces.
- El modelo está entrenado para habla en chino e inglés según el identificador del checkpoint; el rendimiento en otros idiomas no está documentado.
- Riesgo de sesgo por características del hablante (edad, género, acento, canal de grabación) no evaluado en la información disponible.
- La licencia MIT cubre el paquete de AXERA, pero la licencia del checkpoint CAM++ original de ModelScope/3D-Speaker debe verificarse por separado antes de uso comercial.
- El repositorio declara un tamaño de 0,0 GB y solo 27 descargas, lo que sugiere que los binarios pueden estar gestionados fuera del repositorio o que el paquete es reciente.
- Requiere `LD_LIBRARY_PATH` apuntando a `/soc/lib` (AX650) o `/opt/lib` (AX8860) y un BSP concreto; no es portable a otras distribuciones sin ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/campplus.AXERA
- Repositorio de código y conversión: https://github.com/AXERA-TECH/campplus.AXERA
- Instrucciones de conversión: https://github.com/AXERA-TECH/campplus.AXERA/tree/main/model_convert
- 3D-Speaker (proyecto original): https://github.com/modelscope/3D-Speaker
- 3D-Speaker-MT.axera: https://github.com/AXERA-TECH/3D-Speaker-MT.axera
- Magnetar (herramienta de despliegue de AXERA): https://github.com/AXERA-TECH/Magnetar
- axengine (releases del runtime Python): https://github.com/AXERA-TECH/pyaxengine/releases/latest
