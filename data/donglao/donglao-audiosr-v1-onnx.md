# DongLao/DongLao-AudioSR-v1-onnx

## Resumen

DongLao-AudioSR v1 ONNX es un modelo de extension de banda de voz (bandwidth extension / audio super-resolution) desarrollado por DongLao. Toma audio mono muestreado a 8, 12, 16 o 24 kHz y devuelve una senal a 48 kHz: conserva la banda existente hasta aproximadamente el 95 % del Nyquist de entrada y sintetiza la banda superior hasta 24 kHz. Es una optimizacion para CPU del modelo LavaSR v2 (Apache-2.0), distribuida como un unico fichero ONNX fp32 de unos 52 MB que solo requiere `onnxruntime`, `numpy` y `scipy`, sin dependencia de PyTorch.

El modelo esta pensado para integrarse en pipelines de sintesis de voz (en particular con DongLao-TTS, que genera a 24 kHz) y para mejorar grabaciones de voz de baja frecuencia de muestreo. Su relevancia practica esta en el rendimiento en CPU: RTF de 0,0120 con un hilo y 0,0048 con cuatro hilos en un AMD Threadripper 9960X, lo que permite procesar voz en tiempo real sin GPU. No debe confundirse con el modelo de difusion AudioSR de Liu et al. (2023): este es un modelo de una sola pasada basado en la arquitectura Vocos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de una pasada basada en Vocos (vocoder neural con iSTFT), exportada a ONNX |
| Parametros totales | no disponible (el fichero ONNX fp32 ocupa aproximadamente 52 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; campo receptivo de aproximadamente ±0,26 s, procesamiento por segmento completo sin streaming |
| Tipos de cuantizacion | solo fp32 |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | Apache-2.0 (heredada de LavaSR); la arquitectura y la logica de iSTFT provienen de Vocos (MIT) |
| Formato de pesos | ONNX (fp32) |
| Frecuencias de entrada | 8000, 12000, 16000 o 24000 Hz (mono) |
| Frecuencia de salida | 48000 Hz |
| Tamano del repositorio | aproximadamente 0,1 GB |
| Libreria | onnx / onnxruntime |

## Arquitectura y entrenamiento

El modelo es una extension de banda de una sola pasada derivada de LavaSR v2, que a su vez emplea la arquitectura Vocos: un vocoder neural que opera en el dominio de la frecuencia y reconstruye la forma de onda mediante una iSTFT, en lugar de sintetizar directamente en el dominio temporal. DongLao ha exportado el modelo a ONNX en fp32 y ha optimizado la inferencia para CPU, manteniendo la logica de reconstruccion de la banda alta por encima del Nyquist de la entrada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El modelo hereda el entrenamiento de LavaSR v2 (Yatharth Sharma, Apache-2.0). La innovacion destacable de esta version es de despliegue: un unico fichero ONNX de 52 MB ejecutable con `onnxruntime` en CPU, con una aceleracion de aproximadamente 2,3x frente a la version original en PyTorch fp32 (RTF 0,0120 frente a 0,0272 con un hilo) y soporte de paralelismo por workers (hasta 769x tiempo real con 16 workers en el benchmark del autor).

## Capacidades

- Extension de banda de voz: entrada mono a 8, 12, 16 o 24 kHz, salida siempre a 48 kHz.
- Preservacion de la banda original hasta aproximadamente 0,95 x Nyquist y generacion de la banda superior hasta 24 kHz.
- Procesamiento de audio completo por segmentos (no streaming), con memoria lineal respecto a la duracion.
- Ejecucion en CPU con ONNX Runtime, sin PyTorch ni GPU.
- Integracion con DongLao-TTS para producir voz a 48 kHz desde la salida de 24 kHz del TTS.
- Soporte multilingue limitado a vietnamita e ingles (idiomas declarados en la model card).
- No incluye tool calling, function calling, modo thinking ni capacidades de vision o audio-to-text.

## Casos de uso

- Mejora de grabaciones telefonicas o de voz de baja calidad: el modelo convierte audio de 8 o 12 kHz a 48 kHz, anadiendo la banda alta para mejorar la inteligibilidad percibida en grabaciones de call center o entrevistas.
- Post-procesado de TTS a 48 kHz: integrado con DongLao-TTS, permite generar voces sinteticas a 24 kHz y elevarlas a 48 kHz activando la opcion `--sample-rate 48000` en CLI, web o REST.
- Restauracion de archivos de audio historicos o digitalizaciones de baja tasa: recuperacion de contenido de alta frecuencia en material de archivo mono.
- Pipelines de produccion de contenido en vietnamita: generacion de audiolibros, locuciones o podcasts con salida a 48 kHz sin depender de GPU.
- Servicios de atencion al cliente con voz sintetica: mejora de la calidad de la voz generada en tiempo real en CPU, con RTF inferior a 0,005 con cuatro hilos.
- Procesamiento por lotes en servidores sin GPU: el modelo escala con workers paralelos (hasta 769x tiempo real con 16 workers segun el autor), adecuado para transcodificar grandes volumenes de audio.
- Preprocesado para modelos de reconocimiento de voz: elevar la tasa de muestreo de entradas de 8 o 16 kHz a 48 kHz antes de alimentar sistemas ASR que esperan audio de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, PESQ, etc.) en la informacion disponible. El autor indica que no ha realizado pruebas de escucha formales. Los unicos datos medidos son de velocidad, en un AMD Threadripper 9960X:

