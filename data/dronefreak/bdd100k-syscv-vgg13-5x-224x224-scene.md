# dronefreak/bdd100k-syscv-vgg13-5x-224x224-scene

## Resumen

Este repositorio contiene un clasificador de escenas de conducción basado en VGG-13, entrenado sobre el conjunto de datos BDD100K y publicado originalmente por el equipo SysCV de la ETH Zurich dentro de su zoo de modelos para BDD100K. El modelo asigna a cada imagen una única etiqueta de escena entre siete posibles: túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista. No es un modelo generativo ni un modelo de lenguaje: es una red convolucional de clasificación de imágenes de 128.979.527 parámetros, sin ventana de contexto textual ni capacidades de razonamiento.

La relevancia de esta ficha es fundamentalmente práctica: el host original de SysCV (`dl.cv.ethz.ch`) está fuera de línea, y este repositorio actúa como espejo verificado de los pesos, recuperados desde una captura de la Wayback Machine del 29 de enero de 2025, junto con la configuración y los resultados publicados en el GitHub de SysCV. El espejo incluye un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y un script `infer.py` para imágenes, vídeos y webcam.

La arquitectura es la VGG-13 clásica descrita en el paper de ICLR 2015, adaptada con una cabeza de clasificación `ClsHead` de mmcls. El modelo opera sobre recortes de 224x224 píxeles y está pensado como componente de etiquetado de escenas dentro de pipelines de conducción autónoma o análisis de vídeo de tráfico, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG-13 (red neuronal convolucional) con cabeza `ClsHead` de mmcls |
| Parametros totales | 128.979.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | bdd100k (uso educativo, de investigación y sin ánimo de lucro); la configuración de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; configuración en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

El modelo es una VGG-13 estándar: trece capas convolucionales con filtros de 3x3 organizadas en bloques, seguidas de capas totalmente conectadas y una cabeza de clasificación de siete clases. La entrada se normaliza con la media y desviación típica de ImageNet y se procesa en RGB. El preprocesado escala el lado corto a 256 píxeles (una imagen de 1280x720 pasa a 455x256) y aplica un recorte central de 224x224.

El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas (configuración "5x"), con SGD de tasa de aprendizaje 0.01, momento 0.9 y decaimiento de peso 0.0001, aplicando reducciones de la tasa en las épocas 30 y 45. El lote fue de 128 imágenes repartidas en 4 GPU (32 por GPU), con aumentos de datos consistentes en recortes aleatorios redimensionados a 224x224 y volteos horizontales. La configuración original no fija una inicialización explícita del backbone. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador supervisado convencional.

## Capacidades

- Clasificación de imágenes en siete categorías de escena de conducción: túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista.
- Etiquetado por fotograma en vídeo: el script `infer.py` acepta archivos de vídeo y genera una etiqueta por fotograma.
- Inferencia sobre webcam en directo mediante `python infer.py 0 --show`.
- Salida JSON con la etiqueta predicha y las puntuaciones de todas las clases por imagen o fotograma (`--json out.json`).
- Procesamiento por lotes de carpetas de imágenes.
- Ejecución en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni modo de pensamiento. Es exclusivamente un clasificador de imágenes.

## Casos de uso

- Etiquetado automático de escenas en pipelines de conducción autónoma: el modelo clasifica cada fotograma de una grabación de cámara frontal en una de las siete categorías, lo que permite segmentar un trayecto por tipo de entorno (urbano, autopista, túnel) y activar lógicas específicas por escena.
- Análisis y auditoría de vídeo de tráfico: procesar grandes volúmenes de grabaciones con `infer.py` sobre carpetas o vídeos para generar estadísticas de distribución de escenas por franja horaria o ruta.
- Preetiquetado para anotación humana: usar la etiqueta de escena como propuesta inicial que un anotador revisa, reduciendo el coste de curación de datasets propios de conducción.
- Filtrado y recuperación de contenido: indexar un archivo de imágenes o vídeos por etiqueta de escena para búsquedas del tipo "fragmentos en túnel" o "tramos residenciales".
- Monitorización en vehículo o laboratorio: con 0,006 s/imagen en una RTX 4070 SUPER, el modelo puede ejecutarse en tiempo real sobre flujos de cámara para etiquetar la escena actual.
- Investigación y reproducción de resultados: al ser un espejo verificado con MD5 coincidente y predicciones de validación archivadas, sirve para reproducir exactamente los resultados de SysCV en BDD100K sin depender del host original caído.
- Componente de sistemas multitarea: combinar la etiqueta de escena con detectores de objetos o segmentación del mismo zoo de BDD100K para enriquecer la interpretación de la imagen.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuaciones de SysCV), con precisión, exhaustividad y F1 como medias macro sobre las siete clases, incluida `undefined`:

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77.37 | 50.33 | 38.94 | 42.53 |
| test | 77.10 | 49.26 | 37.34 | 41.09 |

