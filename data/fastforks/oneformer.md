# fastforks/oneformer

## Resumen

OneFormer es un modelo de segmentacion de imagenes presentado por Jain et al. en 2023 que unifica segmentacion semantica, de instancias y panoptica en una unica arquitectura de tipo Mask2Former condicionada por un token de tarea. Este repositorio concreto, publicado por el usuario fastforks, no aloja pesos: es una model card que describe y verifica el checkpoint `shi-labs/oneformer_ade20k_swin_large` mediante hashes SHA-256 y lo ejecuta con la libreria fastforks para la tarea semantica sobre ADE20K (150 clases).

El modelo emplea un backbone Swin Large con un decodificador de mascaras y un modulo de consultas condicionado por la tarea. Su relevancia practica estriba en que permite obtener segmentacion densa de alta calidad con un unico checkpoint, y en que la implementacion de fastforks reduce el coste de inferencia hasta 5x frente al codigo original (41,2 ms frente a 205 ms en fp16 a 1024x2048) y rebaja la memoria pico de 7395 MiB a 798 MiB en el backend de kernels.

Es una opcion interesante para desarrolladores que necesitan segmentacion semantica de imagenes de alta resolucion en GPUs de consumo, con licencia MIT en los pesos y soporte de backends portable y kernels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de segmentacion tipo Mask2Former con backbone Swin Large y token de tarea |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de cualquier H x W >= 1, redimensionada o con padding interna) |
| Tipos de cuantizacion | fp16 y fp32 (segun la informacion disponible); no se documentan cuantizaciones de 8 o 4 bits |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT en los pesos; Apache-2.0 en el codigo original |
| Formato de pesos | PyTorch (`pytorch_model.bin`) mas `config.json`; los pesos no se alojan en este repo |

## Arquitectura y entrenamiento

OneFormer sigue el diseno de Mask2Former: un backbone Swin Transformer extrae caracteristicas multiescala y un decodificador de transformer con consultas de objeto produce mascaras y etiquetas de clase. La innovacion clave es la condicionacion por token de tarea: el modelo recibe un token que indica si la tarea es semantica, de instancias o panoptica, lo que permite un unico conjunto de pesos para las tres tareas en lugar de entrenar modelos separados. En este repositorio se ejecuta la variante semantica sobre ADE20K.

El entrenamiento original utiliza ImageNet-21k / ImageNet-22k (release completa de fall 2011) para el pretraining del backbone y ADE20K SceneParsing (150 clases) para el ajuste. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo discriminativo de vision. La implementacion de fastforks anade backends optimizados (`portable` y `kernels`) con paridad numerica verificada frente al codigo original (error maximo absoluto <= 0,002 en CPU float32 y error medio <= 0,001 en GPU float16).

## Capacidades

- Segmentacion semantica densa por pixel sobre 150 clases de ADE20K.
- Salida de logits por pixel (con `logits=True`) o etiquetas de clase tras argmax.
- Entrada de una unica imagen RGB de cualquier resolucion H x W >= 1, con redimensionado o padding interno.
- Soporte de las tareas semantica, de instancias y panoptica en el modelo base (en este repo se ejecuta la semantica).
- Backends de ejecucion `portable` y `kernels`, con soporte de `torch.compile` y exportacion a TensorRT/ONNX.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo exclusivamente visual).

## Casos de uso

- Segmentacion de escenas en pipelines de vision por computador: el modelo etiqueta cada pixel con una de las 150 clases de ADE20K, adecuado para preprocesar imagenes antes de tareas de deteccion o analisis.
- Analisis de imagenes aereas o de satelite de alta resolucion: gracias a su soporte de entradas de hasta 1988x2880 (probado en fp16) y a la baja memoria pico del backend de kernels, puede procesar imagenes grandes sin trocear en exceso.
- Automatizacion de anotacion de datasets: generar mascaras semanticas preliminares que luego revisa un etiquetador humano, reduciendo el coste de creacion de ground truth.
- Edicion de imagenes y efectos por region: usar las mascaras por clase para aplicar cambios selectivos (cielo, vegetacion, edificios) en herramientas de retoque.
- Sistemas de conduccion o robotica en entornos simulados: segmentar la escena para identificar carretera, vehiculos, peatones y vegetacion con latencias de 24,5 ms a 480x640 en el backend de kernels.
- Monitorizacion de espacios urbanos: clasificar regiones de imagenes de camaras fijas (calles, parques, edificios) para analisis de ocupacion o mantenimiento.
- Despliegue en GPU de consumo para prototipado: con 798 MiB de memoria pico en kernels a 1024x2048, cabe en GPUs como la RTX 5060 Ti 16 GB y permite iterar sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados de precision en ADE20K val (cada 40a imagen, mIoU / aAcc %):

