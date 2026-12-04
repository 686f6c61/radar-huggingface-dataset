# ChangyuLiu/qwen3_5-vision-medium

## Resumen

Qwen3.5 Vision (Medium) es un codificador de imagenes autonomo extraido del modelo multimodal Qwen/Qwen3.5-4B y publicado por el usuario ChangyuLiu bajo licencia Apache 2.0. No se trata de un modelo generativo completo, sino de un componente especializado: la torre de vision del modelo base, empaquetada en BF16 y lista para cargarse como `Qwen3_5VisionModel` en la libreria Transformers. Su funcion es convertir imagenes en representaciones vectoriales (embeddings de parches) que otros sistemas pueden consumir para tareas de vision por computador.

El modelo resuelve un problema concreto de ingenieria: reutilizar el encoder visual de un modelo multimodal grande sin arrastrar todo el coste computacional del modelo de lenguaje asociado. Con 333,5 millones de parametros y un repositorio de solo 0,7 GB, es un componente ligero que se puede desplegar de forma independiente para extraccion de caracteristicas visuales, recuperacion de imagenes o como base para fine-tuning de tareas especificas.

Es relevante para desarrolladores que quieran integrar el pipeline visual de la familia Qwen3.5 en sus propios sistemas sin depender del modelo completo de 4B. La arquitectura emplea parches de 16 × 16 y devuelve caracteristicas de 1024 dimensiones por parche, con un merger espacial 2 × 2 que produce caracteristicas de 2560 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (encoder de Qwen3.5), 24 capas, parches 16 × 16 |
| Parametros totales | 333.514.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un encoder de imagenes) |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de caracteristicas | 1024 por parche; 2560 tras merger espacial 2 × 2 |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un encoder de vision transformer de 24 capas que procesa imagenes dividiendolas en parches de 16 × 16 pixeles. Cada parche se proyecta a un vector de 1024 dimensiones, y un merger espacial 2 × 2 agrupa parches vecinos para producir caracteristicas de 2560 dimensiones (accesibles via `pooler_output`). La salida `last_hidden_state` contiene las caracteristicas por token con forma `(num_tokens, feature_dim)`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes utilizadas, ni sobre procesos de alineacion como RLHF o DPO. Al ser un componente extraido del modelo Qwen3.5-4B, hereda los pesos del entrenamiento original de dicho modelo, pero la model card no documenta detalles del preentrenamiento. Tampoco se detalla si se aplicaron tecnicas como atencion lineal o decodificacion especulativa, que no aplican a un encoder de caracteristicas.

## Capacidades

- Extraccion de caracteristicas de imagenes: genera embeddings por parche y embeddings espaciales agrupados.
- Procesamiento de imagenes en formato RGB mediante `AutoImageProcessor`.
- Integracion con Transformers como `Qwen3_5VisionModel` (carga via `AutoModel`).
- Salida de caracteristicas de alta dimension (1024 y 2560) adecuadas para tareas downstream.
- No incluye generacion de texto, razonamiento, codigo ni capacidades conversacionales (es solo la torre visual).
- No soporta tool calling ni agentes de forma nativa (no es un modelo de lenguaje).
- Capacidades multilingues: no aplica ni estan documentadas.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Recuperacion de imagenes por similitud: usar los embeddings de 1024 dimensiones como indice vectorial para busqueda semantica de imagenes en bases de datos, aprovechando la representacion compacta por parche.
- Clasificacion de imagenes con cabezas personalizadas: congelar el encoder y entrenar un clasificador ligero sobre `pooler_output` (2560 dimensiones) para tareas como deteccion de defectos o categorizacion de productos.
- Fine-tuning de tareas visuales especificas: partir de los pesos BF16 del encoder y ajustar capas superiores para segmentacion o deteccion en dominios concretos, con un coste muy inferior al del modelo completo de 4B.
- Preprocesamiento en pipelines multimodales propios: extraer caracteristicas visuales que luego se alimentan a un LLM independiente, replicando el flujo del Qwen3.5 original pero con control total sobre cada componente.
- Analisis de documentos escaneados: generar embeddings de regiones de imagen para tareas de OCR asistido o comprension de layout, usando los parches de 16 × 16 para preservar detalle espacial.
- Prototipado rapido en investigacion: al ocupar 0,7 GB y cargar en BF16, permite experimentar con la representacion visual de Qwen3.5 en entornos con recursos limitados sin descargar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en BF16 (333,5 M de parametros × 2 bytes), mas memoria para activaciones segun el tamano de imagen.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: Transformers con PyTorch (`AutoModel.from_pretrained`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5 Vision (Medium) | 333,5 M | Encoder visual (extraido de Qwen3.5-4B) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4B (aprox.) | Modelo multimodal completo | no disponible | Hugging Face |
| Encoders visuales tipo CLIP ViT-L | ~300 M | Encoder visual | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa con alternativas de la misma categoria (encoders visuales de ~300 M de parametros) no puede completarse con numeros concretos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, respuestas ni descripciones; solo caracteristicas vectoriales.
- Alucinacion: no aplica en el sentido habitual, pero los embeddings pueden no representar fielmente contenido fuera de la distribucion de entrenamiento.
- Sesgos: no documentados en la model card; al heredar pesos de Qwen3.5-4B, podria arrastrar sesgos del dataset original, que no se detalla.
- Limitaciones de idioma: no aplica directamente, aunque el preentrenamiento multimodal podria estar sesgado hacia ciertos dominios visuales no documentados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y las condiciones del modelo base Qwen3.5-4B.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; usar con cautela en produccion.
- No se documentan procesos de evaluacion, robustez ni comportamiento ante imagenes adversarias.
- Dependencia de la version de Transformers que soporte `Qwen3_5VisionModel`; puede requerir una version reciente de la libreria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChangyuLiu/qwen3_5-vision-medium
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision especifica del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
