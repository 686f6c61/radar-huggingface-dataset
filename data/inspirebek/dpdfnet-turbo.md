# inspirebek/dpdfnet-turbo

## Resumen

DPDFNet Turbo es un motor de inferencia escrito en C11 nativo para el modelo de mejora de voz (speech enhancement) DPDFNet de 16 kHz, desarrollado originalmente por Ceva-IP. El autor del repositorio, inspirebek, ha reimplementado la arquitectura upstream en un único fichero C sin dependencias externas más allá de la biblioteca estándar y libm, con el objetivo de ejecutar la supresión de ruido en un solo núcleo de CPU a velocidades muy superiores al tiempo real, incluso en dispositivos móviles de gama baja.

El modelo subyacente sigue la arquitectura DPDFNet: STFT, extracción de características ERB, convoluciones de encoder, una pila de capas GRU y un decoder que produce una máscara espectral. Los pesos son los del modelo upstream entrenado, exportados desde ONNX y cuantizados en una mezcla de INT4-g32 e INT8 por fila. El resultado es un fichero de pesos de 1.416.872 bytes y un binario nativo de 135.224 bytes en macOS arm64, con 63.008 bytes de estado por flujo de audio.

La relevancia de este proyecto radica en su eficiencia: aproximadamente 273 veces el tiempo real en un núcleo de Apple M5, 38 veces en un PC x86_64 con Windows y unas 3 veces en un Redmi Note 8T con un solo hilo. Está pensado para integrarse en pipelines de ASR, telecomunicaciones o dispositivos embebidos donde no es viable ejecutar ONNX Runtime ni Python en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPDFNet (STFT → features ERB → encoder convolucional → pila GRU → decoder → mascara espectral) |
| Parametros totales | no disponible (pesos empaquetados de 1.416.872 bytes en INT4/INT8 mixto; export FP32 de 8.612.812 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas; clips de prueba de 8,9 s a 16 kHz) |
| Tipos de cuantizacion | INT4-g32 (GRU y pointwise) e INT8 por fila (tensores seleccionados), con escalas por fila; export FP32 disponible como referencia |
| Idiomas soportados | en (ingles; el modelo opera sobre audio, la etiqueta de idioma es del pipeline) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bin` personalizado generado por `tools/export_weights.py` a partir de un checkpoint ONNX; no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

La red sigue exactamente la arquitectura DPDFNet de 16 kHz causal para mejora de voz: transformada STFT, extracción de características en escala ERB, una pila de convoluciones de encoder, varias capas GRU y un decoder que estima una máscara aplicada al espectro para reconstruir la señal limpia. El motor C reproduce esta topología sin modificaciones; los pesos son los del modelo upstream ya entrenado, no reentrenados por el autor del port.

La innovación principal no está en el entrenamiento sino en la implementación: un único fichero C11 con kernels portables y rutas optimizadas para NEON SDOT y SME2 (detectadas en tiempo de ejecución y protegidas por preprocesador), estrictamente monohilo, sin pthreads, OpenMP ni llamadas de dispatch. La cuantización mixta INT4-g32/INT8 por fila reduce el peso a 1,4 MB manteniendo 30,33 dB de SNR frente a la salida de referencia FP32. No se documentan datos sobre el corpus de entrenamiento original, número de tokens ni uso de RLHF o DPO, ya que corresponden al modelo upstream de Ceva-IP.

## Capacidades

- Supresión de ruido y mejora de voz en audio de 16 kHz (denoising, noise suppression).
- Procesamiento causal apto para streaming en tiempo real.
- Ejecución en un solo núcleo de CPU sin dependencias externas (solo C11 y libm).
- Compilación cruzada para Android, Linux x86, Windows, macOS x86 y macOS arm64 mediante `zig cc`.
- Modo de pesos INT8 residentes (`INT8_DIRECT=1`) para objetivos con poca RAM.
- Herramienta `bench` para medir latencia, bytes de estado, bytes residentes y checksum de salida.
- Integración como preprocesador en pipelines de reconocimiento automático de voz (etiqueta de pipeline `automatic-speech-recognition`).
- No soporta tool calling, agentes, visión, audio de entrada distinto de WAV 16 kHz ni generación de texto.

## Casos de uso

- Preprocesado para ASR: el motor limpia la señal de entrada antes de pasarla a un reconocedor, reduciendo el ruido de fondo con un coste de CPU mínimo (32,5 ms por clip de 8,9 s en Apple M5).
- Telefonía y VoIP: supresión de ruido en tiempo real en el dispositivo, con 63.008 bytes de estado por flujo y sin necesidad de servidores, adecuado para llamadas en entornos ruidosos.
- Dispositivos embebidos y móviles de gama baja: funciona a unas 3 veces el tiempo real en un Redmi Note 8T monohilo, lo que permite integrarlo en apps Android mediante compilación cruzada.
- Grabación y postproducción de voz: la CLI `dpdfnet enhance in.wav out.wav` permite limpiar grabaciones de 16 kHz por lotes sin infraestructura Python.
- Sistemas de atención al cliente con reconocimiento de voz: al eliminar ruido de fondo antes del ASR se mejora la tasa de acierto en transcripciones de llamadas.
- Kioscos y asistentes de voz en el borde: al no requerir ONNX Runtime ni Python, se puede desplegar en hardware con recursos limitados y arranque rápido.
- Investigación en mejora de voz: el export FP32 de referencia y el script `bench/bench.py` permiten medir SNR, PESQ y STOI frente a la salida de referencia.

## Benchmarks y rendimiento

| Metrica | Original DPDFNet | Este motor (C nativo) |
|---|---|---|
| WB-PESQ (benchmark upstream) | 2,87 | no medido |
| STOI (benchmark upstream) | 0,914 | no medido |
| Mejora SI-SNR (benchmark upstream) | 13,84 dB | no medido |
| SNR frente a referencia FP32 (clip 8,9 s) | referencia | 30,33 dB |
| WB-PESQ frente a referencia FP32 (2 clips) | referencia | 4,402 / 4,014 (media 4,208) |
| STOI frente a referencia FP32 (2 clips) | referencia | 0,9984 / 0,9891 (media 0,994) |
| SI-SNR frente a referencia FP32 (2 clips) | referencia | 30,37 / 23,95 dB (media 27,16 dB) |
| Tamano del modelo | 8,4 MB ONNX FP32 (2,8 MB INT8) | 1.416.872 bytes |
| Velocidad, 1 nucleo x86 | 10× tiempo real | 38× tiempo real (Windows x86_64) |
| Velocidad, 1 nucleo Apple M5 | no medido | 273× tiempo real |

| Plataforma | ms por clip de 8,9 s (1 nucleo) | Tiempo real aproximado |
|---|---|---|
| Apple M5 (ruta GRU SME2) | 32,5 | 273× |
| PC Windows x86_64 | 232,3 | 38× |
| Linux x86_64 (WSL Ubuntu) | 249,0 | 36× |
| macOS x86_64 (Rosetta) | 630,0 | 14× |
| Redmi Note 8T / Kryo 260 (fallback fp32) | 2.928,9 | 3× |

Las salidas de Windows, Linux, macOS x86 y el telefono coinciden con la salida de Apple M5 con una SNR por pares de aproximadamente 49,7 dB.

## Requisitos de hardware

- RAM: pesos residentes de aproximadamente 1,4 MB más 63.008 bytes de estado por flujo; con `INT8_DIRECT=1` se mantienen los pesos empaquetados en INT8 para objetivos con poca memoria.
- CPU: cualquier procesador con compilador C11; se obtienen mejores prestaciones con NEON SDOT (ARM) y SME2 (Apple Silicon), detectados en tiempo de ejecucion.
- GPU: no se requiere ni se soporta GPU; el motor es estrictamente monohilo de CPU.
- Cabe en cualquier GPU de consumo en el sentido de que no la necesita; el despliegue es puramente CPU.
- Opciones de despliegue: binario nativo compilado con `make -C native` (host, Android, Linux x86, Windows, macOS x86) y compilacion cruzada con `zig cc`. No usa vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 3,6565 ms de CPU por segundo de audio en Apple M5; 232,3 ms por clip de 8,9 s en Windows x86_64; 2.928,9 ms por clip en Redmi Note 8T.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DPDFNet Turbo (este) | 1,4 MB pesos INT4/INT8 | audio 16 kHz, WAV | 273× tiempo real en M5; 30,33 dB SNR frente a FP32 | Apache-2.0 | Hugging Face (inspirebek) |
| DPDFNet original (Ceva-IP) | 8,4 MB ONNX FP32 (2,8 MB INT8) | audio 16 kHz | WB-PESQ 2,87, STOI 0,914, SI-SNR 13,84 dB; 10× tiempo real en x86 | no disponible en la informacion | upstream Ceva-IP |
| Alternativas de mejora de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa audio WAV de 16 kHz; no admite otras frecuencias de muestreo ni formatos sin conversion previa.
- La etiqueta de idioma es `en`; no se documenta soporte multilingue ni se ha evaluado en otros idiomas.
- Los benchmarks de calidad PESQ, STOI y SI-SNR del motor se midieron frente a la salida de referencia FP32 en dos clips propios, no frente a referencias limpias del benchmark upstream; los valores upstream de este build no se midieron.
- Riesgo de artefactos o sobre-supresion en escenarios acusticos no representados en el entrenamiento original; no se documentan evaluaciones fuera de los clips de prueba.
- El motor es monohilo por diseno; no aprovecha varios nucleos, lo que limita el throughput en servidores multiproceso.
- La ruta SME2 solo se activa en Apple Silicon arm64; en otras plataformas se usa el fallback portable, con menor rendimiento.
- La licencia Apache-2.0 permite uso comercial, pero los pesos derivan del modelo upstream de Ceva-IP; conviene verificar las condiciones de ese modelo antes de un despliegue comercial.
- El fichero de pesos usa un formato `.bin` propietario generado por `tools/export_weights.py`, que requiere un checkpoint ONNX como entrada; no hay soporte directo de safetensors ni GGUF.
- No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la mejora de voz.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inspirebek/dpdfnet-turbo
- Repositorio de pesos: https://huggingface.co/inspirebek/dpdfnet-turbo-model
- Modelo upstream DPDFNet (Ceva-IP): https://github.com/Ceva-IP/DPDFNet
- Zig (compilacion cruzada): https://ziglang.org/
