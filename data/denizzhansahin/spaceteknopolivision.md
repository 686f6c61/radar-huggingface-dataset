# denizzhansahin/SpaceTeknopoliVision

## Resumen

SpaceTeknopoliVision v3, con nombre en clave "Reka Nišava", es un ecosistema de visión por computador orientado a detección de objetos, desarrollado por denizzhansahin y publicado en Hugging Face bajo el identificador `denizzhansahin/SpaceTeknopoliVision`. El proyecto agrupa una familia de modelos propietarios denominados STVNet (versiones v2 y v3), implementados en C++20 y PyTorch con el objetivo declarado de eliminar dependencias externas de visión clásica y funcionar desde GPUs NVIDIA RTX hasta una Raspberry Pi 5 física.

El paquete de pesos incluye 24 ficheros y seis modelos STVNet, con dos variantes principales: STVNet-Nano v3 (destilado por conocimiento, 2,2 MB en FP16 y 1,4 MB en INT8) y STVNet-Small v3 (modelo profesor, 7,5 MB en FP16 y 76 MB en PyTorch, con 3,92 M de parámetros). La orientación declarada es edge AI y agricultura, con soporte para inferencia en CPU ARM, ONNX Runtime y despliegue nativo mediante el formato `.stvm` con mapeo en memoria (`mmap`).

La relevancia del proyecto reside en su enfoque de despliegue en dispositivos de muy baja potencia: el modelo Small v3 en INT8 ocupa 4,2 MB y reporta 0,6545 mAP@50 a resolución 1024, mientras que el Nano v3 en FP32 alcanza 52,64 FPS con 16 hilos en CPU. No obstante, se trata de un proyecto con nula tracción en el hub (0 descargas, 0 likes) y con licencia propia no estándar, lo que condiciona su evaluación para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | STVNet (v2 y v3), red de detección de objetos propia; familia con variantes Nano y Small. No se detalla la topología interna (backbone, neck, cabeza) en la información disponible |
| Parámetros totales | 3,92 M (STVNet-Small v3, modelo profesor de 300 épocas). Para STVNet-Nano v3 no disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión); resoluciones de entrada soportadas: 640 y 1024 píxeles |
| Tipos de cuantización | FP32 (ONNX), INT8 (ONNX cuantizado), FP16 (formato `.stvm`) |
| Idiomas soportados | en, tr (etiquetas de la model card; al ser un detector de objetos, el concepto de idioma aplica a metadatos y documentación) |
| Licencia | STV-PRAL v2 (`stv-pral-v2`), licencia propia distinta de las licencias open source estándar; texto en https://doi.org/10.5281/zenodo.24698675 |
| Formato de pesos | ONNX (FP32 e INT8), PyTorch `.pt`, formato nativo `.stvm` (FP16 con `mmap`) |

## Arquitectura y entrenamiento

La información disponible describe STVNet como una arquitectura propia de detección de objetos, sin especificar capas, mecanismos de atención ni detalles del backbone. Se publican dos familias: STVNet-Nano v3, obtenida mediante destilación de conocimiento (knowledge distillation) a partir del modelo profesor, y STVNet-Small v3, entrenada durante 300 épocas según la model card. Los registros de entrenamiento por época (`results.csv`) están archivados en el directorio `metrics/` del repositorio.

El conjunto de datos asociado es `denizzhansahin/SpaceTeknopoliVision-FirstDataset`, referenciado como FirstDataset v3. La model card no detalla el número de imágenes, la composición de clases ni el dominio exacto de las anotaciones, más allá de la etiqueta temática `agriculture`. El proyecto declara entrenamiento en dispositivo sobre Raspberry Pi 5, aunque no se documenta en la información proporcionada qué parte del entrenamiento se ejecutó en ese hardware. Tampoco se mencionan técnicas de RLHF, DPO ni aumentos de datos concretos.

## Capacidades

- Detección de objetos en imágenes con resoluciones de entrada de 640 y 1024 píxeles.
- Inferencia en tiempo real en CPU y dispositivos edge: 52,64 FPS con 16 hilos y 42,69 FPS con 4 hilos para el Nano v3 FP32 a 640 píxeles.
- Cuantización INT8 para CPU ARMv8.2 con instrucciones SDOT, orientada a Raspberry Pi y dispositivos similares.
- Ejecución mediante ONNX Runtime y mediante el runtime nativo C++20 con formato `.stvm` y mapeo en memoria.
- Escenarios de objetos pequeños y densos a resolución 1024 (variantes `_1024`).
- Ajuste fino y aprendizaje por transferencia a partir de los pesos PyTorch (`.pt`) en el caso de Nano v3 (25 MB) y Small v3 (76 MB).
- Soporte declarado en GPUs NVIDIA RTX (54,54 FPS), servidores x86 Linux/Windows/macOS (52,64 FPS), Apple Silicon MPS y Raspberry Pi 5 física.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multimodales de texto: no aplica ni se documenta.

