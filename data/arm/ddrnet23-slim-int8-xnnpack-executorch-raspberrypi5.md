# Arm/ddrnet23-slim-int8-xnnpack-executorch-raspberrypi5

## Resumen

DDRNet-23-Slim INT8 es una versión optimizada del modelo de segmentación semántica DDRNet-23-Slim, publicada por Arm para su ejecución en sistemas Linux de borde (edge) basados en arquitecturas Arm. El modelo original fue desarrollado por Yuhui Hong y colaboradores (proyecto DDRNet, licencia MIT) y está especializado en segmentación semántica de imágenes, es decir, la asignación de una clase a cada píxel de la imagen. Arm ha convertido y cuantizado el modelo para el runtime ExecuTorch, con el objetivo de reducir latencia, tamaño y consumo de memoria en dispositivos de bajas prestaciones.

La relevancia de esta publicación radica en que demuestra una ruta completa de despliegue en el borde: conversión a formato `.pte`, cuantización estática INT8 post-entrenamiento (PTQ) con el cuantizador de XNNPACK, y validación tanto de precisión como de rendimiento sobre una Raspberry Pi 5 con CPU Cortex-A76. El resultado principal es una latencia p50 de 222,53 ms (4,49 FPS con un solo hilo) y un tamaño de 5,64 MB, frente a los 742,92 ms y 21,80 MB del modelo FP32 de referencia, con una pérdida de precisión de solo 0,16 puntos porcentuales en mIoU sobre el conjunto de test de CamVid.

