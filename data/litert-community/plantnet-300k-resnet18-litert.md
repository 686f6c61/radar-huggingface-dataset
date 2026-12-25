# litert-community/PlantNet-300K-ResNet18-LiteRT

## Resumen

PlantNet-300K ResNet18 LiteRT es un modelo de clasificación de imágenes para identificación fina de especies vegetales, con 1081 clases (nombres latinos) y 47 MB de peso. Lo publica la organización litert-community a partir de los pesos Apache-2.0 de `cpoisson/plantnet300k-resnet18`, derivados del conjunto de datos PlantNet-300K presentado en NeurIPS 2021.

El modelo se distribuye como artefacto LiteRT/TFLite orientado a ejecución en dispositivo (Android, navegador y placas embebidas), con conversión completa al delegado GPU: 37 de 37 nodos en un único particionado. Esto lo hace relevante para aplicaciones de campo en las que se requiere inferencia local sin conexión, baja latencia y sin dependencia de servicios en la nube.

La entrada es una imagen RGB de 224x224 píxeles normalizada con parámetros de ImageNet y la salida es un vector de 1081 logits con las puntuaciones por especie. El repositorio ocupa 0.0 GB según Hugging Face y registra 312 descargas en la fecha de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN pura, torchvision) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 224x224) |
| Tipos de cuantización | fp16 (el archivo publicado es fp16, según la model card); int8 no requerido para NPU |
| Idiomas soportados | no disponible (etiquetas de salida en latín) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (`plantnet.tflite`) |
| Tamaño del artefacto | 47 MB |
| Entrada | `[1, 3, 224, 224]` NCHW, RGB, normalización ImageNet (media `[0.485, 0.456, 0.406]`, desviación `[0.229, 0.224, 0.225]`, center-crop y resize a 224) |
| Salida | `[1, 1081]` logits de especie; softmax y top-k para la predicción |
| Número de clases | 1081 especies vegetales |
| Librería | LiteRT (ai-edge-litert / LiteRT.js) |

## Arquitectura y entrenamiento

El modelo es un ResNet18 estándar de torchvision, una CNN pura con bloques residuales. No se dispone de información sobre el número de parámetros ni sobre el proceso de entrenamiento del modelo base en la documentación proporcionada; el modelo deriva del trabajo PlantNet-300K (NeurIPS 2021), de cuyo conjunto de datos proceden las 1081 clases.

La conversión a LiteRT se hizo con `litert-torch` (`build_plantnet.py`) y requirió un único parche para compatibilidad GPU: el `MaxPool2d(padding=1)` del stem de ResNet se traduce a un `PADV2` con relleno `-inf`, que falla en el delegado Mali, y se sustituyó por un pad explícito de ceros seguido de maxpool sin padding. El reemplazo es exacto porque la entrada del maxpool es posterior a la ReLU y, por tanto, siempre mayor o igual que cero. La salida coincide con PyTorch con una correlación de 0.99999999999 en CPU y de 0.99999 en GPU (coincidencia en top-1). No se menciona en el material RHLF, DPO ni otras fases de ajuste adicionales.

## Capacidades

- Clasificación de imágenes de alta granularidad: identificación de 1081 especies vegetales con etiquetas latinas.
- Ejecución completamente en dispositivo, en el delegado GPU de LiteRT `CompiledModel`, sin retorno a CPU.
- Compatibilidad con GPU móviles (Mali, Adreno) y, según la model card, con el NPU Hexagon de Qualcomm directamente como archivo publicado, sin conversión adicional.
- Ejecución en navegador mediante LiteRT.js con WebGPU.
- Ejecución en placas embebidas (Raspberry Pi 5) con CPU/XNNPACK.
- Soporte de despliegue en Android mediante Kotlin (`CompiledModel.Options(Accelerator.GPU)`) y en Python mediante `ai_edge_litert`.
- Etiquetado configurable: el índice de clase `i` corresponde a la i-ésima especie cuando los identificadores de PlantNet-300K se ordenan en orden de `ImageFolder` de torchvision, con nombres en `plantnet300K_species_id_2_name.json`.
- No tiene capacidades de generación de texto, tool calling, agentes ni visión general más allá de la clasificación.

