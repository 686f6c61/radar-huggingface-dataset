# Ariaj/ben2-base-webgpu

## Resumen

Ariaj/ben2-base-webgpu es una conversión a ONNX en FP16 del modelo de segmentación de imagen BEN2 en su variante Base, cuyo desarrollo original corresponde a PramaLLC (PramaLLC/BEN2). El objetivo de esta conversión es hacer que el modelo pueda ejecutarse íntegramente en el navegador mediante ONNX Runtime Web con el backend WebGPU, eliminando las incompatibilidades del grafo original con los shaders WGSL.

El modelo realiza segmentación de primer plano y matting alfa sobre imágenes de 1024×1024 píxeles, devolviendo una máscara continua en el rango [0,1]. El autor ha reescrito los bloques LayerNorm que usaban float64, ha aplicado constant folding y ha deduplicado inicializadores, reduciendo el grafo de 13.328 a 3.831 nodos y manteniendo la paridad numérica con el modelo original (diferencia media de 3,07e-6).

Es relevante para desarrolladores que necesiten borrado de fondo y matting en tiempo real del lado del cliente, sin subir imágenes a un servidor. El artefacto pesa 224 MiB, tiene licencia MIT y se distribuye como un único archivo ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de imagen basado en red de atención; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 1024×1024 píxeles) |
| Tipos de cuantizacion | FP16 (pesos y salida); entrada en FP32 |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (un único archivo `onnx/model_fp16.onnx`, 224,0 MiB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base PramaLLC/BEN2 más allá de que se trata de un modelo de segmentación de imágenes con soporte de matting alfa. La conversión a ONNX mantiene la topología del grafo original tras un proceso de optimización: se han sustituido los tres bloques LayerNorm con casts a float64 (`/dec_blk{1,2,3}/norm1`) y sus seis constantes float64 por equivalentes en float32, y se ha ejecutado constant folding con `ORT_ENABLE_BASIC`.

Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica de esta versión es la compatibilidad con WebGPU: el grafo resultante no contiene operadores `com.microsoft` personalizados, tiene un máximo de 5 entradas por nodo (límite WebGPU de 8) y un máximo de 4 entradas en `Concat` y 4 salidas en `Split`.

## Capacidades

- Segmentación de imagen y generación de máscara alfa: produce una máscara de primer plano de 1024×1024 en el rango [0,1] sin necesidad de aplicar sigmoid.
- Eliminación de fondo (background removal) sobre imágenes normalizadas con estadísticas ImageNet.
- Matting alfa con valores continuos, apto para composición de imágenes con transparencia.
- Inferencia en navegador mediante ONNX Runtime Web con backend WebGPU.
- Ejecución sin operadores personalizados de Microsoft, lo que evita problemas de shaders `MultiHeadAttention` en `onnxruntime-web@1.31.1`.
- No soporta generación de texto, razonamiento, código ni tool calling: es un modelo exclusivamente de visión.
- No se declaran capacidades multilingües ni procesamiento de audio.

## Casos de uso

- Eliminación de fondo en editores de imagen web: el modelo se ejecuta en el cliente vía WebGPU y devuelve una máscara alfa de 1024×1024, evitando enviar las imágenes a un servidor y reduciendo la latencia y los costes de infraestructura.
- Herramientas de recorte y composición para e-commerce: los vendedores pueden generar automáticamente imágenes de producto con fondo transparente desde el navegador antes de subirlas a la plataforma.
- Integración en aplicaciones de videollamada o streaming: la máscara de matting alfa permite sustituir el fondo en tiempo real si la inferencia se adapta al presupuesto de fotogramas del dispositivo.
- Generación de avatares y stickers: el matting continuo facilita recortes con bordes suaves que se pueden componer sobre plantillas o fondos personalizados.
- Procesamiento por lotes en pipelines de diseño: al ser un único archivo ONNX, se puede invocar en servidores con ONNX Runtime para redimensionar y normalizar lotes de imágenes antes de la segmentación.
- Aplicaciones de privacidad y edición local: permite procesar fotos sensibles sin salida de datos del dispositivo, útil en entornos sanitarios, educativos o corporativos con restricciones de transferencia.
- Prototipado de modelos de segmentación en demos web: el grafo optimizado (3.831 nodos frente a 13.328) reduce el tiempo de carga y el tamaño en memoria en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica reportada es la paridad numérica frente al `BEN2_Base.onnx` original a 1024×1024: `mean |diff| = 3.07e-6` y `max |diff| = 9.77e-4`, coherente con una diferencia de 1 ULP en FP16.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 224,0 MiB en FP16; en ejecución hay que sumar las activaciones de una entrada 1024×1024 y las del grafo intermedio, que no están cuantificadas en la información disponible.
- GPU recomendadas para servidor: no disponibles en la información proporcionada; al ser un modelo pequeño, no requiere GPUs de datacenter como A100 o H100.
- GPU de consumo: el objetivo principal es WebGPU, por lo que debería ejecutarse en GPUs integradas y dedicadas con soporte WebGPU (no se especifican modelos concretos ni cifras de rendimiento).
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (caso principal); también es desplegable con ONNX Runtime en servidor, aunque no se documentan otras integraciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ariaj/ben2-base-webgpu | no disponible | 1024×1024 píxeles | Paridad con BEN2 Base: max diff 9,77e-4 | MIT | Hugging Face, ONNX FP16 |
| PramaLLC/BEN2 (BEN2_Base.onnx) | no disponible | 1024×1024 píxeles | Referencia original | MIT | Hugging Face |
| Otras alternativas de segmentación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión sin capacidades de lenguaje: no procesa texto ni instrucciones.
- Entrada fija de 1024×1024: las imágenes deben redimensionarse y normalizarse con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225]; no se documenta soporte para otras resoluciones.
- La salida ya está en [0,1] (float16); aplicar una sigmoid adicional alteraría la máscara.
- La conversión a FP16 introduce diferencias de hasta 1 ULP (máximo 9,77e-4) frente al modelo original, relevante si se exige paridad exacta.
- Dependencia de WebGPU: en navegadores o dispositivos sin soporte WebGPU habrá que recurrir a otro backend de ONNX Runtime, cuyo comportamiento no se documenta.
- No se han publicado benchmarks de calidad de segmentación ni evaluaciones de sesgo.
- Riesgo de alucinación no aplicable a un modelo de segmentación, pero sí existe riesgo de máscaras incorrectas en escenas complejas o con sujetos poco contrastados; no se documentan límites de calidad.
- Licencia MIT: permite uso comercial, pero se mantiene la atribución a PramaLLC por los pesos y la arquitectura originales.

## Enlaces

- Hugging Face: https://huggingface.co/Ariaj/ben2-base-webgpu
- Modelo base: https://huggingface.co/PramaLLC/BEN2
- Commit de referencia del archivo original: `e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f` (en el repositorio de PramaLLC/BEN2)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
