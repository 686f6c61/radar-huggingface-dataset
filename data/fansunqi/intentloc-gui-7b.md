# fansunqi/IntentLoc-GUI-7B

## Resumen

IntentLoc-GUI-7B es un modelo de grounding visual para interfaces graficas (GUI grounding) desarrollado por Sunqi Fan y colaboradores, presentado en el articulo *IntentLoc: Reframing GUI Grounding as Intent-Level Object Detection* (arXiv:2612.32063). Se construye sobre el backbone Qwen2.5-VL-7B-Instruct y anade una cabeza detectora de aproximadamente 0,63B de parametros que reformula el problema de localizar un elemento en pantalla como una tarea de deteccion de objetos a nivel de intencion.

En lugar de generar coordenadas como texto, el modelo transforma la instruccion en una consulta semantica que interactua con las caracteristicas visuales mediante un encoder de 4 capas y un decoder con Crosshair Attention de 4 capas, produciendo una distribucion de probabilidad sobre parches de la imagen. El checkpoint tiene 8.919.069.200 parametros totales en bfloat16 y un tamano de repositorio de 17,8 GB.

Su relevancia radica en la mejora de precision frente a alternativas del mismo tamano: alcanza 58,7 de Top-1 en ScreenSpot-Pro, frente a 44,6 de GUI-Actor-7B y 26,8 del Qwen2.5-VL-7B-Instruct base. Esta pensado para agentes de computer-use que necesitan hacer clic en el elemento correcto a partir de una instruccion en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen2.5-VL-7B-Instruct + cabeza IntentLoc (fusion visual dual con compuerta, encoder Transformer de 4 capas, decoder Crosshair Attention de 4 capas, lectura directa por cross-attention) |
| Parametros totales | 8.919.069.200 (~7B backbone + ~0,63B cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | other (pesos para uso en investigacion; codigo MIT; hereda terminos de Qwen2.5-VL-7B-Instruct) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del VLM Qwen2.5-VL-7B-Instruct y le acopla una cabeza especifica de deteccion a nivel de intencion. La instruccion se convierte en una consulta semantica mediante tokens placeholder (`<|pointer_start|>`, `<|pointer_pad|>`, `<|pointer_end|>`); el estado oculto de la ultima capa de ese token actua como query que se fusiona con las caracteristicas visuales (fusion dual con compuerta) y pasa por un encoder Transformer de 4 capas y un decoder de Crosshair Attention de 4 capas con 8 cabezas de atencion. La salida es una distribucion de probabilidad sobre parches de imagen leida directamente de la cross-attention final del decoder, en lugar de coordenadas generadas autoregresivamente.

El entrenamiento se realizo en dos etapas sobre 8 GPU H20 con DeepSpeed ZeRO-3. La etapa 1 (warm start) entrena solo la cabeza IntentLoc y los embeddings de los nuevos tokens con el VLM congelado, usando GUI-Actor-Data (1,25M muestras), learning rate 5e-5 con cosine y 3% de warmup, con loss de KL sobre parches mas 0,1 veces la loss de crosshair. La etapa 2 es un SFT conjunto de todos los parametros con GUI-Actor-Data mas anotaciones adicionales de grounding de software profesional en chino e ingles (subconjunto publicado: IntentLoc-Grounding-Data, 78.853 muestras), learning rate 5e-6 para el backbone, 1e-6 para la cabeza y 5e-5 para los modulos crosshair, con loss combinada 1,0 LM + 0,5 patch + 0,1 crosshair. El checkpoint publicado corresponde al paso 20.000 de 22.113 y usa 4 capas de encoder/decoder, mientras que la configuracion principal del articulo usa 3.

## Capacidades

- Grounding visual de elementos de interfaz a partir de instrucciones en lenguaje natural (GUI grounding).
- Deteccion de objetos a nivel de intencion con salida de distribucion sobre parches y punto de clic normalizado.
- Crosshair Attention progresiva por capa del decoder, con crosshairs intermedios por capa.
- Soporte de instrucciones en ingles y chino.
- Inferencia en un unico forward pass del VLM (no usa generacion autoregresiva de coordenadas).
- Integracion con el pipeline de transformers mediante la clase `IntentLocForConditionalGeneration` y la funcion `locate()`.
- Pensado para agentes de computer-use y automatizacion de escritorio.
- No soporta `generate()` en esta clase de modelo; la lectura se hace con `locate()`.

## Casos de uso

- Automatizacion de escritorio y agentes computer-use: el modelo recibe una captura de pantalla y una instruccion ("abrir el menu de ajustes") y devuelve el punto de clic normalizado, lo que permite a un agente ejecutar acciones sobre la GUI sin generar coordenadas como texto.
- Testing automatizado de interfaces: en pipelines de QA se puede usar para localizar botones, campos o menus por su descripcion semantica y verificar que existen y son clicables en cada build.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural a coordenadas de clic para usuarios con dificultades motoras que operan mediante voz o mandos.
- RPA (automatizacion robotica de procesos) sobre aplicaciones de escritorio: sustituir selectores fragiles por grounding visual cuando la UI cambia de layout o de idioma.
- Evaluacion de modelos de grounding: el checkpoint sirve como referencia en ScreenSpot-Pro y en el benchmark Atypical-GUI-Bench publicado por los autores.
- Investigacion en deteccion visual guiada por lenguaje: la cabeza IntentLoc con Crosshair Attention es reutilizable como componente de investigacion para tareas de localizacion con queries semanticas.
- Soporte multilingue en entornos corporativos: al cubrir ingles y chino, puede operar sobre software profesional en ambos idiomas, que es el dominio de las anotaciones adicionales de entrenamiento.

## Benchmarks y rendimiento

Top-1 accuracy en ScreenSpot-Pro (redimensionado a 3200x1800 px, protocolo GUI-Actor):

| Modelo | ScreenSpot-Pro |
|---|---:|
| Qwen2.5-VL-7B-Instruct | 26,8 |
| Qwen2.5-VL-7B-Finetuned (mismos datos) | 42,4 |
| GUI-Actor-7B | 44,6 |
| IntentLoc-GUI-7B (este checkpoint) | 58,7 |

El articulo reporta 49,2 para IntentLoc-GUI-7B entrenado solo con datos de GUI-Actor; este checkpoint anade las anotaciones extra de grounding y usa cuatro capas de decoder en lugar de tres.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos (8,919B parametros x 2 bytes), mas overhead de activaciones y del procesador visual; en la practica se recomienda una GPU de 24 GB o superior.
- GPU recomendadas: A100 40/80 GB, H100, H20 (la familia usada en entrenamiento) o RTX 4090 de 24 GB para inferencia con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 con atencion FlashAttention 2; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: transformers con el paquete `intentloc` del repositorio de codigo (clase `IntentLocForConditionalGeneration` y funcion `locate()`), con `attn_implementation="flash_attention_2"` y `device_map`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el autor indica que `generate()` no esta soportado por esta clase.
- Latencia y throughput: no disponibles. El autor senala que la cabeza anade cierta latencia sobre el VLM puro, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntentLoc-GUI-7B | ~8,9B (7B backbone + 0,63B cabeza) | no disponible | 58,7 | other (investigacion) | Hugging Face, codigo en GitHub |
| GUI-Actor-7B | ~7B | no disponible | 44,6 | no disponible en la informacion | Hugging Face (dataset GUI-Actor-Data) |
| Qwen2.5-VL-7B-Instruct | ~7B | no disponible | 26,8 | licencia de Qwen2.5-VL | Hugging Face |
| Qwen2.5-VL-7B-Finetuned (mismos datos) | ~7B | no disponible | 42,4 | no disponible | no disponible |

## Limitaciones y advertencias

- Siempre predice una localizacion: no puede rechazar instrucciones no localizables en la imagen.
- Los objetivos que ocupan solo unos pocos parches siguen siendo dificiles; la precision cae bruscamente para elementos muy pequenos en capturas de muy alta resolucion.
- La cabeza anade aproximadamente 0,63B de parametros y algo de latencia respecto al VLM puro.
- Entrenado sobre datos de GUI grounding: no es un detector de objetos de proposito general.
- El checkpoint se entreno antes de finalizar el subconjunto de datos publicado y usa 4 capas de encoder/decoder frente a las 3 del articulo, por lo que los resultados pueden diferir de los reportados.
- Los pesos se liberan para uso en investigacion; el codigo es MIT y el modelo hereda los terminos de licencia de Qwen2.5-VL-7B-Instruct. Verificar antes de uso comercial.
- No soporta `generate()`; hay que usar la API `locate()` del paquete `intentloc`.
- Idiomas soportados limitados a ingles y chino.
- Riesgo de alucinacion de localizaciones: al no poder abstenerse, puede devolver puntos plausibles pero incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansunqi/IntentLoc-GUI-7B
- Articulo (arXiv): https://arxiv.org/abs/2612.32063
- Hugging Face Papers: https://huggingface.co/papers/2612.32063
- PDF del articulo: https://github.com/fansunqi/IntentLoc/blob/main/assets/IntentLoc_paper.pdf
- Codigo: https://github.com/fansunqi/IntentLoc
- Pagina del proyecto: https://intentloc.vercel.app/
- Benchmark Atypical-GUI-Bench: https://huggingface.co/datasets/fansunqi/Atypical-GUI-Bench
- Datos de entrenamiento (subconjunto): https://huggingface.co/datasets/fansunqi/IntentLoc-Grounding-Data
- Dataset GUI-Actor-Data: https://huggingface.co/datasets/cckevinn/GUI-Actor-Data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
