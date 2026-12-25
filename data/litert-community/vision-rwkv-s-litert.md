# litert-community/Vision-RWKV-S-LiteRT

## Resumen

Vision-RWKV-S-LiteRT es una conversión a LiteRT (el runtime de IA *on-device* de Google) del clasificador de imágenes VRWKV-S, derivado del backbone de visión Vision-RWKV publicado en ICLR 2025. Lo mantiene la organización `litert-community` y su propósito es claro: ejecutar la pasada completa de un backbone de visión de estilo RWKV sobre el delegado GPU de LiteRT en dispositivos Android, sin recurrir a *fallback* en CPU.

El modelo resuelve un problema muy concreto de despliegue: el mezclador de tokens original de Vision-RWKV es un kernel CUDA secuencial (`bi_wkv`) difícil de mapear a un grafo de operadores estándar. La conversión reescribe esa operación como una atención con sesgo de decaimiento por canal, lo que permite expresarla con `softmax` y `matmul` 4D. El resultado es un grafo de 1371 nodos que se particiona íntegramente en GPU (fp16) y ocupa 48 MB.

Es relevante ahora porque demuestra que los modelos lineales de atención pueden llevarse a clasificación de imágenes en el móvil con rendimiento medido y verificable: 80,1 % top-1 en ImageNet-1K, con 27,5 ms p50 en navegador sobre WebGPU y 62 ms en el NPU Hexagon de un Snapdragon 8 Elite Gen 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-RWKV (VRWKV-S): transformador de visión con mezclador de tokens Bi-WKV en lugar de autoatención softmax; 12 bloques, dimensión 384, patch 16, 196 tokens (14x14) |
| Parametros totales | no disponible (el paquete fp16 ocupa 48 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de imagen 224x224 en NCHW y matriz de distancias de 196x196 |
| Tipos de cuantizacion | fp16 (unico artefacto publicado en el repositorio) |
| Idiomas soportados | no disponible (clasificacion de imagen, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`vrwkv_s_fp16.tflite`) para LiteRT CompiledModel; no se publican safetensors ni GGUF |

Datos del repositorio: ID `litert-community/Vision-RWKV-S-LiteRT`, 89 descargas, 2 likes, tamaño 0,1 GB, pipeline `image-classification`, creado el 2026-07-08 y actualizado el 2026-12-24. Archivos publicados: `vrwkv_s_fp16.tflite` (48 MB) e `imagenet_classes.txt` (1000 etiquetas ImageNet-1K).

## Arquitectura y entrenamiento

Vision-RWKV sustituye la autoatención softmax por un escaneo lineal WKV bidireccional, el equivalente en visión del mecanismo del modelo de lenguaje RWKV. La variante S tiene 12 bloques con dimensión 384, tokenización por parches de 16x16 (196 tokens para 224x224) y normalización posterior (`post-norm`). No se dispone de los hiperparámetros de entrenamiento originales: el paquete publicado solo documenta la conversión, no el dataset, el número de tokens de imagen ni si hubo fases de ajuste fino adicionales. Los pesos provienen de `OpenGVLab/Vision-RWKV` y el paquete se marca como `base_model_relation: quantized`.

La innovación técnica del paquete es el reescrito del kernel `bi_wkv` como atención con sesgo de decaimiento: dadas las constantes espaciales `spatial_decay` y `spatial_first`, la matriz de logits por canal se define como `L[c,t,i] = k[c,i] - (spatial_decay[c]/T)*|t-i| + (spatial_first[c]/T)*delta(t,i)` y la salida como una suma con softmax sobre i. Como el número de tokens es fijo (196), esto son C matrices de atención `[T,T]` independientes, implementables con un `softmax` y un `matmul` 4D sin escaneo secuencial.

Detalle crítico de tamaño: el sesgo de decaimiento `w·dist` podía plegarse en tiempo de compilación en una constante de 59 MB por bloque, lo que produciría un modelo de 1,5 GB inviable. La solución consistió en alimentar la matriz de distancias de tokens como entrada en tiempo de ejecución (`dist[1,1,196,196]`, con `dist[t,i] = |t-i|`), manteniendo el sesgo como tensor transitorio y reduciendo el paquete a 48 MB. Además, la gamma de LayerScale se integra en los parámetros afines de la normalización siguiente y el desplazamiento de q se implementa con pad, slice y concat.

## Capacidades

- Clasificación de imágenes de 1000 clases ImageNet-1K: devuelve `logits[1,1000]` que se convierten en etiquetas con softmax y argmax.
- Ejecución completa en acelerador gráfico móvil: 1371 de 1371 nodos en el delegado GPU de LiteRT, en una única partición, sin respaldo en CPU.
- Clasificación etiquetada en español de España mediante `imagenet_classes.txt`, con las 1000 etiquetas estándar del conjunto.
- Preprocesado definido: redimensionado a 256 y recorte central a 224x224, con normalización ImageNet en orden NCHW.
- Equivalencia numérica con la versión de escritorio: top-1 en fp16 coincide con fp32 en el ejemplo incluido (perro Samoyedo al 79 %, top-5 idéntico, correlación de logits 0,9989).
- Compatibilidad con múltiples tiempos de ejecución: LiteRT `CompiledModel`, el delegado clásico TFLite GPU v2, XNNPACK en CPU, WebGPU vía LiteRT.js y NPU Hexagon.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Etiquetado en galería fotográfica del móvil: con 48 MB de peso y ejecución íntegra en GPU, la clasificación puede lanzarse por lote al indexar fotos localmente, sin subir imágenes a la nube y con la latencia de decenas de milisegundos por imagen que reportan los dispositivos medidos.
- Triaje previo en aplicaciones de cámara: usar el logit top-1 como filtro de bajo coste antes de invocar modelos mayores (por ejemplo, un detector de objetos o un modelo multimodal), ahorrando cómputo en el dispositivo.
- Procesado en Raspberry Pi 5 y otros bordes sin GPU: el punto de medida con XNNPACK a 4 hilos da 1083 ms p50, adecuado para clasificación por lotes en escenarios de vigilancia o inventario donde no se exige tiempo real.
- Aplicaciones web que clasifican sin servidor: con LiteRT.js y WebGPU, medido a 27,5 ms p50 en Chromium 151 sobre M4 Max, se pueden clasificar fotos en el navegador con privacidad total y sin infraestructura backend.
- Filtrado de imágenes en pipelines de entrada de datos: clasiﬁcar y descartar imágenes fuera de dominio antes de entrenar o evaluar otros modelos, con la ventaja de que el paquete es apache-2.0 y se puede redistribuir.
- Clasificación en dispositivos Android de gama alta con NPU: en un Galaxy S26 con Hexagon v81 el modelo tarda 62,06 ms (frente a 66,92 ms en GPU) y carga de forma 3,99x más rápida (282 ms frente a 1124 ms), lo que permite integrarlo en el flujo de arranque de una app.
- Banco de pruebas para desarrolladores de LiteRT: al estar publicado con particiones GPU verificadas y comparativas entre runtimes, sirve como referencia de cómo reescribir un kernel secuencial de terceros en operadores estándar.

## Benchmarks y rendimiento

Calidad del modelo base, según la model card:

| Metrica | Valor |
|---|---|
| ImageNet-1K top-1 (VRWKV-S) | 80,1 % |
| Top-1 en dispositivo fp16 (muestra incluida) | Samoyed, 79 %; top-5 idéntico a fp32 |
| Correlacion de logits fp16 vs fp32 | 0,9989 |

Latencia y rendimiento medidos:

| Plataforma | Backend | Inferencia | Carga |
|---|---|---|---|
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | NPU | 62,06 ms mediana / 61,38 ms min | 282 ms |
| Samsung Galaxy S26 (Adreno) | GPU | 66,92 ms mediana / 66,69 ms min | 1124 ms |
| Pixel 8a, Android 16 | GPU LiteRT CompiledModel / TFLite GPU v2 | 1371/1371 nodos en GPU | no disponible |
| Raspberry Pi 5, LiteRT 2.2.0.dev20260804 | CPU XNNPACK, 4 hilos | 1083 ms p50 | no disponible |
| Navegador, Chromium 151 en M4 Max | WebGPU (LiteRT.js 2.5.3) | 27,5 ms p50 | no disponible |

Notas metodológicas: las medidas del Galaxy S26 usaron N=50 ejecuciones tras 5 de calentamiento, un acelerador por proceso, estado térmico `NONE` y margen de 0,67-0,69; el NPU requirió artefactos compilados *ahead of time* para SM8850 con QAIRT 2.47.0, mientras que las filas GPU usaron los archivos publicados tal cual. En el navegador, la salida difiere de la de CPU (diferencia relativa máxima 25).

## Requisitos de hardware

- VRAM/almacenamiento: paquete de 48 MB en fp16 (repositorio completo de 0,1 GB); no se publican artefactos int8 ni int4.
- GPU recomendadas: Adreno en Snapdragon 8 Elite Gen 5 (66,92 ms), Tensor G3 en Pixel 8a (1371/1371 nodos en GPU), GPU integradas de Apple vía WebGPU en navegador (27,5 ms p50 en M4 Max).
- NPU: Hexagon v81 en SM8850 con artefactos compilados con QAIRT 2.47.0; LiteRT también permite compilar para NPU en carga inicial en el dispositivo.
- CPU: Raspberry Pi 5 con XNNPACK a 4 hilos rinde a 1083 ms p50; cabe en cualquier dispositivo con 48 MB libres.
- Opciones de despliegue: LiteRT `CompiledModel` (API Kotlin y Python `ai_edge_litert.compiled_model`), TFLite `benchmark_model` con delegado GPU v2 o XNNPACK, y LiteRT.js 2.5.3 con WebGPU en navegador.
- Restricciones de memoria en compilación: la matriz de distancias debe pasarse como entrada de 196x196 en tiempo de ejecución; plegarla como constante generaría un artefacto de 1,5 GB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato y despliegue |
|---|---|---|---|---|---|---|
| Vision-RWKV-S-LiteRT | VRWKV-S, WKV bidireccional lineal | no disponible (48 MB fp16) | 224x224, 196 tokens | 80,1 % (modelo base) | Apache-2.0 | TFLite, LiteRT GPU/NPU/CPU |
| Vision-RWKV (OpenGVLab) | VRWKV, kernel CUDA `bi_wkv` | no disponible | datos variables | 80,1 % en S | Apache-2.0 | PyTorch/CUDA, servidor |
| RWKV-7-World-0.1B-LiteRT | RWKV-7 (lenguaje) | 0,1 B | texto | no aplica | no disponible en la informacion | TFLite, LiteRT |
| Modelos CNN móviles (MobileNet/EfficientNet) | CNN | no disponible | 224x224 | no disponible en la informacion | no disponible | TFLite, ampliamente soportados |

La comparación estricta solo es posible frente al modelo base `OpenGVLab/Vision-RWKV` (misma precisión declarada, pero pensado para CUDA y no para delegados LiteRT) y frente a `RWKV-7-World-0.1B-LiteRT`, que comparte runtime y hogar en la organización pero resuelve una tarea de lenguaje. No se dispone de números verificados de modelos CNN o ViT móviles en esta ficha para comparar latencias en igualdad de condiciones.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1000 clases ImageNet-1K: no admite consultas abiertas, detección con cajas, segmentación ni generación de texto.
- No se documentan sesgos del modelo base; la clasificación en clases ImageNet hereda los sesgos del conjunto de etiquetas y del entrenamiento original.
- Riesgo de alucinación en el sentido de etiquetas confiadas pero incorrectas: el modelo siempre devuelve una distribución sobre 1000 clases, por lo que conviene aplicar umbrales de confianza en producción.
- Restricción práctica de entrada: la secuencia de 196 tokens es fija, así que no se puede cambiar la resolución sin regenerar el grafo y la matriz de distancias.
- Diferencia de salida entre backends: el resultado en navegador con WebGPU difiere del de CPU (diferencia relativa máxima 25), por lo que no conviene mezclar backends en un mismo pipeline de evaluación.
- El rendimiento en NPU requiere artefactos compilados específicamente para SM8850 con QAIRT 2.47.0; los archivos publicados no son portables a cualquier NPU.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantías; no hay información sobre patentes ni sobre el proceso de datos del modelo original.
- No hay datos publicados de cuantización int8 o int4 ni de cuantización para ARM CPU de forma optimizada, lo que limita despliegues fuera de los backends medidos.
- El paquete tiene un uso muy bajo (89 descargas, 2 likes), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Vision-RWKV-S-LiteRT
- Modelo base: https://huggingface.co/OpenGVLab/Vision-RWKV
- Repositorio Vision-RWKV (ICLR 2025): https://github.com/OpenGVLab/Vision-RWKV
- Tarjeta de medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/vision-rwkv-s/CARD.md
- Modelo hermano RWKV-7-World-0.1B-LiteRT: https://huggingface.co/litert-community/RWKV-7-World-0.1B-LiteRT
- Herramienta de medición TFLite/LiteRT: https://ai.google.dev/edge/litert/models/measurement
