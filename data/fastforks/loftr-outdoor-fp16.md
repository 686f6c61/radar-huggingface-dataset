# fastforks/loftr-outdoor-fp16

## Resumen

LoFTR outdoor fp16 es una conversión a precisión de coma flotante de 16 bits del modelo LoFTR (Local Feature TRansformer) original de kornia, un detector y descriptor de características locales para emparejamiento de imágenes (image matching). El modelo base fue desarrollado por el grupo de investigación de ZJU3DV y empaquetado por kornia; esta versión concreta la publica el proyecto fastforks, que se dedica a convertir checkpoints a float16 sin reentrenamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de publicación reciente y de nicho.

LoFTR resuelve el problema del emparejamiento denso de puntos entre pares de imágenes, una tarea fundamental en visión por computador para reconstrucción 3D, SLAM, odometría visual y registro de imágenes. A diferencia de los pipelines clásicos basados en detectores de esquinas y descriptores locales (SIFT, ORB, SuperPoint), LoFTR emplea un transformer con atención cruzada que opera directamente sobre mapas de características densos, lo que le permite encontrar correspondencias incluso en regiones con baja textura o sin puntos de interés detectables.

Esta variante concreta no es un modelo de lenguaje ni un modelo generativo: es un checkpoint de 23,2 MB (frente a los 46,3 MB del original en float32) que conserva los nombres de claves, las formas y los tensores enteros del original. La relevancia de esta ficha es limitada para el público general de un blog de IA, pero es útil para desarrolladores que necesiten desplegar LoFTR en producción con menor huella de memoria y que quieran verificar que la conversión a fp16 no degrada la precisión del emparejamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoFTR (Local Feature TRansformer): CNN backbone + transformer con atención cruzada para matching denso |
| Parametros totales | no disponible (checkpoint de 23,2 MB en fp16; el original float32 ocupa 46,3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (84 de 194 tensores flotantes convertidos; el resto permanece en float32) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (plano, float32 y float16 mezclados) |

## Arquitectura y entrenamiento

LoFTR es un transformer de emparejamiento de características locales. La arquitectura combina un extractor de características convolucional (backbone tipo ResNet con FPN) que produce mapas de características densos a dos resoluciones, seguido de un módulo transformer con auto-atención y atención cruzada entre las dos imágenes. La atención cruzada permite que cada posición de una imagen consulte todas las posiciones de la otra, lo que sustituye la detección explícita de puntos de interés por un matching denso y global. La versión "outdoor" está entrenada específicamente para escenas de exterior, con un vocabulario visual adaptado a ese dominio.

El checkpoint original es un pickle de torch (`loftr_outdoor.ckpt`) en float32. La conversión de fastforks lee el pickle con `torch.load(weights_only=True)`, lo aplana a un safetensors float32 con `flatten_checkpoint.py` y después aplica `convert_fp16.py`, un script determinista que redondea cada valor float32 a float16 salvo en los tensores que se mantienen en float32 por seguridad numérica: estadísticas de normalización, embeddings de posición y de tokens, tensores de dimensión 0 y 1, y cualquier matriz cuyo valor absoluto supere 65504 o cuya conversión introduzca un error relativo mayor que 1e-3. Los nombres de claves, las formas y los tensores enteros no cambian. No hubo reentrenamiento ni ajuste fino.

## Capacidades

- Emparejamiento denso de puntos entre pares de imágenes (image matching), devolviendo correspondencias keypoint a keypoint.
- Detección y descripción implícita de características locales sin detector explícito de esquinas.
- Funcionamiento en regiones de baja textura o con cambios de iluminación moderados, gracias a la atención cruzada global.
- Orientado a escenas de exterior (variante outdoor del checkpoint).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües, de visión generativa, audio ni modo thinking.
- Inferencia en float16 sobre CUDA con la librería fastforks; también puede cargarse como safetensors plano con `load_state_dict` en cualquier framework compatible con PyTorch.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el modelo proporciona correspondencias densas entre pares de imágenes de una misma escena, que alimentan la triangulación y el ajuste de haces para generar nubes de puntos y mallas. La variante outdoor es adecuada para escenas urbanas y de paisaje.
- SLAM y odometría visual: en un pipeline de localización y mapeo simultáneos, LoFTR puede emparejar fotogramas consecutivos o el fotograma actual con un mapa, aportando correspondencias robustas en zonas sin textura donde los detectores clásicos fallan.
- Registro de imágenes (image registration) en teledetección: alineación de imágenes aéreas o satelitales de exterior tomadas en distintas fechas o ángulos, usando el checkpoint outdoor para estimar transformaciones geométricas.
- Aumento de datos y verificación de pares: generación de correspondencias para validar que dos imágenes representan la misma escena, útil en pipelines de curación de datasets de visión.
- Despliegue con restricciones de memoria: al ocupar 23,2 MB en fp16 frente a 46,3 MB en float32, encaja en entornos con VRAM limitada o en inferencia por lotes en GPUs de gama media, manteniendo una precisión verificada idéntica a la del original.
- Investigación en matching de características: base reproducible para comparar variantes de conversión numérica, ya que el repositorio documenta SHA-256 de cada fichero y los scripts de conversión, lo que facilita auditar resultados.
- Integración en pipelines de visión con PyTorch: al ser un safetensors plano con los nombres de claves del autor, se puede cargar con `load_state_dict` en cualquier código que ya use el modelo kornia/loftr, sin dependencia obligatoria de fastforks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (como MMLU, HumanEval o GSM8K, que no aplican a este modelo) en la información disponible. El repositorio sí documenta una verificación numérica de la conversión frente al original, con los errores medios y máximos de los keypoints contra una salida de referencia almacenada:

| Modo | Este fichero: error medio / máximo | Original: error medio / máximo | Salida de este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | keypoints: 0,001802 / 0,01285 (límite 0,0025 / 0,02) | keypoints: 0,001802 / 0,01285 (límite 0,0025 / 0,02) | idéntica | PASS |
| kernels | keypoints: 0,002154 / 0,01472 (límite 0,0025 / 0,02) | keypoints: 0,002154 / 0,01472 (límite 0,0025 / 0,02) | idéntica | PASS |

La verificación se realizó el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comprobando que todos los tensores que el runner mantiene (parámetros, buffers y copias de kernels plegadas y reempaquetadas) son byte a byte idénticos en modo portable y en modo kernels.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 23,2 MB en fp16, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre, incluyendo las integradas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificación se hizo en una RTX 5060 Ti. Para lotes grandes o imágenes de alta resolución, se recomiendan GPUs con más memoria como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 5060 Ti, etc.), e incluso en GPUs de portátil.
- Opciones de despliegue: fastforks (carga directa del fichero fp16 en CUDA), PyTorch con `load_state_dict` sobre el safetensors plano, y cualquier runner compatible con safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loftr-outdoor-fp16 (este) | Matching denso LoFTR, fp16 | 23,2 MB (checkpoint) | no aplica | Apache-2.0 | Hugging Face (fastforks) |
| kornia/loftr (original) | Matching denso LoFTR, float32 | 46,3 MB (checkpoint) | no aplica | Apache-2.0 | Hugging Face (kornia) |
| SuperPoint + SuperGlue | Detector + matcher basado en GNN | no disponible | no aplica | no disponible | Repositorios de investigación |
| SIFT + FLANN | Detector y descriptor clásico | no aplica (algoritmo) | no aplica | patentes históricas (varía) | OpenCV |

