# litert-community/PANNs-CNN14-AudioSet-LiteRT

## Resumen
PANNs CNN14 es un modelo de etiquetado de eventos sonoros (audio tagging) con arquitectura CNN, originalmente desarrollado por Qiuqiang Kong en el marco del proyecto PANNs (Pre-trained Audio Neural Networks) y entrenado sobre las 527 clases de AudioSet. litert-community distribuye ahora una conversión del cuerpo CNN (sin el front-end espectral) a formato LiteRT/TFLite, pensada para inferencia en dispositivo (Android) con aceleración por GPU.

El pipeline se divide en dos etapas: el cálculo del log-mel se realiza en CPU (FFT de 1024 puntos, ventana Hann periódica, filtros mel de 64 bandas) y solo el cuerpo CNN14 se ejecuta en GPU mediante `CompiledModel`. La salida son 527 probabilidades sigmoideas en un esquema multi-etiqueta, es decir, varios eventos pueden coexistir en la misma ventana de audio. El modelo se entrenó con ventanas de 10 s a 32 kHz.

Su relevancia actual es que ofrece etiquetado de sonido en tiempo real en dispositivos de consumo sin conexión a la nube: 12,2 ms de latencia p50 en GPU en un Galaxy S26 y 3,89 ms en NPU. El tamaño del cuerpo CNN en fp16 es de 162 MB, lo que lo hace viable en móviles de gama alta y en Raspberry Pi 5 (391 ms en CPU con 4 hilos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (PANNs CNN14): bloque `bn0` + 6 bloques convolucionales + pooling temporal medio/máximo + 2 capas fully connected + sigmoide |
| Parámetros totales | No disponible en la información proporcionada (tamaño del cuerpo en fp16: 162 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada fija de 10 s de audio mono a 32 kHz (320 000 muestras); log-mel de dimensión [1, 1, 1001, 64] |
| Tipos de cuantización | fp16 (archivo `cnn14_audioset_fp16.tflite`) |
| Idiomas soportados | No disponible (modelo de audio, no de texto; las etiquetas de AudioSet están en inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), más `mel_basis.bin` en float32 y `audioset_labels.txt` |

## Arquitectura y entrenamiento
El modelo original PANNs CNN14 es una red convolucional de 14 capas entrenada sobre AudioSet para clasificación multi-etiqueta de 527 clases de eventos sonoros (voz, música, instrumentos, animales, vehículos, alarmas, sonidos domésticos, etc.). La conversión a LiteRT mantiene el cuerpo CNN con una correlación de 1,000000 frente a PyTorch tanto en fp32 como en fp16, con 45 de 45 nodos residentes en GPU en un único grafo y un único particionado (`LITERT_CL`).

Una decisión técnica destacable es el reparto de carga: el front-end espectral mantiene el log-mel en CPU porque la conversión de la STFT de torchlibrosa (DFT implementada como Conv1d) reduce con precisión fp32 a una correlación de aproximadamente 0,19 en el conversor, y porque el espectro de potencia `|STFT|²` (del orden de 1e6) desborda fp16 en Mali y produce NaN. La validación host frente a torchlibrosa ofrece correlación 1,000000 (diferencia máxima absoluta 0,0017). No se han publicado detalles de datos de entrenamiento (número de tokens o horas de audio, composición del dataset ni uso de RLHF o DPO) en la información proporcionada.

## Capacidades
- Clasificación multi-etiqueta de 527 eventos sonoros de AudioSet sobre ventanas de 10 s de audio.
- Detección simultánea de varios eventos por ventana (salida sigmoidea independiente por clase).
- Etiquetado de voz, música, instrumentos, animales, vehículos, alarmas y sonidos domésticos.
- Inferencia totalmente en dispositivo con aceleración por GPU (ML Drift), NPU (QNN/HTP) y CPU (XNNPACK).
- Compatible con navegador mediante LiteRT.js y WebGPU (resultado equivalente al de CPU).
- Sin soporte de tool calling, generación de texto, visión ni audio a texto (no es ese tipo de modelo).
- Sin capacidades multilingües en el modelo; las etiquetas de salida están en inglés.

## Casos de uso
- Clasificación de bibliotecas de audio: procesar automáticamente archivos de hasta 10 s, trocear por ventanas y obtener las etiquetas top-K para indexar y buscar contenido sonoro en repositorios grandes.
- Detección de eventos en dispositivos IoT y hogar conectado: clasificar sonidos ambientales en Raspberry Pi 5 (391 ms en CPU) o móviles para disparar alertas ante alarmas, cristales rotos o voces.
- Monitorización acústica urbana: desplegar en dispositivos de borde para cuantificar niveles de tráfico, ruido y eventos puntuales sin enviar el audio a la nube, aprovechando la latencia de 12,2 ms en GPU de móvil.
- Moderación de contenido en aplicaciones: filtrar audio de usuario que contenga música protegida, voces o eventos inapropiados antes de publicarlo.
- Etiquetado asistido para anotadores: preetiquetar conjuntos de datos de audio con las 527 clases para reducir trabajo manual antes de la revisión humana.
- Apps de accesibilidad: alertar a personas con discapacidad auditiva en tiempo real (timbre, sirena, ladrido, alarma) con latencia en NPU de 3,89 ms.
- Preprocesado en pipelines de datos: clasificar lotes de audio en servidor con el intérprete de LiteRT en Python para separar música, voz y efectos antes de otros modelos.

## Benchmarks y rendimiento
El modelo original CNN14 reporta una mAP de 0,431 en AudioSet (`Cnn14_mAP=0.431`). No se han publicado resultados de benchmarks de precisión adicionales en la información disponible.

Latencia medida en dispositivo (edge-compat, LiteRT 2.2.0):

| Plataforma | Backend | Latencia p50 | Fecha |
|---|---|---|---|
| Galaxy S26 | GPU (ML Drift) | 12,2 ms | 2026-08-26 |
| Galaxy S26 | NPU (QNN/HTP) | 3,89 ms | 2026-08-26 |
| Raspberry Pi 5 | CPU (XNNPACK, 4 hilos) | 391 ms | 2026-08-31 |
| Navegador Chromium 151 en M4 Max | WebGPU (LiteRT.js 2.5.3) | 13,2 ms | 2026-08-11 |
| Pixel 8a (Tensor G3) | GPU OpenCL (TfLiteGpuDelegateV2) | 45/45 nodos en GPU, ejecuta | — |

## Requisitos de hardware
- Tamaño del modelo en fp16: 162 MB, lo que exige aproximadamente 162 MB de memoria para los pesos más los buffers de activación (ligeros en comparación con un LLM).
- GPU recomendadas: GPU móviles con soporte ML Drift o OpenCL (Pixel 8a/Tensor G3 verificado, Galaxy S26); en escritorio, GPU con WebGPU (M4 Max verificado) o CPU con XNNPACK.
- Cabe en GPU de consumo sin problema: el cuello de botella es el front-end log-mel en CPU (FFT de 1024 puntos sobre 1001 tramas), no la VRAM.
- Opciones de despliegue: `CompiledModel` de LiteRT (Android, Kotlin, acelerador GPU), intérprete `ai_edge_litert.interpreter` en Python para escritorio, LiteRT.js con WebGPU en navegador, `benchmark_model` de TFLite con delegado OpenCL.
- Latencia y throughput: 3,89 ms p50 (NPU Galaxy S26), 12,2 ms p50 (GPU Galaxy S26), 13,2 ms p50 (WebGPU en M4 Max), 391 ms p50 (Raspberry Pi 5 en CPU con 4 hilos).
- Advertencia de despliegue: XNNPACK rechaza el grafo fp16 según la model card, por lo que conviene usar el delegado de GPU o la ruta LiteRT GPU para garantizar ejecución en Android.
- En Android el archivo de 162 MB es demasiado grande para los assets; hay que copiarlo a `filesDir` mediante un script de instalación.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PANNs CNN14 (PyTorch, original) | CNN14 | No disponible en la información proporcionada | 10 s a 32 kHz | Licencia original de PANNs (no confirmada en la información) | Repositorio `qiuqiangkong/audioset_tagging_cnn` |
| PANNs CNN14 LiteRT (este modelo) | CNN14 en LiteRT | No disponible en la información proporcionada | 10 s a 32 kHz | CC-BY-4.0 | Hugging Face `litert-community/PANNs-CNN14-AudioSet-LiteRT` |
| Otras alternativas de audio tagging (AST, YAMNet, BEATs) | No comparadas en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparación frente a otros modelos de audio tagging en la información proporcionada. La comparación más directa es con el PANNs CNN14 original en PyTorch: la conversión LiteRT ofrece correlación 1,000000 frente a él y añade ejecución en dispositivo con GPU/NPU.

## Limitaciones y advertencias
- El modelo no es un modelo de lenguaje ni de generación: no admite texto, tool calling, agentes ni razonamiento multi-paso.
- La entrada es fija: audio mono a 32 kHz, recortado o rellenado a 10 s. Clips más largos requieren troceado manual y agregación de predicciones.
- El front-end log-mel debe reproducirse exactamente (reflect-pad centrado, ventana Hann periódica, FFT de 1024, filtros mel Slaney, `10·log10(max(mel, 1e-10))`); cualquier desviación degrada la salida respecto a la referencia PyTorch.
- Riesgo de desbordamiento a NaN en fp16 si se intenta ejecutar el front-end espectral en GPU Mali; por eso está en CPU.
- XNNPACK rechaza el grafo fp16 en la configuración probada, lo que puede afectar al despliegue en CPU en Android.
- Al ser un clasificador sobre AudioSet, hereda los sesgos de la taxonomía y del dataset; no hay datos en la información proporcionada sobre sesgos por tipo de acento, idioma o entorno sonoro.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que mantener la referencia al autor original de PANNs y a la conversión.
- Latencia en Raspberry Pi 5 (391 ms por ventana de 10 s) puede ser insuficiente para casos en tiempo real estrictos; en ese caso hay que usar GPU/NPU.
- La documentación de entrenamiento, número de parámetros exacto y tamaño del dataset no está disponible en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/PANNs-CNN14-AudioSet-LiteRT
- Repositorio original PANNs (audioset_tagging_cnn): https://github.com/qiuqiangkong/audioset_tagging_cnn
- AudioSet: https://research.google.com/audioset/
- Ficha edge-compat con mediciones en dispositivo: https://github.com/john-rocky/edge-compat/blob/main/cards/panns-cnn14-audioset/CARD.md
- Herramienta de medición `benchmark_model` de LiteRT: https://ai.google.dev/edge/litert/models/measurement
