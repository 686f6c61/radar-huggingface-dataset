# cstr/sam2.1-hiera-tiny-GGUF

## Resumen

SAM 2.1 Hiera-tiny en formato GGUF es una conversión del modelo de segmentación de imágenes Segment Anything Model 2.1 de Meta, en su variante más pequeña basada en el backbone Hiera. El modelo original resuelve la segmentación de imágenes y vídeo a partir de indicaciones (prompts) de puntos o cajas, y esta conversión lo adapta al motor ggml de CrispEmbed para su uso en CPU sin dependencias de PyTorch. El repositorio lo publica el usuario cstr y redistribuye los pesos originales bajo licencia Apache-2.0.

El modelo cuenta con 31.306.244 parámetros (aproximadamente 31 millones) y un tamaño de repo de 0,2 GB. La conversión elimina las partes de memoria de vídeo de SAM 2 y se centra exclusivamente en la segmentación de una sola imagen con prompts de punto y caja. Incluye 296 tensores y dos precisiones publicadas: F16 (62,9 MB) y F32 (125 MB).

Su relevancia actual radica en que permite ejecutar un modelo de segmentación de referencia en entornos ligeros con ggml, útil para aplicaciones de edición de imagen, anotación automática o pipelines de visión por computador que necesitan segmentación interactiva sin GPU dedicada ni stack de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer jerárquico Hiera (encoder de imagen) con FPN y decodificador de máscaras de SAM 2 |
| Parametros totales | 31.306.244 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | F16 (recomendado), F32; Q8_0 medido pero no publicado; Q4_K no utilizable |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (296 tensores) |

## Arquitectura y entrenamiento

El modelo es una conversión del SAM 2.1 Hiera-tiny original de Meta. La arquitectura corresponde al encoder de imagen Hiera (un transformer jerárquico), una red piramidal de características (FPN) y el decodificador de máscaras de SAM 2, que genera máscaras a partir de prompts de punto o caja. La conversión a GGUF mantiene los pesos sin cambios y solo altera el formato: el redimensionado bicúbico de la posición de embedding del tronco se almacena como una matriz de remuestreo de 256×7, de modo que el runtime no necesita código bicúbico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card de esta conversión no detalla el entrenamiento del modelo original. La verificación de la conversión se realizó con la herramienta `test-sam2-diff` de CrispEmbed contra PyTorch 2.7 en CPU, sobre una foto de 1749×1155 con una caja, cuatro puntos de objeto y un punto de fondo: coseno de 1.000000 en todas las etapas (patch embedding, los 12 bloques Hiera, FPN, las tres entradas del decodificador y los logits de máscara), con una diferencia máxima de 3,6e-5 en los logits y 25 de 25 comprobaciones superadas. La versión F16 se considera sin pérdida frente a F32 (coseno del encoder ≥ 0,999999, logits 1.000000, máscaras idénticas).

## Capacidades

- Segmentación de imágenes individuales a partir de prompts de punto y de caja.
- Generación de máscaras de objetos (pipeline `mask-generation`).
- Integración con el motor ggml de CrispEmbed mediante la API C `crispembed_sam2_*`.
- Uso como proveedor de máscaras `sam` en CrispMesh.
- Ejecución en CPU sin dependencias de PyTorch.
- No incluye las partes de memoria de vídeo de SAM 2 (segmentación de vídeo no soportada en esta conversión).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Anotación automática de imágenes: el modelo genera máscaras precisas a partir de un punto o una caja sobre el objeto de interés, lo que acelera el etiquetado en herramientas de anotación sin necesidad de GPU.
- Edición de imagen asistida: permite seleccionar objetos con un clic o una caja para aplicar recortes, rellenos o filtros localizados en aplicaciones de escritorio con CPU.
- Segmentación interactiva en aplicaciones web ligeras: al ejecutarse con ggml en CPU, puede integrarse en servicios sin stack de PyTorch, reduciendo el peso de las dependencias.
- Preprocesado en pipelines de visión por computador: genera máscaras de objetos que alimentan etapas posteriores de clasificación, detección o seguimiento en imágenes estáticas.
- Herramientas de accesibilidad: selección de regiones de una imagen mediante indicaciones simples para usuarios con dificultades motoras.
- Integración en CrispMesh: uso como proveedor de máscaras `sam` para flujos de trabajo de malla y segmentación dentro de ese ecosistema.
- Prototipado e investigación: validación de algoritmos de segmentación en entornos con recursos limitados gracias al tamaño reducido del modelo (62,9 MB en F16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de verificación de la conversión frente a PyTorch (coseno 1.000000 en todas las etapas, diferencia máxima de 3,6e-5 en logits de máscara, 25 de 25 comprobaciones superadas) y una caída de IoU a 0,9895 en una de las cuatro salidas de máscara con Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el modelo F16 ocupa 62,9 MB de pesos, por lo que la memoria necesaria es mínima.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente para los pesos; no se requieren A100 ni H100.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, e incluso iGPU) y en CPU.
- Opciones de despliegue: motor ggml de CrispEmbed (API C `crispembed_sam2_*`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 2.1 Hiera-tiny (GGUF, este repo) | 31,3 M | no aplica | GGUF (F16/F32) | Apache-2.0 | Hugging Face (cstr) |
| SAM 2.1 Hiera-tiny (original, PyTorch) | 31,3 M | no aplica | PyTorch | Apache-2.0 | GitHub facebookresearch/sam2 |
| SAM 2.1 Hiera-tiny (ONNX) | 31,3 M | no aplica | ONNX | Apache-2.0 | Hugging Face (cstr/sam2.1-hiera-tiny-ONNX) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión no incluye las partes de memoria de vídeo de SAM 2; no es apta para segmentación de vídeo.
- Solo soporta segmentación de una sola imagen con prompts de punto y caja.
- Q4_K no es utilizable para este modelo según la model card; Q8_0 degrada una de las cuatro salidas de máscara (IoU 0,9895 frente a PyTorch).
- Se recomienda comparar contra PyTorch en CPU, no en el backend MPS de Apple: PyTorch 2.7 en MPS calcula incorrectamente el `max_pool2d` con stride en el encoder Hiera.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la model card; al ser un modelo de segmentación, los errores se manifiestan como máscaras imprecisas, no como texto inventado.
- Licencia Apache-2.0 permite uso comercial, pero los pesos originales son Copyright Meta Platforms, Inc. y afiliados; la conversión solo cambia el formato.
- No se dispone de información sobre idiomas ni sobre limitaciones de contexto, al no ser un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/sam2.1-hiera-tiny-GGUF
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Repositorio original SAM 2: https://github.com/facebookresearch/sam2
- CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- CrispMesh: https://github.com/CrispStrobe/CrispMesh
- Exportación ONNX: https://huggingface.co/cstr/sam2.1-hiera-tiny-ONNX
