# guangzhaoli/InsertFuse

## Resumen

InsertFuse es un adaptador LoRA para edición de imágenes guiada por referencia, desarrollado por el usuario guangzhaoli y construido sobre el modelo base Qwen/Qwen-Image-Edit-2511. Resuelve un problema concreto de composición fotográfica: seleccionar un sujeto en una imagen de referencia y marcar dónde debe insertarse en una escena destino, de modo que el modelo utilice la referencia para la apariencia del objeto y la escena destino para la colocación y la pose.

El repositorio publica un checkpoint de 16 pasos compuesto por dos ficheros: `model.safetensors` (el adaptador LoRA) y `mask_geometry_tokenizer.safetensors` (un tokenizador de geometría de máscara). El tamaño total del repositorio es de 3,4 GB y el pipeline declarado es image-to-image. Se trata de un trabajo de investigación asociado a un artículo en arXiv (2608.06490), con página de proyecto, paper e inferencia publicados.

Su relevancia radica en que aborda la inserción de objetos guiada por referencia con control espacial explícito mediante máscaras, un caso de uso poco cubierto por los modelos de edición de imagen generalistas, que suelen fallar al preservar la identidad del sujeto de referencia cuando se traslada a otra escena.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen-Image-Edit-2511 (arquitectura del modelo base: no disponible en la información proporcionada) |
| Parámetros totales | No disponible (el repo ocupa 3,4 GB e incluye adaptador LoRA y tokenizador de geometría de máscara) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el autor indica soporte de BF16 en GPU NVIDIA) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, `mask_geometry_tokenizer.safetensors`) |

## Arquitectura y entrenamiento

InsertFuse se distribuye como un adaptador LoRA que se aplica sobre el modelo base Qwen/Qwen-Image-Edit-2511, junto con un componente adicional denominado mask geometry tokenizer, que codifica la geometría de la máscara de inserción. El pipeline de inferencia está publicado en el repositorio de GitHub del autor (`insertfuse/pipeline.py`) y el checkpoint liberado está configurado para 16 pasos de muestreo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas más allá del mecanismo de condicionamiento por máscara y referencia descrito en la model card. El artículo asociado (arXiv:2608.06490) es la fuente indicada para los detalles de entrenamiento, pero su contenido no está incluido en la información proporcionada.

## Capacidades

- Inserción de objetos guiada por referencia: toma un sujeto seleccionado en una imagen de referencia y lo inserta en una escena destino.
- Control espacial mediante máscara: el usuario marca la región donde debe colocarse el objeto en la imagen destino.
- Preservación de apariencia: la apariencia del objeto proviene de la imagen de referencia.
- Adaptación de colocación y pose: la posición y la pose del objeto se ajustan a la escena destino.
- Edición image-to-image: el pipeline declarado es de imagen a imagen.
- Muestreo en 16 pasos: el checkpoint publicado está configurado para 16 pasos de inferencia.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, visión general, audio o modo de razonamiento.

## Casos de uso

- Composición publicitaria: insertar un producto recortado de una foto de catálogo en una escena de estilo de vida, marcando la región de la mesa o el estante donde debe aparecer y conservando la apariencia exacta del producto desde la referencia.
- Diseño de interiores y visualización de mobiliario: colocar un mueble concreto (silla, lámpara) extraído de una imagen de referencia en una fotografía de una habitación, respetando la perspectiva y la iluminación de la escena destino.
- Creación de contenido para comercio electrónico: generar variantes de una misma escena con distintos objetos insertados a partir de referencias, útil para probar combinaciones de producto sin sesiones de fotografía.
- Edición fotográfica creativa: añadir un sujeto (mascota, persona, objeto) a una fotografía existente manteniendo la identidad visual del sujeto de referencia y ajustando su pose al contexto.
- Prototipado de escenas para previsualización: insertar activos 3D renderizados o recortes en un fondo fotográfico para validar composiciones antes de una producción final.
- Automatización de pipelines de edición por lotes: integrar el pipeline de 16 pasos en un flujo que reciba pares de imagen de referencia, imagen destino y máscara, y genere la composición resultante de forma reproducible mediante el script de demo y los checksums SHA256 publicados.
- Investigación en edición de imágenes: servir como referencia reproducible para estudiar condicionamiento por máscara y transferencia de apariencia, dado que el paper, el código de inferencia y los pesos están publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte de BF16 (requisito explícito del autor).
- Entorno de inferencia: Linux x86-64, Python 3.12 y el gestor de paquetes `uv`.
- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 3,4 GB, pero el modelo base Qwen/Qwen-Image-Edit-2511 se carga por separado y su huella en memoria no está indicada.
- GPU recomendadas: no disponible. El autor solo especifica "NVIDIA GPU con soporte BF16", sin modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pipeline de inferencia propio del repositorio (`insertfuse/pipeline.py`) ejecutado mediante `run_demo.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El checkpoint está configurado para 16 pasos de muestreo, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia explícito es el modelo base Qwen/Qwen-Image-Edit-2511, sobre el que InsertFuse se aplica como adaptador LoRA; no se ofrecen datos de rendimiento ni de parámetros que permitan una comparación cuantitativa con alternativas de la misma categoría.

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| InsertFuse | Adaptador LoRA para inserción guiada por referencia | Qwen/Qwen-Image-Edit-2511 | No disponible | Hugging Face (repo `guangzhaoli/InsertFuse`) |
| Qwen/Qwen-Image-Edit-2511 | Modelo base de edición de imagen | No aplica | No disponible | Hugging Face |
| Alternativas de inserción de objetos guiada por referencia | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del adaptador ni del tokenizador de geometría de máscara, lo que impide confirmar si el uso comercial está permitido. Es un bloqueo potencial para producción.
- Dependencia del modelo base: el adaptador requiere cargar Qwen/Qwen-Image-Edit-2511 por separado, cuyas condiciones de licencia y requisitos de hardware no se detallan en la información disponible.
- Requisito de máscara: el flujo exige seleccionar el sujeto en la referencia y marcar la región de inserción en la escena destino; no se describe un modo totalmente automático sin máscara.
- Entorno de ejecución restringido: el autor indica Linux x86-64, Python 3.12, `uv` y GPU NVIDIA con BF16; no se menciona soporte para macOS, CPU ni GPUs sin BF16.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser un modelo de edición de imagen, el riesgo relevante sería la generación de artefactos o la alteración no deseada del fondo, pero no se documenta.
- Limitaciones de contexto o idioma: no disponible.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: proyecto de investigación reciente, sin validación comunitaria extensa.
- No se publican benchmarks ni comparativas de calidad frente a alternativas, por lo que el rendimiento real en producción no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guangzhaoli/InsertFuse
- Página de proyecto: https://insertfuse.github.io/
- Paper (arXiv:2608.06490): https://arxiv.org/abs/2608.06490
- Código de inferencia (GitHub): https://github.com/guangzhaoli/InsertFuse
- Pipeline de inferencia: https://github.com/guangzhaoli/InsertFuse/blob/main/insertfuse/pipeline.py
- Instrucciones para imágenes propias: https://github.com/guangzhaoli/InsertFuse#your-own-images
- Adaptador LoRA (16 pasos): https://huggingface.co/guangzhaoli/InsertFuse/blob/main/16step/model.safetensors
- Tokenizador de geometría de máscara: https://huggingface.co/guangzhaoli/InsertFuse/blob/main/16step/mask_geometry_tokenizer.safetensors
- Modelo base Qwen/Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
