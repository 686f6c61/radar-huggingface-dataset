# mlboydaisuke/Depth-Anything-3-LiteRT

## Resumen

Depth-Anything-3-LiteRT es una conversion a formato LiteRT/TFLite del modelo Depth Anything 3 en su variante Small, desarrollada originalmente por ByteDance-Seed. El modelo realiza estimacion de profundidad monoculo (una imagen RGB de entrada produce un mapa de profundidad) y esta optimizado para ejecutarse integramente en la GPU de dispositivos moviles mediante la API CompiledModel de LiteRT con el delegado ML Drift.

La relevancia de esta conversion radica en que elimina por completo las operaciones incompatibles con GPU (no hay fallback a CPU/XNNPACK): el grafo completo se compila en un unico particion con 1460 de 1460 nodos en el delegado. El checkpoint resultante ocupa 55 MB en FP16, acepta una entrada fija de [1, 3, 896, 504] en formato NCHW normalizada con estadisticas de ImageNet y mantiene una correlacion de 0.99948 frente a la pipeline oficial de PyTorch.

La arquitectura subyacente es un backbone DINOv2 ViT-S con RoPE y una cabeza de profundidad DPT/DualDPT, heredada de DA3-SMALL. La licencia es Apache-2.0, tanto en el modelo original como en esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-S con RoPE + cabeza de profundidad DPT/DualDPT (depth estimation monoculo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de imagen) |
| Tipos de cuantizacion | FP16 (unico formato publicado en este repo) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (da3_small_gpu_fp16.tflite, 55 MB) |
| Entrada | [1, 3, 896, 504] NCHW float32, normalizacion ImageNet (mean=[0.485,0.456,0.406], std=[0.229,0.224,0.225]) |
| Salida | [1, 1, 896, 504] mapa de profundidad |
| Relacion de aspecto | Retrato ~9:16 nativa (896 alto x 504 ancho) |
| Delegado GPU | LiteRT CompiledModel con Accelerator.GPU (ML Drift), 1460/1460 nodos en delegado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Depth Anything 3 (variante Small), que combina un backbone de vision tipo transformer DINOv2 ViT-S con embeddings posicionales rotatorios (RoPE) y una cabeza de estimacion de profundidad basada en DPT/DualDPT. La inferencia procesa la imagen a resolucion nativa manteniendo su relacion de aspecto, con el lado mayor escalado a 896 y multiplos de 14, en lugar de forzar un recorte cuadrado.

La conversion a LiteRT requirio una serie de reescrituras especificas para hacer el grafo compatible con la GPU movil: separacion de la atencion QKV fusionada en tres Linears con atencion 4D, plegado de LayerScale en attn.proj/mlp.fc2, fijado de pos_embed bicubico como constante, sustitucion de ConvTranspose2d por zero-stuff + Conv2d, eliminacion de resize con align_corners=True (unica reescritura no exacta, origen del ~0.05% de discrepancia residual), desactivacion del re-embedding posicional UV de la cabeza y sustitucion de asignaciones indexadas por torch.cat. No se realizo ningun reentrenamiento: se trata de un cambio de formato fiel a los pesos originales.

El modelo fuente fue entrenado por ByteDance-Seed sobre una coleccion masiva de datos de profundidad monoculo que combina datasets sinteticos y imagenes reales con profundidad pseudo-etiquetada, la misma linea de datos que emplea la familia Depth Anything.

## Capacidades

- Estimacion de profundidad monoculo a partir de una unica imagen RGB.
- Inferencia completamente en GPU movil sin operaciones de fallback a CPU.
- Entrada de resolucion fija 896x504 en orientacion retrato (9:16).
- Salida de mapa de profundidad de la misma resolucion que la entrada.
- Preprocesamiento estandarizado con normalizacion ImageNet en formato NCHW.
- Compatible con la API CompiledModel de LiteRT para Android (Kotlin/Java) y runtime C++.
- Precision numerica verificada: correlacion 0.99948 frente a PyTorch oficial; cos 0.99993 / Pearson 0.99975 entre GPU y CPU en dispositivo.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni multilingues por ser un modelo puramente visual.

## Casos de uso

- Realidad aumentada en movil: el modelo permite insertar objetos virtuales en una escena real estimando la profundidad de cada pixel a partir de la camara, ejecutandose en GPU con 55 MB de huella, lo cual encaja en presupuestos de memoria de dispositivos Android de gama media-alta.
- Efectos de desenfoque de fondo (bokeh) en tiempo real: el mapa de profundidad permite separar primer plano y fondo; la relacion de aspecto retrato 9:16 coincide con el encuadre tipico de camara frontal.
- Reconstruccion 3D ligera en dispositivos: la salida de profundidad combinada con la imagen RGB permite generar nubes de puntos o mallas para escaneo rapido de objetos en el movil sin depender de la nube.
- Segmentacion guiada por profundidad: usar el mapa como entrada auxiliar para separar regiones en aplicaciones de edicion fotografica o deteccion de obstaculos.
- Navegacion asistencial para personas con discapacidad visual: estimacion de obstaculos cercanos en tiempo real desde la camara del telefono, con la ventaja de ejecucion 100% on-device y sin latencia de red.
- Control de gestos o interaccion espacial: estimar la distancia de la mano a la camara para interfaces sin contacto en aplicaciones de accesibilidad o kioscos.
- Vision por robotica de bajo coste: integrar el modelo en sistemas embebidos (Raspberry Pi, placas Android) para percepcion de profundidad economica sin GPU dedicada.
- Investigacion de despliegue movil: usar este checkpoint como referencia reproducible de conversion LiteRT/LiteRT-torch con numeros de fidelidad documentados para estudiar tecnicas de reescritura de grafos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados en la model card son metricas de fidelidad de la conversion:

