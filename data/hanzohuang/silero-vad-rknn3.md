# HanzoHuang/Silero-VAD-RKNN3

## Resumen

Silero-VAD-RKNN3 es una adaptacion del detector de actividad de voz (VAD) Silero de 16 kHz para la NPU de los SoC Rockchip RK3572, publicada por el usuario HanzoHuang bajo licencia MIT. El modelo no es un LLM ni genera texto: es un clasificador binario de voz/no voz que procesa audio mono a 16 kHz y devuelve una probabilidad de habla cada 32 ms. La relevancia radica en que desacopla la parte pesada (el encoder sobre el espectro) hacia la NPU RKNN3 en FP16, dejando el decoder recurrente en CPU, lo que permite ejecutar VAD en tiempo real en hardware embebido de bajo consumo.

Tecnicamente, la arquitectura se divide en tres piezas: un frontend de calculo de espectro de magnitud con ventana y solapamiento, un encoder convolucional exportado en formato RKNN (FP16) que corre en la NPU y un decoder recurrente (celda GRU/LSTM en NumPy) que corre en CPU consumiendo el embedding y el estado previo. El paquete incluye cuatro artefactos obligatorios: `basis.npy` (base de Fourier), `silero.rknn` y `silero.weight` (encoder NPU) y `decoder.npz` (pesos recurrentes mas el embedding cacheado de silencio).