## Casos de uso

- Monitorización agrícola en campo con Raspberry Pi 5: el Nano v3 en formato `.stvm` (2,2 MB) o INT8 (1,4 MB) permite inferencia local sin conexión en dispositivos con mapeo en memoria, reduciendo latencia y consumo frente a enviar vídeo a la nube.
- Detección de plagas o frutos en cámaras trampa: la variante Small v3 a 1024 píxeles con 0,6545 mAP@50 en INT8 está orientada a escenas densas de objetos pequeños, adecuada para conteo en imágenes de alta resolución.
- Inspección visual en líneas de producción: con 42,69 FPS en 4 hilos sobre CPU, el Nano v3 en ONNX FP32 puede ejecutarse en un PC industrial sin GPU dedicada para detección en cinta transportadora.
- Sistemas embebidos con presupuesto de memoria mínimo: los pesos INT8 de 1,4 a 4,2 MB caben en microcontroladores de gama alta o SoCs con poca RAM, y el runtime C++20 sin dependencias de visión clásica simplifica la integración.
- Ajuste fino para un dominio vertical concreto: los checkpoints PyTorch de Nano v3 (25 MB) y Small v3 (76 MB, profesor con 3,92 M de parámetros) permiten reentrenar sobre datasets propios pequeños con recursos modestos.
- Procesamiento por lotes en servidor x86: el Small v3 a 1024 píxeles con 29,93 FPS en 16 hilos puede usarse en pipelines offline de anotación asistida o auditoría de imágenes archivadas.
- Investigación educativa en visión por computador: el ecosistema incluye código fuente en C++20, demo en Gradio Space y dataset público, lo que facilita reproducir el pipeline completo de entrenamiento, destilación y despliegue.

## Benchmarks y rendimiento

| Modelo | Formato | Resolución | mAP@50 | mAP@50-95 | Throughput CPU (4 hilos) | Throughput CPU (16 hilos) | Tamaño |
|---|---|---|---|---|---|---|---|
| STVNet-Nano v3 (KD) | ONNX FP32 | 640 | No disponible | No disponible | 42,69 FPS | 52,64 FPS | 4,4 MB |
| STVNet-Nano v3 (KD) | ONNX INT8 | 640 | No disponible | No disponible | No disponible | No disponible | 1,4 MB |
| STVNet-Nano v3 (KD) | `.stvm` FP16 | No disponible | No disponible | No disponible | No disponible | No disponible | 2,2 MB |
| STVNet-Small v3 | ONNX FP32 | 640 | No disponible | No disponible | 21,66 FPS | 29,93 FPS | 15 MB |
| STVNet-Small v3 | ONNX FP32 | 1024 | 0,6540 | 0,3718 | No disponible | No disponible | 15 MB |
| STVNet-Small v3 | ONNX INT8 | 1024 | 0,6545 | No disponible | No disponible | No disponible | 4,2 MB |

Rendimiento global declarado en la model card: 54,54 FPS en NVIDIA RTX y 52,64 FPS en servidores x86 Linux/Windows/macOS. No se especifican el modelo de GPU RTX, el procesador x86 ni el conjunto de validación empleado para las métricas mAP. No se han publicado resultados comparativos con otros detectores (YOLO, DETR, RT-DETR) en la información disponible.

## Requisitos de hardware

- Los pesos más ligeros (STVNet-Nano v3 INT8, 1,4 MB; `.stvm` FP16, 2,2 MB) están diseñados para caber en Raspberry Pi 5 y SoCs ARMv8.2 con SDOT.
- Las variantes de 1024 píxeles ocupan 1,5 MB (Nano INT8), 4,2 MB (Small INT8) y 15 MB (Small FP32), con requisitos de memoria de activaciones no documentados.
- La model card reporta 52,64 FPS con 16 hilos en CPU x86 y 54,54 FPS en NVIDIA RTX; no se detalla el modelo concreto de GPU ni de CPU.
- No se indican requisitos mínimos de VRAM. Por tamaño de pesos, cualquier GPU consumer moderna (RTX 3060 o superior) quedaría muy por encima de lo necesario, pero no hay cifras publicadas de VRAM ni de latencia en GPU.
- Opciones de despliegue documentadas: ONNX Runtime (FP32 e INT8), runtime nativo C++20 con formato `.stvm`, PyTorch para ajuste fino, y soporte declarado en Apple Silicon MPS.
- No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de detección de objetos.
- Existe una demo en Gradio Space y un portal web (`vision.linksphere.tr`) con secciones de arquitectura y benchmarks.

