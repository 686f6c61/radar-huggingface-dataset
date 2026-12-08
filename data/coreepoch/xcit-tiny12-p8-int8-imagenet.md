# CoreEpoch/xcit-tiny12-p8-int8-imagenet

## Resumen

XCiT-Tiny-12/P8 Kenosis es una versión cuantizada a int8 del modelo de clasificación de imágenes XCiT-Tiny-12/P8 de Meta AI (Facebook), distribuida en formato ONNX por CoreEpoch. El modelo original, disponible en timm como `xcit_tiny_12_p8_224.fb_dist_in1k`, emplea una arquitectura XCiT (Cross-Covariance Image Transformer) con parches de 8x8 píxeles y resolución de entrada de 224x224, entrenado sobre ImageNet-1K. CoreEpoch aplica su cuantizador propietario Kenosis para reducir el peso de 27,0 MB a 8,37 MB manteniendo la precisión prácticamente intacta (81,158% top-1 frente al 81,218% del original).

La relevancia de esta ficha radica en que demuestra que la cuantización post-entrenamiento a int8 puede conservar la precisión de un transformer de visión con solo 128 imágenes de calibración y sin reentrenamiento, al tiempo que reduce el tiempo de inferencia en CPU entre un 25% y un 45% según el runtime. El archivo único `.onnx` funciona tanto en ONNX Runtime como en OpenVINO, lo que simplifica el despliegue en entornos de borde y CPU sin GPU.

El modelo está pensado para clasificación de imágenes en 1.000 clases de ImageNet, con un enfoque claro en eficiencia en CPU y dispositivos de borde. No es un modelo generativo ni multimodal: es un clasificador de imagen puro, con licencia Apache-2.0 sobre los pesos derivados, aunque la herramienta de cuantización Kenosis es propietaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XCiT (Cross-Covariance Image Transformer), parches 8x8, 12 capas |
| Parámetros totales | no disponible (modelo tiny; el original pesa 27,0 MB en fp32) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada fija 1x3x224x224) |
| Tipos de cuantización | int8 (post-entrenamiento, calibrado con 128 imágenes, sin reentrenamiento) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (pesos derivados); Kenosis, el cuantizador, es propietario |
| Formato de pesos | ONNX (archivo único `xcit_tiny12_p8_224_int8_kenosis.onnx`, 8.369.008 bytes) |

## Arquitectura y entrenamiento

El modelo base es un XCiT-Tiny-12/P8 de Meta AI (El-Nouby et al., 2021), un transformer de visión que sustituye la self-attention estándar por cross-covariance attention, lo que reduce la complejidad cuadrática respecto al número de tokens y mejora la eficiencia en imágenes de alta resolución. La variante tiny-12 usa 12 capas y parches de 8x8 píxeles sobre entradas de 224x224, lo que produce una rejilla de 28x28 tokens. El modelo original fue entrenado con destilación de Facebook (fb_dist_in1k) sobre ImageNet-1K.

La versión Kenosis aplica cuantización post-entrenamiento a int8 con calibración sobre solo 128 imágenes, sin reentrenamiento ni ajuste fino. El resultado es un grafo ONNX estándar que conserva la topología del modelo original pero con pesos y activaciones en int8. La model card no detalla el número exacto de tokens de entrenamiento del modelo base, la composición del dataset más allá de ImageNet-1K, ni si hubo RLHF/DPO (no aplica en un clasificador). La innovación técnica destacable es la propia cuantización Kenosis: mantiene la precisión dentro de 0,06 puntos porcentuales (81,158% frente a 81,218%) y acelera la inferencia en CPU, especialmente con OpenVINO.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K (salida de logits `[1,1000]` en orden de synset ordenado).
- Inferencia en CPU con ONNX Runtime y OpenVINO mediante un único archivo ONNX.
- Preprocesado medido y documentado: redimensionado del lado corto a 224, recorte central, normalización con media/desviación de ImageNet.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.
- Optimizado para despliegue en borde y CPU (tags: edge, cpu).

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el archivo ONNX de 8,37 MB cabe en memoria de dispositivos con recursos limitados y se ejecuta en CPU sin GPU, lo que permite clasificar imágenes localmente en cámaras, Raspberry Pi o gateways IoT.
- Moderación de contenido visual en servidores sin GPU: con 15,1 ms por imagen en OpenVINO a 4 hilos, se pueden procesar decenas de imágenes por segundo en CPU para filtrar contenido por categoría ImageNet.
- Etiquetado automático de imágenes en pipelines de datos: el modelo puede preclasificar lotes de imágenes para enrutarlas a anotadores humanos o a modelos más grandes, reduciendo coste computacional.
- Prototipado rápido de aplicaciones de visión: al ser un único archivo ONNX con API sencilla de ONNX Runtime, se integra en scripts Python sin dependencias de frameworks pesados.
- Clasificación en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 sobre los pesos permite uso comercial en productos derivados, siempre que no se redistribuya la herramienta Kenosis.
- Inferencia de bajo consumo en portátiles y equipos de escritorio: con 96,4 ms por imagen a 1 hilo en ONNX Runtime, es viable en CPUs consumer sin AVX-VNNI dedicado (aunque el benchmark se midió con AVX-VNNI).
- Benchmarking de cuantización: sirve como referencia para comparar el impacto de int8 frente a fp32 en transformers de visión, dado que la model card publica precisión y latencia de ambos.

