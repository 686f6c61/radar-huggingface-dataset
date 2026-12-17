# fastforks/lingbot-depth-dc-fp16

## Resumen

`fastforks/lingbot-depth-dc-fp16` es una conversión a precisión mixta (FP16 con vectores en FP32) del modelo `robbyant/lingbot-depth-postrain-dc-vitl14` de Robbyant, publicada por el usuario fastforks bajo licencia Apache-2.0. No es un modelo nuevo: es un checkpoint derivado sin reentrenamiento, creado el 17 de diciembre de 2026, que reduce el tamaño del archivo de 1284,84 MB a 899,72 MB (unos 385 MB menos, aproximadamente un 30 % de ahorro) para abaratar la descarga y el almacenamiento.

El modelo subyacente es un sistema de *depth completion*: recibe una imagen RGB y una profundidad métrica como *prompt* (entrada dispersa) y devuelve un mapa de profundidad denso. La arquitectura se apoya en un codificador ViT-Large/14 (`vitl14` en el nombre del checkpoint base), con cabezales de salida de profundidad y de máscara, e incluye mecanismos como *LayerScale folding*, pesos de plano de vista (*view-plane weights*) y proyecciones en los bloques del backbone.

Su relevancia es acotada pero práctica: para desarrolladores que despliegan modelos de percepción 3D en GPUs de consumo, esta variante FP16 permite inferencia en CUDA FP16 con un archivo un 30 % más pequeño y salidas verificadas idénticas a las del checkpoint original en los modos `portable` y `kernels`. Es, por tanto, una pieza de infraestructura de despliegue más que un avance de modelado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT-Large/14) con cabezales de profundidad y máscara; codificador `encoder.backbone` con al menos 24 bloques |
| Parámetros totales | no disponible (el tamaño del checkpoint FP16 es de 899,72 MB; el original, 1284,84 MB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | FP16 mixto con vectores y parámetros sensibles a precisión en FP32 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`lingbot-depth-dc-fp16.safetensors`); el original es `model.pt` |

## Arquitectura y entrenamiento

El checkpoint base es `robbyant/lingbot-depth-postrain-dc-vitl14`, un modelo de *depth completion* construido sobre un backbone ViT-Large con parches de 14×14. La conversión de fastforks no reentrena ni modifica la arquitectura: aplica un particionado de precisión sobre los tensores del checkpoint original. Los vectores permanecen en FP32 y se mantienen en FP32 los parámetros sensibles a la precisión, entre ellos las proyecciones usadas para el *LayerScale folding*, los pesos de plano de vista y los cabezales de salida finales (`depth_head.output_blocks.*`, `mask_head.output_blocks.*`).

El script de conversión documentado en la model card excluye explícitamente de la conversión a FP16 las proyecciones de atención y las capas `mlp.fc2` de los bloques 0 a 23 del backbone, además de `encoder.image_*`, `encoder.backbone.mask_token`, `neck.input_blocks.*` y los cabezales de salida. El resultado son 425 tensores en modo `portable` y 629 tensores en modo `kernels`, con una llamada *golden* verificada en cada modo. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si hubo etapas de ajuste fino o RLHF (no aplicable en un modelo de visión).

## Capacidades

- *Depth completion*: genera un mapa de profundidad denso a partir de una imagen RGB y una profundidad métrica dispersa o como *prompt*.
- Predicción de máscara: incluye un cabezal de máscara (`mask_head`) además del cabezal de profundidad (`depth_head`).
- Inferencia en CUDA FP16: el checkpoint está pensado para ejecutarse en FP16 en GPU, con vectores en FP32 para preservar precisión.
- Compatibilidad de despliegue con FastForks: un listado de versión de FastForks que incluya este archivo lo selecciona automáticamente en una nueva descarga para inferencia CUDA FP16.
- Reproducibilidad: la conversión es reproducible mediante las herramientas de FastForks (`flatten_checkpoint.py`, `convert_fp16.py`) y verificación SHA-256.
- No dispone de generación de texto, razonamiento, código, matemáticas, *tool calling*, capacidades de agente ni multilingüismo: es un modelo puramente visual-geométrico.

## Casos de uso

