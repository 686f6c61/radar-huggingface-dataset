# dronefreak/bdd100k-syscv-resnet18-4x-weather

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet18-4x-weather` es un clasificador de imágenes basado en ResNet-18 que asigna a cada fotograma de escena de conducción una única etiqueta meteorológica entre siete clases: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy. Lo publica el usuario dronefreak como espejo de los pesos originales del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich), cuyo servidor `dl.cv.ethz.ch` está fuera de servicio; los pesos se recuperaron de una captura de Wayback Machine del 29 de enero de 2025 y se reempaquetaron en safetensors con un entorno fijado y un script `infer.py`.

No es un modelo generativo ni un modelo de lenguaje: es un cabezal de clasificación de imagen (LinearClsHead sobre una columna vertebral ResNet-18) con 11.189.703 parámetros totales y un repositorio de 0,1 GB. Su función es etiquetar condiciones meteorológicas en el dataset BDD100K, una tarea auxiliar del pipeline de conducción autónoma que permite filtrar, estratificar o enrutar imágenes según el clima antes de tareas posteriores como detección de objetos o segmentación.

La relevancia actual es práctica: el modelo original era difícil de obtener por la caída del host de SysCV, y este espejo ofrece una verificación reproducible (misma etiqueta que las predicciones oficiales en las 10.000 imágenes de validación, puntuaciones dentro de 2e-06) con precisión top-1 del 81,57 % en validación y 81,39 % en test, según los ficheros de resultados de SysCV.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales) con LinearClsHead, librería mmcls |
| Parámetros totales | 11.189.703 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión completa; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | bdd100k (uso educativo, de investigación y sin ánimo de lucro); la configuración de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; configuración en `config.json` |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 clásica (Deep Residual Learning for Image Recognition, CVPR 2016) con un cabezal de clasificación lineal de 7 clases. La entrada es un recorte central de 640x640 píxeles de la imagen completa, sin redimensionado, en RGB con media y desviación estándar de ImageNet. El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 48 épocas (configuración "4x"), con SGD de tasa de aprendizaje 0,1, momento 0,9, decaimiento de peso 0,0001, reducciones de tasa en las épocas 24 y 36, y lotes de 48 imágenes (4 GPU x 12 imágenes) con recortes aleatorios de 640x640 y volteos horizontales. La configuración no fija una inicialización explícita de la columna vertebral.

La innovación relevante no está en la arquitectura, sino en la reproducibilidad del espejo: el autor verifica que los pesos cargan de forma estricta en la configuración de SysCV, que el MD5 (`a5128499f959df8adbb5bbeafe11a688`) coincide con el fichero de SysCV, y que las etiquetas predichas coinciden con las predicciones oficiales de validación para las 10.000 imágenes, con puntuaciones de clase dentro de 2e-06 en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) y 4e-07 en CPU sobre 20 imágenes. No hay RLHF ni DPO: es un clasificador supervisado con entropía cruzada.

## Capacidades

- Clasificación de imagen en 7 clases meteorológicas: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy.
- Asignación de una única etiqueta por imagen o fotograma, con puntuaciones de todas las clases disponibles mediante `--json`.
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeos y webcam a través de `infer.py`.
- Funcionamiento en GPU (CUDA 11.8) y en CPU; 0,007 s/imagen en RTX 4070 SUPER incluyendo decodificación JPEG y 0,08 s/imagen con 8 hilos de CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y discriminativo.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Filtrado y estratificación de datasets de conducción: etiquetar automáticamente las imágenes de BDD100K o de un dataset propio con la condición meteorológica para construir subconjuntos balanceados por clima antes de entrenar detectores o segmentadores.
- Enrutamiento de pipelines de percepción: usar la etiqueta de clima para seleccionar el modelo o los umbrales adecuados (por ejemplo, un detector distinto para lluvia o nieve) en un sistema de conducción autónoma.
- Análisis de robustez: medir cómo varía el rendimiento de un detector de objetos entre condiciones clear, rainy o foggy, usando este clasificador como fuente de etiquetas de condición.
- Preprocesado de vídeo de flotas: procesar grabaciones de cámaras de vehículos a 0,007 s/imagen en GPU para anotar cada fotograma con su clima y habilitar búsquedas o alertas por condición meteorológica.
- Monitorización de condiciones en tiempo real: integrar `infer.py` con webcam o stream para etiquetar fotogramas en directo en un prototipo de asistencia al conductor.
- Etiquetado asistido en anotación: preetiquetar imágenes con la clase de clima para reducir el trabajo manual en proyectos de anotación de escenas de conducción.
- Investigación en meteorología visual: emplear las puntuaciones por clase como señal débil para estudiar la distribución de condiciones en BDD100K o en datasets similares.

## Benchmarks y rendimiento

Resultados declarados por el autor a partir de los ficheros de puntuaciones de SysCV; precisión, exhaustividad y F1 son medias macro sobre las 7 clases (incluida `undefined`). La precisión top-1 figura como no verificada en el model-index.

| Split | Top-1 accuracy (%) | Precision (%) | Recall (%) | F1 (%) |
|---|---|---|---|---|
| val | 81,57 | 70,30 | 62,98 | 65,16 |
| test | 81,39 | 75,29 | 63,31 | 66,11 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 1-2 GB para un modelo de 11,2 M de parámetros en precisión completa con lotes pequeños; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verifica en una RTX 4070 SUPER. Para producción a gran escala, A100 o H100 no son necesarias por el reducido tamaño del modelo.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4070, etc.) e incluso en CPU.
- Opciones de despliegue: el repositorio incluye `infer.py` con torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0 y Python 3.10, con requisitos separados para CUDA 11.8 y CPU (`env/requirements-cu118.txt`, `env/requirements-cpu.txt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,007 s/imagen en RTX 4070 SUPER (incluye decodificación JPEG) y 0,08 s/imagen con 8 hilos de CPU, según el autor.

