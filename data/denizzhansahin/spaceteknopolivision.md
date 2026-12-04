# denizzhansahin/SpaceTeknopoliVision

## Resumen

SpaceTeknopoliVision v3, denominado "Reka Nišava", es un ecosistema de visión por computador para detección de objetos desarrollado por denizzhansahin. Se distribuye como un conjunto de pesos preentrenados de la familia STVNet (v2 y v3) en formato ONNX, PyTorch y un formato propietario `.stvm`, e incluye una implementación de inferencia escrita en C++20 sin dependencias externas de visión clásica. El paquete cubre cinco modelos STV con 18 ficheros de pesos, desde variantes Nano orientadas a edge hasta una variante Small que actúa como teacher en un esquema de destilación de conocimiento.

El modelo resuelve el problema de la detección de objetos en entornos con recursos limitados, con especial énfasis en hardware Raspberry Pi 5 y despliegue en agricultura y edge AI. La familia se articula en torno a STVNet-Nano v3 (destilado, 2,2 MB en FP16) y STVNet-Small v3 (teacher, 7,5 MB), con variantes de entrada a 640 y 1024 píxeles y cuantizaciones INT8 que reducen el peso hasta 1,4 MB.

La relevancia actual del proyecto reside en su enfoque de "soberanía" técnica: inferencia en C++20 con cero dependencias de OpenCV, entrenamiento realizado en dispositivo (Raspberry Pi 5) y un formato de pesos propio optimizado para `mmap` sin copia. La licencia es propietaria (STV-PRAL v2) y el soporte de idiomas declarado es inglés y turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | STVNet v2 y v3 (red neuronal convolucional propietaria para detección de objetos) |
| Parametros totales | 3,92 M (STVNet-Small v3 teacher); Nano no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 640x640 o 1024x1024) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (formato `.stvm`), INT8 (ONNX) |
| Idiomas soportados | en, tr (etiquetas y documentación) |
| Licencia | STV-PRAL v2 (propietaria, `license: other`) |
| Formato de pesos | ONNX, PyTorch (`.pt`), `.stvm` (formato propietario FP16 con `mmap`) |

## Arquitectura y entrenamiento

STVNet es una arquitectura convolucional propietaria para detección de objetos, no un transformer. La familia v3 emplea destilación de conocimiento: STVNet-Small v3 actúa como teacher (entrenado durante 300 épocas, 3,92 M de parámetros) y STVNet-Nano v3 se entrena como student para reducir el tamaño hasta 2,2 MB en FP16. El pipeline de inferencia se implementa en C++20 con instrucciones SIMD y sin dependencias de librerías clásicas de visión por computador, lo que permite despliegue nativo en Raspberry Pi 5, Linux/Windows/macOS x86 y Apple Silicon MPS.

El modelo se entrenó sobre el dataset `denizzhansahin/SpaceTeknopoliVision-FirstDataset` (v3). La model card indica que parte del entrenamiento se realizó en dispositivo sobre Raspberry Pi 5. Se ofrecen variantes con resolución de entrada 640 y 1024, esta última orientada a escenas densas con objetos pequeños. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un detector).

## Capacidades

- Detección de objetos en imágenes con salida de cajas delimitadoras y clases, en resolución 640 o 1024.
- Inferencia en tiempo real en CPU: 42,69 FPS (4 hilos) y 52,64 FPS (16 hilos) para Nano v3 FP32 en 640.
- Inferencia en GPU NVIDIA RTX: hasta 54,54 FPS según la model card.
- Despliegue en Raspberry Pi 5 con pesos INT8 (1,4 MB) optimizados para ARMv8.2 SDOT.
- Formato `.stvm` con carga mediante `mmap` sin copia para arranque rápido en C++20.
- Soporte de fine-tuning y transfer learning a través de los pesos PyTorch (`.pt`).
- Capacidades multilingües limitadas a etiquetas y documentación en inglés y turco; no es un modelo de lenguaje.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).

## Casos de uso

- Monitorización agrícola en campo: el modelo Nano v3 INT8 (1,4 MB) se ejecuta en Raspberry Pi 5 alimentada por batería para detectar plagas o frutos en tiempo real, con un consumo de memoria mínimo y sin dependencias externas.
- Control de calidad en línea de producción: la variante Small v3 a 1024 px (0,6540 mAP@50) se integra en una pipeline C++20 sobre x86 para inspeccionar piezas en cinta transportadora a 21-30 FPS.
- Vigilancia perimetral en dispositivos edge: STVNet-Nano v3 FP16 con `mmap` permite arranque casi instantáneo en cámaras IP con SoC ARM, procesando flujo de vídeo a 640 px.
- Detección de objetos pequeños en imágenes aéreas o de dron: la variante de 1024 px está diseñada para escenas densas con objetos pequeños, adecuada para inventario de cultivos o conteo de ganado.
- Prototipado rápido en investigación: los pesos PyTorch (25 MB Nano, 76 MB Small) permiten fine-tuning sobre datasets propios para experimentar con destilación de conocimiento.
- Despliegue en entornos sin GPU ni contenedores pesados: la implementación C++20 sin OpenCV facilita la integración en sistemas embebidos con restricciones de dependencias y auditoría de código.
- Aplicaciones de visión en vehículos o robótica móvil: la latencia baja en CPU (42 FPS a 4 hilos) permite detección en tiempo real sin acelerador dedicado.

