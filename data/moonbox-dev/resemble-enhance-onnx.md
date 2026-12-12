# moonbox-dev/resemble-enhance-ONNX

## Resumen

Resemble Enhance ONNX es una conversión a formato ONNX del modelo de mejora de voz Resemble Enhance, desarrollado originalmente por Resemble AI y empaquetado por moonbox-dev para su uso en dispositivo con ONNX Runtime (CPU, CUDA y DirectML). El modelo resuelve dos tareas complementarias sobre audio de voz: eliminación de ruido (denoising) y restauración de calidad con superresolución, generando salida a 44,1 kHz. Es relevante porque permite ejecutar un pipeline de mejora de voz de alta fidelidad sin depender de PyTorch en producción, con grafos ONNX separados por componente y un script de orquestación en Python.

La arquitectura combina un denoiser UNet sobre STFT de 1680 puntos, un encoder IRMAE que trabaja sobre mel de 128 bandas, una red de velocidad de flow matching (CFM) invocada 32 veces por clip y un decoder IRMAE con vocoder UnivNet. El repositorio ocupa 0,7 GB y se distribuye únicamente en precisión fp16 (almacenamiento fp16 con aritmética fp32); el autor descartó publicar int8 porque degrada la calidad en modo enhance en 13 de los 824 ficheros de test.