## Comparativa con modelos similares

| Aspecto | SpaceTeknopoliVision STVNet | Detectores edge genéricos (YOLO nano/small, familia YOLOv8/v11) | No disponible |
|---|---|---|---|
| Parámetros | 3,92 M (Small v3); Nano no disponible | Rangos similares en la gama nano/small, cifras exactas no disponibles en esta ficha | No disponible |
| Resolución de entrada | 640 y 1024 | Configurable, habitualmente 640 | No disponible |
| Rendimiento publicado | 0,6545 mAP@50 (Small v3 INT8, 1024) | No disponible en la información proporcionada | No disponible |
| Licencia | STV-PRAL v2, propia | AGPL-3.0 o licencias comerciales según variante | No disponible |
| Disponibilidad | Hugging Face, GitHub, demo Gradio, 0 descargas | Ampliamente disponible | No disponible |

La información proporcionada no incluye comparativas directas con otros detectores, por lo que no es posible establecer una comparación rigurosa de precisión o latencia frente a alternativas consolidadas. Los datos de esta tabla reflejan únicamente lo documentado en la model card y en los metadatos del hub.

## Limitaciones y advertencias

- Tracción nula en el hub: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación independiente por parte de la comunidad.
- Licencia STV-PRAL v2 propia: no es una licencia open source reconocida por la OSI; las condiciones de uso comercial deben consultarse en el texto enlazado (DOI 10.5281/zenodo.24698675) antes de cualquier despliegue en producción.
- Métricas incompletas: solo se publica mAP para dos variantes (Small v3 a 1024); no hay datos de precisión para el Nano v3, ni curvas precisión-recall, ni métricas por clase.
- Conjunto de validación no descrito: se desconoce el dataset exacto sobre el que se calcularon los 0,6545 mAP@50, lo que impide valorar la generalización.
- Sesgos y dominio: el enfoque declarado es agrícola y el dataset es único y propio; no hay evidencia de robustez frente a condiciones de iluminación, oclusión o dominios ajenos al entrenamiento.
- Riesgo de sobreajuste al dominio: con un único dataset de entrenamiento y un modelo profesor de 3,92 M de parámetros, la transferencia a otras tareas de detección no está garantizada.
- Documentación arquitectónica escasa: no se detalla la arquitectura interna de STVNet, lo que dificulta la auditoría técnica y la reproducibilidad.
- Ausencia de comparativas: no hay benchmarks frente a detectores estándar, por lo que las cifras de FPS y mAP no son directamente contrastables.
- Código y runtime C++20 propietarios: aunque hay repositorio en GitHub, la compatibilidad con herramientas estándar (TensorRT, OpenVINO) no está documentada.
- Etiquetas de idioma `en` y `tr` en los metadatos: no implican capacidades multilingües de un modelo de visión; solo afectan a la documentación y las clases del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/denizzhansahin/SpaceTeknopoliVision
- Dataset: https://huggingface.co/datasets/denizzhansahin/SpaceTeknopoliVision-FirstDataset
- Colección en Hugging Face: https://huggingface.co/collections/denizzhansahin/spaceteknopolivision-6b0d317569a986c8d1e3f600
- Demo en Gradio Space: https://huggingface.co/spaces/denizzhansahin/SpaceTeknopoliVision
- Portal del proyecto: https://vision.linksphere.tr
- Arquitectura: https://vision.linksphere.tr/architecture
- Benchmarks: https://vision.linksphere.tr/benchmarks
- Repositorio en GitHub: https://github.com/denizzhansahin/SpaceTeknopoliVision
- Licencia STV-PRAL v2 (DOI): https://doi.org/10.5281/zenodo.24698675
- Perfil en X: https://x.com/spaceteknopoli
- Canal de YouTube: https://www.youtube.com/@SpaceTeknopoli
- Ficha en Product Hunt: https://www.producthunt.com/products/spaceteknopolivision-reka-nisava
