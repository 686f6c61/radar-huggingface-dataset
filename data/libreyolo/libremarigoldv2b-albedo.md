# LibreYOLO/LibreMarigoldV2b-albedo

## Resumen

LibreMarigoldV2b-albedo es un adaptador de estimación de albedo (reflectancia difusa de la superficie) para el modelo Marigold V2 de Huawei, empaquetado y distribuido por el proyecto LibreYOLO. No se trata de un modelo completo e independiente: el repositorio contiene únicamente los pesos del adaptador y los tensores de prompt del submodelo `albedo` de Marigold V2, que deben combinarse con el modelo base congelado Qwen/Qwen-Image-Edit-2509, descargado por separado. El resultado es un pipeline de imagen a imagen que, dada una fotografía RGB, devuelve un mapa de albedo en RGB lineal de coma flotante en el rango [0,1].

La relevancia de esta ficha es doble. Por un lado, Marigold V2 aplica la arquitectura de diffusion transformer (DiT) del modelo de edición de imagen Qwen-Image-Edit-2509 a tareas de estimación de propiedades intrínsecas de la escena, un campo tradicionalmente dominado por redes discriminativas. Por otro, LibreYOLO ofrece una integración práctica mediante su librería `libreyolo`, con conversión documentada, validación de paridad numérica frente a la implementación nativa y licencia Apache-2.0, lo que facilita su uso en investigación y en productos comerciales.

El modelo está pensado para descomposición intrínseca de imágenes (intrinsic image decomposition): separar el albedo de la iluminación para obtener una representación de la reflectancia del material independiente de las condiciones de luz. Es útil en realzado fotográfico, relighting, generación de texturas y pipelines de visión por computador que necesiten una estimación de color base de la escena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) heredada de Qwen/Qwen-Image-Edit-2509, con adaptador de estimación de albedo de Marigold V2 |
| Parametros totales | no disponible (el checkpoint del adaptador ocupa 1,9 GB; el modelo base se distribuye aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolución de entrada configurable, por defecto lienzo nativo redondeado a múltiplos de 16, o 512×512 con `imgsz=512`) |
| Tipos de cuantizacion | inferencia probada en CUDA con NF4 y BF16 |
| Idiomas soportados | no aplica (modelo de imagen; los prompts son tensores fijos, no texto libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch para la librería `libreyolo`) |
| Modelo base requerido | Qwen/Qwen-Image-Edit-2509 (revisión `d3968ef930e841f4c73640fb8afa3b306a78167e`), descargado por separado |
| Origen de los pesos | huawei-bayerlab/marigold-v2-0, subcarpeta `albedo`, revisión `6fd6d1ca246c9d2d99a4d8ac375a4eccc87178ad` |
| Librería | `libreyolo` (extra `libreyolo[marigold]`) |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El adaptador se apoya en la arquitectura de difusión de Qwen-Image-Edit-2509, un transformer de difusión para edición de imágenes, y añade los pesos específicos de la cabeza de albedo de Marigold V2 junto con tensores de prompt congelados. Marigold V2 reformula la estimación de propiedades intrínsecas como un problema de generación condicionada: el modelo parte de ruido y, guiado por la imagen de entrada y los tensores de prompt, produce el mapa de albedo. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada.

La conversión realizada por LibreYOLO añade metadatos propios y un marcador de variante, pero deja intactos el adaptador de inferencia, el decodificador y los tensores de prompt. Se omiten únicamente dos tensores de proyección iREPA usados solo en entrenamiento. La validación reportada consiste en dos comparaciones de salida entre la implementación nativa y la de LibreYOLO ejecutadas en el mismo worker sobre NVIDIA L40S con PyTorch 2.10.0+cu128, con una diferencia absoluta máxima de 0.0. Esa cifra acredita paridad de implementación, no precisión frente a benchmarks publicados ni coincidencia bit a bit entre máquinas distintas. La integración no soporta entrenamiento, exportación ni ejecución en MPS.

## Capacidades

- Estimación de albedo a partir de una imagen RGB, devolviendo un mapa en RGB lineal de coma flotante en [0,1].
- Generación de una previsualización en sRGB separada del mapa numérico, de modo que el valor de albedo no se confunde con el color visualizado.
- Procesamiento a resolución nativa con lienzo redondeado a múltiplos de 16, o a lienzo cuadrado fijo de 512×512 mediante `imgsz=512`; la salida se reescala a la resolución original.
- Integración con la API de LibreYOLO: carga del checkpoint `.pt`, inferencia sobre una imagen y exportación del resultado con `result.plot().save(...)`.
- Inferencia en CUDA con cuantización NF4 o BF16.
- No soporta tool calling, agentes, razonamiento multi-turno, visión general, audio ni generación de texto: es un modelo puramente de imagen a imagen.
- No admite prompts de texto libres; los tensores de prompt son fijos y forman parte del checkpoint.

## Casos de uso