## Casos de uso

- Aplicación móvil de identificación de plantas en campo: el usuario fotografía una hoja o flor y la app ejecuta el modelo en la GPU del teléfono (0.90 ms en NPU Hexagon del Samsung Galaxy S26; 3.49 ms en GPU Adreno). La latencia permite un flujo interactivo con captura continua.
- Identificación offline en zonas sin cobertura: al empaquetar el `.tflite` de 47 MB dentro de la app Android, la clasificación funciona completamente sin red, adecuado para trabajo de campo botánico o actividades agrícolas en áreas remotas.
- Aplicaciones web de catálogo vegetal con LiteRT.js y WebGPU: la inferencia medida es de 2.67 ms p50 en Chromium 151 sobre M4 Max, lo que permite clasificar lotes de miniaturas en el navegador sin servidor.
- Agricultura de precisión en placa embebida: sobre Raspberry Pi 5 con LiteRT 2.2.0 y CPU/XNNPACK a 4 hilos la latencia es de 34.1 ms p50, suficiente para clasificar imágenes de una cámara conectada a intervalos de pocos fotogramas por segundo.
- Automatización de herbarios y colecciones: con top-k sobre los 1081 logits, se pueden proponer las mejores candidatas para revisión humana en tareas de etiquetado asistido de especímenes fotografiados.
- Verificación en producción de inventario vegetal: como clasificador auxiliar en cámaras de control de activos biológicos, con ejecución en Snapdragon NPU (0.90 ms por inferencia, carga en 110 ms en caché) para procesar flujos de vídeo a alta velocidad.
- Educación y divulgación en apps de senderismo: identificación rápida de flora con etiquetas en latín, integrada en apps de campo que ya usan un formato de modelo de menos de 50 MB.

## Benchmarks y rendimiento

No hay datos de precisión (accuracy, top-1 o top-5) sobre PlantNet-300K en la información proporcionada. El material sí incluye mediciones de latencia y compatibilidad de ejecución:

| Plataforma | Runtime / backend | Latencia | Notas |
|---|---|---|---|
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | LiteRT `CompiledModel` 2.2.0, NPU Hexagon, primer lanzamiento | 0.90 ms mediana / 0.88 ms mínimo | Carga 586 ms |
| Samsung Galaxy S26 | LiteRT `CompiledModel` 2.2.0, NPU Hexagon, caché | 0.90 ms mediana / 0.89 ms mínimo | Carga 110 ms |
| Samsung Galaxy S26 | LiteRT `CompiledModel` 2.2.0, GPU Adreno | 3.49 ms mediana / 3.17 ms mínimo | Carga 464 ms |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | 34.1 ms p50 | Medición 2026-08-31 |
| Navegador, Chromium 151 over M4 Max | LiteRT.js 2.5.3, WebGPU | 2.67 ms p50 | Salida coincide con CPU; medición 2026-08-11 |
| Pixel 8a (Tensor G3, Android 16) | TFLite `benchmark_model`, `LITERT_CL` GPU | no disponible (solo cobertura) | 37/37 nodos en GPU |
| Pixel 8a | TFLite `benchmark_model`, `TfLiteGpuDelegateV2` (OpenCL) | no disponible (solo cobertura) | 37/37 nodos en GPU; más lento que `LITERT_CL` |

La model card aclara que las filas de `LITERT_CL` y `TfLiteGpuDelegateV2` corresponden a runtimes distintos, no a una contradicción, y que el delegado clásico OpenCL es más lento en este caso.

## Requisitos de hardware

