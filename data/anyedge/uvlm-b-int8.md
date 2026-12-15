# AnyEdge/uVLM-b-INT8

## Resumen

uVLM-b-INT8 es un modelo de vision-lenguaje (VLM) de tipo image captioning desarrollado por AnyEdge, presentado en CVPR 2026 bajo el nombre de μVLM (micro-VLM). Con solo 29,0 millones de parámetros y un checkpoint INT8 de 29,69 MB, el modelo está diseñado específicamente para inferencia en micro-NPU y dispositivos embebidos, un nicho donde los VLM convencionales resultan inviables por tamaño y consumo.

La arquitectura combina un encoder visual OverMod con un decodificador AttSSM basado en Mamba (state-space model), lo que evita la complejidad cuadrática de la atención estándar y reduce el coste computacional en hardware limitado. El modelo genera descripciones de imágenes en inglés y se distribuye con un runtime propio (`_uvlm.so`) para Linux x86-64 con CPython 3.12.

Su relevancia radica en demostrar que un VLM de menos de 30 MB puede alcanzar métricas competitivas en COCO Karpathy test (CIDEr 118,13 con beam 5), ofreciendo una alternativa práctica para aplicaciones de visión en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder OverMod + decodificador AttSSM basado en Mamba (state-space model) |
| Parametros totales | 29,0 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (pesos con escalas en punto flotante y tensores selectos en mayor precisión) |
| Idiomas soportados | Inglés (en) |
| Licencia | uvlm-research-license-1.0 (license: other) |
| Formato de pesos | safetensors (checkpoint INT8 de 29,69 MB) |

## Arquitectura y entrenamiento

El modelo empareja un encoder visual denominado OverMod con un decodificador AttSSM basado en Mamba. El uso de un state-space model en lugar de un transformer de atención completa reduce el coste de decodificación y facilita el despliegue en micro-NPU. El checkpoint almacena pesos INT8 con escalas en punto flotante y algunos tensores en mayor precisión; el runtime descomprime los pesos según sea necesario durante la inferencia.

El entrenamiento se evalúa sobre COCO Karpathy test (5.000 imágenes frente a 25.010 captions humanos), con cuatro vistas de imagen por muestra. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla el proceso de cuantización más allá del formato final INT8.

## Capacidades

- Generación de descripciones de imágenes (image captioning) en inglés.
- Procesamiento de múltiples vistas de una misma imagen (cuatro vistas en la configuración de evaluación).
- Decodificación con búsqueda por haz (beam search) configurable: beam 3 y beam 5 documentados.
- Inferencia en CPU y en GPU CUDA (BF16) mediante el script `caption.py`.
- Ejecución en dispositivos embebidos y micro-NPU gracias al runtime propio `_uvlm.so`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni visión más allá del captioning.

## Casos de uso

- Descripción automática de imágenes en dispositivos IoT: el modelo cabe en 29,69 MB y puede ejecutarse en micro-NPU o CPU, lo que permite generar captions localmente sin conexión a la nube en cámaras inteligentes o sensores visuales.
- Accesibilidad para personas con discapacidad visual: integrado en gafas o dispositivos portátiles, el modelo describe escenas en tiempo real con un coste computacional mínimo.
- Indexado y etiquetado de imágenes en repositorios locales: procesar lotes de fotografías en un servidor sin GPU para generar metadatos textuales que alimenten motores de búsqueda.
- Moderación de contenido visual en el borde: generar descripciones de imágenes subidas por usuarios en un dispositivo intermedio antes de decidir si requieren revisión humana.
- Monitorización de flotas o cámaras de tráfico: el modelo puede describir escenas de tráfico (como muestra el ejemplo de COCO 210273 con autobuses y coches) en hardware de bajo consumo.
- Prototipado de pipelines de visión en investigación: al ser un modelo pequeño con licencia de investigación, sirve como baseline reproducible para experimentos de captioning en entornos con recursos limitados.
- Educación y demostraciones en aula: el modelo se ejecuta en CPU con dependencias mínimas (PyTorch, numpy, Pillow, safetensors), lo que facilita su uso en entornos docentes sin GPU.

## Benchmarks y rendimiento

Resultados en COCO Karpathy test (5.000 imágenes, 25.010 captions de referencia, puntuaciones escaladas por 100):

| Decodificación | BLEU-1 | BLEU-4 | METEOR | SPICE | CIDEr |
|---|---:|---:|---:|---:|---:|
| Beam 3 | 78,33 | 36,62 | 27,38 | 20,83 | 118,00 |
| Beam 5 (por defecto) | 78,34 | 36,66 | 27,39 | 20,82 | 118,13 |

La model card compara cualitativamente con dos baselines: ConvNeXt V2 Pico + Transformer (decodificador de dos capas, INT8, beam 3) y NeuralTalk (VGG + LSTM, beam 1). No se proporcionan métricas numéricas de esos baselines en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint INT8 ocupa 29,69 MB; la inferencia completa cabe holgadamente en menos de 1 GB de memoria, incluso en CPU.
- GPU recomendadas: cualquier GPU CUDA con soporte BF16 para la regeneración del benchmark; para inferencia local basta CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU sin GPU.
- Opciones de despliegue: script `caption.py` con runtime propio `_uvlm.so` (Linux x86-64, glibc, CPython 3.12, probado en Ubuntu 22.04); PyTorch 2.7.0 con índice CUDA 12.8 o CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (CIDEr) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uVLM-b-INT8 | 29,0 M | No disponible | 118,13 (beam 5) | uvlm-research-license-1.0 | Hugging Face |
| ConvNeXt V2 Pico + Transformer (baseline) | No disponible | No disponible | No disponible | No disponible | No disponible |
| NeuralTalk (VGG + LSTM) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de métricas numéricas de los baselines en la información proporcionada; la comparación en la model card es cualitativa mediante ejemplos de captions.

## Limitaciones y advertencias

- El modelo solo genera captions en inglés; no soporta otros idiomas.
- La licencia uvlm-research-license-1.0 es de investigación: no se garantiza uso comercial sin revisar los términos del fichero LICENSE.
- El modelo está especializado exclusivamente en image captioning; no soporta diálogo, preguntas sobre la imagen ni razonamiento multi-paso.
- Riesgo de alucinación inherente a modelos generativos de texto: los ejemplos de la model card muestran errores de descripción (por ejemplo, confundir una silla con una mesa).
- La inferencia local requiere Linux x86-64 con glibc y CPython 3.12; no se documenta soporte para Windows, macOS ni otras arquitecturas.
- La longitud de contexto no está especificada, lo que limita la planificación de despliegues con captions largos.
- El pipeline `inference: false` en los metadatos indica que no se ofrece inferencia gestionada en Hugging Face; el despliegue debe hacerse localmente con el runtime proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/AnyEdge/uVLM-b-INT8
- Pesos: https://huggingface.co/AnyEdge/uVLM-b-INT8/resolve/main/uvlm-b-int8.safetensors
- Runtime: https://huggingface.co/AnyEdge/uVLM-b-INT8/resolve/main/_uvlm.so
- Paper (CVPR 2026): https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_mVLM_A_Vision_Language_Model_for_mNPUs_CVPR_2026_paper.pdf
- Licencia: https://huggingface.co/AnyEdge/uVLM-b-INT8/blob/main/LICENSE
- NeuralTalk (baseline): https://cs.stanford.edu/people/karpathy/neuraltalk/
- COCO 2014 validation images: https://s3.amazonaws.com/images.cocodataset.org/zips/val2014.zip
