# litert-community/Depth-Anything-3-Small-LiteRT

## Resumen

Depth Anything 3 Small LiteRT es una conversión optimizada de Depth Anything 3 Small (desarrollado por ByteDance-Seed) al formato LiteRT/TFLite, publicada por la comunidad litert-community. El modelo resuelve la estimación de profundidad monocular: a partir de una única imagen RGB en formato retrato (896×504) genera un mapa de profundidad, ejecutándose íntegramente en la GPU de dispositivos móviles mediante la API `CompiledModel` de LiteRT con el delegado ML Drift, sin operaciones de fallback en CPU.

La relevancia de esta versión radica en que el grafo original de DA3 no es compatible con GPU móvil «out of the box»: el repositorio documenta una serie de reescrituras exactas (fusión de QKV en three linears, LayerScale plegado en las proyecciones, interpolación bicúbica de `pos_embed` horneada como constante, sustitución de `ConvTranspose2d` por zero-stuff + `Conv2d`) para eliminar operadores problemáticos como `TRANSPOSE_CONV` o `BROADCAST_TO`. El resultado es un checkpoint FP16 de 55 MB (repo de 0,1 GB) que conserva una correlación de Pearson de 0,99948 frente al pipeline oficial de PyTorch, con la única diferencia no exacta en el cambio de `align_corners=True` a `False` en la cabeza DPT.

Es relevante para desarrolladores que necesitan un estimador de profundidad monoculares en aplicaciones móviles con presupuesto de memoria reducido, ejecución en GPU discreta del SoC y sin dependencia de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2 ViT-S con RoPE + cabeza de profundidad DPT/DualDPT |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por imagen, entrada fija 896×504) |
| Tipos de cuantización | FP16 en LiteRT/TFLite (nombre de fichero `da3_small_gpu_fp16.tflite`) |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 (heredada de Depth Anything 3) |
| Formato de pesos | LiteRT/TFLite (`CompiledModel`) |
| Entrada | Tensor `[1, 3, 896, 504]` NCHW float32, normalizado ImageNet (mean [0.485, 0.456, 0.406], std [0.229, 0.224, 0.225]) |
| Salida | Tensor `[1, 1, 896, 504]` de profundidad |
| Tamaño en disco | 55 MB (FP16); repo 0,1 GB |
| Dispositivo de referencia | Pixel 8a, LiteRT GPU (`Accelerator.GPU`) |
| Relación con el modelo base | Cuantizado/convertido desde `depth-anything/DA3-SMALL` |

## Arquitectura y entrenamiento

El modelo se deriva de Depth Anything 3 Small, que combina un backbone tipo ViT (DINOv2 ViT-S) con codificación posicional rotatoria (RoPE) y una cabeza de predicción de profundidad DPT/DualDPT. La entrada se procesa a resolución nativa de aspecto (lado mayor 896, múltiplo de 14) y se genera una salida densa de profundidad mono-canal.

La conversión a LiteRT se realizó con `litert-torch` aplicando reescrituras GPU-clean: eliminación del prefijo `model.` del checkpoint, constante para `max_position` en RoPE, separación de la atención QKV fusionada en tres proyecciones lineales y atención 4D (exacta a 1e-6), plegado de LayerScale en `attn.proj` y `mlp.fc2`, horneado de `pos_embed` bicúbico como constante, sustitución de `ConvTranspose2d` por zero-stuff + `Conv2d` con pesos invertidos (equivalente a ~1e-7), cambio de `align_corners=True` a `False` en la interpolación de la cabeza DPT (única reescritura no exacta), desactivación del pos-embed UV de la cabeza y sustitución de la inserción del token de cámara por `torch.cat`. El grafo resultante no contiene `GATHER_ND`, tensores de más de 4D ni `TRANSPOSE_CONV`, `BROADCAST_TO` u operadores prohibidos. No se dispone de detalles sobre el dataset o el procedimiento de entrenamiento (RLHF/DPO) en la información proporcionada.

