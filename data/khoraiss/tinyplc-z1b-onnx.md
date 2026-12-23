# khoraiss/tinyplc-z1b-onnx

## Resumen

TinyPLC (`tiny-z1-b`) es un modelo neuronal ligero y causal para ocultacion de perdida de paquetes (Packet Loss Concealment, PLC) en audio VoIP/UDP en tiempo real. Lo desarrolla el usuario khoraiss (Arif Batuhan Bahar, Egemen Koray Keleş y Burak Tuzcu, proyecto de fin de grado de la Universidad de Marmara) y se distribuye como grafo ONNX autonomo de 7,9 MB con 2,06 millones de parametros, sin dependencia de PyTorch en inferencia.

El modelo opera a 16 kHz con tramas de 20 ms (320 muestras) y hop de 10 ms (160 muestras), con una latencia algoritmica de 10 ms. Resuelve el problema de reconstruir audio inteligible cuando se pierden paquetes en transmisiones UDP, superando a Opus 1.5.2 Deep PLC (16 kbps) en PESQ, STOI y PLCMOS sobre el benchmark completo de 966 trazas reales de Microsoft Teams del INTERSPEECH 2022 PLC Challenge.

Su relevancia actual radica en que ofrece calidad perceptual superior a codecs clasicos en un artefacto de menos de 8 MB, ejecutable en CPU a 64 veces tiempo real (0,31 ms por trama en un solo hilo de Apple Silicon), lo que lo hace viable para despliegue en dispositivos y servidores sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal causal de dominio STFT con estado recurrente (hidden=384, layers=2, bands=8, compress=0.3) |
| Parametros totales | 2.063.266 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming; ventana de 320 muestras, hop de 160) |
| Tipos de cuantizacion | no disponible (artefacto ONNX en float32) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`weights/tinyplc_z1b.onnx`, 7,9 MB) |

## Arquitectura y entrenamiento

TinyPLC es un modelo causal de dominio frecuencial que acepta tramas STFT de un solo hop (ventana 320, hop 160, 161 bins complejos) junto con indicadores binarios de perdida (`prev_lost`, `current_lost`) y un estado recurrente de forma `[2, 1, 384]`. La salida es la trama STFT reconstruida y el estado actualizado. La reconstruccion usa solapamiento-adicion con ventana sqrt-Hann y un lookahead de media trama (10 ms), con paso bit-exacto en tramas limpias.

El entrenamiento se realizo sobre VCTK 0.92 (36.646 enunciados de entrenamiento) durante 150.000 pasos en una NVIDIA A100. La funcion objetivo combina perdida STFT multi-resolucion con perdidas adversariales GAN mediante discriminadores multi-resolucion (MRD) y multi-periodo (MPD). El modelo tiene 2,06 millones de parametros con `hidden=384`, 2 capas y 8 bandas de compresion (factor 0,3).

## Capacidades

- Ocultacion de perdida de paquetes (PLC) en audio de voz a 16 kHz en tiempo real.
- Inferencia en streaming causal con estado recurrente explicito entre tramas.
- Paso bit-exacto en tramas limpias (sin perdida), sin alterar el audio original.
- Reconstruccion de rafagas de perdida de hasta ~1 segundo (evaluado en buckets de <=120 ms, 120-320 ms y 320-1000 ms).
- Ejecucion sin PyTorch mediante ONNX Runtime en CPU.
- No soporta tool calling, agentes, vision, audio de entrada generativo ni capacidades multilingues textuales (es un modelo de audio-to-audio).

## Casos de uso

- VoIP sobre UDP en tiempo real: integrar el grafo ONNX en el receptor para reconstruir paquetes perdidos antes de la reproduccion, con latencia adicional de solo 10 ms y RTF de 0,0155 en CPU.
- Clientes de videollamada en dispositivos sin GPU: al caber en 7,9 MB y ejecutarse en un hilo de CPU, puede embeberse en moviles, Raspberry Pi o navegadores con ONNX Runtime Web.
- Gateways y servidores de telefonia (SIP/RTP): aplicar PLC en el borde para mejorar la inteligibilidad percibida en enlaces con perdida del 18 % o superior.
- Sistemas de comunicacion critica (radio, emergencias): mantener inteligibilidad (STOI 0,902 en el benchmark completo) cuando la red sufre rafagas de perdida de 320-1000 ms.
- Pipelines de grabacion y transcripcion: preprocesar audio VoIP archivado con huecos para mejorar la tasa de reconocimiento posterior de ASR.
- Evaluacion comparativa de codecs: usar el modelo como referencia neuronal de PLC frente a Opus Classic y Deep PLC en condiciones controladas de perdida.
- Demos interactivas: el Space `khoraiss/tinyplc-audio-plc-demo` permite probar el modelo en vivo con trazas de perdida.

## Benchmarks y rendimiento

Evaluacion sobre las 966 trazas reales de Microsoft Teams del INTERSPEECH 2022 PLC Challenge (perdida media 18,3 %, 5.796 ejecuciones):