- Reconstrucción 3D en robótica móvil: el modelo completa la profundidad dispersa de un LiDAR o de un sensor ToF a partir de la imagen RGB, permitiendo generar nubes de puntos densas en tiempo real en un robot con GPU integrada o de consumo.
- Realidad aumentada en dispositivos: a partir de una profundidad métrica escasa (por ejemplo, de un sensor de profundidad de baja resolución) y la imagen de la cámara, el modelo produce un mapa denso útil para oclusión y anclaje de objetos virtuales.
- Automoción y ADAS: fusión de profundidad LiDAR dispersa con imagen para obtener mapas de profundidad densos que alimenten módulos de detección de obstáculos o *free-space*.
- Fotografía computacional: generación de mapas de profundidad para efectos de desenfoque (*bokeh*) o reenfoque a partir de una imagen y una profundidad aproximada.
- Escaneo de interiores y gemelos digitales: completar la profundidad de capturas RGB-D de baja densidad para reconstrucción de escenas en aplicaciones de arquitectura o inmobiliaria.
- Evaluación e investigación en percepción: como *baseline* reproducible de *depth completion* en GPUs de consumo, gracias a la reducción de tamaño del checkpoint y a la verificación de equivalencia con el original.
- Despliegue en entornos con almacenamiento o ancho de banda limitados: el ahorro de 385 MB por checkpoint facilita la distribución en flotas de dispositivos o en contenedores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia funcional, no de precisión métrica:

| Modo | Tensores | Llamadas golden | Resultado |
|---|---:|---:|---|
| portable | 425 | 1 | Tensores de salida y golden outputs idénticos al original en CUDA FP16 |
| kernels | 629 | 1 | Tensores de salida y golden outputs idénticos al original en CUDA FP16 |

La validación se realizó en una RTX 5060 Ti, comparando el checkpoint original cargado en CUDA FP16 con esta copia, usando el mismo modo para ambos archivos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint FP16 ocupa 899,72 MB en disco, por lo que la huella en VRAM es del orden de 1-2 GB incluyendo activaciones, aunque no se ha publicado una cifra exacta.
- GPU recomendadas: no disponible; la única GPU mencionada en la validación es una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, la validación se hizo en una RTX 5060 Ti, una GPU de gama media de consumo.
- Opciones de despliegue: el formato es safetensors y la librería declarada es `fastforks`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de *depth completion* (parámetros, contexto, rendimiento o licencia de alternativas).

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: cualquier limitación del checkpoint base `robbyant/lingbot-depth-postrain-dc-vitl14` se hereda íntegramente.
- La conversión a FP16 puede introducir degradaciones numéricas en parámetros no protegidos; el autor mitiga esto manteniendo en FP32 vectores, proyecciones de LayerScale, pesos de plano de vista y cabezales de salida, pero no se han publicado métricas de precisión de profundidad tras la conversión.
- La validación de equivalencia se limita a una llamada *golden* por modo en una única GPU (RTX 5060 Ti); no hay evidencia publicada de equivalencia en otras arquitecturas o drivers.
- El archivo de inferencia contiene solo los tensores del modelo; no incluye código de inferencia ni configuración de pipeline (el campo `pipeline` no está disponible).
- No hay información sobre sesgos, dominios de entrenamiento ni rendimiento fuera de distribución; al ser un modelo de visión, no aplican sesgos lingüísticos, pero sí posibles sesgos de dominio (escenas de interior/exterior, condiciones de iluminación, tipos de sensor).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo `NOTICE` y la licencia de las herramientas de conversión (`LICENSE-conversion`) para cumplir con las atribuciones.
- El modelo base es un *postrain* de Robbyant; no se documenta en esta ficha el detalle de su entrenamiento ni su precisión absoluta, por lo que no debe asumirse un rendimiento de estado del arte sin verificar el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/lingbot-depth-dc-fp16
- Modelo base: https://huggingface.co/robbyant/lingbot-depth-postrain-dc-vitl14
- Checkpoint original: https://huggingface.co/robbyant/lingbot-depth-postrain-dc-vitl14/resolve/d1b06f7538d4b56387412799c528542c795df169/model.pt
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/a852892bf8af68eee8b32943b753538e68df68fc/tools
- Licencia: https://huggingface.co/fastforks/lingbot-depth-dc-fp16/blob/main/LICENSE
- Licencia de conversión: https://huggingface.co/fastforks/lingbot-depth-dc-fp16/blob/main/LICENSE-conversion
- NOTICE: https://huggingface.co/fastforks/lingbot-depth-dc-fp16/blob/main/NOTICE
