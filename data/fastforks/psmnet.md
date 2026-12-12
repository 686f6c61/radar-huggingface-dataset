# fastforks/psmnet

## Resumen

PSMNet (Pyramid Stereo Matching Network) es una red neuronal convolucional para emparejamiento estéreo (stereo matching) publicada originalmente por Jia-Ren Chang y Yong-Sheng Chen en 2018 (CVPR). Dada una pareja de imágenes izquierda/derecha rectificadas, el modelo produce un mapa de disparidad (disparity map) en píxeles desde la vista izquierda, del cual puede derivarse profundidad mediante calibración. Este repositorio, `fastforks/psmnet`, no contiene pesos: es una model card que documenta la integración del modelo original en la librería `fastforks`, que descarga los pesos de los autores y los verifica por SHA-256.

La relevancia actual del repositorio no está en el modelo en sí (es un trabajo de 2018), sino en la infraestructura de despliegue que lo envuelve: backends `portable` y `kernels`, comparativas de latencia y memoria frente al código original, y validación de paridad numérica. La arquitectura emplea una pirámide espacial (spatial pyramid) para extraer características multi-escala, un volumen de coste 3D por concatenación y tres hourglasses 3D apilados con regresión soft-argmin, con disparidad máxima de 192 píxeles.

El modelo está pensado para investigación y para pipelines de visión por computador que requieran estimación de profundidad densa a partir de estéreo. Su tamaño y consumo de memoria lo hacen viable en GPU de consumo, aunque con limitaciones claras en resoluciones muy altas. La licencia de los pesos se asume MIT a partir del código, sin declaración explícita por parte de los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con pirámide espacial, volumen de coste 3D por concatenación y tres hourglasses 3D apilados con soft-argmin |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 241, relleno a múltiplo de 16) |
| Tipos de cuantizacion | fp32 y fp16 (soportados en los backends); no se documentan cuantizaciones de menor precisión |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Código MIT; pesos sin licencia separada declarada, asumida MIT a partir del código; licencia registrada como "other" / "see-model-card" |
| Formato de pesos | Pesos originales de los autores (`pretrained_sceneflow_new.tar`), no alojados en el repositorio; verificación por SHA-256 (`eb3029f7ed5e`) |

## Arquitectura y entrenamiento

PSMNet sigue el paradigma clásico de stereo matching en cuatro etapas. Primero, un extractor de características con módulos de pirámide espacial y pooling multi-escala produce representaciones robustas a variaciones de escala y a regiones sin textura. Segundo, las características de ambas vistas se concatenan para construir un volumen de coste 3D. Tercero, tres hourglasses 3D apilados procesan el volumen con conexiones residuales entre etapas, refinando progresivamente el coste. Finalmente, una regresión soft-argmin convierte el volumen en un mapa de disparidad diferenciable, con un máximo de disparidad de 192 píxeles.

El checkpoint disponible (`psmnet-sceneflow@1`) se entrenó sobre el dataset Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. No se documenta en la información disponible el número de tokens ni composición detallada del dataset, ni si hubo etapas de ajuste fino posteriores. La innovación técnica destacable es el uso de soft-argmin para obtener disparidad subpíxel de forma diferenciable, junto con la pirámide espacial para manejar regiones de baja textura.

## Capacidades

- Estimación de disparidad estéreo densa a partir de una pareja de imágenes izquierda/derecha rectificadas.
- Salida de un mapa de disparidad en píxeles a la resolución de entrada (tensor float32 `[H, W]`).
- Derivación de profundidad mediante calibración de la cámara (no incluida en el modelo).
- Procesamiento en fp32 y fp16, con backends `portable` y `kernels` seleccionables.
- Soporte de entradas de cualquier tamaño H x W >= 241, con relleno automático a múltiplo de 16.
- Verificación de paridad numérica con el código original (CPU fp32: max |diff| <= 0.002; GPU fp16: mean |diff| <= 0.05 px y p99 <= 0.5 px).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción 3D y fotogrametría: el mapa de disparidad permite generar nubes de puntos densas a partir de pares estéreo, útil en pipelines de escaneo de objetos o entornos.
- Robótica móvil y navegación: estimación de profundidad en tiempo real para evitación de obstáculos, con latencias de 49,6 ms a 480x640 en el backend `kernels`.
- Vehículos autónomos y ADAS: percepción de profundidad a partir de cámaras estéreo, aprovechando la ventana de disparidad de hasta 192 píxeles para escenas de tráfico.
- Realidad aumentada y mixta: oclusión y colocación de objetos virtuales mediante profundidad densa por frame, con resoluciones moderadas que caben en GPU de consumo.
- Inspección industrial y metrología: medición de distancias y volúmenes a partir de pares estéreo calibrados, con precisión subpíxel verificada frente al código original.
- Investigación en visión por computador: línea base reproducible para comparar nuevos métodos de stereo matching, con paridad numérica documentada y benchmarks de latencia y memoria.
- Procesamiento de vídeo estéreo: el bajo consumo de memoria a 720x1280 (1108 MiB asignados en backend `kernels`) permite procesar secuencias en GPU de 16 GB.