## Capacidades

- Estimación de profundidad monocular: una imagen RGB → mapa de profundidad denso `[1, 1, 896, 504]`.
- Ejecución íntegra en GPU móvil mediante LiteRT `CompiledModel` y el delegado ML Drift, sin operaciones en CPU.
- Entrada fija optimizada para aspecto retrato ~9:16 (896×504); para otras relaciones de aspecto es necesario reconvertir con el script de conversión.
- Salida numéricamente fiel al pipeline oficial FP32 de PyTorch (correlación de Pearson 0,99948).
- No soporta generación de texto, código, tool calling, agentes, capacidades multilingües ni thinking mode (es un modelo de visión pura).
- Preprocesado obligatorio: resize a 504×896 (W×H), división `x/255` y normalización ImageNet en NCHW.

## Casos de uso

- Realidad aumentada móvil: insertar objetos virtuales en la escena con oclusión coherente usando el mapa de profundidad generado en la GPU del dispositivo a 896×504, sin latencia de red ni coste de servidor.
- Reconstrucción de escena en apps de escaneo doméstico: procesar cada fotograma en el móvil para obtener profundidad por píxel y, a partir de varios puntos de vista, construir mapas de profundidad para planificación de trayectorias o mediciones aproximadas.
- Segmentación por profundidad en retoque fotográfico: aislar el sujeto en primer plano a partir del mapa de profundidad para efecto de desenfoque de fondo (bokeh) o sustitución de fondo, aprovechando la ventana de entrada de retrato 9:16 que coincide con la cámara vertical.
- Navegación asistida para personas ciegas o con baja visión: pipelines de detección de obstáculos en tiempo real en móvil que combinan detección de objetos con el mapa de profundidad para estimar distancias medias a los obstáculos cercanos.
- Control de gestos y UI sin contacto: en aplicaciones de accesibilidad, usar la profundidad para distinguir la mano en primer plano del cuerpo y validar gestos con un chequeo de distancia sin hardware extra.
- Creación de contenido 3D a partir de fotografía vertical: la salida de profundidad de 896×504 sirve para generar mallas o mapas de paralaje en apps de vídeo corto y efectos de cámara, con ejecución local y sin enviar imágenes a servidores.
- Prototipado de robótica y drones de bajo coste: integrar el TFLite en placas con GPU Mali/Adreno para SLAM o evitación de colisiones a escala reducida, verificando previamente la fidelidad con el pipeline PyTorch de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, NYUv2, KITTI, etc.) en la información disponible. El único dato cuantitativo publicado es la fidelidad frente al pipeline oficial PyTorch:

| Métrica | Valor |
|---|---|
| Correlación de Pearson vs. DA3-Small oficial (PyTorch FP32) en 896×504 | 0,99948 |
| Correlación con entrada cuadrada 896×896 con letterbox | 0,977 (descartada por la pérdida de fidelidad) |
| FP16 vs. FP32 | 1,0 (sin degradación apreciable) |
| Dispositivo de validación | Pixel 8a, LiteRT GPU |

## Requisitos de hardware

- Checkpoint FP16 de 55 MB; el repo completo ocupa 0,1 GB.
- VRAM/RAM estimada: no disponible en la documentación; con 55 MB de pesos, la reserva de memoria de activaciones GPU debe validarse empíricamente en el dispositivo objetivo.
- GPUs recomendadas: el autor valida en Pixel 8a con LiteRT GPU (delegado ML Drift). No se publican resultados en otras GPU móviles ni en GPU de escritorio (A100, H100, RTX 4090).
- Cabe en cualquier GPU móvil con soporte de LiteRT/ML Drift; no aplica a GPU consumer de escritorio al ser un binario TFLite para móvil.
- Opciones de despliegue: LiteRT `CompiledModel` (Android, Kotlin), con opciones de aceleración GPU. Para el modelo base DA3-Small en escritorio se usaría el pipeline PyTorch oficial, no este TFLite.
- Latencia y throughput: no disponibles. El autor indica cualitativamente que la versión rectangular nativa es «más rápida» por tener menos tokens que la versión cuadrada 896×896.