La comparación con SuperPoint/SuperGlue y SIFT es cualitativa: no se dispone de datos de benchmarks en la información proporcionada para cuantificar diferencias de precisión o velocidad frente a estas alternativas.

## Limitaciones y advertencias

- Es un modelo de visión para emparejamiento de imágenes; no genera texto, no razona y no admite instrucciones en lenguaje natural.
- El checkpoint está especializado en escenas de exterior; su rendimiento en interiores puede ser inferior al de la variante indoor de LoFTR.
- La conversión a fp16 mantiene 110 de 194 tensores flotantes en float32 por seguridad numérica; no es una cuantización completa a fp16, por lo que el ahorro de memoria es parcial (46,3 MB a 23,2 MB).
- Riesgo de fallo en pares de imágenes con cambios extremos de iluminación, oclusiones severas o movimiento de objetos; la atención cruzada no garantiza correspondencias correctas en todos los casos.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo base permanecen con los autores originales; el aviso NOTICE del repositorio describe el cambio realizado.
- fastforks no está afiliado a los autores del modelo original; la verificación numérica la realiza el propio publicador, no un tercero independiente.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-07), por lo que no hay historial de uso en producción ni validación comunitaria.
- No se documentan sesgos sociales ni de alucinación en el sentido de los modelos de lenguaje; los riesgos son los propios de un modelo de visión (fallos de correspondencia, sensibilidad a la textura y a la geometría de la escena).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/loftr-outdoor-fp16
- Modelo base kornia/loftr: https://huggingface.co/kornia/loftr
- Revisión concreta del checkpoint original: https://huggingface.co/kornia/loftr/tree/0fb3b456cf176746709c38fa9cf80695a1c82dac
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión (commit): https://github.com/kleinicke/fastforks (commit 066db78e8, `tools/convert_fp16.py`)
- Licencia upstream de LoFTR: https://github.com/zju3dv/LoFTR/blob/HEAD/LICENSE
- Repositorio original de LoFTR (ZJU3DV): https://github.com/zju3dv/LoFTR
