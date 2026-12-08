# nanxfu/fg-clip2-base-onnx-int8

## Resumen

FG-CLIP2 Base ONNX INT8 es una versión cuantizada del modelo de visión-lenguaje FG-CLIP2 Base, desarrollado originalmente por Qihoo 360 (qihoo360). Se trata de una arquitectura CLIP de doble torre (textual y visual) que genera embeddings alineados entre imágenes y texto, lo que permite tareas de búsqueda multimodal, clasificación zero-shot y atribución de prompts. Esta variante concreta ha sido convertida a formato ONNX y cuantizada dinámicamente a INT8 por el usuario nanxfu para su uso en CPU y en el runtime `onnxruntime-web` (WASM), orientada a la atribución de prompts en la aplicación AIGC Studio.

El modelo resuelve el problema de ejecutar un encoder CLIP en entornos sin GPU, reduciendo el tamaño de los pesos y permitiendo inferencia en navegador o en servidores sin aceleración hardware. El repositorio ocupa 0,4 GB e incluye dos grafos ONNX separados: el textual (283,4 MB) y el visual (97,0 MB), junto con el tokenizador.

Por su naturaleza cuantizada y su enfoque de despliegue ligero, es relevante para desarrolladores que necesitan integrar búsqueda o alineación imagen-texto en aplicaciones web o en pipelines de CPU con requisitos de latencia y memoria contenidos, aceptando una pequeña pérdida de fidelidad respecto al modelo FP32 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de doble torre (encoder textual + encoder visual), convertido a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámica (QUInt8) sobre ONNX; modelo base en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx` para textual y visual) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base `qihoo360/fg-clip2-base` sigue el paradigma CLIP de dos torres independientes: un encoder de texto y un encoder de imagen que proyectan sus salidas a un espacio latente compartido, de modo que la similitud coseno entre embeddings refleja la correspondencia semántica entre una imagen y una descripción textual. Esta variante concreta no aporta información sobre el proceso de entrenamiento original (número de pares imagen-texto, composición del dataset, uso de RLHF o ajuste fino), por lo que esos datos deben consultarse en la model card del modelo base.

La innovación técnica de esta ficha es la conversión a ONNX y la cuantización dinámica INT8. La cuantización dinámica calcula los rangos de escala en tiempo de ejecución para las activaciones, lo que simplifica el despliegue y reduce el tamaño de los pesos sin requerir un dataset de calibración. El autor reporta la similitud coseno entre las salidas FP32 e INT8: 0,927448 para la torre textual y 0,779142 para la visual, lo que indica una degradación notablemente mayor en el encoder de imagen que en el de texto.

## Capacidades

- Generación de embeddings de texto e imagen en un espacio compartido para búsqueda multimodal.
- Búsqueda imagen-a-texto y texto-a-imagen mediante similitud coseno.
- Clasificación zero-shot de imágenes a partir de etiquetas textuales.
- Atribución de prompts: identificación de qué parte de un prompt se corresponde con una imagen, caso de uso declarado por el autor en AIGC Studio.
- Inferencia en CPU y en navegador mediante `onnxruntime-web` (WASM).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes; es un modelo de representación, no generativo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atribución de prompts en aplicaciones de generación de imágenes: el modelo compara el embedding de la imagen generada con fragmentos del prompt para estimar qué términos influyeron más, integrándose en el flujo de AIGC Studio mediante `onnxruntime-web`.
- Búsqueda semántica en bibliotecas de imágenes: indexar los embeddings visuales de un catálogo y recuperar las imágenes más cercanas a una consulta textual, ejecutando el encoder visual en CPU.
- Moderación y clasificación zero-shot: asignar categorías a imágenes sin entrenamiento específico comparando con embeddings de etiquetas textuales, aprovechando el bajo coste de la torre textual cuantizada.
- Filtrado en pipelines de datos: descartar pares imagen-texto mal alineados calculando la similitud coseno entre ambos embeddings antes de entrenar otros modelos.
- Aplicaciones web sin backend GPU: desplegar búsqueda multimodal directamente en el navegador con WASM, evitando costes de servidor y manteniendo los datos del usuario en el cliente.
- Prototipado rápido en entornos con recursos limitados: validar una idea de producto multimodal con un modelo de 0,4 GB que cabe en memoria de cualquier portátil, antes de invertir en el modelo FP32 o en GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la similitud coseno entre las salidas FP32 e INT8:

| Torre | Similitud coseno FP32 vs INT8 | Tamano del grafo |
|---|---|---|
| Textual | 0,927448 | 283,4 MB |
| Visual | 0,779142 | 97,0 MB |

## Requisitos de hardware

- VRAM: no aplica para el despliegue previsto; el modelo está pensado para CPU. En memoria RAM, los dos grafos ONNX suman aproximadamente 380 MB, más el tokenizador (34,4 MB).
- GPU: no es el objetivo de esta variante; puede ejecutarse en GPU mediante ONNX Runtime con el proveedor CUDA, pero no se documentan requisitos ni rendimiento.
- GPU de consumo: irrelevante para el caso de uso declarado; cualquier CPU moderna es suficiente.
- Despliegue: ONNX Runtime (CPU), `onnxruntime-web` con backend WASM para navegador. No se proporcionan pesos GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles. La cuantización dinámica INT8 suele acelerar la inferencia en CPU respecto a FP32, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| fg-clip2-base-onnx-int8 (esta ficha) | no disponible | no disponible | ONNX INT8 | Apache 2.0 | CLIP cuantizado para CPU/WASM |
| qihoo360/fg-clip2-base | no disponible | no disponible | safetensors (presumible) | Apache 2.0 | CLIP original en FP32 |
| OpenCLIP (variantes base) | ~150 M (ViT-B/32) | 77 tokens de texto | safetensors, ONNX | MIT / Apache 2.0 según variante | CLIP de referencia de la comunidad |

La comparación con OpenCLIP es orientativa: no se dispone de datos de parámetros ni de contexto del modelo FG-CLIP2 Base en la información proporcionada, por lo que las cifras de la fila OpenCLIP corresponden a la variante ViT-B/32 estándar y no deben interpretarse como equivalencia exacta.

## Limitaciones y advertencias

- La torre visual pierde bastante fidelidad tras la cuantización (similitud coseno 0,779142 frente a 0,927448 de la textual); para tareas sensibles a la precisión del embedding de imagen conviene validar contra el modelo FP32.
- No se documentan sesgos del modelo base; al ser un CLIP, es probable que herede sesgos de los datos imagen-texto originales, pero no hay información concreta.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en búsqueda o clasificación cuando los conceptos son visualmente ambiguos.
- Idiomas soportados no disponibles; el comportamiento multilingüe del encoder textual no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y las condiciones del modelo base `qihoo360/fg-clip2-base` y del intermedio `pigzhou/fg-clip2-base-immich`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- El pipeline no está declarado en Hugging Face, lo que puede complicar la carga automática con `transformers`; el uso previsto es mediante ONNX Runtime directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nanxfu/fg-clip2-base-onnx-int8
- Modelo base: https://huggingface.co/qihoo360/fg-clip2-base
- Modelo intermedio: https://huggingface.co/pigzhou/fg-clip2-base-immich
- Proyecto AIGC Studio: https://github.com/nanxfu/aigc-studio