| Sistema | Bitrate | PESQ | STOI | PLCMOS | ΔPLCMOS vs. Repeat |
|---|---|---|---|---|---|
| Clean Reference (PCM16) | 256,0 kbps | 4,644 | 1,000 | 4,351 | — |
| PCM16 + Zero-fill | 256,0 kbps | 2,193 | 0,839 | 2,713 | -0,200 |
| PCM16 + Repeat-last | 256,0 kbps | 2,376 | 0,873 | 2,913 | 0,000 |
| Opus 1.5.2 Classic PLC (16k) | 15,2 kbps | 2,393 | 0,850 | 3,107 | +0,194 |
| Opus 1.5.2 Deep PLC (16k) | 15,2 kbps | 2,518 | 0,871 | 3,150 | +0,237 |
| PCM16 + TinyPLC tiny-z1-b | 256,0 kbps | 2,587 | 0,902 | 3,249 | +0,336 |
| Opus 1.5.2 Classic PLC (32k) | 30,2 kbps | 2,502 | 0,862 | 3,292 | +0,379 |
| Opus 1.5.2 Deep PLC (32k) | 30,2 kbps | 2,633 | 0,882 | 3,343 | +0,430 |

Holdout disjunto de 876 clips por longitud de rafaga:

| Bucket | Clips | Perdida media | Repeat (PESQ / STOI / PLCMOS) | tiny-z1-b (PESQ / STOI / PLCMOS) |
|---|---|---|---|---|
| Overall Holdout | 876 | 17,7 % | 2,397 / 0,878 / 2,929 | 2,609 / 0,906 / 3,272 |
| <= 120 ms | 484 | 9,3 % | 2,795 / 0,945 / 3,269 | 3,049 / 0,958 / 3,698 |
| 120-320 ms | 274 | 26,6 % | 1,909 / 0,821 / 2,473 | 2,090 / 0,860 / 2,787 |
| 320-1000 ms | 115 | 32,4 % | 1,828 / 0,733 / 2,539 | 1,937 / 0,795 / 2,607 |

Rendimiento de inferencia: 0,31 ms por trama de media (p95 0,33 ms) en un hilo de CPU Apple Silicon, RTF 0,0155 (64x tiempo real).

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con ONNX Runtime (artefacto de 7,9 MB en float32).
- GPU recomendadas: no necesarias; el modelo esta disenado para ejecucion en CPU. Cualquier GPU compatible con ONNX Runtime puede usarlo, pero no aporta ventaja significativa.
- Cabe en cualquier CPU moderna; probado en Apple Silicon con un solo hilo a 0,31 ms/trama.
- Despliegue: ONNX Runtime (`CPUExecutionProvider`), integrable en aplicaciones Python, C++, moviles o web. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio ONNX).
- Latencia: 10 ms algoritmicos (media trama de lookahead) mas el coste de inferencia de 0,31 ms por trama.
- Throughput: 64x tiempo real en un hilo de CPU Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Bitrate | PESQ | STOI | PLCMOS | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| TinyPLC tiny-z1-b | 2,06 M | 256,0 kbps (PCM16) | 2,587 | 0,902 | 3,249 | MIT | ONNX |
| Opus 1.5.2 Deep PLC (16k) | no disponible (codec) | 15,2 kbps | 2,518 | 0,871 | 3,150 | BSD (Opus) | codec nativo |
| Opus 1.5.2 Deep PLC (32k) | no disponible (codec) | 30,2 kbps | 2,633 | 0,882 | 3,343 | BSD (Opus) | codec nativo |
| Repeat-last (baseline) | 0 | 256,0 kbps | 2,376 | 0,873 | 2,913 | no aplica | no aplica |

TinyPLC supera a Opus Deep PLC a 16 kbps en las tres metricas y queda por debajo de Opus Deep PLC a 32 kbps solo en PESQ y PLCMOS, aunque lo supera en STOI (0,902 frente a 0,882). No se han identificado otros modelos neuronales de PLC comparables en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con VCTK 0.92 (voz limpia de hablantes ingleses); el rendimiento en otros idiomas, condiciones de ruido o codecs distintos no esta verificado.
- Solo soporta 16 kHz con tramas de 20 ms y hop de 10 ms; no es adaptable a otras frecuencias de muestreo sin reentrenamiento.
- La reconstruccion de rafagas largas (320-1000 ms) degrada notablemente la calidad (PESQ 1,937, STOI 0,795), aunque sigue mejorando al baseline Repeat-last.
- El modelo es causal y de dominio STFT; artefactos musicales o de fase son posibles en perdidas prolongadas.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo se publica con 0 descargas y 0 likes, sin validacion externa de la comunidad.
- El repositorio figura con tamano 0,0 GB en metadatos de Hugging Face, lo que puede indicar que los pesos no estan subidos o que el calculo de tamano no se ha actualizado; conviene verificar la descarga del archivo `weights/tinyplc_z1b.onnx`.
- No hay informacion sobre sesgos demograficos, robustez frente a ruido de fondo ni comportamiento con voces infantiles o no nativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khoraiss/tinyplc-z1b-onnx
- Demo interactiva: https://huggingface.co/spaces/khoraiss/tinyplc-audio-plc-demo
- Proyecto hermano (vision UDP): https://huggingface.co/khoraiss/visdrone-yolo11n-aerostream
- Dataset VCTK 0.92: no disponible (enlace no proporcionado en la informacion)
- Paper o publicacion asociada: no disponible
