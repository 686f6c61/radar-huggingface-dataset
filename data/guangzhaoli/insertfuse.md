# guangzhaoli/InsertFuse

## Resumen

InsertFuse es un adaptador LoRA sobre Qwen-Image-Edit-2511 que implementa un marco unificado para la inserción de imágenes guiada por referencia (reference-guided image insertion), una tarea de edición de imagen en la que se inserta un elemento extraído de una imagen de referencia dentro de una imagen objetivo sin necesidad de prompt textual. El adaptador lo publica el usuario guangzhaoli en Hugging Face junto a un artículo arXiv (2608.06490) y un repositorio de código en GitHub, y el pipeline declarado es image-to-image.

La propuesta sustituye el "¿qué inserto?" y el "¿dónde lo pongo?" por dos señales geométricas: una máscara de selección sobre la referencia y una máscara de destino sobre la imagen base. A partir de ellas, el modelo adapta el sujeto a la nueva pose y escena, cubriendo accesorios, animales, prendas, personas y objetos generales con un único modelo. El adaptador pesa 3,40 GB en BF16 y se acompaña de un tokenizador de geometría de máscara de 6,33 KB.

Es relevante ahora porque la edición guiada por máscara y referencia era un terreno fragmentado entre pipelines de inpainting y modelos de edición instruccional, y este trabajo unifica varias categorías bajo el mismo marco. Al ser un LoRA sobre un modelo base reconocido (Qwen-Image-Edit-2511), permite reutilizar el ecosistema de despliegue de dicho modelo sin partir de cero. La versión publicada es un checkpoint de 16 pasos, pensado para inferencia de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre Qwen-Image-Edit-2511; incluye un mask geometry tokenizer |
| Parametros totales | no disponible (el LoRA ocupa 3,40 GB en BF16; los parámetros del modelo base no se detallan) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo BF16 disponible en la publicación |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |
| Pipeline | image-to-image |
| Modelo base | Qwen/Qwen-Image-Edit-2511 |
| Tarea | Inserción de imágenes guiada por referencia, inpainting |
| Versión publicada | checkpoint de 16 pasos |
| Tamaño del repo | 3,4 GB |
| Entorno requerido | Linux x86-64, Python 3.12, uv, GPU NVIDIA con soporte BF16 |

## Arquitectura y entrenamiento

InsertFuse se distribuye como un adaptador LoRA entrenado sobre Qwen-Image-Edit-2511, no como un modelo completo. El componente diferencial del marco es un tokenizador de geometría de máscara (mask_geometry_tokenizer.safetensors) que codifica la información espacial de las dos máscaras de entrada —la que selecciona el sujeto en la imagen de referencia y la que indica su ubicación en la imagen objetivo— de modo que el modelo reciba una condición geométrica explícita en lugar de instrucciones en lenguaje natural. Esta condición es la que permite mezclar categorías heterogéneas (accesorios, animales, prendas, personas, objetos generales) dentro de un mismo modelo.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens o imágenes vistas, ni si se aplicó RLHF o DPO; al tratarse de un adaptador de difusión estos esquemas de preferencia no serían el mecanismo estándar. Tampoco se detalla la estrategia de degradación de pasos que justifica la variante de 16 pasos, más allá de indicarse que es el checkpoint recomendado por los autores para usar con el código de inferencia. La macroarquitectura subyacente corresponde a la del modelo base Qwen-Image-Edit-2511, cuyos detalles no se reproducen en la información proporcionada.

## Capacidades

- Inserción de un sujeto tomado de una imagen de referencia dentro de una imagen objetivo, sin prompt de texto.
- Adaptación del sujeto insertado a la nueva pose, escala y escena.
- Edición guiada por máscaras: la máscara de referencia selecciona el elemento y la máscara objetivo define su ubicación.
- Cobertura multicategoría con un único modelo: accesorios, animales, prendas de ropa, personas y objetos generales.
- Inpainting y edición de imagen de extremo a extremo con salida image-to-image.
- Funcionamiento en 16 pasos de inferencia en BF16 sobre GPU NVIDIA.
- API de Python y scripts de demostración incluidos en el repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad de audio.

## Casos de uso