## Comparativa con modelos similares

No se dispone de datos de otros clasificadores meteorológicos comparables en la información proporcionada. La comparación más directa es con el propio checkpoint original de SysCV, del que este es un espejo idéntico en pesos y resultados.

| Modelo | Parámetros | Contexto/entrada | Top-1 val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (espejo ResNet-18 4x weather) | 11,2 M | imagen 640x640 | 81,57 % | bdd100k | Hugging Face |
| Checkpoint original SysCV ResNet-18 4x weather | 11,2 M | imagen 640x640 | 81,57 % | bdd100k / Apache-2.0 (config) | host `dl.cv.ethz.ch` caído; solo Wayback Machine |
| Otras variantes del zoo de tagging de SysCV | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos de dataset: entrenado solo con BDD100K (escenas de conducción de determinadas regiones y condiciones de captura), por lo que puede generalizar mal a otros países, cámaras o condiciones de iluminación no representadas.
- Riesgo de etiqueta `undefined`: la clase existe y las métricas macro la incluyen; una proporción de imágenes puede recibir esta etiqueta sin condición meteorológica clara.
- Precisión y exhaustividad macro moderadas (70,30 % y 62,98 % en validación) pese al 81,57 % de top-1, lo que indica desequilibrio entre clases y posible confusión en clases minoritarias como foggy o partly cloudy.
- Entrada rígida: recorte central de 640x640 sin redimensionado; imágenes de otras resoluciones o relaciones de aspecto pueden perder información relevante en los bordes.
- Licencia restrictiva: la licencia bdd100k permite uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del fichero `LICENSE.txt`.
- Dependencias antiguas y frágiles: torch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0, con Python 3.10; la integración en stacks modernos puede requerir contenedores o entornos aislados.
- No es un modelo generativo ni de lenguaje: no debe esperarse razonamiento, tool calling ni generación de texto.
- El model-index marca la precisión top-1 como no verificada (`verified: false`), aunque el autor documenta la verificación contra las predicciones de SysCV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet18-4x-weather
- Fichero de licencia: https://huggingface.co/dronefreak/bdd100k-syscv-resnet18-4x-weather/blob/main/LICENSE.txt
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/resnet18_4x_weather_tag_bdd100k.py
- Zoo de modelos de tagging de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
