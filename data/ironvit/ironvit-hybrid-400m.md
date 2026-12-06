# IRONVIT/IronViT-Hybrid-400M

## Resumen

IronViT-Hybrid-400M es un codificador visual (vision encoder) de 445 millones de parametros desarrollado por IRONVIT, el equipo vinculado a XPeng Robotics Foundation. Su proposito es servir como extractor de caracteristicas visuales de uso general para tareas densas (segmentacion, estimacion de profundidad) y de clasificacion, manteniendo una interfaz compatible con modelos de vision-lenguaje. La innovacion central es una arquitectura hibrida de atencion: de sus 27 bloques, 9 usan atencion softmax y 18 usan atencion lineal con kernel ELU+1, lo que reduce el coste de prefill en resoluciones altas y secuencias largas sin sacrificar en exceso la calidad representacional del softmax.

El modelo se entrena en dos etapas de destilacion multi-profesor. La etapa II destila desde el "softmax capability bridge", es decir, el checkpoint de refinamiento de 90k pasos de la misma ejecucion que produjo IronViT-Softmax-400M, de modo que ambas variantes son intercambiables en un VLM o en scripts de probing. Emplea parches de 16x16 con merge 2, 1152 dimensiones ocultas, 16 cabezas y un MLP de 4304 con activacion gelu_pytorch_tanh.