El modelo está pensado para integración en pipelines de audio: procesa ficheros WAV, trocea automáticamente los audios de más de 30 segundos en fragmentos con solapamiento de 1 segundo y permite fijar una semilla para obtener resultados reproducibles, a diferencia del modelo original que muestrea ruido del generador global de torch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 4 grafos ONNX: UNet denoiser sobre STFT, encoder IRMAE, red de velocidad flow matching (CFM) y decoder IRMAE + vocoder UnivNet |
| Parametros totales | no disponible (el repo pesa 0,7 GB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio en fragmentos de 30 s con solapamiento de 1 s |
| Tipos de cuantizacion | fp16 (almacenamiento fp16, matemáticas fp32). No se publica int8 ni int4 |
| Idiomas soportados | no disponible (procesamiento de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (cuatro grafos: denoiser.onnx, encoder.onnx, cfm.onnx, decoder.onnx) más config.json y pipeline.py |

## Arquitectura y entrenamiento

El pipeline se compone de cuatro grafos ONNX independientes. El denoiser es una UNet que opera sobre una STFT de 1680 puntos: recibe magnitud, coseno y seno de fase con forma [1, 841, T] y devuelve el espectro denoised. El encoder IRMAE transforma un mel normalizado de 128 bandas [1, 128, T] en un latente [1, 64, T]. La red CFM (flow matching) recibe el latente, la condición mel y el tiempo t, y produce una velocidad; se invoca 32 veces por clip con solver midpoint. El decoder IRMAE junto con el vocoder UnivNet toma el latente y ruido [1, 128, T+10] y genera la forma de onda a 44,1 kHz con forma [1, 420·T].

El procesamiento de señal que rodea a los grafos (STFT, mel spectrogram, remuestreo y bucle del solver ODE) permanece fuera de los grafos, en `pipeline.py`, que reproduce la API de resemble-enhance 0.0.1 con `denoise()` y `enhance(nfe=32, solver="midpoint", lambd=0.5, tau=0.5)`. Los pesos corresponden al checkpoint original de Resemble AI almacenado en fp16; no hay información sobre el dataset de entrenamiento, número de tokens de audio ni si hubo ajuste por RLHF, por lo que esos datos se consideran no disponibles. La innovación destacable respecto al original es la inyección explícita de semilla para los dos muestreos de ruido (punto de partida del flow y ruido del vocoder), lo que hace las ejecuciones reproducibles.

## Capacidades

- Eliminación de ruido de fondo en grabaciones de voz (modo denoise).
- Restauración y superresolución de calidad de voz con salida a 44,1 kHz (modo enhance).
- Pipeline combinado denoise + enhance en una sola pasada.
- Procesamiento de ficheros largos mediante troceado automático en fragmentos de 30 s con 1 s de solapamiento.
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime.
- Resultados reproducibles fijando semilla (los dos muestreos de ruido son entradas de los grafos).
- API programática en Python (`pipeline.OrtParts` y `pipeline.run`) y CLI (`python fp16/pipeline.py entrada.wav salida.wav --cuda`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio; es un modelo audio-a-audio.

## Casos de uso

- Limpieza de podcasts y entrevistas: el modo denoise elimina ruido estacionario y de fondo de grabaciones domésticas antes de publicar, con salida a 44,1 kHz lista para distribución.
- Restauración de archivos históricos: el modo enhance recupera inteligibilidad y brillo en grabaciones de baja calidad o ancho de banda limitado, útil en digitalización de archivos sonoros.
- Preprocesado para ASR: aplicar denoise antes de enviar audio a un sistema de reconocimiento de voz reduce la tasa de error en entornos ruidosos; el pipeline puede encadenarse delante del motor ASR.
- Producción de vídeo y doblaje: mejorar la pista de voz de una grabación de campo antes de mezclarla, con salida a 44,1 kHz compatible con flujos de edición estándar.
- Atención al cliente y call centers: limpiar grabaciones de llamadas almacenadas para análisis de calidad, transcripción posterior o cumplimiento normativo, ejecutando en CPU sin GPU dedicada.
- Aplicaciones de escritorio y edge: al estar en ONNX con soporte DirectML, puede integrarse en herramientas de escritorio Windows que procesen audio localmente sin depender de PyTorch ni de la nube.
- Investigación en procesamiento de voz: banco de pruebas reproducible (semilla fija) para comparar pipelines de denoising y enhancement con métricas PESQ, STOI y SI-SDR.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el test set VoiceBank-DEMAND (824 utterances ruidosas), en precisión fp16 con matemáticas fp32 y ejecución en CUDA:

| Metrica | Modo denoise | Modo enhance |
|---|---|---|
| PESQ | 2,823 | 2,333 |
| SI-SDR | 12,42 dB | no disponible |
| STOI | no disponible | 0,9128 |
| Distancia al original (media) | 87,1 dB / 66,0 dB | 53,8 dB / 24,4 dB |
| Peor fichero | -0,01 dB | PESQ -0,095 |

No se han publicado comparaciones con otros modelos de mejora de voz en la información disponible. El autor indica que int8 en modo enhance degrada 13 de los 824 ficheros más de 0,1 PESQ respecto al original (peor caso -1,14), motivo por el que no se publica esa precisión.

## Requisitos de hardware

- VRAM estimada: el conjunto de pesos en fp16 suma aproximadamente 710 MB (138,2 MB cfm + 448,9 MB decoder + 21,5 MB denoiser + 101,8 MB encoder), por lo que la inferencia cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060 en adelante) o DirectML en Windows; también funciona en CPU, suficiente para el procesamiento por lotes de ficheros.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM; en CPU el pipeline es viable aunque más lento.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) mediante `pipeline.py`; requiere numpy, scipy, soundfile, torch y torchaudio (builds CPU suficientes para STFT, mel y remuestreo).
- Latencia y throughput: no disponibles en la información proporcionada. El coste computacional dominante es la red CFM, invocada 32 veces por clip, y el decoder con vocoder UnivNet.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Resemble Enhance ONNX (este) | Denoising + enhancement | 44,1 kHz | MIT | ONNX | Reproducible con semilla; CPU/CUDA/DirectML |
| ResembleAI/resemble-enhance (original) | Denoising + enhancement | 44,1 kHz | MIT | PyTorch | Requiere PyTorch; salida no determinista entre ejecuciones |
| Otros modelos de mejora de voz | Denoising / enhancement | variable | variable | variable | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se publica precisión int8 ni int4: solo fp16, lo que limita la reducción de tamaño en despliegues con restricciones de memoria.
- Los ficheros de más de 30 s se unen con cross-fades simples en lugar del merge del original, por lo que pueden aparecer diferencias ligeras en las juntas.
- El pipeline depende de torch y torchaudio para STFT, mel y remuestreo, aunque solo se necesiten builds CPU; no es una dependencia puramente ONNX.
- El modo enhance es estocástico por naturaleza (flow matching y ruido del vocoder); la reproducibilidad exige fijar semilla explícitamente.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación multilingüe; el rendimiento puede variar según el tipo de ruido y las condiciones de grabación.
- Riesgo de artefactos o sobre-suavizado en voces muy degradadas o con ruido no estacionario; el peor fichero del benchmark enhance pierde 0,095 PESQ respecto al original.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base original de Resemble AI antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/resemble-enhance-ONNX
- Modelo base original: https://huggingface.co/ResembleAI/resemble-enhance
- Ficheros del repo: https://huggingface.co/moonbox-dev/resemble-enhance-ONNX/tree/main/fp16
- Pipeline de ejecución: https://huggingface.co/moonbox-dev/resemble-enhance-ONNX/blob/main/fp16/pipeline.py