El autor verificó la reproducibilidad: en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) sobre las 10.000 imágenes de validación se obtiene la misma etiqueta que las predicciones de SysCV para cada imagen, con puntuaciones dentro de 2e-06; en CPU, sobre 20 imágenes, las puntuaciones coinciden dentro de 5e-07. El MD5 de los pesos (`17f986dbb0a484cc0195f5676b93695b`) coincide con el fichero MD5 de SysCV. No se han publicado en la información disponible resultados comparativos con otros modelos de etiquetado de escena.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 128,98 M de parámetros; en precisión completa (FP32) los pesos ocupan aproximadamente 0,5 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más de VRAM, incluyendo el proceso de decodificación de imagen.
- GPU recomendadas: RTX 4070 SUPER (medición del autor: 0,006 s/imagen incluyendo decodificación JPEG), y por extensión cualquier GPU consumer moderna (RTX 3060 en adelante). Para lotes grandes, A100 o H100 aportan margen de sobra, aunque el modelo no los necesita.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU (0,07 s/imagen con 8 hilos).
- Opciones de despliegue: el repositorio está pensado para mmcls 0.25.0 con mmcv-full 1.7.2 y torch 2.0.1 en Python 3.10, mediante `infer.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes de este tipo.
- Latencia y throughput: 0,006 s/imagen en RTX 4070 SUPER y 0,07 s/imagen en CPU con 8 hilos, según el autor.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos de etiquetado de escena sobre BDD100K para establecer una comparación cuantitativa fiable. Como referencia cualitativa de la misma categoría (clasificación de escenas de conducción sobre BDD100K), podrían considerarse otras arquitecturas del zoo de SysCV (por ejemplo, ResNet u otras variantes de VGG con distintos recortes y multiplicadores de épocas), pero sus cifras no están disponibles en esta ficha y no se inventan.

| Modelo | Parámetros | Contexto/entrada | Top-1 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGG-13 5x 224x224 scene (este) | 128,98 M | 224x224 px | 77,37 | bdd100k | espejo en HF |
| Otras variantes del zoo SysCV | no disponible | no disponible | no disponible | Apache-2.0 (config) | host original caído |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K limita el uso a fines educativos, de investigación y sin ánimo de lucro. El uso comercial requiere revisar los términos y probablemente negociar una licencia aparte.
- Clases desequilibradas: la precisión, exhaustividad y F1 macro (50,33 / 38,94 / 42,53 en validación) son notablemente inferiores a la accuracy top-1, lo que indica un rendimiento desigual entre las siete clases, con probabilidad de clases minoritarias mal cubiertas (gasolineras, túneles).
- Clase `undefined`: el modelo incluye una categoría comodín que absorbe imágenes ambiguas; las predicciones en esa clase deben tratarse con cautela en producción.
- Dominio restringido: entrenado exclusivamente con imágenes de BDD100K (conducción en entornos urbanos y de autopista); el rendimiento fuera de ese dominio (otras geografías, condiciones meteorológicas extremas, cámaras no frontales) no está validado.
- Riesgo de error en condiciones adversas: no se documenta evaluación específica por condiciones de noche, lluvia o deslumbramiento, pese a que el vídeo de demostración incluye una secuencia nocturna.
- Sin capacidades de texto ni razonamiento: no debe emplearse para tareas de lenguaje, agentes o tool calling; cualquier expectativa en ese sentido es un error de uso.
- Dependencias antiguas: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0) puede requerir contenedores o entornos virtuales dedicados y no es trivial de integrar en stacks modernos.
- Procedencia de los pesos: recuperados de la Wayback Machine, aunque verificados por MD5 contra el fichero original de SysCV; conviene mantener esa verificación en despliegues.
- Sin datos de sesgo demográfico ni geográfico más allá de la composición de BDD100K; no se han publicado análisis de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-vgg13-5x-224x224-scene
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/vgg13_5x_224x224_scene_tag_bdd100k.py
- Zoo de modelos de etiquetado de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de VGG (ICLR 2015): https://arxiv.org/abs/1409.1556
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-vgg13-5x-224x224-scene/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