| Variante | Dataset | original fp32 | original fp16 | portable | portable fp32 | kernels | portable + torch.compile |
|---|---|---|---|---|---|---|---|
| oneformer-swinl-ade20k | ADE20K val, cada 4a imagen | 54,49 / 85,06 | 54,26 / 85,05 | 54,37 / 85,05 | 54,46 / 85,05 | 54,38 / 85,14 | no disponible |
| oneformer-swinl-ade20k | ADE20K val (50 imagenes), 1024x2048 fijo | no disponible | no disponible | 50,54 / 88,27 | no disponible | 50,11 / 88,25 | no disponible |

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120; tiempos en ms, memoria en MiB asignada / reservada):

| Entrada | original fp32 | original fp16 | portable | kernels | torch.compile | TensorRT fp16 |
|---|---|---|---|---|---|---|
| 1024x2048 | 307 ms | 205 ms (7395 / 7792) | 137 ms (1765 / 1896) | 41,2 ms (798 / 886) | 182 ms (2372 / 2426) | 83,3 ms (4524 / 4576) |

Rendimiento a resoluciones fijas (portable / kernels):

| Resolucion | portable | kernels |
|---|---|---|
| 480x640 | 83,1 ms / 1012 / 1260 | 24,5 ms / 728 / 792 |
| 720x1280 | 113,7 ms / 1223 / 1662 | 33,3 ms / 826 / 1144 |
| 1080x1920 | 124,0 ms / 1762 / 2266 | 36,8 ms / 805 / 928 |
| 12 MP 3000x4000 | 219,7 ms / 6675 / 7048 | 142,3 ms / 6622 / 6940 |

Arranque y primera llamada a 512x512: carga de 5,08 s (original), 2,94 s (portable), 2,97 s (kernels); primera llamada de 0,81 s (original), 0,27 s (portable), 0,18 s (kernels). La preparacion de `torch.compile` cuesta 85,8 s y la de ONNX + engine de TensorRT 140 s.

## Requisitos de hardware

- VRAM estimada para inferencia: 798 MiB pico asignados en kernels a 1024x2048; 1765 MiB en portable a la misma resolucion; 4524 MiB en TensorRT fp16; 6675 MiB a 12 MP en portable.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU NVIDIA con soporte CUDA y sm_120 o inferior deberia funcionar. No se documentan resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con margen amplio en fp16 usando el backend de kernels (menos de 1 GiB a 1024x2048).
- Opciones de despliegue: fastforks con backends `portable` y `kernels`, `torch.compile`, exportacion a ONNX y TensorRT fp16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM).
- Latencia y throughput: 41,2 ms por imagen a 1024x2048 en kernels (5x mas rapido que el original fp16 y 3,3x que portable); 24,5 ms a 480x640. No se documenta throughput en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneFormer (Swin-L, ADE20K) via fastforks | no disponible | imagen de cualquier H x W; probado hasta 1988x2880 | 54,38 mIoU en ADE20K val (kernels) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (`shi-labs/oneformer_ade20k_swin_large`) y repo fastforks |
| Mask2Former (Swin-L, ADE20K) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (repo original de Facebook) |
| SegFormer (ADE20K) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (repo original de NVIDIA) |

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos de segmentacion, por lo que la comparativa se limita a senalar la existencia de alternativas de la misma categoria (Mask2Former, del que OneFormer deriva, y SegFormer como enfoque mas ligero) sin cifras verificables.

## Limitaciones y advertencias

- Es un modelo de segmentacion semantica de 150 clases fijas (ADE20K); no reconoce clases fuera de ese vocabulario.
- El repositorio no aloja pesos: requiere descargar el checkpoint desde `shi-labs/oneformer_ade20k_swin_large` y verificar los SHA-256 indicados.
- Riesgo de alucinacion entendido como asignacion erronea de clases en regiones ambiguas o mal segmentadas; la mIoU rondando 54% en ADE20K val implica errores frecuentes en clases poco representadas.
- La precision medida en un subconjunto (cada 4a imagen de validacion) puede no ser representativa del conjunto completo.
- La licencia MIT en los pesos permite uso comercial, pero la model card advierte de que el paquete original es de uso de investigacion y recomienda revisar las condiciones antes de otros usos.
- Los benchmarks se limitan a una unica GPU (RTX 5060 Ti 16 GB, sm_120) y a versiones concretas de torch (2.14.1+cu130) y fastforks; el rendimiento en otras arquitecturas no esta verificado.
- No se documentan sesgos demograficos ni de contenido del dataset ADE20K/ImageNet, pero al tratarse de datos de escenas interiores y exteriores es esperable un sesgo hacia escenas comunes en dichos datasets.
- Los resultados de TensorRT requieren 140 s de construccion de engine, lo que puede no ser rentable en cargas de trabajo con pocas peticiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/oneformer
- Pesos originales: https://huggingface.co/shi-labs/oneformer_ade20k_swin_large
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernel-libs
- Codigo original de transformers (commit c4c4605f9618): https://github.com/huggingface/transformers
- Documentacion de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Configuracion del modelo (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/oneformer/card.toml
- Model card original: https://huggingface.co/shi-labs/oneformer_ade20k_swin_large/blob/4a5bac8e64f82681a12db2e151a4c2f4ce6092b2/README.md