Es relevante ahora porque propone una via practica para abaratar la inferencia de codificadores visuales de alta resolucion manteniendo el rendimiento de un ViT softmax de tamano comparable, con licencia Apache 2.0 y pesos en safetensors integrables via transformers con codigo remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer hibrido (softmax + atencion lineal), 27 bloques |
| Parametros totales | 445.028.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa imagenes por parches; rejilla posicional aprendida de 48x48) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible (modelo puramente visual, sin torre de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer visual con atencion mixta: los bloques en las posiciones [3, 7, 11, 15, 19, 23, 24, 25, 26] usan atencion softmax y el resto usa atencion lineal con kernel `act(x) = 1 + elu(x)`, calculada como `kv = Σ act(k) act(v)ᵀ / (L · 8)` y modulada por una compuerta `sigmoid(gate_proj(x))`. La configuracion incluye parche de 16, factor temporal 2 y merge 2, posiciones aprendidas sobre rejilla 48x48 combinadas con RoPE 2-D, y una lectura final con 8 registros mas attention pooling de consulta aprendida (MAP) que produce un resumen global de 1152 dimensiones. La salida de parches se entrega en orden bloqueado (block_h, block_w, intra_h, intra_w) y puede reordenarse a rejilla raster mediante `to_raster_order`.

El entrenamiento se realizo en dos etapas de destilacion multi-profesor. La etapa II toma como profesor el checkpoint de refinamiento de 90k pasos de la ejecucion que genero IronViT-Softmax-400M, lo que transfiere la calidad representacional del softmax al modelo hibrido. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion tecnica principal es el uso de atencion lineal en la mayoria de bloques para reducir el coste cuadratico del prefill en secuencias largas de parches, manteniendo bloques softmax distribuidos para preservar capacidad expresiva.

## Capacidades

- Extraccion de caracteristicas visuales densas: devuelve `patch_features` de 1152 dimensiones por parche y `global_features` de 1152 dimensiones con pooling MAP.
- Clasificacion de imagenes: linear probe, kNN y zero-shot mediante un adaptador a espacio de texto de PE-Core-G14-448.
- Segmentacion semantica densa: evaluado en ADE20K con mIoU de 52.60.
- Estimacion de profundidad: evaluado en NYUv2 con RMSE de 0.343.
- Integracion como torre visual en modelos vision-lenguaje, con interfaz identica a IronViT-Softmax-400M (sustitucion directa).
- Soporte de alta resolucion gracias a la rejilla posicional 48x48 y al bajo coste de prefill de la atencion lineal.
- No soporta tool calling, agentes ni generacion de texto: es exclusivamente un codificador visual.

## Casos de uso

- Segmentacion semantica en produccion: usar `patch_features` reordenadas a rejilla raster como entrada de una cabeza de segmentacion ligera; el mIoU de 52.60 en ADE20K lo hace adecuado para pipelines de analisis de escenas.
- Estimacion de profundidad monocular: alimentar las caracteristicas densas a un decodificador de profundidad; el RMSE de 0.343 en NYUv2 indica precision util para robotica y navegacion.
- Torre visual en un VLM: sustituir directamente IronViT-Softmax-400M en un modelo vision-lenguaje existente sin cambiar la interfaz ni los scripts de probing.
- Busqueda y recuperacion de imagenes: usar `global_features` como embedding de imagen para indexado y similitud vectorial en sistemas de recuperacion multimodal.
- Clasificacion zero-shot: emplear el adaptador `pe_zeroshot_head.pt` para clasificar imagenes sin entrenamiento adicional, con 82.88 de precision en IN-1k.
- Preprocesado de alta resolucion para robotica: la atencion lineal reduce el coste de prefill en imagenes grandes, adecuado para percepcion en tiempo real en plataformas con GPU limitada.
- Etiquetado automatico de datasets: generar pseudo-etiquetas densas (segmentacion, profundidad) sobre grandes volumenes de imagenes antes de un entrenamiento supervisado.

## Benchmarks y rendimiento

| Benchmark | IronViT-Hybrid-400M | IronViT-Softmax-400M | SigLIP2 NaFlex SO400M |
|---|---|---|---|
| IN-1k linear probe | 87.12 | 87.35 | 87.45 |
| IN-1k kNN | 85.37 | 85.82 | 85.28 |
| IN-1k zero-shot | 82.88 | 83.27 | no disponible |
| ADE20K mIoU | 52.60 | 52.97 | 44.48 |
| NYUv2 RMSE (menor es mejor) | 0.343 | 0.339 | 0.459 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.9 GB en bfloat16 (445M parametros), mas memoria para activaciones que crece con la resolucion de la imagen.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para resoluciones moderadas; A100 o H100 para lotes grandes y alta resolucion.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o mas, especialmente a resoluciones bajas o medias.
- Opciones de despliegue: transformers con `AutoModel` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la atencion lineal en 18 de 27 bloques reduce el coste de prefill en secuencias largas frente a un ViT softmax puro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rejilla | IN-1k linear probe | ADE20K mIoU | Licencia |
|---|---|---|---|---|---|
| IronViT-Hybrid-400M | 445M | rejilla 48x48, atencion mixta | 87.12 | 52.60 | Apache 2.0 |
| IronViT-Softmax-400M | ~400M (no confirmado) | rejilla 48x48, softmax puro | 87.35 | 52.97 | Apache 2.0 |
| SigLIP2 NaFlex SO400M | no disponible en la informacion | no disponible | 87.45 | 44.48 | no disponible en la informacion |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde a instrucciones; solo extrae caracteristicas visuales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene auditar el repositorio antes de usarlo en produccion.
- El orden de los parches en la salida es bloqueado, no raster; para tareas densas es obligatorio reordenar con `to_raster_order` o los resultados seran incorrectos.
- La evaluacion zero-shot depende de un adaptador externo (`pe_zeroshot_head.pt`) y de un clasificador de texto fijo de PE-Core-G14-448; no es un zero-shot nativo del modelo.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento, por lo que el riesgo de sesgo demografico o de dominio no puede evaluarse con la informacion disponible.
- Riesgo de degradacion en dominios muy alejados de los datos de destilacion (por ejemplo, imagenes medicas o satelitales) sin fine-tuning.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias ni soporte por parte del autor.
- El numero de descargas (71) y de likes (0) sugiere adopcion muy temprana; la validacion independiente es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/IRONVIT/IronViT-Hybrid-400M
- Variante softmax: https://huggingface.co/IRONVIT/IronViT-Softmax-400M
- Paper: https://arxiv.org/abs/2609.29252
- Pagina del proyecto: https://xpeng-robotics.github.io/iron-fm/?model=vit
- Repositorio GitHub: https://github.com/xpeng-robotics-foundation/IronViT
