# csrstka/Inkling-2-Mini-oQ4e-fp16

## Resumen

Inkling-2-Mini-oQ4e-fp16 es una distribucion cuantizada del modelo Inkling-2-Mini, publicada por el usuario csrstka en Hugging Face. Se trata de un checkpoint multimodal (lenguaje mas vision) de aproximadamente 26.388 millones de parametros en el modulo de lenguaje y 318 millones en el modulo de vision, cuantizado mediante la herramienta oQ (oMLX v0.8.4) con un esquema de precision mixta que combina NVFP4, affine 4-bit y affine 8-bit junto con algunas capas en BF16, FP16 y FP32.

El resultado es un checkpoint de 16,283 GiB de almacenamiento con un promedio efectivo de 5,237 bits por peso, lo que reduce de forma sustancial el espacio necesario frente a los pesos originales en alta precision. La distribucion esta pensada para el ecosistema MLX de Apple, ya que la libreria declarada es mlx y los formatos de cuantizacion empleados (NVFP4 y affine) estan orientados a la inferencia en hardware Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo de unos 26.000 millones de parametros con vision integrada en equipos con memoria unificada moderada, algo inviable con pesos en FP16. La informacion publicada por el autor se centra exclusivamente en el esquema de cuantizacion y el desglose de almacenamiento; no se detallan arquitectura interna, datos de entrenamiento, licencia ni idiomas, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no la documenta; el tag `inkling2_loop` sugiere una variante de la familia Inkling 2) |
| Parametros totales | 26.388.646.400 (modulo de lenguaje: 26.388B; vision: 0.318B; total logico del checkpoint: 26.707B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: NVFP4 grupo 16 (76,327% de los pesos), affine 4-bit grupo 64 (15,265%), affine 8-bit grupo 64 (5,887%), BF16 (1,190%), FP16 (0,005%), FP32 (1,325%); promedio efectivo 5,237 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx); repo de 34,4 GB, checkpoint cuantizado de 16,283 GiB |
| Tamano del checkpoint | 17,484 GB / 16,283 GiB en almacenamiento |
| Herramienta de cuantizacion | oQ (oMLX v0.8.4) |
| Modalidad | texto y vision (modulo de vision de 0,318B de parametros) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Inkling-2-Mini: no se especifica si es un transformer denso, un MoE o una variante hibrida, ni el numero de capas, dimensiones ocultas o mecanismo de atencion. El tag `inkling2_loop` apunta a una posible variante de la familia Inkling 2, pero no hay informacion publicada que permita confirmar detalles estructurales. Tampoco se indican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion. El autor aplico oQ (oMLX v0.8.4), una herramienta de cuantizacion de precision mixta que asigna distintos formatos segun la sensibilidad de cada tensor. La mayor parte de los pesos (20.384B, el 76,327%) se almacena en NVFP4 con grupo 16, un formato de coma flotante de 4 bits con escala por bloque; un 15,265% (4.077B) usa affine 4-bit con grupo 64; un 5,887% (1.572B) se mantiene en affine 8-bit; y una fraccion pequena conserva BF16 (1,190%), FP16 (0,005%) y FP32 (1,325%), presumiblemente capas sensibles como normas o embeddings. El resultado es un promedio de 5,237 bits por peso, con un checkpoint final de 16,283 GiB frente a los 34,4 GB del repo completo.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, segun el modulo de lenguaje de 26.388B de parametros.
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0,318B de parametros, por lo que se espera soporte de entrada multimodal, aunque el autor no detalla tareas concretas.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y ocupa 16,283 GiB, por lo que encaja en equipos con memoria unificada de 24 GB o mas (MacBook Pro M-series con 24-32 GB, Mac Studio). Se cargaria con la libreria mlx y permitiria ejecutar un modelo de 26B en local sin GPU dedicada.
- Prototipado de asistentes multimodales: al incluir modulo de vision, sirve para experimentar con pipelines de imagen mas texto (descripcion de imagenes, preguntas sobre capturas) en entornos de desarrollo sobre macOS.
- Evaluacion de tecnicas de cuantizacion: el desglose por formatos (NVFP4, affine 4/8-bit, BF16/FP32) lo convierte en un caso de estudio util para comparar calidad frente al modelo original en alta precision y medir el impacto de la precision mixta.
- Despliegue en estaciones de trabajo sin GPU NVIDIA: al depender de MLX, permite servir el modelo en hardware Apple donde no hay CUDA, cubriendo necesidades de inferencia interna o demos.
- Investigacion sobre modelos de ~26B con vision: util como checkpoint de referencia para estudiar el comportamiento de modelos multimodales de ese tamano bajo cuantizacion agresiva.
- Pruebas de integracion en aplicaciones de escritorio macOS: la reduccion a 16 GiB facilita empaquetar el modelo en apps nativas que usen MLX como backend de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta el esquema de cuantizacion y el desglose de almacenamiento; no hay datos de MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo sin cuantizar.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el checkpoint ocupa 16,283 GiB en almacenamiento; para inferencia hay que sumar la cache KV y los buffers de activaciones, por lo que se recomienda un minimo de 24 GB de memoria unificada y, para contextos largos, 32 GB o mas.
- GPU recomendadas: hardware Apple Silicon (familias M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra) al ser un checkpoint MLX. No es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con 24 GB o mas de memoria unificada. En GPUs de consumo NVIDIA no se puede usar directamente sin conversion de formato.
- Opciones de despliegue: libreria mlx (MLX de Apple) y el ecosistema oMLX asociado a la herramienta de cuantizacion. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, se trata de un checkpoint cuantizado de ~26B con vision en formato MLX, categoria en la que existen otras distribuciones comunitarias, pero sin datos publicados no es posible establecer una comparativa fiable.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; hay que contactar con el autor o consultar el modelo base antes de usarlo en produccion.
- No se documentan los idiomas soportados ni el rendimiento por idioma; el comportamiento en castellano es incierto.
- La cuantizacion a un promedio de 5,237 bits/peso puede degradar la calidad respecto al modelo original, especialmente en tareas sensibles como matematicas o codigo; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no hay datos especificos del autor.
- Sesgos conocidos: no disponibles; dependen del dataset de entrenamiento del modelo base, que no se documenta.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Dependencia del ecosistema MLX: no es portable directamente a CUDA, lo que limita su uso en infraestructura NVIDIA.
- El repo tiene 34,4 GB aunque el checkpoint cuantizado ocupe 16,283 GiB; conviene revisar que archivos se descargan para no duplicar espacio.
- Modelo publicado por un usuario individual (csrstka) sin documentacion de procedencia del modelo base; verificar el origen de Inkling-2-Mini antes de confiar en el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/csrstka/Inkling-2-Mini-oQ4e-fp16
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
