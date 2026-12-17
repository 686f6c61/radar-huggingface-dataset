# imosudi/hailoaoi

## Resumen

`imosudi/hailoaoi` no es un modelo de lenguaje, sino un pipeline reproducible de visión por computador para inspección óptica automatizada (AOI) de placas de circuito impreso (PCB). El autor, `imosudi`, empaqueta el flujo completo: entrenamiento de YOLO11n sobre un dataset de defectos de PCB, exportación a ONNX estático en FP32, calibración determinista a INT8 y compilación a un fichero `.hef` ejecutable en el acelerador Hailo-8L (13 TOPS) montado sobre Raspberry Pi 5.

El problema que resuelve es la detección de siete clases de defectos de fabricación en placas desnudas (`missing_hole`, `mouse_bite`, `open_circuit`, `short`, `spur`, `spurious_copper`, `pin_hole`) en un entorno de borde con recursos limitados. El repositorio incluye el dataset empaquetado en `dataset.tar` (20.383 imágenes etiquetadas), un `Makefile` con diez etapas orquestadas, configuración centralizada en `config/config.yaml` y notebooks listos para Google Colab y Kaggle.

Su relevancia radica en que documenta de forma explícita y reproducible la cadena de cuantización y compilación para Hailo-8L con YOLO11n, incluyendo la atención `C2PSA` y la fijación de versiones del Hailo Dataflow Compiler (3.34.0 o 3.29.0), un detalle habitualmente ausente en otros repositorios de despliegue en borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de objetos de una etapa, variante nano, con módulo de atención C2PSA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija 1x3x640x640) |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 (PTQ con calibración de 100 imágenes hacia Hailo-8L `.hef`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch `.pt`, ONNX estático FP32 (`model.onnx`), Hailo Executable Format (`.hef`) |

## Arquitectura y entrenamiento

El modelo es un YOLO11n estándar de Ultralytics, exportado con entrada estática `1x3x640x640` en FP32 (`dynamic: false`). El pipeline entrena o ajusta `yolo11n.pt` con hiperparámetros por defecto `EPOCHS=50`, `BATCH=16`, `IMGSZ=640` y `SEED=42`, y guarda los pesos en `artifacts/pytorch/best.pt`.

El dataset proviene de `ParsaVictor/pcb-bare-board-defect-detection` (fusión de PKU-Market-PCB y DeepPCB) y se divide en 18.276 imágenes de entrenamiento, 1.090 de validación y 1.017 de test, con 7 clases de defecto. La cuantización se realiza mediante PTQ con un tensor de calibración determinista de 100 imágenes (`calib_data.npy`) y la compilación traduce ONNX a HAR y de ahí a `.hef` para Hailo-8L, fijando los nodos de salida de la cabeza de detección (`/model.23/...`). El toolchain de Hailo DFC se fija en 3.34.0 (con `numpy==1.26.4` y `onnxruntime==1.18.0`) o, en su defecto, 3.29.0 con su conjunto de dependencias heredado.

## Capacidades

- Detección de objetos en imágenes de PCB con 7 clases de defecto: `missing_hole`, `mouse_bite`, `open_circuit`, `short`, `spur`, `spurious_copper` y `pin_hole`.
- Inferencia en borde sobre Raspberry Pi 5 con acelerador Hailo-8L (13 TOPS) mediante ficheros `.hef`.
- Exportación reproducible a ONNX estático FP32 y compilación a INT8 PTQ.
- Validación automática de métricas (`mAP50` y `mAP50-95`) y de rendimiento con HailoRT.
- Pipeline orquestado con `Makefile` (10 etapas: dataset, train, export, calibrate, compile, validate, clean) y notebooks para Colab y Kaggle.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector de visión puro.

## Casos de uso

- Inspección en línea de fabricación de PCB: el modelo detecta los siete tipos de defecto sobre imágenes de placa desnuda y puede ejecutarse en Raspberry Pi 5 + Hailo-8L junto a la cadena de producción, sin depender de GPU ni de la nube.
- Control de calidad en lotes pequeños: con 20.383 imágenes etiquetadas y un pipeline reproducible, un taller puede reentrenar YOLO11n con sus propias muestras y recompilar el `.hef` para su acelerador.
- Prototipado rápido en borde: los notebooks de Colab y Kaggle permiten entrenar en GPU en la nube y desplegar después el `.hef` en el dispositivo, reduciendo el coste de iteración.
- Sistemas de visión embebidos de bajo consumo: el formato INT8 y el acelerador de 13 TOPS permiten inferencia continua en un dispositivo de menos de 10 W, adecuado para estaciones de inspección distribuidas.
- Integración en líneas de trazabilidad industrial: las métricas `mAP50`/`mAP50-95` y la validación con HailoRT permiten fijar puertas de calidad antes de liberar un modelo a producción.
- Investigación en cuantización PTQ: el repositorio documenta versiones exactas del Hailo DFC y dependencias, lo que sirve como referencia reproducible para estudiar el impacto de INT8 en detectores YOLO11n.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio define puertas de validación (`mAP50` y `mAP50-95`) y métricas de HailoRT, pero no incluye valores numéricos en la información proporcionada.

## Requisitos de hardware

- Entrenamiento: GPU CUDA recomendada (el `make setup` detecta `nvidia-smi` e instala PyTorch con CUDA); también funciona en CPU, aunque más lento. Los notebooks de Colab y Kaggle cubren el entrenamiento en GPU en la nube.
- Compilación `.hef`: no requiere hardware Hailo; se ejecuta con Hailo DFC 3.34.0 o 3.29.0 en Linux x86_64.
- Inferencia: Raspberry Pi 5 con acelerador Hailo-8L (13 TOPS) y HailoRT. La validación del `.hef` requiere hardware Hailo-8L real.
- VRAM estimada: no disponible. YOLO11n es un modelo nano y, en FP32 con entrada 640x640, el consumo es reducido, pero no se publica una cifra concreta.
- Despliegue: pipeline propio con `Makefile` y `train_and_compile.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros detectores en la información disponible. Como referencia estructural, YOLO11n es la variante nano de la familia YOLO11 de Ultralytics, y el pipeline está específicamente orientado a Hailo-8L, por lo que las alternativas naturales serían otras variantes de YOLO (YOLOv8n, YOLO11s) o detectores cuantizados para el mismo acelerador; no obstante, no se dispone de cifras comparativas en la información proporcionada.

## Limitaciones y advertencias

- Es un detector de visión, no un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso.
- El dataset cubre siete clases de defectos de PCB; el rendimiento fuera de ese dominio (otras placas, otras condiciones de iluminación) no está garantizado.
- La cuantización INT8 PTQ con solo 100 imágenes de calibración puede degradar la precisión frente al modelo FP32; el repositorio incluye puertas de `mAP50`/`mAP50-95`, pero no publica los valores obtenidos.
- La validación del `.hef` exige hardware Hailo-8L real; sin él solo se pueden ejecutar las etapas de entrenamiento, exportación y compilación.
- El dataset supera el límite de 20.000 ficheros de Hugging Face y se distribuye como `dataset.tar`; es necesario usar `hf download` (no `git clone`) para descargar correctamente los objetos LFS.
- La licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; conviene revisar las licencias de Ultralytics (YOLO11) y del dataset original, que pueden imponer condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/imosudi/hailoaoi
- Dataset base: `ParsaVictor/pcb-bare-board-defect-detection` (referenciado en la model card)
- Notebook Google Colab: `colab/yolov11aoi_compile.ipynb` (en el repositorio)
- Notebook Kaggle: `kaggle/yolov11aoi_compile.ipynb` (en el repositorio)
- Configuración: `config/config.yaml` y `data.yaml` (en el repositorio)