| Proceso | RTF, 1 hilo | RTF, 4 hilos | 0,48 s iniciales (1 / 4 hilos) |
|---|---|---|---|
| LavaSR v2 original, PyTorch fp32 | 0,0272 | 0,0110 | 16,6 / 8,0 ms |
| DongLao-AudioSR-v1-onnx (ONNX Runtime fp32) | 0,0120 | 0,0048 | 7,1 / 3,2 ms |

Throughput con workers paralelos (80 segmentos, una sesion de 1 hilo por worker): 1 / 2 / 4 / 8 / 16 workers producen 81x / 158x / 297x / 516x / 769x tiempo real. No se han medido resultados en otras CPU (x86 antiguas, ARM).

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El fichero ONNX fp32 ocupa aproximadamente 52 MB en disco y en memoria.
- GPU recomendadas: no aplica; no se distribuye version GPU. Puede ejecutarse con ONNX Runtime en cualquier CPU soportada.
- Cabe en cualquier equipo: es un modelo de 52 MB, apto para portatiles, servidores y dispositivos con CPU moderna.
- Opciones de despliegue: ONNX Runtime con `onnxruntime`, `numpy` y `scipy`; la libreria `donglaotts` (extra `[sr]`) gestiona la carga del modelo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de audio).
- Latencia y throughput: RTF 0,0120 con un hilo y 0,0048 con cuatro hilos en Threadripper 9960X; 0,48 s de audio procesados en 7,1 ms (un hilo) o 3,2 ms (cuatro hilos). Escalado hasta 769x tiempo real con 16 workers.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DongLao-AudioSR-v1-onnx | Extension de banda (Vocos, una pasada) | 8/12/16/24 kHz -> 48 kHz | CPU, ONNX fp32 | Apache-2.0 | Hugging Face |
| LavaSR v2 (YatharthS) | Extension de banda (Vocos, una pasada) | Hasta 48 kHz | PyTorch, CPU/GPU | Apache-2.0 | Hugging Face y GitHub |
| AudioSR (Liu et al., 2023) | Super-resolucion por difusion | Hasta 48 kHz | GPU recomendada | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de calidad comparativa entre estos modelos en la informacion proporcionada. La diferencia documentada frente a LavaSR v2 es de rendimiento en CPU (aproximadamente 2,3x mas rapido con un hilo) y de huella de despliegue (un unico fichero ONNX sin PyTorch).

## Limitaciones y advertencias

- Solo acepta audio mono a 8000, 12000, 16000 o 24000 Hz; otras tasas (22,05, 32, 44,1 kHz) se rechazan y deben remuestrearse antes.
- No soporta streaming: procesa segmentos completos con un campo receptivo de aproximadamente ±0,26 s y memoria lineal con la duracion.
- Solo fp32; no hay versiones cuantizadas.
- La tasa de 24 kHz es la mas validada; 8 y 12 kHz funcionan pero con calidad inferior en la banda generada.
- Solo se ha probado con voz limpia limitada en banda; no se ha evaluado con codecs telefonicos, ruido o reverberacion, ni con pruebas de escucha formales.
- Riesgo de artefactos o alucinacion de contenido de alta frecuencia en audio no visto durante el entrenamiento.
- Idiomas declarados: vietnamita e ingles; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de atribucion a LavaSR y a Vocos (MIT) segun el fichero NOTICE del repositorio.
- No esta afiliado a los autores de LavaSR ni al modelo de difusion AudioSR; no confundir ambos.
- El modelo se invoca a traves de la libreria `donglaotts`; el repositorio solo contiene los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-AudioSR-v1-onnx
- LavaSR (modelo base): https://huggingface.co/YatharthS/LavaSR
- LavaSR (repositorio): https://github.com/ysharma3501/LavaSR
- Paper LavaSR: https://arxiv.org/abs/2603.07285
- Paper Vocos: https://arxiv.org/abs/2306.00814
- DongLao-TTS: https://github.com/DongLaoAI/donglao-tts
