# alexwang24/dinov2-small-w8-web

## Resumen

DINOv2-small-w8-web es una variante cuantizada del modelo de extracción de características visuales DINOv2-small de Meta AI, publicada por el usuario alexwang24. Se trata de un ViT-S/14 (Vision Transformer small con parches de 14x14) exportado a formato ONNX y modificado para almacenar sus pesos MatMul en int8 simétrico, con el objetivo de reducir el tamaño de descarga de 88,5 MB a 26,2 MB sin alterar el coste computacional en inferencia.

La particularidad técnica del modelo es que la cuantización solo afecta al almacenamiento: los nodos constantes de conversión (Cast, Mul, Reshape) se pliegan de nuevo a fp32 al crear la sesión de ONNX Runtime, de modo que el cálculo efectivo es idéntico al del modelo fp32 original. Esto lo diferencia de las cuantizaciones int8 convencionales, que sí operan en precisión reducida y degradan la calidad de los embeddings.

El modelo está pensado para ejecutarse en el navegador mediante WebAssembly y WebGPU, y se usa en producción en la aplicación Afterlux para agrupar fotos del mismo momento. Su relevancia radica en demostrar que es posible reducir drásticamente el peso de descarga de un modelo de visión sin sacrificar fidelidad de embeddings ni velocidad de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14), exportado a ONNX |
| Parametros totales | no disponible (el modelo base DINOv2-small tiene aproximadamente 22 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1×3×224×224) |
| Tipos de cuantizacion | Pesos MatMul en int8 simétrico con escala fp32 por bloque de 64 filas por columna de salida; patch embedding, embeddings posicionales, normas y sesgos en fp32 |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 (licencia de DINOv2) |
| Formato de pesos | ONNX (`dinov2-small-w8b64.onnx`, 26,2 MB frente a 88,5 MB en fp32) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer ViT-S/14 derivado de facebook/dinov2-small de Meta AI, que emplea atención global estándar sobre parches de imagen de 14x14 píxeles y produce un embedding CLS de la imagen completa. La exportación a ONNX proviene de onnx-community/dinov2-small en el commit `8b1f705a3a7f6f062f6bdd21986c1583d3ef105d` (fichero `onnx/model.onnx`).

La modificación introducida por el autor afecta únicamente a los 72 pesos MatMul del modelo, que se almacenan en int8 simétrico con una escala fp32 por cada bloque de 64 filas por columna de salida, reconstruidos mediante nodos constantes Cast → Mul → Reshape. El plegado de constantes de ONNX Runtime revierte estos nodos a fp32 al construir la sesión, por lo que el cómputo es el del modelo fp32 original. No se ha realizado un entrenamiento adicional ni un proceso de cuantización con calibración: la precisión de los pesos se recupera íntegramente antes de la inferencia. Los detalles del entrenamiento original (número de tokens, composición del dataset, uso de autosupervisión DINO/iBOT) corresponden a la model card de DINOv2 y no se reproducen en esta información.

## Capacidades

- Extracción de características visuales: genera un embedding CLS por imagen a partir de entradas de 1×3×224×224 con normalización ImageNet.
- Salida `last_hidden_state`, cuya primera fila corresponde al token CLS.
- Similitud semántica entre imágenes mediante coseno de embeddings (usada para agrupar fotos del mismo momento).
- Ejecución en navegador mediante ONNX Runtime con backend WebAssembly y WebGPU.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.
- Sin capacidades multilingües ni de audio.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Agrupación de fotos por momento: el modelo calcula el embedding CLS de cada imagen y permite agrupar fotografías tomadas en la misma sesión comparando similitudes de coseno, tal como hace Afterlux en producción.
- Búsqueda visual en el navegador: al ejecutarse con WebGPU/WebAssembly, permite indexar y consultar imágenes localmente sin enviar datos a un servidor, útil en aplicaciones de gestión de fotos personales.
- Deduplicación de imágenes: la alta fidelidad de los embeddings (coseno mínimo de 0,9993 frente al modelo fp32) permite detectar duplicados y near-duplicates con umbrales fiables.
- Clasificación zero-shot mediante prototipos: los embeddings pueden compararse con vectores medios de clases para etiquetar imágenes sin reentrenamiento.
- Extracción de características para pipelines de recuperación (retrieval) de imágenes en aplicaciones web de bajo consumo.
- Preprocesamiento ligero en el cliente: al reducir la descarga a 26,2 MB, es viable cargar el modelo en dispositivos con ancho de banda limitado o en aplicaciones PWA.
- Filtrado y curación automática de fotos: selección de las mejores tomas de una ráfaga descartando imágenes redundantes mediante similitud de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta métricas de fidelidad frente al modelo fp32:

| Metrica | Resultado |
|---|---|
| Coseno mínimo por imagen (CLS) frente a fp32 | ≥ 0,9993 (sobre 1.805 fotos) |
| Desviación de cosenos por pares (percentil 99) | 0,0068 |
| Desviación de cosenos por pares en int8 convencional del mismo export | ≈ 0,05 |
| Tamaño del fichero | 26,2 MB (frente a 88,5 MB en fp32) |

## Requisitos de hardware

- Inferencia en navegador mediante ONNX Runtime con backend WebAssembly o WebGPU; no requiere GPU dedicada.
- El modelo se ejecuta con el mismo coste computacional que el fp32 original, ya que los pesos se reconstruyen a fp32 al crear la sesión.
- Cabe en cualquier dispositivo con capacidad para ejecutar ONNX Runtime en el navegador; el tamaño de descarga es de 26,2 MB.
- No se especifican latencias ni throughput concretos en la información disponible.
- Opciones de despliegue: ONNX Runtime (WebAssembly, WebGPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión ONNX de este tipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| alexwang24/dinov2-small-w8-web | no disponible (base ≈22 M) | 224×224 | ONNX int8 (26,2 MB) | Apache 2.0 | Pesos int8 con cómputo fp32; alta fidelidad de embeddings |
| facebook/dinov2-small | no disponible (≈22 M) | 224×224 | PyTorch/safetensors | Apache 2.0 | Modelo base original de Meta AI |
| onnx-community/dinov2-small | no disponible (≈22 M) | 224×224 | ONNX fp32 (88,5 MB) | Apache 2.0 | Export ONNX de referencia del que deriva esta variante |
| Export int8 convencional del mismo modelo | no disponible | 224×224 | ONNX int8 | Apache 2.0 | Mayor desviación de cosenos (≈0,05) y fallback a CPU en WebGPU |

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni tiene capacidades generativas, de razonamiento o de tool calling.
- No se han publicado evaluaciones de sesgos; al derivar de DINOv2, hereda los sesgos presentes en los datos de entrenamiento originales de Meta AI.
- No es un modelo generativo, por lo que el riesgo de alucinación no aplica en el sentido habitual; sí puede producir agrupaciones erróneas si los embeddings de imágenes distintas son próximos.
- La cuantización solo reduce el tamaño de descarga: no disminuye el coste de cómputo ni la memoria de inferencia respecto al modelo fp32.
- El rendimiento depende del soporte de WebGPU/WebAssembly del navegador y del dispositivo; en entornos sin WebGPU puede requerir el backend de CPU.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia de DINOv2 incluido en el fichero `LICENSE`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se recomienda validar la integridad del ONNX antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexwang24/dinov2-small-w8-web
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Export ONNX de referencia: https://huggingface.co/onnx-community/dinov2-small
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Aplicación que lo usa: https://afterlux.app