- Descomposición intrínseca para relighting: obtener el albedo de una fotografía y recombinarlo con un mapa de iluminación sintético para simular distintas condiciones de luz sin alterar los colores de los materiales.
- Realzado fotográfico y corrección de color: usar el mapa de albedo como referencia de reflectancia para separar castas de iluminación y aplicar balance de blancos más fiel en imágenes de producto o arquitectura.
- Generación de texturas para motores 3D: extraer el albedo de fotografías de superficies y reutilizarlo como mapa base en materiales PBR, reduciendo el trabajo manual de authoring.
- Preprocesado en pipelines de visión por computador: normalizar la apariencia de escenas antes de tareas de detección o segmentación, de modo que el modelo posterior sea menos sensible a cambios de iluminación.
- Investigación en visión intrínseca: servir como referencia de implementación reproducible de Marigold V2 con licencia permisiva, útil para comparar métodos de estimación de albedo bajo las mismas condiciones.
- Prototipado rápido en CUDA: al admitir NF4 y BF16, permite iterar sobre lotes de imágenes en una GPU de centro de datos o en una GPU de consumo con suficiente memoria, integrando la inferencia en scripts de Python mediante `libreyolo`.
- Augmentación de datos sintéticos: generar pares imagen-albedo para entrenar modelos discriminativos de estimación de reflectancia o de materiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la diferencia absoluta máxima de 0.0 entre la implementación nativa y la de LibreYOLO en dos comparaciones sobre NVIDIA L40S con PyTorch 2.10.0+cu128, que mide paridad de implementación y no precisión del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint del adaptador ocupa 1,9 GB, pero la inferencia requiere además cargar el modelo base Qwen/Qwen-Image-Edit-2509, cuyo tamaño no se detalla en la información proporcionada; en BF16 el consumo será sustancialmente mayor que el del adaptador.
- GPU validadas: NVIDIA L40S con PyTorch 2.10.0+cu128, en las modalidades NF4 y BF16.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer en la documentación; la cuantización NF4 reduce el requisito de memoria y es la vía razonable para intentarlo en tarjetas con menos VRAM, pero no hay cifras publicadas.
- Despliegue: la vía soportada es la librería `libreyolo` con el extra `libreyolo[marigold]` y la rama `feat/marigoldv2` del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de imagen.
- Plataformas: CUDA soportado; MPS, exportación y entrenamiento no soportados por esta integración.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto o resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreMarigoldV2b-albedo | Adaptador de difusion para albedo sobre Qwen-Image-Edit-2509 | no disponible (adaptador de 1,9 GB) | lienzo nativo multiple de 16 o 512×512 | Apache-2.0 | Hugging Face, via `libreyolo` |
| huawei-bayerlab/marigold-v2-0 | Modelo original de Marigold V2 (incluye subcarpeta `albedo`) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen-Image-Edit-2509 | Diffusion transformer base para edicion de imagen | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación con métodos discriminativos clásicos de estimación de albedo (por ejemplo, redes tipo U-Net entrenadas de forma supervisada) no está disponible en la información proporcionada, y no se han publicado métricas que permitan situar este adaptador frente a ellos.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el base Qwen/Qwen-Image-Edit-2509 fijado a la revisión indicada, el checkpoint no funciona.
- La validación cubre solo paridad de implementación en una GPU concreta; no hay evidencia publicada de precisión frente a benchmarks de albedo ni de coincidencia bit a bit entre máquinas.
- No soporta entrenamiento, exportación ni MPS en esta integración, lo que limita su uso en Mac con Apple Silicon y en flujos de fine-tuning.
- El albedo devuelto es RGB lineal en [0,1] y no debe confundirse con la previsualización sRGB; mezclar ambos en producción introduce errores de color.
- Riesgo de alucinación visual: al ser un modelo generativo de difusión, puede inventar texturas o colores plausibles en regiones ambiguas, oclusivas o con iluminación extrema.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un modelo de edición de imagen entrenado con datos a gran escala puede heredar sesgos de representación de materiales, tonos de piel y escenas.
- Idiomas: no aplica, ya que no procesa texto libre; los prompts son tensores fijos.
- Licencia: Apache-2.0 permite uso comercial, pero los pesos preentrenados no están cubiertos por la licencia MIT del código fuente de LibreYOLO; conviene revisar `LICENSE` y `NOTICE` del repositorio y la licencia del modelo base.
- El número de descargas (57) y de likes (0) indica una adopción muy temprana; la estabilidad de la API y del formato `.pt` puede cambiar.
- La integración depende de una rama de desarrollo (`feat/marigoldv2`) del repositorio de LibreYOLO, no de una versión estable publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreMarigoldV2b-albedo
- Modelo base Marigold V2: https://huggingface.co/huawei-bayerlab/marigold-v2-0
- Revisión concreta del submodelo albedo: https://huggingface.co/huawei-bayerlab/marigold-v2-0/tree/6fd6d1ca246c9d2d99a4d8ac375a4eccc87178ad
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Revisión fijada de Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509/tree/d3968ef930e841f4c73640fb8afa3b306a78167e
- Implementación de origen de Marigold V2: https://github.com/huawei-bayerlab/marigold-v2/tree/cc6a7031abcd59fd9e1ceff7fdd0d9687d389bc5
- Rama de integración de LibreYOLO: https://github.com/LibreYOLO/libreyolo/tree/feat/marigoldv2
- Script de conversión: https://github.com/LibreYOLO/libreyolo/blob/feat/marigoldv2/libreyolo/models/marigold_v2/convert.py
