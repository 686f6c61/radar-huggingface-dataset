# ai-babai/sam3-text-onnx

## Resumen

SAM 3 es el modelo de segmentación de imagen de Meta presentado como sucesor de SAM 2, que añade la capacidad de segmentar por concepto textual: en lugar de dar puntos o cajas como prompt, se le pasa una imagen y una etiqueta como "cat" y devuelve máscaras, cajas y puntuaciones de todas las instancias de ese concepto. `ai-babai/sam3-text-onnx` es un empaquetado en ONNX con cuantización Q4 de los tres grafos necesarios (codificador visual, codificador de texto y decodificador de prompts) para ejecutarlo en el navegador mediante Transformers.js y WebGPU.

El paquete no entrena ni modifica el modelo: es un artefacto de despliegue que permite cargar todo el pipeline de SAM 3 desde un único ID de modelo en JavaScript, sin necesidad de Python ni de servidores de inferencia. Los tres grafos suman 772 777 814 bytes y el repositorio completo ocupa 1,5 GB.

Es relevante para desarrolladores que quieran integrar segmentación guiada por texto en aplicaciones web con privacidad por diseño (la imagen no sale del navegador) y para quien necesite un formato portable y verificado contra la implementación de referencia en FP32 de Python. La exportación fue validada con Chromium WebGPU frente a Python FP32, con una IoU de máscara mínima de 0,99575 en las detecciones comprobadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3 (Meta): codificador visual, codificador de texto y decodificador de prompts, exportados como tres grafos ONNX independientes |
| Parametros totales | no disponible (los tres grafos ONNX suman 772 777 814 bytes en Q4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la secuencia de texto se rellena o trunca a 32 tokens; la imagen se redimensiona a 1008 × 1008) |
| Tipos de cuantizacion | Q4 (sufijo `_q4` en los tres grafos); el modelo base `facebook/sam3` está referenciado como `base_model:quantized` |
| Idiomas soportados | no disponible (las etiquetas de concepto se procesan con el tokenizador de SAM 3; la model card no documenta cobertura lingüística) |
| Licencia | SAM License (`license: other`, `license_name: sam-license`), heredada de `facebook/sam3` |
| Formato de pesos | ONNX (tres grafos: `vision_encoder_q4.onnx`, `text_encoder_q4.onnx`, `prompt_decoder_q4.onnx`) |

## Arquitectura y entrenamiento

El paquete reproduce la arquitectura de SAM 3 de Meta en tres etapas desacopladas. El codificador visual recibe `pixel_values` en float32 con resolución 1008 × 1008 y emite tres niveles de características float32. El codificador de texto recibe `input_ids` y `attention_mask` int64 de 32 tokens y produce características de texto float32. El decodificador de prompts combina los tres niveles visuales, las características de texto y la máscara de atención para devolver logits de máscara, cajas XYXY normalizadas, logits de detección, logits de presencia y logits de máscara semántica.

El preprocesado estira la imagen a 1008 × 1008, reescala a [0, 1] y normaliza con media y desviación típica de 0,5 por canal. La puntuación de instancia es el producto de la sigmoid del logit de detección por la sigmoid del logit de presencia. No se documentan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO: eso corresponde a la model card original de Meta, no a este empaquetado.

La innovación técnica de este artefacto es la exportación reproducible: dos exportaciones independientes con las herramientas fijadas produjeron el mismo SHA-256 para cada grafo, y el recetario `EXPORT.md` incluye el script, las dependencias y una comprobación contra máscaras FP32 de Python. El diseño de tres grafos se inspira en el exportador de Card Anvil y en la interfaz y parámetros Q4 documentados por tepirale.

## Capacidades

- Segmentación guiada por texto: dada una imagen y una etiqueta de concepto (por ejemplo `cat`), devuelve máscaras, cajas delimitadoras en píxeles (XYXY) y puntuaciones por instancia.
- Segmentación multi-instancia: detecta varias apariciones del mismo concepto en una imagen; la validación reporta dos gatos, cero aviones y un camión en las imágenes de prueba.
- Generación de máscaras semánticas: el decodificador emite logits de máscara semántica además de las máscaras de instancia.
- Umbralización configurable: `threshold` para detección y `mask_threshold` para la máscara, ambos a 0,5 en el ejemplo de la model card.
- Ejecución en navegador: soporte de Transformers.js con `Sam3Model` y `Sam3Processor`, con `device: 'webgpu'` y `dtype: 'q4'`.
- Post-procesado integrado en el procesador: `post_process_instance_segmentation` devuelve máscaras, cajas y puntuaciones listas para consumir.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni generación de texto: es un modelo de visión especializado en segmentación.

## Casos de uso

