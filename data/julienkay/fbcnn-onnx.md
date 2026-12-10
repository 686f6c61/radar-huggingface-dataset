# julienkay/FBCNN-onnx

## Resumen

FBCNN-onnx es una exportación no oficial a formato ONNX del modelo FBCNN (Flexible Blind JPEG Artifacts Removal), presentado originalmente en el paper "Towards Flexible Blind JPEG Artifacts Removal" (ICCV 2021) por Jiaxi Jiang, Kai Zhang y Radu Timofte. El modelo resuelve la eliminación de artefactos de compresión JPEG y de bloqueo en imágenes, prediciendo además el factor de calidad JPEG estimado de la entrada. Esta exportación concreta, publicada por julienkay, está pensada para su uso con Unity Inference Engine dentro de la herramienta Crisp, que la emplea para limpiar texturas antes de reescalarlas.

El modelo es una red convolucional de eliminación de artefactos con una arquitectura de tipo encoder-decoder con módulos residuales, con una configuración de canales `nc=[64, 128, 256, 512]` y 4 bloques residuales (`nb=4`). No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto, sino que opera sobre tensores de imagen de dimensiones dinámicas. El repositorio ocupa 0,1 GB y el archivo ONNX principal (`onnx/fbcnn_color.onnx`) pesa 137,2 MiB.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue (un binario ONNX con pesos en float16) más que de un modelo fundacional. Resulta útil para desarrolladores que necesiten integrar restauración de imágenes comprimidas en pipelines de Unity o en cualquier runtime compatible con ONNX Runtime, sin depender de PyTorch en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN encoder-decoder con bloques residuales (FBCNN, configuración `nc=[64,128,256,512]`, `nb=4`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada [1, 3, H, W] con H y W dinámicos, múltiplos de 8) |
| Tipos de cuantización | pesos almacenados en float16 con Cast a float32; el grafo computa en float32 |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), 137,2 MiB |

## Arquitectura y entrenamiento

La arquitectura corresponde a FBCNN tal como se define en `network_fbcnn.py` del repositorio original. Se trata de una red convolucional con estructura encoder-decoder y bloques residuales, configurada con canales `[64, 128, 256, 512]` y 4 bloques (`nb=4`). La innovación del FBCNN original es su carácter "flexible y ciego": el modelo predice un factor de calidad JPEG (salida `quality`, tensor [1, 1] en rango [0, 1]) que condiciona internamente el proceso de restauración, lo que le permite adaptarse a distintos niveles de compresión sin conocer de antemano el factor de calidad de la imagen de entrada.

Sobre el entrenamiento no se aporta información en la model card: no se indica el número de tokens (no aplica), la composición del dataset, ni si hubo etapas de ajuste fino adicionales. La exportación se realizó con `torch.onnx.export` en opset 17, con altura y anchura dinámicas, y los pesos float32 con 16 o más valores se almacenaron como float16 seguidos de un `Cast` a float32. El forward exportado es el de FBCNN sin su padding de entrada: la herramienta Crisp le entrega teselas de tamaño múltiplo de 8.

## Capacidades

- Eliminación de artefactos de compresión JPEG y de bloqueo en imágenes RGB.
- Predicción del factor de calidad JPEG de la imagen de entrada (salida `quality` en [0, 1]).
- Procesamiento de imágenes de resolución arbitraria, con altura y anchura dinámicas (múltiplos de 8).
- Operación en float32 en el grafo, con pesos almacenados en float16 para reducir el tamaño del archivo.
- Integración con Unity Inference Engine y con la herramienta Crisp para limpieza de texturas antes del reescalado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de imagen a imagen.

## Casos de uso

- Limpieza de texturas en videojuegos: integrado en Crisp, el modelo elimina artefactos de compresión de las texturas antes de aplicar un upscaler como Real-ESRGAN, mejorando la calidad final del asset sin necesidad de reexportar desde el motor.
- Restauración de imágenes comprimidas en pipelines de preprocesado: se puede insertar como paso previo en un pipeline de visión por computador para reducir el ruido de bloqueo antes de tareas de detección o segmentación.
- Archivado y recuperación de material gráfico: útil para recuperar imágenes antiguas o recompresas varias veces, donde el modelo predice la calidad estimada y atenúa los artefactos.
- Procesamiento por teselas en aplicaciones de escritorio o móviles: al aceptar dimensiones dinámicas múltiplos de 8, se puede trocear la imagen y procesar por bloques para controlar el uso de memoria.
- Integración en herramientas de edición de imagen dentro de Unity: el modelo se carga con `Upscaler.LoadAsync` y se aplica con `UpscaleSettings { RemoveCompression = true }`, lo que permite ofrecer restauración en tiempo de ejecución.
- Evaluación de calidad de compresión: la salida `quality` permite estimar el factor de calidad JPEG de un lote de imágenes sin decodificar metadatos, útil en auditorías de pipelines de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo ONNX ocupa 137,2 MiB y el grafo computa en float32, por lo que el consumo dependerá de la resolución de las teselas de entrada.
- GPU recomendadas: no disponible. Al ser un modelo convolucional pequeño y ejecutable vía ONNX Runtime o Unity Inference Engine, es plausible su ejecución en GPU de gama media, pero no se aportan datos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: Unity Inference Engine (destino principal), ONNX Runtime y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FBCNN-onnx (este) | CNN de eliminación de artefactos JPEG, export ONNX | Imagen RGB [1,3,H,W] | Imagen limpia + factor de calidad | Apache-2.0 | Hugging Face (julienkay/FBCNN-onnx) |
| FBCNN original (PyTorch) | CNN de eliminación de artefactos JPEG | Imagen RGB | Imagen limpia + factor de calidad | Apache-2.0 | GitHub (jiaxi-jiang/FBCNN) |
| Real-ESRGAN | GAN de superresolución | Imagen RGB | Imagen reescalada | BSD-3-Clause | Varios repositorios |
| DnCNN | CNN de denoising | Imagen | Imagen limpia | MIT | Varios repositorios |

La comparación con alternativas de la misma categoría (restauración de imagen) es limitada porque no se dispone de datos de rendimiento del modelo en la información proporcionada. Real-ESRGAN y DnCNN resuelven tareas relacionadas pero distintas (superresolución y denoising genérico), por lo que no son directamente intercambiables.

## Limitaciones y advertencias

- Exportación no oficial: el autor original del modelo no participa en este repositorio; la conversión a ONNX y a float16 la realiza julienkay.
- Solo se exporta el modelo en color (`fbcnn_color`); no se incluye la variante en escala de grises.
- El forward exportado omite el padding de entrada del FBCNN original, por lo que es responsabilidad del integrador entregar teselas con dimensiones múltiplos de 8.
- El grafo computa en float32 aunque los pesos se almacenen en float16; no se garantiza una ganancia de velocidad por la cuantización, solo reducción de tamaño.
- No hay datos publicados de benchmarks ni de latencia, lo que dificulta estimar su comportamiento en producción.
- Riesgo de artefactos o suavizado excesivo en imágenes con texturas de alta frecuencia, propio de los métodos de restauración convolucionales.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de copyright y la atribución a los autores originales.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es incorrecta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/julienkay/FBCNN-onnx
- Repositorio original de FBCNN: https://github.com/jiaxi-jiang/FBCNN
- Releases de FBCNN (pesos `fbcnn_color.pth`): https://github.com/jiaxi-jiang/FBCNN/releases
- Herramienta Crisp: https://github.com/julienkay/tools.doji.crisp
- Script de exportación: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/export_fbcnn.py
- Script de conversión a float16: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/onnx_weights_fp16.py
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@2.6/manual/index.html
