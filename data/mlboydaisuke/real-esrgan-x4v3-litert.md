# mlboydaisuke/real-esrgan-x4v3-litert

## Resumen

Real-ESRGAN General x4v3 — LiteRT es una conversión del modelo de superresolución `realesr-general-x4v3` (SRVGGNetCompact, aproximadamente 1,2 millones de parámetros, licencia BSD-3-Clause) a formato LiteRT `.tflite` con residencia completa en GPU. Lo publica el usuario mlboydaisuke en Hugging Face mediante la ruta oficial `litert_torch`, y su objetivo es ejecutar superresolución de imágenes reales ×4 en dispositivos móviles, aprovechando el delegado GPU de LiteRT en lugar de caer a CPU.

El interés técnico está en que la conversión estándar de esta arquitectura no es compatible con GPU: PReLU se traduce en operaciones `GREATER`+`SELECT`+`MUL` y PixelShuffle genera tensores de más de 4 dimensiones, ambos rechazados por el delegado GPU. Esta versión reescribe PReLU como `relu(x) − a·relu(−x)` y PixelShuffle como una convolución transpuesta one-hot con stride 4, consiguiendo un grafo con cero `GATHER`/`SELECT`/`TopK`/`Cast` y sin tensores de más de 4 dimensiones.

El resultado son 3,5 MB en FP16, entrada de 128×128 píxeles RGB en NHWC (rango 0–1) y salida de 512×512. Verificado en un Pixel 8a con 211/211 nodos en una única partición GPU y correlación ≈0,995 frente a la referencia CPU/PyTorch. Es relevante para desarrolladores Android que necesitan upscaling de imagen en local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (CNN pura, superresolucion ×4) |
| Parametros totales | ~1,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | FP16 (unico artefacto publicado) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | LiteRT `.tflite` (GPU-native) |
| Entrada | `[1, 128, 128, 3]` NHWC, RGB, float 0–1 |
| Salida | `[1, 512, 512, 3]` NHWC, RGB, float 0–1 |
| Tamano del repositorio | 0.0 GB (artefacto ~3.5 MB) |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

La arquitectura es SRVGGNetCompact, una red convolucional compacta de aproximadamente 1,2 millones de parámetros diseñada por los autores de Real-ESRGAN para superresolución de imágenes del mundo real. Los pesos son el lanzamiento oficial `realesr-general-x4v3`, entrenado por los autores de Real-ESRGAN sobre conjuntos públicos de superresolución (DIV2K, Flickr2K, OST) y un pipeline sintético de degradación de alto orden. No se añadieron datos privados ni adicionales: únicamente se reescribió el grafo de operaciones para que fuera compatible con GPU.

Las innovaciones de esta conversión son dos reescrituras de operadores. PReLU se sustituye por `relu(x) − a·relu(−x)` con parámetro `a` por canal, lo que solo emplea RELU, MUL y SUB. PixelShuffle(4) se sustituye por una ConvTranspose con stride 4 y kernel one-hot, implementada como zero-stuff nearest seguido de Conv2d, consiguiendo un resultado exacto sin `TRANSPOSE_CONV` ni tensores de más de 4 dimensiones. El grafo resultante no contiene `GATHER`, `SELECT`, `TopK` ni `Cast`.

## Capacidades

- Superresolución de imágenes del mundo real ×4: entrada 128×128 a salida 512×512 píxeles.
- Ejecución completamente en GPU en dispositivos móviles mediante el delegado GPU de LiteRT (211/211 nodos, 1 partición).
- Procesamiento de imágenes grandes mediante teselado en parches de 128×128.
- Salida en RGB float 0–1 (requiere clamp a [0,1]).
- Inferencia on-device sin conexión a red.
- No dispone de capacidades de texto, visión semántica, tool calling, agentes ni multilingüismo: es un modelo puramente de imagen-a-imagen.

## Casos de uso

