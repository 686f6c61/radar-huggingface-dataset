# fastforks/sam2-1-hiera-large-video-fp16

## Resumen

`fastforks/sam2-1-hiera-large-video-fp16` es una conversion a precision mixta (FP16) del checkpoint `facebook/sam2.1-hiera-large` de Meta, publicada por el usuario `fastforks` el 17 de diciembre de 2026. No es un modelo nuevo ni un reentrenamiento: es el mismo modelo Segment Anything Model 2.1 (SAM 2.1) con el encoder Hiera-Large, redistribuido en formato safetensors y con la mayoria de tensores convertidos a FP16 para reducir el peso en disco de 898,08 MB a 758,12 MB.

SAM 2.1 es un modelo de segmentacion de imagen y video que, dado un prompt (punto, caja, mascara o texto), devuelve mascaras de objetos en fotogramas individuales o a lo largo de secuencias de video mediante un modulo de memoria. La relevancia de esta publicacion concreta es logistica: ofrece el checkpoint en safetensors (mas seguro y portable que el `.pt` original de PyTorch) y con menor huella de almacenamiento y descarga, manteniendo supuestamente la misma salida numerica en inferencia CUDA FP16.

El repo ocupa 0,8 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con image encoder Hiera-Large (vision transformer jerarquico) + prompt encoder + mask decoder + memory attention/encoder para video |
| Parametros totales | no disponible (el repo pesa 758,12 MB en FP16; el checkpoint original 898,08 MB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no tiene ventana de texto) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles a precision retenidos en FP32 (precision mixta); no se documentan GGUF, INT8 ni INT4 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`sam2.1-hiera-large-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SAM 2.1 de Meta: un image encoder Hiera-Large que extrae caracteristicas multiescala de cada fotograma, un prompt encoder que codifica puntos, cajas y mascaras de entrada, un mask decoder que produce las mascaras, y —para video— un modulo de memoria compuesto por memory attention, memory encoder y un video tracker que propaga la identidad del objeto entre fotogramas. El checkpoint incluye pesos del tracker de video cargados de forma perezosa (lazy), segun la validacion del autor.

No hubo entrenamiento adicional: la model card indica explicitamente que la conversion se hizo "without retraining". El proceso consistio en aplanar el checkpoint original (`sam2.1_hiera_large.pt`) con `flatten_checkpoint.py` y convertirlo a FP16 con `convert_fp16.py`, preservando en FP32 una lista explicita de tensores sensibles a la precision (patch embedding, ciertos bloques del trunk, proyecciones de atencion, mask decoder, prompt encoder y modulos de memoria). El SHA-256 del fichero resultante es `1df1a1faac39db179b037fd8e7e01c6152c3b21a6b3767d2c40ca82df0ed0ba8`.

## Capacidades

- Segmentacion de imagen a partir de prompts: puntos, cajas, mascaras o combinaciones de ellos.
- Segmentacion de video con propagacion de mascaras a lo largo de fotogramas mediante el modulo de memoria (video tracker).
- Seguimiento de multiples objetos simultaneamente (la validacion menciona dos objetos sobre seis fotogramas de DAVIS).
- Generacion de mascaras con logits y scores de objeto por prompt.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta tool calling ni agentes.
- No dispone de modo thinking, vision-language, audio ni capacidades multilingues.

## Casos de uso

- Edicion de video asistida: el modelo propaga la mascara de un objeto seleccionado en el primer fotograma a lo largo de toda la secuencia, lo que permite aplicar rotoscopia o reemplazo de fondo sin anotar fotograma a fotograma.
- Segmentacion interactiva en herramientas de anotacion: un anotador hace clic o dibuja una caja sobre un objeto y el modelo devuelve la mascara, acelerando la creacion de datasets de segmentacion.
- Analisis de video de vigilancia o trafico: seguimiento de vehiculos o peatones mediante prompts iniciales, extrayendo trayectorias y conteos por objeto.
- Procesamiento de imagen medica o cientifica: segmentacion de estructuras delimitadas por un punto o caja semilla, siempre que el dominio se haya validado con el modelo base.
- Automatizacion de pipelines de vision por computador: integracion como etapa de segmentacion previa a clasificacion, medicion o recorte en flujos batch sobre GPU.
- Despliegue en entornos con VRAM o ancho de banda limitados: al pesar 758 MB en FP16 frente a 898 MB del original, reduce el coste de descarga y almacenamiento en nodos de inferencia CUDA FP16 sin cambios de salida documentados.
- Reproducibilidad de experimentos: el formato safetensors y la verificacion SHA-256 facilitan auditoria y comparacion con el checkpoint original de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validacion de equivalencia funcional frente al checkpoint original: en una RTX 5060 Ti, cargando ambos en CUDA FP16, se obtuvieron tensores identicos en los modos `portable` (920 tensores, 1 llamada golden) y `kernels` (918 tensores, 1 llamada golden), y salidas identicas (mascaras, logits de mascara y scores de objeto) sobre seis fotogramas de DAVIS bike-packing con dos objetos y prompts de mascara y caja en el primer fotograma.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 758,12 MB en FP16, por lo que la inferencia en CUDA FP16 requiere al menos esa cantidad mas activaciones y buffers del tracker de video.
- GPU recomendadas: no se especifican; el autor valido en una RTX 5060 Ti (16 GB). Cualquier GPU NVIDIA con soporte CUDA FP16 y al menos 4-6 GB de VRAM deberia poder cargar el modelo, aunque el margen real depende de la resolucion de entrada y de la longitud del video.
- Cabe en GPU consumer: si, segun la validacion del autor en RTX 5060 Ti; no se documentan pruebas en GPUs de menor VRAM.
- Opciones de despliegue: la libreria declarada es `fastforks`; el modelo original se usa normalmente a traves del paquete `sam2` de Meta en PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| `fastforks/sam2-1-hiera-large-video-fp16` | no disponible (758,12 MB FP16) | Imagen y video, sin ventana de texto | Apache-2.0 | Hugging Face (repo fastforks) |
| `facebook/sam2.1-hiera-large` (base) | no disponible (898,08 MB FP32) | Imagen y video, sin ventana de texto | Apache-2.0 | Hugging Face / Meta |
| SAM 2.1 Hiera-Small / Base / Tiny | no disponibles en la informacion | Imagen y video | Apache-2.0 | Hugging Face / Meta |
| SAM (v1) ViT-H | no disponible en la informacion | Solo imagen | Apache-2.0 | Hugging Face / Meta |

La comparativa se limita a variantes de la misma familia SAM/SAM 2.1; no se dispone de datos de benchmarks para comparar rendimiento numerico entre ellas.

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: cualquier limitacion del SAM 2.1 Hiera-Large original (fallos en objetos muy pequenos, oclusiones prolongadas, dominios fuera de distribucion) se hereda intacta.
- La equivalencia numerica solo se valido en CUDA FP16 sobre una RTX 5060 Ti y un clip de seis fotogramas; no hay garantia documentada en otras GPUs, otros modos de precision ni secuencias mas largas.
- Los tensores sensibles a la precision se mantienen en FP32 de forma selectiva; modificar la lista de claves preservadas puede degradar la calidad de las mascaras.
- El repo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026: es una publicacion de terceros sin adopcion demostrada, por lo que conviene verificar el SHA-256 antes de usarlo en produccion.
- No es un modelo de lenguaje: no admite prompts textuales ni tareas de generacion, razonamiento o codigo.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso NOTICE y la atribucion a Meta y al conversor.
- Requiere el runtime `fastforks` o adaptar los pesos al paquete `sam2` de Meta; la libreria declarada no es la oficial.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam2-1-hiera-large-video-fp16
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-large
- Repositorio SAM 2 de Meta: https://github.com/facebookresearch/sam2
- Checkpoint original: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_large.pt
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