## Comparativa con modelos similares

| Modelo | Tarea | Backbone | Resolución | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Depth Anything 3 Small LiteRT (este) | Profundidad monocular | DINOv2 ViT-S + RoPE, cabeza DPT/DualDPT | Fija 896×504 (retrato) | Apache-2.0 | LiteRT/TFLite GPU, 55 MB FP16 | Conversión optimizada para GPU móvil |
| Depth Anything 3 Small (depth-anything/DA3-SMALL) | Profundidad monocular | DINOv2 ViT-S + RoPE, cabeza DPT/DualDPT | Lado mayor 896, múltiplo de 14 (aspecto nativo) | Apache-2.0 | PyTorch (safetensors) | Modelo base de referencia, ejecución general en servidor/escritorio |
| Depth Anything V2 Small | Profundidad monocular | ViT-S (variante V2) | Variable | Apache-2.0 | PyTorch, ONNX, CoreML | Generación anterior; sin la conversión LiteRT GPU documentada de este repo |
| MiDaS Small | Profundidad monocular | MiT-B0 (Swin-like) | 384×384 | MIT | PyTorch, ONNX | Modelo más ligeros gestionados en escritorio; menor resolución de salida |

Para el modelo base y para alternativas de terceros, los datos de parámetros exactos y de calidad de profundidad publicados no están disponibles en la información proporcionada; esta tabla se limita a lo documentado en la model card y en el repo del autor.

## Limitaciones y advertencias

- Entrada de escala fija 896×504 (retrato ~9:16): usar otra relación de aspecto requiere reconvertir con el script de conversión; el letterboxing cuadrado degrada la correlación a 0,977.
- El preprocesado debe replicarse exactamente (resize 504×896, `x/255`, normalización ImageNet, NCHW) o las salidas no serán comparables.
- Diferencia de ~0,05 % frente al modelo oficial debida a la reescritura `align_corners=True` → `False`, impuesta por la GPU móvil; no es un error de conversión, pero es una restricción de hardware irreducible.
- Solo se ha validado en Pixel 8a con LiteRT GPU; el comportamiento en otros SoC (Mali, Adreno) o versiones de LiteRT no está documentado.
- Solo ejecución en GPU: no hay fallback en CPU, por lo que un dispositivo sin GPU compatible con LiteRT no puede ejecutar el modelo.
- El modelo es únicamente de profundidad monocular: no genera texto, no soporta idiomas ni tool calling; no debe usarse para tareas fuera de visión.
- Sesgos conocidos del modelo base o del dataset de entrenamiento: no disponibles en la documentación. Como estimador de profundidad, puede fallar en superficies reflectantes, texturas repetitivas o regiones con iluminación inconsistente, igual que DA3-Small; no hay evaluación de errores métricos (RMSE, AbsRel) publicada para esta versión.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; heredada de Depth Anything 3.
- Advertencia para producción: al ser un binario TFLite específico de plataforma, cualquier cambio de versión de LiteRT o del delegado GPU puede alterar el comportamiento; conviene fijar versión de runtime y ejecutar pruebas de regresión contra la salida PyTorch oficial.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Depth-Anything-3-Small-LiteRT
- Modelo base DA3-Small: https://huggingface.co/depth-anything/DA3-SMALL
- Repositorio oficial Depth Anything 3 (ByteDance-Seed): https://github.com/ByteDance-Seed/depth-anything-3
- Directorio de modelos LiteRT de la comunidad: https://huggingface.co/litert-community (no verificado individualmente)
- Documentación de LiteRT: no disponible en la información proporcionada