- Mejora de fotos en aplicaciones Android: el modelo permite ampliar capturas o miniaturas a ×4 en el propio teléfono con residencia total en GPU, evitando enviar imágenes a servidores y reduciendo latencia y consumo de red.
- Restauración de imágenes históricas o de baja resolución: aplicando teselado de 128×128 se pueden recuperar detalles en escaneos antiguos o fotos comprimidas, con el pipeline de degradación realista con el que fue entrenado.
- Optimización de miniaturas y previsualizaciones: generar una versión 512×512 a partir de un recorte 128×128 para interfaces que muestran imágenes ampliadas en pantallas de alta densidad.
- Procesado por lotes en dispositivos con recursos limitados: el tamaño de 3,5 MB y la CNN compacta de 1,2 M parámetros permiten integrarlo en aplicaciones sin sobrecargar memoria.
- Integración en pipelines de cámara o galería: upscaling previo a la visualización o al almacenamiento cuando el sensor o la compresión han reducido la resolución efectiva.
- Prototipado de superresolución on-device: la app de ejemplo de `litert-samples` (compiled_model_api/super_resolution) sirve como base para comparar antes/después y evaluar el delegado GPU en hardware Android real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados en la model card son de verificación: 211/211 nodos en una única partición GPU en un Pixel 8a, correlación ≈0,995 frente a la referencia CPU/PyTorch y correlación 1,000000 de la reescritura frente al original. No se indican latencias ni throughput medidos.

## Requisitos de hardware

- VRAM/tamano de artefacto: 3,5 MB en FP16, apto para memoria de GPU móvil.
- Hardware de referencia: verificado en Pixel 8a con el delegado GPU de LiteRT (residencia completa LITERT_CL).
- GPU de escritorio: no disponible; el artefacto está orientado a LiteRT en dispositivos, no a A100/H100/RTX 4090.
- Encaje en GPU de consumo: no aplica directamente, al ser un formato `.tflite` para LiteRT; para escritorio habría que usar el modelo original en otro formato.
- Opciones de despliegue: LiteRT (CompiledModel API) con delegado GPU; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Real-ESRGAN General x4v3 — LiteRT (este) | ~1,2 M | ×4 | BSD-3-Clause | LiteRT `.tflite` (FP16, GPU) | Reescrito para residencia GPU móvil; 3,5 MB |
| Real-ESRGAN `realesr-general-x4v3` original | ~1,2 M | ×4 | BSD-3-Clause | PyTorch (`.pth`) | Mismos pesos; grafo original no compatible con GPU LiteRT |
| Real-ESRGAN x4plus | no disponible en la informacion | ×4 | BSD-3-Clause | PyTorch | Variante de mayor tamano del mismo proyecto; datos no disponibles aqui |

No hay datos de rendimiento cuantitativo comparativo en la informacion disponible.

## Limitaciones y advertencias

- Entrada fija de 128×128: imágenes mayores requieren teselado manual en parches, con posible artefactos en las uniones si no se gestionan solapamientos.
- Solo existe artefacto FP16: no se publican variantes cuantizadas a INT8 ni a otros formatos.
- La salida está en rango 0–1 y requiere clamp a [0,1] antes de visualizar.
- Riesgo de alucinacion visual: como todo modelo de superresolucion generativa, puede inventar texturas o detalles inexistentes en zonas de baja informacion.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse con DIV2K/Flickr2K/OST puede presentar un sesgo hacia contenidos fotograficos naturales y degradar en dominios muy distintos (documentos, dibujos tecnicos).
- Licencia BSD-3-Clause: permite uso comercial, pero exige conservar el aviso de copyright y la clausula de no aval; conviene verificar la atribucion del proyecto Real-ESRGAN original.
- El modelo no detecta ni reconoce caras ni atributos personales; solo procesa pixeles. No obstante, el upscaling de imagenes con personas puede aumentar su legibilidad, con las implicaciones legales correspondientes.
- Compatibilidad restringida a LiteRT con delegado GPU en Android; fuera de ese entorno no hay garantia de ejecucion completa en GPU.
- Repositorio con 34 descargas y 0 likes en el momento de la consulta: ecosistema de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/real-esrgan-x4v3-litert
- Ejemplo Android y script de conversion: https://github.com/google-ai-edge/litert-samples (directorio compiled_model_api/super_resolution)
- Solicitud de modelos on-device: https://github.com/john-rocky/on-device-requests