- Anotación asistida de datasets: el modelo propone máscaras para un concepto concreto sobre lotes de imágenes y un revisor humano solo corrige; la salida incluye cajas y puntuaciones para priorizar la revisión.
- Edición de imágenes en el navegador: una herramienta web puede seleccionar un objeto por nombre ("perro", "coche") y aplicar recortes o rellenos sin enviar la imagen a un servidor, gracias a la ejecución con WebGPU y Transformers.js.
- Moderación de contenido visual: detectar y localizar instancias de conceptos prohibidos en imágenes subidas por usuarios, usando las puntuaciones de detección y presencia para fijar umbrales.
- Análisis de inventario y estanterías: contar y localizar productos de una categoría en fotos de tienda o almacén, aprovechando la segmentación multi-instancia.
- Investigación en visión por computador: generar máscaras de referencia rápidas en el navegador para prototipar pipelines antes de pasar a la implementación completa en Python.
- Automatización de flujos de diseño gráfico: aislar sujetos por concepto para composiciones, miniaturas o fondos transparentes dentro de una aplicación web.
- Docencia y demos interactivas: mostrar en una página estática cómo funciona la segmentación por concepto sin infraestructura de servidor, con el modelo cargado desde un ID de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una validación funcional: en dos imágenes, Chromium WebGPU y Python FP32 devolvieron dos gatos, cero aviones y un camión con umbrales de detección y máscara de 0,5; en las tres detecciones, la IoU de máscara mínima fue 0,99575 y la mayor diferencia de coordenadas de caja fue de 1,65 píxeles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los tres grafos Q4 suman 772 777 814 bytes, por lo que los pesos ocupan aproximadamente 0,77 GB y el consumo real dependerá de las activaciones a 1008 × 1008.
- GPU recomendadas: no disponible. El ejemplo oficial usa WebGPU en Chromium, lo que en la práctica requiere un navegador con soporte WebGPU y una GPU compatible (integradas recientes y dedicadas).
- GPU de consumo: no hay lista de modelos verificados en la información disponible; el tamaño de pesos Q4 sugiere que puede caber en GPUs de consumo con WebGPU, pero no se confirma.
- Opciones de despliegue: Transformers.js con `@huggingface/transformers`, `Sam3Model` y `Sam3Processor`, `device: 'webgpu'` y `dtype: 'q4'`. No se documentan otras rutas (vLLM, llama.cpp, Ollama, TGI) para este paquete ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ai-babai/sam3-text-onnx` | no disponible (772 777 814 bytes en Q4) | Imagen 1008 × 1008; texto 32 tokens | Segmentación por concepto textual en ONNX/Transformers.js | SAM License | Hugging Face, 62 descargas, 1 like |
| `facebook/sam3` | no disponible | no disponible | Segmentación por concepto textual (modelo base) | SAM License | Hugging Face |
| `facebook/sam2` | no disponible | no disponible | Segmentación de vídeo e imagen con prompts de punto/caja | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros comparables para establecer una comparación cuantitativa con alternativas; la comparativa se limita a formato, tarea y licencia.

## Limitaciones y advertencias

- Licencia SAM License: no es una licencia de código abierto estándar; hay que revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- El paquete es solo un artefacto de exportación: no aporta mejoras de precisión sobre `facebook/sam3`; las diferencias frente a FP32 son las de la cuantización Q4 (IoU mínima de 0,99575 en la validación reportada).
- La validación es muy limitada: dos imágenes y tres detecciones; no hay evidencia de comportamiento en dominios difíciles (oclusión, objetos pequeños, imágenes médicas o satelitales).
- La entrada de texto se trunca a 32 tokens, lo que restringe la longitud de las etiquetas de concepto.
- La imagen se estira a 1008 × 1008 sin preservar la relación de aspecto, lo que puede distorsionar objetos muy alargados.
- No se documentan sesgos conocidos ni cobertura lingüística; el tokenizador puede comportarse de forma desigual con etiquetas en idiomas distintos del inglés.
- Riesgo de alucinación de instancias: como todo detector, puede producir detecciones falsas por encima del umbral; conviene calibrar `threshold` y `mask_threshold` por dominio.
- Requiere una versión de Transformers.js con soporte de `Sam3Model` y `Sam3Processor` y un navegador con WebGPU; no se garantiza funcionamiento en entornos sin WebGPU.
- El repositorio tiene muy poca adopción (62 descargas, 1 like) y fue creado y actualizado en diciembre de 2026; no hay historial de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/sam3-text-onnx
- Modelo base: https://huggingface.co/facebook/sam3
- Checkpoint de origen citado: https://huggingface.co/facebook/sam3/tree/3c879f39826c281e95690f02c7821c4de09afae7
- Recetario de exportación: `EXPORT.md` en el repositorio
- Resultados de validación: `validation/webgpu.json` en el repositorio
- Paquete anterior con los grafos originales de tepirale: https://huggingface.co/ai-babai/sam3-text-onnx/tree/f6a3569a29b986efe6bfe396a46d8638f27099d2
- Atribuciones: `NOTICE` en el repositorio
- Licencia: `LICENSE` en el repositorio
- Perfil del autor: https://huggingface.co/ai-babai