## Benchmarks y rendimiento

Precisión en datasets públicos (variante `psmnet-sceneflow`, medido en RTX 5060 Ti, torch 2.14.1+cu130):

| Dataset | Métrica | Original fp32 | Original fp16 | Portable | Kernels |
|---|---|---|---|---|---|
| ETH3D two-view train | bad > 1 px % / EPE | 15,14 / 2,152 | 15,13 / 2,152 | 15,11 / 2,154 | 15,13 / 2,148 |
| Middlebury 2014 trainingH | bad > 2 px % / EPE | 36,06 / 11,482 | 36,06 / 11,484 | 36,06 / 11,484 | 36,07 / 11,482 |

Latencia y memoria (estéreo sintético, 994x1482):

| Modo | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|
| Original fp32 | 760 | 6015 / 6090 |
| Portable | 340 | 1881 / 2402 |
| Kernels | 231 | 1469 / 1782 |

Rendimiento a tamaños fijos (tiempo ms / memoria asignada / reservada en MiB):

| Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|
| Portable | 69,0 / 426 / 606 | 206,2 / 1256 / 1780 | 479,2 / 2834 / 3966 | OOM |
| Kernels | 49,6 / 415 / 518 | 140,3 / 1108 / 1414 | 329,2 / 2459 / 3104 | OOM |

El backend `kernels` ofrece una aceleración de 1,5x frente a `portable` en 994x1482. `torch.compile` y TensorRT no mejoran el rendimiento (440 ms y 669 ms respectivamente frente a 340 ms de `portable`). El modelo agota la memoria (OOM) a 12 MP en una GPU de 16 GB.

## Requisitos de hardware

- VRAM estimada: 415-426 MiB a 480x640; 1108-1256 MiB a 720x1280; 2459-2834 MiB a 1080x1920 (backend `kernels` / `portable`).
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), cualquier GPU con al menos 4 GB para resoluciones moderadas; A100/H100 para resoluciones altas o lotes.
- Cabe en GPU de consumo: sí, hasta 1080x1920 con holgura en 8-16 GB; no cabe a 12 MP en 16 GB.
- Opciones de despliegue: librería `fastforks` (`pip install fastforks`), backends `portable` y `kernels`; exportación a ONNX y TensorRT documentada.
- Latencia: 49,6 ms a 480x640, 140,3 ms a 720x1280, 329,2 ms a 1080x1920 (backend `kernels`, RTX 5060 Ti).
- Arranque: carga de 0,30-0,59 s; primera llamada de 0,16-0,32 s según backend.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. La comparativa interna entre el código original y los backends de `fastforks` se ha detallado en la sección de benchmarks. Para alternativas de la misma categoría (por ejemplo, GC-Net, CRL, AANet) no hay datos en la información disponible.

## Limitaciones y advertencias

- Requiere imágenes estéreo rectificadas y calibradas; no funciona con pares no rectificados sin preprocesado.
- Disparidad máxima limitada a 192 píxeles, lo que restringe la profundidad mínima detectable en escenas cercanas.
- Agota la memoria (OOM) a 12 MP en una GPU de 16 GB; no apto para imágenes de muy alta resolución sin teselado.
- El repositorio no aloja pesos: depende de enlaces externos de los autores y de verificación SHA-256, lo que introduce un punto de fallo en la cadena de suministro.
- Licencia de pesos no declarada explícitamente por los autores; se asume MIT a partir del código, lo que debe verificarse antes de uso comercial.
- Modelo de 2018: no incorpora avances posteriores en stereo matching (por ejemplo, métodos basados en transformers o cost volumes aprendidos de forma más eficiente).
- Riesgo de alucinación no aplica (no es un modelo generativo de lenguaje), pero sí puede producir disparidades erróneas en regiones sin textura, oclusiones o superficies reflectantes.
- No soporta procesamiento de lenguaje, tool calling ni agentes; su uso está acotado a visión por computador.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/psmnet
- Repositorio `fastforks`: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de PSMNet: https://github.com/JiaRenChang/PSMNet
- Commit fijado del código original: https://github.com/JiaRenChang/PSMNet/tree/87ac9093afbf6545c093bd9d26c5ffd66e49a7b8
- Evidencia de licencia: https://github.com/JiaRenChang/PSMNet/blob/87ac9093afbf6545c093bd9d26c5ffd66e49a7b8/README.md#L96-L98
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos (enlace de los autores): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1NDKrWHkwgMKtDwynXVU12emK3G5d5kkp