- Comercio electrónico y catálogo de producto: a partir de una imagen de referencia de un accesorio o prenda y una foto de la modelo o maniquí objetivo, InsertFuse coloca el artículo con la pose correcta, lo que evita sesiones fotográficas adicionales por variante de color o producto.
- Prueba virtual de prendas y accesorios: la máscara de referencia selecciona la prenda y la máscara objetivo define la zona del cuerpo; el adaptador ajusta la prenda a las manos, torso o cabeza del usuario en la foto destino.
- Composición publicitaria: insertar un producto en una escena ya fotografiada sin reintentar la fotografía, usando la máscara destino para delimitar el espacio disponible y la referencia para el objeto.
- Retoque y edición creativa: añadir animales u objetos a una fotografía manteniendo coherencia de iluminación y perspectiva, sin redactar prompts, lo que reduce la curva de uso para editores no técnicos.
- Integración de activos en escenarios 3D o renderizados: insertar un elemento de una imagen de referencia en un plano renderizado para previsualizar composiciones antes de la producción final.
- Automatización de pipelines de contenido visual: el flujo es determinista en sus entradas (dos máscaras) y puede orquestarse en lote con la API de Python del repositorio, admitiendo verificación mediante los checksums SHA256 publicados.
- Prototipado de investigación en edición guiada por referencia: el adaptador sobre Qwen-Image-Edit-2511 permite reproducir el método del artículo y comparar con líneas base sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo arXiv (2608.06490), pero no se incluyen tablas numéricas de métricas (FID, CLIP, SSIM, etc.) en el material proporcionado. Tampoco se publican cifras de latencia ni throughput.

## Requisitos de hardware

- GPU NVIDIA con soporte de BF16 obligatoria según la model card; no se documenta soporte para CPU ni Apple Silicon.
- VRAM: no se indica una cifra oficial. El adaptador pesa 3,40 GB en BF16 y debe cargarse junto con Qwen-Image-Edit-2511, de modo que la VRAM total depende del modelo base, cuyo requisito no está detallado en la información disponible.
- La inferencia se ejecuta en 16 pasos, lo que reduce el coste frente a un muestreo de más pasos, aunque no se aportan tiempos medidos.
- No se especifican modelos de GPU concretos recomendados (A100, H100, RTX 4090, etc.); solo se exige compatibilidad BF16.
- Opciones de despliegue: el repositorio oficial de GitHub con scripts `run_demo.sh`, API de Python y entorno gestionado con `uv`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un adaptador de difusión.
- Entorno de sistema: Linux x86-64 y Python 3.12.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| InsertFuse (LoRA sobre Qwen-Image-Edit-2511) | Adaptador de edición de imagen guiada por referencia | 3,40 GB en BF16 (adaptador) | no disponible | no disponible | no disponible | Hugging Face + GitHub + arXiv |
| Qwen/Qwen-Image-Edit-2511 | Modelo base de edición de imagen | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Pipelines de inpainting con máscaras (p. ej. Stable Diffusion Inpainting) | Modelo de inpainting | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa no es posible con los datos proporcionados; la única diferencia contrastada es que InsertFuse añade la condición de referencia explícita y el tokenizador de geometría de máscara sobre el mismo modelo base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el permiso de uso comercial del adaptador ni del modelo base; conviene consultar la licencia de Qwen/Qwen-Image-Edit-2511 antes de desplegar en producción.
- Solo se publica un checkpoint en BF16; no hay versiones cuantizadas (GGUF, FP8, INT8), lo que limita el despliegue en GPUs de gama de consumo con poca VRAM.
- No se documentan sesgos ni evaluaciones de robustez; al ser un modelo de difusión entrenado sobre datos de imagen, son esperables sesgos de representación de personas y objetos según el dataset de entrenamiento.
- Riesgo de alucinación visual: la inserción puede generar geometrías o texturas inconsistentes cuando la máscara de destino es pequeña, ambigua o incompatible con la perspectiva de la escena.
- La dependencia de dos máscaras implica que la calidad del resultado está acotada por la precisión de la segmentación manual o automática previa.
- El adaptador debe usarse junto con el tokenizador de geometría de máscara; cargar solo `model.safetensors` produce un comportamiento incorrecto.
- El código exige Linux x86-64, Python 3.12 y GPU NVIDIA con BF16; no hay soporte documentado para otros entornos.
- El repositorio tiene 45 descargas y 1 like en el momento de la consulta: es un lanzamiento reciente (21 de diciembre de 2026) con validación comunitaria muy limitada.
- No se especifican idiomas soportados ni capacidades textuales; no debe asumirse comprensión de instrucciones en lenguaje natural.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/guangzhaoli/InsertFuse
- Fichero del adaptador: https://huggingface.co/guangzhaoli/InsertFuse/blob/main/16step/model.safetensors
- Tokenizador de geometría de máscara: https://huggingface.co/guangzhaoli/InsertFuse/blob/main/16step/mask_geometry_tokenizer.safetensors
- Checksums: https://huggingface.co/guangzhaoli/InsertFuse/blob/main/16step/SHA256SUMS
- Configuración: https://huggingface.co/guangzhaoli/InsertFuse/blob/main/config.json
- Código de inferencia: https://github.com/guangzhaoli/InsertFuse
- Ejemplos: https://github.com/guangzhaoli/InsertFuse/tree/main/examples
- Artículo arXiv (resumen): https://arxiv.org/abs/2608.06490
- Artículo arXiv (PDF): https://arxiv.org/pdf/2608.06490
- Página del proyecto: https://insertfuse.github.io/
- Vídeo de demostración: https://insertfuse.github.io/#video
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
