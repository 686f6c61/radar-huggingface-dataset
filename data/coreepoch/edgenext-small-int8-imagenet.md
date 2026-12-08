# CoreEpoch/edgenext-small-int8-imagenet

## Resumen

EdgeNeXt-S Kenosis es una versión cuantizada a INT8 del clasificador de imágenes EdgeNeXt-Small de timm, publicada por CoreEpoch bajo el identificador `CoreEpoch/edgenext-small-int8-imagenet`. El modelo parte del checkpoint original `timm/edgenext_small.usi_in1k` (Maaz et al., 2022), entrenado sobre ImageNet-1K, y lo transforma en un único fichero ONNX estándar de 6,97 MB que mantiene una precisión top-1 del 81,53 % frente al 81,57 % del original. La compresión se realiza mediante Kenosis, el cuantizador propietario de Core Epoch, aplicado sin reentrenamiento y calibrado sobre solo 128 imágenes.

El interés práctico del modelo reside en su relación entre precisión, tamaño y latencia en CPU: reduce el peso de 22,5 MB a 6,97 MB y acelera la inferencia entre un 8 % y un 40 % según el runtime y el número de hilos, con una pérdida de precisión inferior a 0,1 puntos porcentuales. Está pensado para despliegues de clasificación de imágenes en entornos sin GPU, como dispositivos edge o servicios de CPU compartida, y funciona indistintamente con ONNX Runtime y OpenVINO.

Arquitectónicamente es una CNN híbrida de la familia EdgeNeXt, diseñada para eficiencia en dispositivos con recursos limitados. El modelo no es generativo ni multilingüe: es un clasificador cerrado sobre las 1000 clases de ImageNet-1K, con entrada fija de 320×320 píxeles y salida de logits sobre el orden de synsets ordenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EdgeNeXt-Small (CNN híbrida con bloques de atención, familia EdgeNeXt) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1x3x320x320) |
| Tipos de cuantizacion | INT8 (post-training quantization, calibración con 128 imágenes) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (ficheros del modelo; el cuantizador Kenosis es propietario) |
| Formato de pesos | ONNX estándar (`edgenext_s_320_int8_kenosis.onnx`, 6.967.304 bytes) |

## Arquitectura y entrenamiento

El modelo base es EdgeNeXt-Small en su variante `usi_in1k` de timm, una red convolucional híbrida que combina convoluciones separables en profundidad con bloques de atención para capturar dependencias globales a bajo coste computacional. El checkpoint original está entrenado sobre ImageNet-1K con resolución de 320 píxeles; la model card no detalla el número de tokens, la composición exacta del dataset ni si hubo fases de destilación o ajuste fino adicionales más allá de la referencia a Maaz et al. (2022).

La innovación de esta publicación no está en el entrenamiento sino en la compresión: Kenosis aplica cuantización INT8 post-entrenamiento sin reentrenamiento, calibrando con 128 imágenes disjuntas del conjunto de validación de 49.872 imágenes usado para medir precisión. El resultado es un grafo ONNX estándar que conserva el transform de inferencia medido (redimensionado del lado corto a 320, recorte central, normalización con media y desviación estándar de ImageNet) y que se ejecuta tanto en ONNX Runtime como en OpenVINO sobre CPU.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1K, con salida de logits `[1,1000]` en orden de synsets ordenados.
- Inferencia en CPU pura mediante ONNX Runtime (`CPUExecutionProvider`) y OpenVINO.
- Entrada RGB de 320×320 píxeles con normalización estándar de ImageNet (`/255`, media `[0.485,0.456,0.406]`, desviación `[0.229,0.224,0.225]`).
- Ejecución en un único fichero ONNX de 6,97 MB, sin dependencias de frameworks de deep learning pesados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües, de visión general (detección, segmentación, OCR) ni de audio.
- No incluye modo thinking ni ninguna capacidad generativa.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el fichero de 6,97 MB cabe en memoria de dispositivos con recursos muy limitados y se ejecuta en CPU sin GPU, lo que permite desplegar clasificación de 1000 clases en Raspberry Pi, routers o cámaras inteligentes.
- Filtrado y moderación de contenido visual a gran escala: con 9,2 ms por imagen en OpenVINO a 4 hilos, un solo servidor CPU puede procesar más de 100 imágenes por segundo para etiquetar y enrutar contenido antes de un análisis más costoso.
- Preetiquetado en pipelines de anotación: el modelo genera etiquetas automáticas de ImageNet que los anotadores humanos revisan, reduciendo el coste de curación de datasets de visión.
- Servicios de clasificación en CPU compartida: al ejecutarse en ONNX Runtime sin GPU, se puede integrar en funciones serverless o contenedores ligeros donde el coste por inferencia es crítico.
- Indexación y búsqueda de catálogos de productos: clasificación rápida de imágenes de producto en categorías genéricas para poblar metadatos y habilitar búsqueda por categoría.
- Monitorización de flujos de vídeo de baja frecuencia: muestreo de fotogramas y clasificación en tiempo casi real en hardware sin acelerador, por ejemplo para detectar presencia de determinadas clases en cámaras de seguridad.
- Pruebas de regresión y comparación de cuantizadores: al publicar precisión y latencia medidas con metodología explícita, sirve como referencia para evaluar pipelines de cuantización INT8 alternativos.