## Benchmarks y rendimiento

Precisión en validación de ImageNet-1K (49.872 imágenes, top-1):

| Modelo | ONNX Runtime | OpenVINO | Tamaño |
|---|---|---|---|
| Original (fp32) | 81,218% | 81,218% | 27,0 MB |
| Kenosis (int8) | 81,158% | 81,158% | 8,37 MB |

Latencia media por imagen (60 ejecuciones, CPU con AVX-VNNI):

| Runtime | Hilos | Original | Kenosis |
|---|---|---|---|
| ONNX Runtime | 1 | 131,5 ms | 96,4 ms |
| ONNX Runtime | 4 | 58,8 ms | 51,6 ms |
| OpenVINO | 1 | 88,5 ms | 49,4 ms |
| OpenVINO | 4 | 25,7 ms | 15,1 ms |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para CPU y no requiere GPU.
- GPU recomendadas: no disponibles; el modelo no está optimizado para GPU (formato ONNX con cuantización int8 orientada a CPU).
- Cabe en cualquier CPU consumer: el archivo pesa 8,37 MB y la inferencia usa instrucciones AVX-VNNI para máximo rendimiento, aunque funciona en CPUs sin ellas con mayor latencia.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider) y OpenVINO. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia estimada: 15,1 ms por imagen con OpenVINO a 4 hilos; 96,4 ms con ONNX Runtime a 1 hilo; 51,6 ms con ONNX Runtime a 4 hilos.
- Throughput estimado: aproximadamente 66 imágenes/s con OpenVINO a 4 hilos y 10,4 imágenes/s con ONNX Runtime a 1 hilo, según los tiempos medianos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión ImageNet top-1 | Licencia | Formato |
|---|---|---|---|---|---|
| XCiT-Tiny-12/P8 Kenosis (este) | no disponible (tiny) | 224x224 | 81,158% | Apache-2.0 (pesos) | ONNX int8, 8,37 MB |
| XCiT-Tiny-12/P8 original (timm) | no disponible (tiny) | 224x224 | 81,218% | Apache-2.0 | PyTorch fp32, 27,0 MB |
| Otros clasificadores tiny de timm (p. ej. DeiT-Tiny, ViT-Tiny) | no disponible en la información | 224x224 | no disponible | Apache-2.0 habitualmente | PyTorch, ONNX |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparación cuantitativa más amplia. La comparación más directa es contra el modelo base original, que pierde 0,06 puntos de precisión a cambio de reducir el tamaño un 69% y mejorar la latencia entre un 12% y un 45% según runtime e hilos.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del dataset ImageNet-1K y del modelo base XCiT; no se documentan análisis de sesgo específicos en la model card.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución o clases ambiguas.
- Limitaciones de contexto o idioma: solo clasifica imágenes en 1.000 clases de ImageNet; no procesa texto ni otros idiomas; la entrada debe ser exactamente 1x3x224x224 RGB con la normalización indicada.
- Restricciones de licencia: los pesos derivados son Apache-2.0, pero la licencia cubre solo los archivos del modelo y no concede derechos sobre Kenosis, el cuantizador propietario de CoreEpoch. El uso comercial de los pesos es posible; la redistribución o ingeniería inversa de la herramienta Kenosis no está permitida por esta licencia.
- Caveat para producción: la calibración se hizo con solo 128 imágenes, lo que puede producir degradación en dominios muy distintos a ImageNet; conviene validar en el dominio objetivo antes de desplegar.
- El rendimiento medido asume CPU con AVX-VNNI; en CPUs sin esa extensión la latencia puede ser mayor y no se publican datos al respecto.
- El repositorio tiene 0,0 GB de tamaño reportado y solo 50 descargas, lo que indica poca validación comunitaria; conviene verificar el SHA-256 publicado antes de usar el archivo.
- No se proporcionan datos sobre el número de parámetros exactos ni sobre el proceso de entrenamiento del modelo base más allá de la referencia a timm y Meta AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoreEpoch/xcit-tiny12-p8-int8-imagenet
- Modelo base en timm: https://huggingface.co/timm/xcit_tiny_12_p8_224.fb_dist_in1k
- Página de Kenosis (CoreEpoch): https://coreepoch.dev/kenosis/
- Contacto: contact@coreepoch.dev
- Paper de XCiT (El-Nouby et al., 2021): no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
