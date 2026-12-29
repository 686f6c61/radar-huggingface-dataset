# ChangyuLiu/lfm3_vl-vision

## Resumen

LFM3-VL Vision es un codificador de imagen independiente en BF16 extraido de LiquidAI/LFM3-VL-2B, empaquetado por ChangyuLiu como un repositorio listo para usar con `transformers`. No es un modelo generativo completo: es el componente de vision que produce caracteristicas de imagen para el pipeline multimodal LFM3-VL. Se carga como `Lfm3VlVisionModel` y su tarea declarada es `image-feature-extraction`.

El codificador tiene 14 capas, procesa imagenes en parches de 16 x 16 y devuelve caracteristicas por parche de dimension 1024. Ademas, el repositorio incluye en `projector.safetensors` el merger de parches 2 x 2 preentrenado original, que devuelve caracteristicas de dimension 2048. Con un tamano de repositorio de 0,4 GB, resulta relevante para quienes quieran inspeccionar, reutilizar o sustituir la torre de vision de LFM3-VL-2B en tareas de extraccion de caracteristicas, memoria de recuperacion visual o investigacion sobre el modelo multimodal.

El modelo publicado no describe idiomas, contexto de texto ni capacidades de generacion, ya que su funcion es visual pura. La licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder de 14 capas, patching de 16 x 16, con patch merger 2 x 2 opcional en `projector.safetensors` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision; no procesa texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | LFM Open License v1.0 (`license: other`, `lfm-open-license-v1-0`) |
| Formato de pesos | safetensors (BF16), con `projector.safetensors` adicional |

## Arquitectura y entrenamiento

El repositorio contiene la torre de vision extraida de `LiquidAI/LFM3-VL-2B`, escindida como modelo autonomo de extraccion de caracteristicas. El encoder consta de 14 capas, opera sobre parches de 16 x 16 y produce un tensor `last_hidden_state` con caracteristicas de ancho 1024 por parche. El codificador espera `pixel_values` y `image_grid_thw` (numero de parches por imagen en tiempo, altura y anchura), lo que indica un mecanismo de rejilla de parches con posible variabilidad de resolucion.

El repositorio incluye tambien el merger de parches 2 x 2 preentrenado original en `projector.safetensors`. Ese merger se instancia como `Lfm3VlMultiModalProjector` a partir de la configuracion embebida en los metadatos del safetensors y proyecta las caracteristicas de 1024 a 2048 dimensiones. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de alineacion (RLHF/DPO) para este componente.

## Capacidades

- Extraccion de caracteristicas visuales por parche: devuelve `last_hidden_state` con caracteristicas de dimension 1024 para cada parche de 16 x 16.
- Proyeccion adicional a 2048 dimensiones mediante el patch merger 2 x 2 preentrenado incluido en `projector.safetensors`.
- Procesamiento de imagenes de resolucion variable controlada por `image_grid_thw`.
- Integracion nativa con `transformers` (`AutoImageProcessor`, `AutoModel`, `Lfm3VlVisionModel`, `Lfm3VlConfig`).
- Uso como componente sustituible o reutilizable en pipelines multimodales del ecosistema LFM3-VL.
- No dispone de generacion de texto, razonamiento linguistico, tool calling, agentes ni capacidades multilingues, al ser exclusivamente un encoder visual.

## Casos de uso

- Investigacion de la torre de vision de LFM3-VL-2B: cargar solo el encoder permite analizar representaciones por parche y comparar el efecto del merger 2 x 2 frente a las caracteristicas sin proyectar, sin levantar el modelo completo.
- Recuperacion de imagen (image retrieval) y memoria visual: las caracteristicas de 1024 o 2048 dimensiones pueden indexarse en un motor vectorial tipo FAISS para busqueda por similitud entre imagenes o entre imagen y consultas asociadas.
- Clasificacion y deteccion con cabezas ligeras: congelar el encoder y entrenar cabezas lineales o MLP sobre las caracteristicas para tareas de clasificacion de imagen, segmentacion por parches o deteccion debil.
- Pipelines de vision documental: extraer embeddings por parche de paginas escaneadas para agrupar documentos visualmente o alimentar etapas posteriores de OCR y layout.
- Generacion aumentada por recuperacion visual (RAG multimodal): usar los embeddings de 2048 dimensiones como representacion de imagenes en un indice que alimente a un VLM generativo independiente.
- Control de calidad y deduplicacion de datasets de imagenes: calcular embeddings de todo un corpus para detectar duplicados casi identicos o agrupaciones por cercania semantica.
- Inferencia embebida en produccion: al ser solo un encoder BF16 de 0,4 GB de repositorio, puede desplegarse como microservicio de embeddings visuales con baja huella de memoria en comparacion con un VLM completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; los pesos en BF16 ocupan aproximadamente 0,4 GB en disco, por lo que la VRAM de inferencia debe situarse en el orden de 1-2 GB incluyendo activaciones segun resolucion y numero de parches.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en la practica; encaja con RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: carga nativa con `transformers` (`AutoModel.from_pretrained(..., dtype="auto")`); tambien es viable exportar a ONNX o usar `torch.compile` para aceleracion. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/lfm3_vl-vision | Vision encoder de 14 capas extraido de LFM3-VL-2B | no disponible | Parches 16 x 16, features 1024 (o 2048 con merger) | LFM Open License v1.0 | Hugging Face, 51 descargas |
| LiquidAI/LFM3-VL-2B | VLM completo del que procede | 2B (segun nombre) | Multimodal imagen + texto | LFM Open License v1.0 | Hugging Face |
| Encoders visuales genericos tipo CLIP/SigLIP | Vision encoder para embeddings | no disponible | Parches y features propios | variable segun modelo | Hugging Face |

La comparativa con encoders alternativos no puede cuantificarse porque no hay benchmarks publicados ni datos de parametros del encoder en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, respuestas ni codigo; solo caracteristicas visuales.
- Los datos de parametros totales, idiomas y cuantizaciones no estan disponibles; no deben inferirse del tamano de 0,4 GB del repositorio, que figura como no verificado.
- La model card menciona en el ejemplo de uso el repositorio `ChangyuLiu/lfm3_vl_vision-small`, lo que no coincide con el ID real `ChangyuLiu/lfm3_vl-vision`; conviene ajustar el identificador al cargar.
- Riesgo de sesgo visual heredado del modelo base `LiquidAI/LFM3-VL-2B`; no se documenta ninguna auditoria de sesgos.
- El uso comercial y la redistribucion estan sujetos a la LFM Open License v1.0; es necesario revisar el archivo LICENSE antes de integrarlo en productos.
- La proyeccion a 2048 dimensiones depende de cargar `projector.safetensors` y reconstruir el merger con la configuracion de metadatos; un fallo en ese paso produce caracteristicas no compatibles con los consumidores esperados de LFM3-VL.
- El repositorio tiene una adopcion muy baja (51 descargas, 0 likes) y fue creado y actualizado en fechas recientes; no existe validacion comunitaria del empaquetado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChangyuLiu/lfm3_vl-vision
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
