# litert-community/RTMPose-Animal-AP10K-LiteRT

## Resumen

RTMPose-Animal-AP10K-LiteRT es una conversión a LiteRT del modelo RTMPose de MMPose (OpenMMLab), entrenado sobre el conjunto de datos AP-10K para estimación de poses de animales. El modelo sigue un enfoque top-down: recibe un recorte cuadrado del animal y predice 17 puntos clave (ojos, nariz, cuello, raíz de la cola y cuatro extremidades) mediante dos mapas SimCC 1D (`simcc_x` y `simcc_y`) de 512 bins cada uno.

La relevancia de esta ficha radica en su orientación a ejecución completamente en dispositivo (*on-device*): el grafo se ha convertido para residir íntegramente en la GPU del móvil (333/333 nodos en `LITERT_CL`), con un peso de 27,5 MB en fp16 y soporte adicional para NPU Hexagon vía `CompiledModel`. Está publicado por `litert-community` y cuenta con 1771 descargas, lo que indica adopción en la comunidad de despliegue en Android.

El modelo base es OpenMMLab MMPose (relación declarada: cuantizado). La conversión aplica las mismas correcciones del recetario de RTMPose humano para Mali (SafeRMSNorm y transformación de la BMM en `act@act` a broadcast-reduce), de modo que la correlación entre la salida en dispositivo y PyTorch alcanza 0,999.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RTMPose (CNN con SimCC 1D), pipeline top-down |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp16 (LiteRT); versión base en PyTorch fp32 |
| Idiomas soportados | no disponible (modelo de visión, sin componente idiomático) |
| Licencia | apache-2.0 |
| Formato de pesos | tflite / LiteRT (`rtm_animal_fp16.tflite`) |
| Entrada | `[1, 3, 256, 256]` NCHW, RGB 0-255 con media/desvío de mmpose |
| Salidas | `simcc_x[1,17,512]`, `simcc_y[1,17,512]` |
| Puntos clave | 17 (AP-10K) |
| Tamaño del artefacto | 27,5 MB (fp16) |
| Modelo base | open-mmlab/mmpose |
| Librería | LiteRT |

## Arquitectura y entrenamiento

RTMPose es una familia de estimadores de pose basada en redes convolucionales que sustituye la decodificación habitual de mapas de calor 2D por la decodificación SimCC: se predicen dos distribuciones 1D (una por eje) sobre bins discretos equivalentes a píxeles multiplicados por dos. La cabeza de atención guiada (GAU) de la arquitectura incorpora operaciones BMM que la conversión reescribe como broadcast-reduce para evitar operadores problemáticos en GPU móvil; del mismo modo, `ScaleNorm` se traduce a `SafeRMSNorm`, reduciendo el valor antes de elevar al cuadrado (`Σx²` se escala por 64) para evitar desbordamientos en fp16 en GPUs Mali. El resultado son "banned ops NONE" y grafos de dimensión máxima 4D, con correlación tflite-vs-torch de 1,0 y dispositivo-vs-torch de 0,999.

El entrenamiento se realiza sobre AP-10K, un dataset de poses de animales de 10.000 imágenes con 54 familias de mamíferos y 17 puntos clave anotados (ojos, nariz, cuello, raíz de la cola y las cuatro extremidades). La conversión no altera el config ni los pesos funcionales: "solo cambian config y checkpoint a AP-10K". No se dispone de información sobre número de tokens, composición detallada del dataset ni uso de RLHF/DPO, por lo que estos datos se marcan como no disponibles.

## Capacidades

- Estimación de pose de animales con 17 puntos clave (ojos, nariz, cuello, raíz de la cola, extremidades) sobre recortes cuadrados.
- Decodificación SimCC integrada en el grafo: la salida ya son dos mapas 1D que se decodifican con `argmax` sobre cada eje y se dividen entre 2.
- Ejecución completa en GPU (LiteRT `CompiledModel`, 333/333 nodos en `LITERT_CL`) y en NPU Hexagon (QNN/HTP) sin recompilar el archivo publicado; LiteRT compila en el dispositivo al primer uso (1,1 s).
- Soporte para tres backends verificados: GPU móvil (Adreno, ML Drift), NPU Hexagon (v81) y WebGPU en navegador (Chromium 151 sobre M4 Max, LiteRT.js 2.5.3).
- Preprocesado embebido en el contrato de entrada: recorte cuadrado centrado, redimensionado a 256×256, normalización mmpose (media [123,675, 116,28, 103,53]; desvío [58,395, 57,12, 57,375]).
- Sin capacidades multilingües, de generación de texto, razonamiento ni tool calling: es un modelo puramente de visión y detección de puntos clave.