| Metrica | Valor |
|---|---|
| Correlacion vs PyTorch oficial (FP32) | 0.99948 |
| Correlacion GPUs vs CPU/XNNPACK en Pixel 8a | cos 0.99993 / Pearson 0.99975 |
| Nodos en delegado GPU | 1460/1460 (particion unica) |
| Discrepancia residual | ~0.05% (atribuida a align_corners True→False) |
| Tamano del modelo | 55 MB (FP16) |

## Requisitos de hardware

- Tamano del modelo en disco: 55 MB (FP16).
- VRAM/RAM estimada para inferencia: no disponible explicitamente, pero inferior a 200 MB considerando entrada [1,3,896,504] en FP32 (aproximadamente 5.4 MB) y buffer de activaciones de un ViT-S.
- Dispositivo validado: Pixel 8a con delegado ML Drift (LITERT_CL) en GPU.
- GPU recomendadas: GPU moviles compatibles con LiteRT ML Drift (Qualcomm Adreno, ARM Mali via openCL, Apple con extensiones equivalentes no validadas aqui); no disponible lista exhaustiva.
- No hay soporte documentado para GPU de escritorio (A100, H100, RTX 4090) en este formato TFLite; para inferencia en servidor conviene usar el checkpoint original de DA3-SMALL en PyTorch.
- Opciones de despliegue: LiteRT CompiledModel (Android Kotlin/Java), runtime C++ de LiteRT. No hay soporte directo con vLLM, llama.cpp, Ollama ni TGI (incompatibles con vision TFLite).
- Latencia y throughput: no disponibles. La model card menciona que la resolucion nativa rectangular es mas rapida que 896x896 por procesar menos tokens.

## Comparativa con modelos similares

| Modelo | Backbone | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything 3 Small (original) | DINOv2 ViT-S + DPT | Aspecto nativo, lado mayor 896 | Referencia (PyTorch FP32) | Apache-2.0 | Hugging Face, ByteDance-Seed |
| Depth Anything 3 LiteRT (este) | DINOv2 ViT-S + DPT | [1,3,896,504] fijo | corr 0.99948 vs original | Apache-2.0 | Hugging Face (LiteRT/TFLite) |
| Depth Anything V2 Small | DINOv2 ViT-S | Resolucion libre | Benchmark publico (no comparado aqui) | Apache-2.0 (variantes Small) | Hugging Face |
| MiDaS / DPT-Hybrid | ViT-Hybrid | Resolucion variable | Benchmark publico (no comparado aqui) | MIT | Hugging Face |

Otros modelos comparables del tipo metric depth: Depth Pro (Apple), Metric3D v2, ZoeDepth; sus datos de rendimiento frente a DA3-SMALL no estan en la informacion proporcionada.

## Limitaciones y advertencias

- La entrada debe ser exactamente de forma [1, 3, 896, 504] en NCHW y con normalizacion ImageNet; otros aspectos o resoluciones requieren reconvertir el modelo.
- La reescritura align_corners=True→False introduce ~0.05% de discrepancia respecto al modelo oficial; es una limitacion impuesta por la GPU movil, no corregible en este checkpoint.
- La verificacion GPU→CPU se ha realizado unicamente en Pixel 8a; el comportamiento en otros SoC con delegado ML Drift no esta documentado.
- El checkpoint esta disenado para orientacion retrato; usarlo en apaisado degrada la correlacion a ~0.977 si se letterboxea a cuadrado.
- Los datos de entrenamiento originales pueden contener PII (personas, matricula, rotulos) porque incluyen escenas reales; aplicar filtrado propio si se usa en produccion o se redistribuye el modelo.
- No hay datos de sesgos, robustez a condiciones adversas (baja luz, dominios no vistos) ni evaluaciones independientes en esta model card.
- No se ha publicado soporte para cuantizacion INT8 ni para ejecucion en NPU/DSP; solo se distribuye FP16.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece ninguna garantia ni soporte del autor de la conversion.
- El numero de descargas es 21 y likes 0: es un modelo reciente (creado 2026-06-25) sin comunidad consolidada, por lo que cualquier uso en produccion deberia ir precedido de evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Depth-Anything-3-LiteRT
- Modelo base (DA3-SMALL): https://huggingface.co/depth-anything/DA3-SMALL
- Repositorio Depth Anything 3: https://github.com/ByteDance-Seed/depth-anything-3
- Paper: https://arxiv.org/abs/2511.10647
- Solicitudes de modelos on-device: https://github.com/john-rocky/on-device-requests
