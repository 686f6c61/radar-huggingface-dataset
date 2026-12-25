# ChangyuLiu/mage_vit

## Resumen

Mage-ViT es un codificador de visión (vision encoder) independiente empaquetado por el usuario ChangyuLiu a partir del checkpoint preentrenado `microsoft/Mage-ViT` de Microsoft. Se distribuye como un modelo de extracción de características de imagen y vídeo, con arquitectura ViT de 24 capas que opera sobre parches de 16 × 16 píxeles y devuelve características de parche de 1024 dimensiones, además de una característica global de 1024 dimensiones mediante su cabeza de pooling.

El modelo está pensado para servir como componente de representación visual en pipelines de visión-lenguaje, como el pipeline Mage-VL de Microsoft, donde la selección de parches dependiente de códec se realiza aguas arriba. Su relevancia actual radica en que expone de forma aislada y en BF16 un encoder visual preentrenado que, en otros contextos, solo está disponible embebido dentro de modelos multimodales mayores, lo que facilita su reutilización en tareas de extracción de características, búsqueda visual y sistemas de agentes multimodales.

El repositorio ocupa 0,6 GB, cuenta con 315.694.080 parámetros según los metadatos del Hub y se publica bajo licencia MIT. La información pública disponible sobre el modelo es escasa: no se detallan idiomas soportados, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de 24 capas, parches de 16 × 16, con cabeza de pooling |
| Parametros totales | 315.694.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen/vídeo por parches, no contexto textual) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en BF16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` en transformers) |

## Arquitectura y entrenamiento

Se trata de un Vision Transformer de 24 capas que procesa imágenes divididas en parches de 16 × 16 píxeles. La salida `last_hidden_state` proporciona características por parche de anchura 1024, y `pooler_output` devuelve una característica global también de 1024 dimensiones. Para entradas de vídeo, el modelo admite coordenadas temporales de parche, con la selección de parches dependiente de códec delegada al pipeline Mage-VL aguas arriba.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo es un fine-tune/empaquetado del checkpoint preentrenado `microsoft/Mage-ViT`, y se distribuye en BF16 como checkpoint independiente. La model card no describe innovaciones técnicas adicionales más allá de la propia arquitectura ViT y el soporte de coordenadas temporales para vídeo.

## Capacidades

- Extracción de características de imagen: genera características por parche (1024 dimensiones) y una característica global (1024 dimensiones) a partir de una imagen RGB.
- Extracción de características de vídeo: soporta coordenadas temporales de parche, con selección de parches dependiente de códec realizada aguas arriba.
- Codificador visual reutilizable: puede integrarse como encoder en pipelines de visión-lenguaje o de agentes multimodales.
- Pipeline de transformers `image-feature-extraction`.
- Requiere `trust_remote_code=True` para cargar el modelo y el procesador.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes, al ser un modelo exclusivamente de visión.

## Casos de uso

- Búsqueda y recuperación visual: usar las características globales de 1024 dimensiones como embeddings de imagen para indexar y recuperar imágenes similares en un motor vectorial, aprovechando que el modelo devuelve un vector compacto y normalizable por imagen.
- Clasificación y detección con cabezas ligeras: congelar el encoder y entrenar clasificadores o cabezas de detección sobre las características por parche de 1024 dimensiones, reduciendo el coste de entrenamiento frente a entrenar un backbone desde cero.
- Segmentación semántica: emplear las características por parche como entrada a decodificadores ligeros (por ejemplo, un decoder tipo MLP o transformer ligero) para tareas de segmentación densa.
- Integración en pipelines de visión-lenguaje: usar el encoder como torre visual de un modelo multimodal propio, conectándolo a un LLM mediante un proyector, de forma análoga a como lo usa el pipeline Mage-VL.
- Procesamiento de vídeo con selección de parches: en pipelines que ya gestionan la selección de parches dependiente de códec aguas arriba, utilizar el modelo para extraer características espacio-temporales de fotogramas.
- Sistemas de agentes multimodales: alimentar agentes que necesitan representaciones visuales compactas para razonar sobre capturas de pantalla, documentos escaneados o imágenes de producto, delegando la parte lingüística a un LLM separado.
- Filtrado y deduplicación de datasets de imágenes: calcular embeddings globales para detectar imágenes duplicadas o casi duplicadas en conjuntos de datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 con 315,7 millones de parámetros ocupa aproximadamente 0,6 GB de pesos; en la práctica se recomienda reservar entre 1,5 y 2 GB de VRAM para pesos, activaciones y procesamiento por lotes de imágenes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en BF16; para procesamiento por lotes a gran escala se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con `AutoModel` y `AutoImageProcessor` (requiere `trust_remote_code=True`); despliegue como servicio mediante TGI o vLLM si se confirma compatibilidad con el código personalizado; exportación a ONNX no documentada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/mage_vit | 315,7 M | Parches 16 × 16, imagen y vídeo | no disponible | MIT | Hugging Face |
| microsoft/Mage-ViT | no disponible | Parches 16 × 16, imagen y vídeo | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 (referencia) | ~304 M (torre visual) | Imagen 224 × 224 | benchmarks públicos de CLIP | MIT (OpenAI) | Hugging Face |
| SigLIP ViT-SO400M (referencia) | ~400 M (torre visual) | Imagen 384 × 384 | benchmarks públicos de SigLIP | Apache 2.0 | Hugging Face |

La comparativa se limita a referencias de la misma categoría (encoders visuales de tamaño similar); no se dispone de datos de rendimiento de Mage-ViT para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos ni la composición del dataset de entrenamiento.
- Riesgo de alucinación: no aplica directamente al ser un encoder de características, pero las representaciones pueden amplificar sesgos presentes en los datos de preentrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa texto; no se especifican idiomas. Para vídeo, la selección de parches dependiente de códec debe realizarse aguas arriba.
- Restricciones de licencia: MIT, permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de desplegarlo. El modelo tiene 26 descargas y 0 likes, por lo que su validación comunitaria es mínima. No se han publicado benchmarks que respalden su calidad frente a alternativas como CLIP o SigLIP.

## Enlaces

- Hugging Face: https://huggingface.co/ChangyuLiu/mage_vit
- Modelo base: https://huggingface.co/microsoft/Mage-ViT