## Benchmarks y rendimiento

| Modelo / variante | Entrada | mAP@50 | mAP@50-95 | FPS (4 hilos) | FPS (16 hilos) | Tamano |
|---|---|---|---|---|---|---|
| STVNet-Small v3 (1024, INT8) | 1024 | 0,6545 | no disponible | no disponible | no disponible | 4,2 MB |
| STVNet-Small v3 (1024, FP32) | 1024 | 0,6540 | 0,3718 | no disponible | no disponible | 15 MB |
| STVNet-Small v3 (640, FP32) | 640 | no disponible | no disponible | 21,66 | 29,93 | 15 MB |
| STVNet-Nano v3 KD (640, FP32) | 640 | no disponible | no disponible | 42,69 | 52,64 | 4,4 MB |
| STVNet-Nano v3 KD (RTX GPU) | 640 | no disponible | no disponible | no disponible | 54,54 | 4,4 MB |

No se han publicado resultados de benchmarks comparativos con otros detectores (YOLO, RT-DETR, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todos los casos; los pesos van de 1,4 MB (Nano INT8) a 76 MB (Small PyTorch). Cabe en cualquier GPU consumer.
- GPU recomendadas: NVIDIA RTX (la model card reporta 54,54 FPS), Apple Silicon MPS. No requiere GPU dedicada.
- CPU: x86 Linux/Windows/macOS y ARM Raspberry Pi 5. La variante INT8 está optimizada para ARMv8.2 SDOT.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en iGPU; también en Raspberry Pi 5.
- Opciones de despliegue: runtime C++20 propio del proyecto, ONNX Runtime, PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector).
- Latencia y throughput: 42,69-52,64 FPS en CPU (Nano 640), 21,66-29,93 FPS (Small 640), 54,54 FPS en RTX. El formato `.stvm` reduce el tiempo de carga por `mmap`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP@50 | Licencia | Formatos |
|---|---|---|---|---|---|
| STVNet-Small v3 | 3,92 M | 640/1024 | 0,6540-0,6545 | STV-PRAL v2 (propietaria) | ONNX, PyTorch, `.stvm` |
| YOLOv8n (referencia) | no disponible en la informacion | 640 | no disponible en la informacion | AGPL-3.0 | ONNX, PyTorch |
| YOLOv5n (referencia) | no disponible en la informacion | 640 | no disponible en la informacion | GPL-3.0 | ONNX, PyTorch |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con YOLO u otros detectores. La comparativa anterior solo refleja categoría y licencia; los valores de mAP y parámetros de los modelos de referencia no están disponibles en la información.

## Limitaciones y advertencias

- Licencia propietaria STV-PRAL v2: es necesario revisar el texto completo (DOI 10.5281/zenodo.24698675) antes de cualquier uso comercial; no es una licencia open source estándar.
- No se han publicado métricas de sesgo ni evaluaciones de robustez frente a dominios distintos al dataset de entrenamiento.
- Riesgo de sobreajuste al dataset `SpaceTeknopoliVision-FirstDataset`; el rendimiento en escenas fuera de distribución (iluminación, ángulos, clases no vistas) es desconocido.
- El mAP@50-95 solo se reporta para Small v3 a 1024 (0,3718), lo que indica margen de mejora en localización precisa.
- El formato `.stvm` es propietario y requiere el runtime C++20 del proyecto; no es portable a otros frameworks sin conversión.
- El modelo es un detector de objetos, no un modelo de lenguaje: no soporta razonamiento, tool calling ni generación de texto.
- La documentación y etiquetas están en inglés y turco; no hay soporte declarado para otros idiomas.
- No se detalla la composición del dataset ni el número de imágenes de entrenamiento, lo que dificulta evaluar la cobertura de clases.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que implica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/denizzhansahin/SpaceTeknopoliVision
- Dataset: https://huggingface.co/datasets/denizzhansahin/SpaceTeknopoliVision-FirstDataset
- Demo Gradio: https://huggingface.co/spaces/denizzhansahin/SpaceTeknopoliVision
- Colección en Hugging Face: https://huggingface.co/collections/denizzhansahin/spaceteknopolivision-6b0d317569a986c8d1e3f600
- Repositorio GitHub: https://github.com/denizzhansahin/SpaceTeknopoliVision
- Portal del proyecto: https://vision.linksphere.tr
- Documentación de arquitectura: https://vision.linksphere.tr/architecture
- Benchmarks: https://vision.linksphere.tr/benchmarks
- Licencia (DOI): https://doi.org/10.5281/zenodo.24698675
- X (Twitter): https://x.com/spaceteknopoli
- YouTube: https://www.youtube.com/@SpaceTeknopoli
- Product Hunt: https://www.producthunt.com/products/spaceteknopolivision-reka-nisava
