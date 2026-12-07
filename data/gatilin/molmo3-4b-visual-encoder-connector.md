# gatilin/molmo3-4b-visual-encoder-connector

## Resumen

`gatilin/molmo3-4b-visual-encoder-connector` es un paquete derivado no oficial que extrae unicamente el codificador visual (vision transformer) y el conector de imagen del modelo multimodal `allenai/Molmo3-4B` de Ai2. No es un modelo generativo: es un componente reutilizable para extraccion de caracteristicas visuales, empaquetado con los nombres de tensor originales y valores en FP32. El repositorio contiene los 403 tensores de `model.vit.*` y los 10 tensores de `model.connector.*` de la revision `59552be9728184f8ed4a852100119619032ee864` del modelo base.

El interes practico es acotado pero claro: permite reutilizar el front-end visual de Molmo 3 sin cargar el modelo de lenguaje completo, util para pipelines de vision, investigacion sobre representaciones visuales o experimentos de alineacion vision-lenguaje con componentes congelados. El codificador consta de 25 bloques transformer inicializados aguas arriba desde SigLIP 2 so400m, y el conector lee las capas 24 y 18.

Conviene subrayar que este paquete no realiza grounding 3D, segmentacion ni respuesta a preguntas sobre imagenes por si solo: el modelo de lenguaje, las cabezas de pointing y segmentacion, el procesador de imagen completo y el pipeline de generacion no estan incluidos. El total de parametros del componente es de 437.809.744 (unos 438 M), con un tamano de repositorio de 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (25 bloques) + conector multimodal; inicializado desde SigLIP 2 so400m |
| Parametros totales | 437.809.744 (403 tensores `model.vit.*` + 10 tensores `model.connector.*`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (componente visual; entrada de parches `[batch, 729, 588]`) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP32) |
| Idiomas soportados | no disponible (componente sin salida de texto) |
| Licencia | Apache 2.0 (con aviso sobre datasets de entrenamiento de terceros) |
| Formato de pesos | safetensors |
| Modelo base | allenai/Molmo3-4B (revision `59552be9728184f8ed4a852100119619032ee864`) |
| Pipeline | image-feature-extraction |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El componente replica la parte visual de Molmo 3 4B: un vision transformer de 25 bloques con inicializacion heredada de SigLIP 2 so400m, seguido de un conector que combina las salidas de las capas 24 y 18 para producir caracteristicas alineadas con el espacio del modelo de lenguaje. La entrada esperada por `model.vit` son tensores de parches ya normalizados con forma `[batch, 729, 588]`, y la salida son los estados ocultos de las 25 capas. El conector acepta ventanas de pooling y su mascara de validez.

No se ha reentrenado nada: los pesos son copia directa de la revision fijada del modelo base, en FP32 y con nombres originales. La validacion realizada por el autor consiste en un smoke test en CPU con un unico imagen de COCO128 redimensionada directamente a 378 x 378, seguida de una ventana de conector de 2 x 2, con salidas finitas. Ese preprocesamiento simplificado no equivale al pipeline oficial de tiling, y no se probaron tareas de VQA, grounding, segmentacion ni video. Los detalles de trazabilidad estan en `extraction.json`, `tensor_mapping.json` y `validation.json`.

## Capacidades

- Extraccion de caracteristicas visuales: genera estados ocultos de 25 capas a partir de parches de imagen normalizados.
- Pooling y agregacion mediante el conector, con soporte de ventanas y mascara de validez.
- Reutilizacion como front-end visual congelado en pipelines multimodales propios.
- Compatibilidad con las clases oficiales de Molmo 3: los 413 parametros cargan estrictamente en ellas.
- No incluye generacion de texto, tool calling, agentes, capacidades multilingues ni modo de razonamiento.
- No incluye grounding 3D, segmentacion ni respuesta visual a preguntas por si mismo.

## Casos de uso

- Investigacion sobre representaciones visuales: cargar solo el ViT y el conector para estudiar las activaciones de las capas 24 y 18 sin el coste de un modelo de 4B completo.
- Destilacion o alineacion vision-lenguaje: usar las caracteristicas extraidas como entrada congelada para entrenar cabezas o adaptadores propios sobre un LLM distinto.
- Precalculo de embeddings de imagen: generar caracteristicas para indexacion o busqueda visual en pipelines offline, con la ventaja de que el componente pesa unos 1,8 GB.
- Prototipado de sistemas multimodales: validar el preprocesamiento y las formas de tensor antes de integrar el Molmo 3 completo en produccion.
- Auditori­a de componentes: comparar las salidas del paquete con las del modelo base para verificar fidelidad de la extraccion en entornos de investigacion.
- Educacion y docencia: ilustrar la separacion entre codificador visual y conector en arquitecturas multimodales con un artefacto pequeno y trazable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de validacion es un smoke test en CPU con una imagen de COCO128 redimensionada a 378 x 378 y una ventana de conector de 2 x 2, con salidas finitas; no se reportan metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, unos 1,75 GB solo para pesos; con activaciones y overhead, entre 2 y 3 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con 4 GB o mas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoria de casos sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien funciona en CPU, como demuestra el smoke test del autor.
- Opciones de despliegue: carga directa con las clases oficiales de Molmo 3 mediante `load_visual('.')`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/molmo3-4b-visual-encoder-connector | 437,8 M | no aplica (componente visual) | Apache 2.0 | Hugging Face |
| allenai/Molmo3-4B (completo) | no disponible en la informacion | no disponible | Apache 2.0 con avisos sobre datasets | Hugging Face |
| SigLIP 2 so400m (origen de la inicializacion) | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible en la informacion |

La comparacion directa con alternativas de la misma categoria (codificadores visuales sueltos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el LLM, las cabezas de pointing y segmentacion ni el procesador de imagen completo no puede realizar VQA, grounding ni segmentacion.
- El preprocesamiento oficial de tiling no esta incluido; el smoke test usa un redimensionado simplificado a 378 x 378 que no refleja el pipeline real.
- La validacion es minima: una sola imagen, sin pruebas de video, grounding ni inferencia completa del modelo.
- El autor no descarga ni verifica con hash los shards completos de origen; la trazabilidad se apoya en metadatos de un espejo de ModelScope y en la comprobacion de los rangos descargados.
- La licencia Apache 2.0 del modelo base convive con avisos de Ai2 sobre datasets de entrenamiento de terceros que incluyen datos academicos y de investigacion no comercial; conviene revisar las guias de Ai2 antes de un uso comercial.
- Es un paquete derivado independiente, no una release oficial de Ai2, con cero descargas y cero likes en el momento de la consulta.
- Riesgo de sesgos y alucinacion: no aplica directamente al no generar texto, pero las representaciones visuales heredan los sesgos de los datos de entrenamiento de SigLIP 2 y Molmo 3.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/molmo3-4b-visual-encoder-connector
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