## Casos de uso

- **Monitorización de ganado en granjas**: el modelo se ejecuta en cámaras embebidas de bajo consumo (Raspberry Pi 5: 58,3 ms p50 en CPU/XNNPACK a 4 hilos; 1,29 ms en NPU de móvil) para detectar cojeras o posturas anómalas cruzando los 17 puntos clave a lo largo del tiempo.
- **Apps móviles de bienestar animal**: en Android, la inferencia en NPU (1,29 ms p50) permite procesar vídeo en tiempo real a 30 fps sin calentar el dispositivo (headroom 0,80–0,81 sobre 1,0), apta para asistir al usuario en la valoración de la postura de una mascota.
- **Análisis biomecánico offline de vídeos**: el pipeline por lotes en escritorio (Python + `ai_edge_litert.interpreter`) permite extraer series temporales de puntos clave de vídeos de animales para investigación veterinaria o etología, con fidelidad de 0,999 frente a la referencia PyTorch.
- **Control de fauna en cámaras trampa**: el pipeline top-down se integra tras un detector de animales; el recorte del sujeto se procesa a 6,22 ms p50 en WebGPU (navegador) para inspección visual de poses en paneles web sin servidor.
- **Robótica y seguimiento de mascotas**: los 17 puntos clave (extremidades, cuello, raíz de la cola) se usan como señal de control cinemático en cuadrúpedos robóticos o juguetes interactivos que reaccionan a la postura detectada.
- **Etiquetado semi-automático de datasets**: sobre imágenes ya etiquetadas parcialmente, el modelo propone los 17 puntos clave como borrador, reduciendo el esfuerzo de anotación antes de la revisión humana.
- **Evaluación de salud animal en refugios**: integrado en una app de móvil que sube fotos, el modelo devuelve la posición de los puntos clave para clasificar posturas (agachado, sentado, de pie) y priorizar revisiones veterinarias.

## Benchmarks y rendimiento

| Plataforma | Runtime / Backend | Latencia p50 | Notas |
|---|---|---|---|
| Galaxy S26 (Snapdragon 8 Elite Gen 5) | LiteRT 2.2.0 · NPU (QNN/HTP) | 1,29 ms | 4,31× más rápido que GPU; carga 115 ms; JIT en dispositivo 1,1 s |
| Galaxy S26 | LiteRT 2.2.0 · GPU (ML Drift, Adreno) | 5,56 ms | carga 1,44 s |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804 · CPU/XNNPACK, 4 hilos | 58,3 ms | único backend CPU viable |
| Navegador Chromium 151 (M4 Max) | LiteRT.js 2.5.3 · WebGPU | 6,22 ms | salida coincide con CPU |
| Pixel 8a (Tensor G3) | LiteRT `CompiledModel` (LITERT_CL) GPU | no disponible | 333/333 nodos en GPU; corre |
| Pixel 8a | TFLite `benchmark_model` (TfLiteGpuDelegateV2, OpenCL) | no disponible | 333/333 nodos en GPU; más lento que LITERT_CL |
| Pixel 8a | TFLite `benchmark_model` (XNNPACK, 4 hilos) | no disponible | XNNPACK rechaza el grafo fp16 |

Métricas de precisión: correlación dispositivo-vs-PyTorch SimCC de 0,999 con 17/17 puntos clave; correlación tflite-vs-torch de 1,0. No se han publicado resultados de benchmarks estándar (no hay MMLU, HumanEval, GSM8K ni métricas AP/OKS de AP-10K) en la información disponible.

## Requisitos de hardware