- Tamaño del artefacto: 47 MB en fp16; cabe en memoria de cualquier teléfono moderno y en RAM de placas embebidas.
- GPU recomendadas: GPU integradas en móviles con soporte de LiteRT (Mali, Adreno), GPUs de escritorio con WebGPU para LiteRT.js, y CPU con XNNPACK como alternativa.
- Cabe en hardware de consumo: sí, en Raspberry Pi 5 con CPU a 4 hilos (34.1 ms por inferencia) y en cualquier móvil Android de gama media o alta.
- NPU: requiere los archivos de runtime de terceros no incluidos en el repositorio: `libLiteRtDispatch_Qualcomm.so` y `libLiteRtCompilerPlugin_Qualcomm.so` del zip `litert_npu_runtime_libraries_jit.zip` de las releases de `google-ai-edge/LiteRT`, y las librerías de Qualcomm QAIRT (`libQnnHtp.so`, `libQnnSystem.so`, `libQnnHtpV81Stub.so`, `libQnnHtpV81Skel.so`, `libQnnHtpPrepare.so`, `libQnnIr.so`, `libQnnSaver.so`). Se elige el runtime según la versión del Hexagon: SM8550 a v73, SM8650 a v75, SM8750 a v79, SM8850 a v81.
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin en Android, Python con `ai_edge_litert`), TFLite `benchmark_model`, LiteRT.js con WebGPU en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 0.90 ms en NPU Hexagon (Galaxy S26), 3.49 ms en GPU Adreno, 34.1 ms p50 en Raspberry Pi 5 CPU y 2.67 ms p50 en navegador WebGPU; no se reporta throughput agregado en el material.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables de la misma tarea con datos de rendimiento que permitan construir una tabla fiable. Como referencia interna del propio repositorio, el modelo base `cpoisson/plantnet300k-resnet18` en formato PyTorch y este artefacto LiteRT comparten pesos y arquitectura, con la diferencia de que el artefacto LiteRT está optimizado para despliegue en dispositivo con compatibilidad GPU/NPU. No hay datos de latencia del modelo base para comparar.

## Limitaciones y advertencias

- El modelo clasifica únicamente entre las 1081 especies de PlantNet-300K; una planta fuera de ese conjunto recibirá igualmente una de esas 1081 etiquetas si no se aplica un umbral de confianza o un mecanismo de rechazo.
- No se han publicado métricas de precisión en la información disponible: no se puede garantizar el top-1 ni el top-5 en producción.
- La foto debe estar normalizada y recortada al formato esperado (center-crop y resize a 224, normalización ImageNet); no se documenta robustez ante ángulos, iluminación o fondos distintos de los del conjunto de pruebas.
- El mapeo índice a especie depende del orden de `ImageFolder` de torchvision sobre los identificadores ordenados; un orden distinto en el pipeline de producción etiquetaria incorrectamente las salidas. Se debe usar `plantnet300K_species_id_2_name.json`.
- Los archivos de runtime del NPU Hexagon no se distribuyen en el repositorio y hay que descargarlos de terceros (Google y Qualcomm); la versión del runtime debe coincidir con el chipset (v73, v75, v79, v81).
- En Android, la ruta `CompiledModel` y el delegado OpenCL clásico difieren en rendimiento; conviene medir en el dispositivo objetivo antes de fijar el runtime.
- Licencia Apache-2.0 tanto del artefacto como de los pesos base, según la model card, lo que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El uso en producción de resultados con impacto real (por ejemplo, identificación de plantas tóxicas o medicinales) requiere validación humana adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/PlantNet-300K-ResNet18-LiteRT
- Pesos base: https://huggingface.co/cpoisson/plantnet300k-resnet18
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/plantnet-300k-resnet18/CARD.md
- PlantNet-300K (NeurIPS 2021): https://github.com/plantnet/PlantNet-300K
- Releases de LiteRT con las librerías de runtime NPU: https://github.com/google-ai-edge/LiteRT/releases
- Documentación de medición de LiteRT/TFLite: https://ai.google.dev/edge/litert/models/measurement