## Benchmarks y rendimiento

Precisión top-1 sobre validación de ImageNet-1K (49.872 imágenes, disjuntas de las 128 de calibración):

| Modelo | ONNX Runtime | OpenVINO | Tamano |
|---|---|---|---|
| Original | 81,565 % | 81,565 % | 22,5 MB |
| Kenosis (este modelo) | 81,535 % | 81,483 % | 6,97 MB |

Latencia mediana por imagen sobre 60 ejecuciones en CPU con AVX-VNNI:

| Runtime | Hilos | Original | Kenosis |
|---|---|---|---|
| ONNX Runtime | 1 | 62,0 ms | 47,8 ms |
| ONNX Runtime | 4 | 27,1 ms | 25,0 ms |
| OpenVINO | 1 | 43,8 ms | 26,4 ms |
| OpenVINO | 4 | 13,5 ms | 9,2 ms |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU. El fichero ONNX ocupa 6,97 MB y el pico de memoria durante la inferencia es del orden de decenas de MB.
- GPU recomendadas: no aplica. La model card advierte explícitamente de que en el plugin GPU de OpenVINO devuelve predicciones incorrectas; debe ejecutarse en CPU.
- Cabe en cualquier CPU consumer moderna; el rendimiento mejora con AVX-VNNI (las cifras publicadas se midieron en una CPU con esa extensión).
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` y OpenVINO. No se mencionan llama.cpp, Ollama, vLLM ni TGI, que no aplican a este tipo de modelo.
- Latencia: 47,8 ms/imagen (ONNX Runtime, 1 hilo), 25,0 ms (4 hilos), 26,4 ms (OpenVINO, 1 hilo) y 9,2 ms (OpenVINO, 4 hilos).
- Throughput estimado: aproximadamente 20 img/s con ONNX Runtime a 1 hilo y 108 img/s con OpenVINO a 4 hilos, según las latencias publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precisión top-1 | Licencia | Formato |
|---|---|---|---|---|---|
| EdgeNeXt-S Kenosis (este) | no disponible | 320×320 | 81,53 % | MIT (ficheros) | ONNX INT8, 6,97 MB |
| EdgeNeXt-S original (timm) | no disponible | 320×320 | 81,57 % | MIT | PyTorch, 22,5 MB |
| Otras variantes INT8 de EdgeNeXt | no disponible | 320×320 | no disponible | no disponible | no disponible |

La comparación directa disponible en la información proporcionada se limita al modelo original frente a su versión cuantizada; no se han publicado comparativas con otras familias de clasificadores ligeros (MobileNet, EfficientNet, etc.) en la documentación consultada.

## Limitaciones y advertencias

- El modelo solo clasifica las 1000 clases de ImageNet-1K; no reconoce categorías fuera de ese vocabulario y no es un modelo de propósito general.
- La cuantización INT8 introduce una pérdida de precisión pequeña pero medible (0,03 puntos en ONNX Runtime y 0,08 en OpenVINO respecto al original).
- La calibración se realizó con solo 128 imágenes; el comportamiento en dominios muy alejados de ImageNet (imágenes médicas, satelitales, industriales) puede degradarse de forma no caracterizada.
- La model card advierte de que el modelo devuelve predicciones incorrectas en el plugin GPU de OpenVINO; debe usarse exclusivamente en CPU.
- La licencia MIT cubre únicamente los ficheros del modelo y no concede derechos sobre Kenosis, el cuantizador propietario de Core Epoch; el uso comercial del fichero ONNX está permitido, pero no la reutilización del proceso de cuantización.
- No se han publicado análisis de sesgos por clase, robustez ante perturbaciones adversariales ni evaluación en imágenes fuera de distribución.
- El modelo tiene 50 descargas y 0 likes en el momento de la consulta, por lo que su adopción y validación por la comunidad es todavía muy limitada.
- No dispone de soporte multilingüe ni de texto; cualquier caso de uso que requiera lenguaje, razonamiento o generación queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/CoreEpoch/edgenext-small-int8-imagenet
- Modelo base en timm: https://huggingface.co/timm/edgenext_small.usi_in1k
- Página de Kenosis (benchmarks y contacto): https://coreepoch.dev/kenosis/
- Paper de EdgeNeXt (Maaz et al., 2022): no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