- **VRAM / memoria**: el artefacto pesa 27,5 MB en fp16; no requiere memoria de GPU dedicada en móvil, ya que el grafo completo (333 nodos) se ejecuta en la GPU/NPU del dispositivo.
- **GPUs y aceleradores recomendados**: NPU Hexagon v81 (Snapdragon 8 Elite Gen 5) es el backend más rápido (1,29 ms p50); GPU Adreno vía ML Drift (`CompiledModel`) es el backend GPU principal (5,56 ms p50); GPU Tensor G3 (Pixel 8a) soporta el grafo completo en `LITERT_CL`; WebGPU en navegador requiere Chromium 151+.
- **Consumer GPU**: no hay datos de ejecución en GPUs de escritorio (A100, H100, RTX 4090); la ruta verificada es móvil, Pi y navegador.
- **CPU**: Raspberry Pi 5 con XNNPACK a 4 hilos (58,3 ms p50) es el único caso CPU funcional; XNNPACK rechaza los grafos fp16 en Pixel 8a.
- **Despliegue**: LiteRT (`CompiledModel` en Kotlin/Android, `ai_edge_litert.interpreter` en Python), LiteRT.js para navegador; no hay datos sobre vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión sin componente generativo).
- **Latencia y throughput**: 1,29 ms p50 en NPU (≈775 inferencias/s en teoría, limitado por el resto del pipeline), 5,56 ms en GPU Adreno, 58,3 ms en Pi 5; carga en NPU 115 ms (12,54× más rápida que en GPU, 1,44 s).

## Comparativa con modelos similares

| Modelo | Tipo | Puntos clave | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMPose-Animal-AP10K-LiteRT | RTMPose (SimCC), AP-10K | 17 | LiteRT GPU/NPU/WebGPU | Apache-2.0 | Hugging Face |
| RTMPose (MMPose) humano | RTMPose (SimCC) | no disponible en la info | PyTorch | Apache-2.0 | OpenMMLab |
| RTMPose-Animal-LiteRT (sin AP-10K) | RTMPose (SimCC), otros datasets | no disponible | LiteRT | no disponible | no disponible |

La comparación detallada con alternativas de la misma categoría (por ejemplo, otros modelos de pose animal como HRNet o ViTPose convertidos a LiteRT) no está disponible en la información proporcionada. La única relación documentada es con el RTMPose humano de MMPose, que comparte familia y recetario de conversión, diferenciándose únicamente en config y checkpoint.

## Limitaciones y advertencias

- **Enfoque top-down**: requiere un recorte cuadrado centrado en el animal; el rendimiento depende de la calidad del detector previo, que no forma parte de este artefacto.
- **Degradación en CPU**: XNNPACK rechaza los grafos fp16 ("failed to delegate DEPTHWISE_CONV_2D"), por lo que no hay cifra CPU utilizable en Pixel 8a; el único CPU funcional verificado es Raspberry Pi 5.
- **Precisión en fp16**: las correcciones para Mali (SafeRMSNorm con división por 64, BMM a broadcast-reduce) son específicas de GPU móvil y pueden introducir diferencias numéricas en otros aceleradores; la correlación medida es 0,999 frente a PyTorch.
- **Riesgo de alucinación de puntos clave**: como todo estimador de pose, puede predecir puntos clave plausibles pero espacialmente erróneos en casos de oclusión, animales parcialmente visibles o especies no representadas en AP-10K (el dataset cubre 54 familias de mamíferos; aves, reptiles o peces quedan fuera).
- **Restricción de dominio**: solo mamíferos de AP-10K; no hay validación publicada sobre otras especies.
- **Licencia**: Apache-2.0 permite uso comercial con atribución; verificar los términos del modelo base MMPose (también Apache-2.0).
- **Producción**: no hay métricas AP/OKS publicadas sobre AP-10K para esta conversión; se recomienda validar end-to-end con el detector previo antes de desplegar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/litert-community/RTMPose-Animal-AP10K-LiteRT)
- [Repositorio MMPose (modelo base)](https://github.com/open-mmlab/mmpose)
- [Ficha edge-compat con mediciones](https://github.com/john-rocky/edge-compat/blob/main/cards/rtmpose-animal-ap10k/CARD.md)
- [Guía de NPU Android (Hexagon)](https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md)
- [Guía de GPU Android](https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gp)
- [Herramienta de medición LiteRT](https://ai.google.dev/edge/litert/models/measurement)
- [Dataset AP-10K (referencia)](https://github.com/AlexTheBad/AP-10K)