Se trata, por tanto, de un modelo de visión por computador para segmentación, no de un modelo de lenguaje: no genera texto ni mantiene conversaciones. Su interés para desarrolladores e investigadores está en servir como ejemplo reproducible de optimización INT8 para hardware Arm de bajo consumo, y como componente listo para usar en pipelines de segmentación en dispositivos empotrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DDRNet-23-Slim (red neuronal convolucional con conexiones de doble resolución para segmentación semántica) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 960x720 en el protocolo de evaluación) |
| Tipos de cuantización | INT8 estática PTQ, simétrica, pesos por canal y activaciones por tensor (XNNPACKQuantizer) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` (modelo cuantizado listo para runtime ExecuTorch) |

## Arquitectura y entrenamiento

El modelo base es DDRNet-23-Slim, una red convolucional diseñada específicamente para segmentación semántica en tiempo real. Su rasgo arquitectónico distintivo es la estructura de doble resolución (dual-resolution), que mantiene dos ramas paralelas con distintas resoluciones espaciales y las fusiona mediante bloques de fusión de alta y baja resolución, lo que permite obtener mapas de segmentación precisos con un coste computacional contenido. El sufijo "Slim" indica una variante reducida del modelo DDRNet-23, pensada para despliegue con recursos limitados.

Arm no ha reentrenado el modelo: ha aplicado un flujo de conversión y validación consciente del hardware. La cuantización se realizó como PTQ estática sobre el modelo original, calibrando con las 468 imágenes de entrenamiento y validación de CamVid, y se aplicó de forma completa (sin excluir capas ni requerir cirugía del grafo). El modelo resultante se exportó a ExecuTorch y se ejecuta con el delegado XNNPACK + KleidiAI, que aprovecha las extensiones de instrucciones de Arm para acelerar las operaciones INT8. No se mencionan datos sobre número de tokens de entrenamiento ni sobre técnicas de RLHF/DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Segmentación semántica de imágenes: asigna una clase a cada píxel de la imagen de entrada, con salida de mapa de segmentación y estadísticas por clase.
- Inferencia en dispositivos de borde con CPU Arm: diseñado para ejecutarse en Linux de borde sin acelerador dedicado.
- Ejecución con un solo hilo: los resultados publicados corresponden a 1 hilo, lo que facilita su uso en sistemas con pocos núcleos disponibles.
- Aumento de datos en test (TTA) opcional: el ejemplo de inferencia activa por defecto la media de dos pasadas con volteo horizontal, y permite desactivarla para reproducir la latencia de una sola pasada.
- Gestión de relaciones de aspecto: el ejemplo redimensiona y recorta al centro imágenes que no son 960x720 para preservar la proporción.
- Salida estructurada opcional: el script de ejemplo puede escribir estadísticas por clase en JSON además de la imagen de salida.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, ni capacidades multilingües, de audio o de generación de texto.

## Casos de uso

- Segmentación en tiempo real en Raspberry Pi 5 y dispositivos similares: el modelo ofrece 4,49 FPS con un solo hilo en Cortex-A76, suficiente para aplicaciones de visión embebida que no requieren alta frecuencia de refresco, como monitorización de escenas o robótica de bajo coste.
- Vehículos autónomos a escala reducida y robótica móvil: la segmentación de carretera, acera, edificios y vegetación (clases de CamVid) permite a un robot o vehículo pequeño interpretar su entorno con un modelo de 5,64 MB que cabe holgadamente en memoria.
- Sistemas de vigilancia y análisis de vídeo en el borde: al ejecutarse localmente sin GPU, permite procesar flujos de cámara en dispositivos empotrados preservando la privacidad, ya que las imágenes no salen del dispositivo.
- Prototipado de pipelines de segmentación: el repositorio incluye `example.py`, `config.yaml` con el contrato de entrada/salida y dependencias fijadas con `uv`, lo que facilita reproducir la inferencia y validar resultados antes de integrar el modelo en producción.
- Investigación en optimización de modelos: sirve como referencia reproducible de cuantización INT8 PTQ con XNNPACK + KleidiAI, con benchmarks FP32 frente a INT8 y scripts de calibración, útil para estudiar el compromiso precisión/latencia en hardware Arm.
- Aplicaciones de agricultura de precisión o inspección industrial: la segmentación semántica permite delimitar regiones de interés (cultivos, superficies, defectos) en imágenes capturadas por dispositivos de bajo consumo desplegados en campo o en línea de producción.
- Educación y demostraciones de ExecuTorch: el modelo y su ejemplo mínimo permiten mostrar el flujo completo de exportación, cuantización y despliegue de un modelo de visión en un runtime de borde.

## Benchmarks y rendimiento

Los datos publicados por Arm comparan el modelo original FP32 con la versión optimizada INT8, medidos en Raspberry Pi 5 (Cortex-A76, 4 núcleos a 2,4 GHz, Raspberry Pi OS 64-bit basado en Debian 13 "Trixie", ExecuTorch 1.1.0, batch size 1, 1 hilo, 10 ejecuciones de calentamiento y 100 medidas).

| Métrica | Original / baseline | Arm-optimized | Mejora |
|---|---:|---:|---:|
| Latencia p50 | 742,92 ms | 222,53 ms | 3,34x |
| Latencia p90 | 743,45 ms | 222,71 ms | 3,34x |
| Latencia p99 | 757,60 ms | 226,12 ms | 3,35x |
| Throughput (FPS) | 1,35 | 4,49 | 3,33x |
| Tamaño del modelo | 21,80 MB | 5,64 MB | 3,86x menor |
| Memoria pico | 196,33 MB | 93,05 MB | 2,11x menos |

Precisión sobre CamVid (split test, 233 muestras, métrica mIoU, runtime ExecuTorch):

| Métrica | Original / baseline | Arm-optimized | Cambio |
|---|---:|---:|---:|
| mIoU | 74,68% | 74,52% | -0,16 pp |

No se han publicado resultados de benchmarks frente a otros modelos de segmentación en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU. La memoria pico medida es de 93,05 MB en la configuración de referencia.
- GPU recomendadas: no aplica; el despliegue está orientado a CPU Arm. No se documenta soporte de GPU.
- Cabe en hardware de consumo: sí, el objetivo declarado es Edge Linux, con Raspberry Pi 5 (Cortex-A76) como dispositivo de referencia. Cualquier SoC Arm con Linux de 64 bits y soporte de ExecuTorch debería poder ejecutarlo, aunque el rendimiento puede variar.
- Opciones de despliegue: runtime ExecuTorch 1.1.0 con delegado XNNPACK + KleidiAI. El repositorio incluye `example.py`, `pyproject.toml` y `uv.lock` para reproducir el entorno con `uv sync --frozen`.
- Latencia y throughput estimados: 222,53 ms p50 y 4,49 FPS con 1 hilo en Raspberry Pi 5; no se publican cifras con más hilos ni en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / entrada | Precisión (mIoU CamVid) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DDRNet-23-Slim INT8 (este modelo) | CNN segmentación, INT8 ExecuTorch | 5,64 MB (.pte) | Imagen 960x720 | 74,52% | MIT | Hugging Face (Arm) |
| DDRNet-23-Slim FP32 (base) | CNN segmentación, FP32 | 21,80 MB | Imagen 960x720 | 74,68% | MIT | GitHub (ydhongHIT/DDRNet) |
| Otras alternativas de segmentación ligera | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos con otros modelos de segmentación ligeros (por ejemplo, variantes de DeepLab, BiSeNet o SegFormer) que permitan una comparación rigurosa de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo especializado en segmentación semántica: no genera texto, no razona, no soporta tool calling ni agentes. No debe evaluarse como un modelo de lenguaje.
- Precisión limitada al dominio de CamVid: las clases y la precisión (74,52% mIoU) están medidas sobre el conjunto de test de CamVid; el rendimiento en otros dominios (imágenes médicas, satelitales, industriales) puede degradarse notablemente y requiere reevaluación con datos propios.
- Pérdida de precisión por cuantización: la cuantización INT8 introduce una caída de 0,16 puntos porcentuales de mIoU frente al FP32; en otros conjuntos de datos la degradación podría ser mayor.
- Dependencia de la configuración de referencia: los resultados de latencia y memoria se midieron en Raspberry Pi 5 con ExecuTorch 1.1.0 y XNNPACK + KleidiAI; no garantizan el mismo rendimiento en otros SoC Arm, versiones de runtime o configuraciones de hilos.
- Sin datos sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo entrenado con un dataset de conducción urbana (CamVid), puede tener un rendimiento desigual en escenas o condiciones de iluminación no representadas.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright y verificar las condiciones del modelo base original.
- TTA activada por defecto: el ejemplo promedia dos pasadas con volteo horizontal, lo que duplica el coste de inferencia; para reproducir la latencia publicada debe desactivarse.
- Sin información sobre idiomas ni capacidades multilingües: no aplica, pero conviene señalar que la model card no documenta ningún aspecto lingüístico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/ddrnet23-slim-int8-xnnpack-executorch-raspberrypi5
- Model card en el Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/ddrnet23-slim-int8-xnnpack-executorch-raspberrypi5/ddrnet23-slim-int8-pte
- Repositorio original de DDRNet: https://github.com/ydhongHIT/DDRNet
- Modelo base en Hugging Face: https://huggingface.co/ydhongHIT/DDRNet
