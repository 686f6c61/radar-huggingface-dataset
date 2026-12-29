# ChangyuLiu/mage-vit

## Resumen

Mage-ViT es un codificador de vision (vision encoder) independiente publicado por ChangyuLiu y empaquetado a partir del checkpoint preentrenado de Microsoft Mage-ViT. Se distribuye en formato BF16 con safetensors y se integra en la libreria Transformers mediante codigo personalizado (`trust_remote_code=True`). Su proposito es extraer caracteristicas de imagen y video: devuelve caracteristicas por parche de 1024 dimensiones y una caracteristica global tambien de 1024 dimensiones mediante su cabeza de pooling.

El modelo resuelve la necesidad de disponer de un backbone visual reutilizable para tareas de recuperacion, clasificacion, segmentacion o como componente de pipelines multimodales (como Mage-VL). Con 24 capas, parches de 16 x 16 y unos 315,7 millones de parametros, es relevante ahora porque Microsoft ha liberado el checkpoint visual de forma independiente bajo licencia MIT, lo que facilita su uso comercial y su inspeccion frente a backbones propietarios.

No se dispone de informacion sobre longitud de contexto, idiomas ni datos de entrenamiento en la documentacion proporcionada; la ficha refleja esas carencias de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con 24 capas, parches de 16 x 16, codigo personalizado (`mage_vit`, `codec-vit`) |
| Parametros totales | 315.694.080 (~315,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible oficialmente; pesos en BF16 (safetensors) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Pipeline | image-feature-extraction |
| Modelo base | microsoft/Mage-ViT |
| Tamano del repo | 0,6 GB |
| Descargas / likes | 56 / 0 |
| Fecha de creacion | 2026-11-26 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

Se trata de un encoder de vision tipo ViT de 24 capas que opera sobre parches de 16 x 16 pixeles y produce caracteristicas de 1024 dimensiones por parche, ademas de una caracteristica global de 1024 dimensiones a traves de su cabeza de pooling. El checkpoint se presenta como el modelo visual preentrenado independiente liberado por Microsoft, empaquetado a partir de microsoft/Mage-ViT. Para entradas de video, soporta coordenadas temporales de parche, con la seleccion de parches dependiente de codec realizada aguas arriba por el pipeline Mage-VL.

No se ha proporcionado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco hay datos sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). El uso requiere `trust_remote_code=True` debido a que el modelo incluye codigo personalizado.

## Capacidades

- Extraccion de caracteristicas de imagen: devuelve `last_hidden_state` con caracteristicas por parche de 1024 dimensiones.
- Caracteristica global de imagen mediante `pooler_output` (1024 dimensiones), util para recuperacion y clasificacion.
- Extraccion de caracteristicas de video con coordenadas temporales de parche (seleccion de parches dependiente de codec en el pipeline Mage-VL).
- Integracion con Transformers mediante `AutoImageProcessor` y `AutoModel`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al ser un encoder visual puro.
- No se documentan modos de pensamiento (thinking), audio ni vision generativa.

## Casos de uso

- Recuperacion de imagenes (image retrieval): usar `pooler_output` como embedding global de 1024 dimensiones para indexar un catalogo y recuperar imagenes similares mediante busqueda vectorial.
- Clasificacion de imagenes: congelar el encoder y entrenar una cabeza lineal sobre las caracteristicas globales para tareas de cribado visual en produccion.
- Segmentacion y deteccion densa: emplear `last_hidden_state` (caracteristicas por parche de 16 x 16) como backbone para cabezas de segmentacion o deteccion.
- Analisis de video: procesar fotogramas con coordenadas temporales para tareas de reconocimiento de acciones o recuperacion de clips, integrandolo en pipelines tipo Mage-VL.
- Control de calidad industrial: extraer embeddings de imagenes de producto y detectar anomalias por distancia en el espacio de caracteristicas.
- Busqueda visual en comercio electronico: generar embeddings de imagenes de producto para busqueda por similitud visual a escala.
- Componente de pipeline multimodal: usar el encoder como torre visual en arquitecturas vision-language, sustituyendo backbones propietarios bajo licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 0,6-0,7 GB por el tamano de los pesos, mas activaciones segun la resolucion de la imagen (mayor con resoluciones altas y lotes grandes).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en BF16; GPU de datacenter como A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4070 o RTX 4090, incluso en BF16 o cuantizado a FP16/INT8.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; no se documentan exportaciones a GGUF, ONNX, vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChangyuLiu/mage-vit | 315,7 M | Imagen/video, parches 16 x 16 | MIT | Hugging Face |
| microsoft/Mage-ViT | no disponible | Imagen/video | no disponible | Hugging Face (modelo base) |
| Otros ViT-L/16 (p. ej. CLIP ViT-L) | ~300 M | Imagen, parches 14 x 16 | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo porque no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo; al ser un encoder visual entrenado por Microsoft, puede heredar sesgos de los datos de preentrenamiento no documentados.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la calidad de las caracteristicas puede degradarse en dominios fuera de distribucion.
- No se documentan idiomas ni datos de entrenamiento, lo que limita la evaluacion de robustez.
- Requiere `trust_remote_code=True` para cargar el modelo, con el riesgo de seguridad asociado a ejecutar codigo personalizado.
- La seleccion de parches para video depende del pipeline Mage-VL y del codec, por lo que el uso aislado en video puede requerir preprocesado adicional.
- Licencia MIT: permite uso comercial con atribucion; conviene conservar el aviso de licencia.
- La documentacion del autor indica `repo_id = "ChangyuLiu/mage_vit"` en el ejemplo, mientras que el ID real es `ChangyuLiu/mage-vit`; verificar el identificador al cargar.
- El modelo tiene pocas descargas (56) y ningun like, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/ChangyuLiu/mage-vit
- Modelo base: https://huggingface.co/microsoft/Mage-ViT
- Licencia MIT: https://huggingface.co/ChangyuLiu/mage-vit/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