El autor unicamente ha verificado la correccion numerica frente a la referencia CPU JIT con audio sintetico: 86 tramas, con coincidencia del 100% en las decisiones al umbral 0.5 y una diferencia maxima absoluta de probabilidad de 0,0007142. La precision general y el throughput no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder convolucional en NPU (RKNN3, FP16) + decoder recurrente en CPU; VAD sobre tramas de 32 ms |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por tramas: 512 muestras + 64 de historial a 16 kHz) |
| Tipos de cuantizacion | FP16 en el encoder RKNN; FP32 en el decoder y el frontend |
| Idiomas soportados | no disponible (deteccion de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | RKNN (`.rknn` + `.weight`), NPZ (`.npz`) y NPY (`.npy`) |

## Arquitectura y entrenamiento

La solucion adapta el modelo Silero VAD de 16 kHz original y lo parte en dos dominios de ejecucion. Por cada paso se leen 512 muestras mono con 64 muestras de historial; se calcula un espectro de magnitud `float32` de forma `(1, 129, 1, 4)` mediante una base de Fourier precalculada (`basis.npy`) aplicada con ventanas solapadas. Ese espectro entra al encoder convolucional exportado a RKNN3, que devuelve un embedding de 128 valores. Sobre ese embedding y el estado recurrente previo, un decoder recurrente en CPU (celda tipo GRU con puertas input/forget/candidate/output) calcula un logit, aplicado despues con sigmoid para obtener la probabilidad de voz.

El diseno incorpora dos optimizaciones de despliegue: el estado recurrente se actualiza en todas las tramas, incluidas las de silencio, y se cachea el embedding FP32 constante de silencio digital (`weights['silence']`) para evitar invocar la NPU cuando el espectro es nulo. En streaming se recomienda mantener una unica sesion de runtime abierta y arrastrar las 64 muestras de historial junto con los dos vectores de estado entre fragmentos. No se proporcionan datos de entrenamiento, tamano del dataset, tokens ni si hubo RLHF/DPO; el modelo es una adaptacion de inferencia del checkpoint Silero existente, no un entrenamiento nuevo documentado.

## Capacidades

- Deteccion de actividad de voz binaria (voz / no voz) sobre audio mono a 16 kHz PCM16.
- Salida de probabilidad de voz cada 32 ms, con umbral configurable (el ejemplo usa 0,5).
- Procesamiento en streaming con estado recurrente persistente entre fragmentos.
- Ejecucion del encoder en la NPU RK3572 (RKNN3 1.1.0) y del decoder en CPU.
- Cacheo del embedding de silencio para evitar invocaciones innecesarias a la NPU.
- No soporta generacion de texto, tool calling, agentes, vision ni audio distinto de VAD.

## Casos de uso

- Wake-word y asistentes por voz en dispositivos embebidos: usar el VAD como puerta previa para no activar el reconocedor de voz cuando no hay habla, reduciendo consumo de CPU en placas Rockchip RK3572.
- Ahorro de ancho de banda en telefonia o VoIP: segmentar el audio en el borde y transmitir solo las tramas marcadas como voz, con una granularidad de 32 ms.
- Contabilidad y recorte de silencios en grabaciones: eliminar segmentos no vocalizados antes de subirlos a un ASR en la nube o de almacenarlos.
- Deteccion de presencia y actividad en dispositivos IoT de audio: activar o suspender otros modulos (ASR, codec, radio) segun la probabilidad de voz.
- Transcripcion en tiempo real por fragmentos: usar el VAD para trocear una sesion larga en bloques de habla y enviarlos a un motor ASR, manteniendo el estado recurrente para no perder coherencia entre fragmentos.
- Filtrado previo en pipelines de diarizacion o analisis: descartar tramas no vocales para reducir el coste computacional de los pasos posteriores en entornos con NPU y CPU compartidas.
- Pruebas de integracion de VAD en hardware Rockchip: validar el pipeline frontend-espectro + NPU + decoder CPU frente a la referencia CPU JIT en un tablero real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica verificacion reportada es de correccion numerica, no de precisión de tarea: sobre 86 tramas de audio sintetico (36 de voz y 50 de no voz), las 86 decisiones coincidieron con la referencia CPU JIT al umbral 0,5, con una diferencia maxima absoluta de probabilidad de 0,0007142. El encoder se ejecuto 38 veces. El autor indica expresamente que la precision general y el throughput no se midieron.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3572 con acceso a NPU y runtime RKNN3 1.1.0.
- El encoder (`silero.rknn` + `silero.weight`) se ejecuta en NPU en FP16; el frontend de espectro y el decoder recurrente se ejecutan en CPU en FP32, por lo que se requiere un entorno Python 3 con NumPy.
- No procede estimar VRAM de GPU: no es un modelo pensado para GPU, sino para inferencia en NPU embebida. No se dispone de datos de memoria.
- El ejemplo proporcionado invoca el ejecutable de proveedor `rknn3_model_test`, que debe instalarse aparte y estar en `PATH`; lanza un proceso nuevo por cada espectro no nulo, por lo que solo sirve para comprobaciones de correccion de audio corto.
- Para streaming real se recomienda mantener una sesion de runtime abierta, arrastrando las 64 muestras de historial y los dos vectores de estado recurrentes.
- Latencia y throughput: no disponibles; solo se conoce la cadencia nominal de una probabilidad cada 32 ms a 16 kHz, no mediciones de rendimiento reales.
- Opciones de despliegue: RKNN3 runtime sobre RK3572; el decoder y el frontend son portables a cualquier CPU con NumPy. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no aplica a este tipo de modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato de ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silero-VAD-RKNN3 (este) | no disponible | 16 kHz mono, tramas de 32 ms | RKNN3 (NPU) + NumPy (CPU) | MIT | Hugging Face |
| Silero VAD original (16 kHz) | no disponible | 16 kHz mono, tramas de 32 ms | PyTorch / ONNX / CPU JIT | MIT | Repositorio snakers4/silero-vad |
| Otros VAD basados en WebRTC / GMM | no disponible | 16 kHz mono | C nativo en CPU | diversa | no disponible |

La comparativa con cifras de precision o throughput no esta disponible: el autor solo documenta la coincidencia numerica frente a la referencia Silero CPU JIT sobre audio sintetico, no comparaciones publicadas con otros detectores.

## Limitaciones y advertencias

- Solo se ha validado con audio sintetico (86 tramas): no hay mediciones de precision, recall, falsos positivos ni rendimiento en audio real.
- Solo admite entrada mono a 16 kHz, 16 bits PCM (WAV); cualquier otra frecuencia, numero de canales o profundidad lanza error en el ejemplo.
- Requiere hardware Rockchip RK3572 con NPU y RKNN3 1.1.0; no funcional fuera de esta plataforma en su forma actual.
- El frontend y el decoder dependen de NumPy; no se documenta soporte para otros lenguajes ni para ejecucion sin Python.
- El ejemplo lanza un proceso de CLI por cada espectro no nulo, con overhead alto; no es apto para inferencia en tiempo real sin reescribir el bucle de sesion.
- El embedding cacheado de silencio implica que una grabacion solo de silencio no ejercita la NPU, por lo que no sirve para validar actividad de NPU.
- El historial de 64 muestras y los dos vectores de estado deben gestionarse explicitamente; reinicios indebidos o no actualizar el estado en silencio alteran las probabilidades.
- Hay que mantener juntos ficheros y pesos de la misma revision; mezclar revisiones puede producir resultados inconsistentes.
- Licencia MIT: permite uso comercial con atribucion y mantencion del aviso de licencia original (`UPSTREAM-LICENSE.txt`), pero no se ofrecen garantias.
- No se documentan sesgos, idiomas ni dominio de entrenamiento del modelo Silero subyacente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/Silero-VAD-RKNN3
- Directorio de pesos RK3572/fp16: https://huggingface.co/HanzoHuang/Silero-VAD-RKNN3/tree/main/RK3572/fp16
- Proyecto Silero VAD original: https://github.com/snakers4/silero-vad
