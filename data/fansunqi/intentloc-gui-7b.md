# fansunqi/IntentLoc-GUI-7B

## Resumen

IntentLoc-GUI-7B es un checkpoint de 7B publicado por el autor fansunqi que implementa el modelo presentado en el articulo *IntentLoc: Reframing GUI Grounding as Intent-Level Object Detection*. El modelo reformula el problema del GUI grounding (localizar el elemento de interfaz sobre el que actuar dada una instruccion en lenguaje natural) como una tarea de deteccion de objetos a nivel de intencion: en lugar de generar coordenadas como texto, convierte la instruccion en una consulta semantica que interactua con las caracteristicas visuales dentro de un detector encoder-decoder y produce una distribucion de probabilidad sobre parches de la imagen.

Se construye sobre el backbone Qwen2.5-VL-7B-Instruct (aproximadamente 8,9 mil millones de parametros totales segun los pesos safetensors, de los cuales unos 0,63B corresponden a la cabeza IntentLoc) y anade un mecanismo de Crosshair Attention que refina progresivamente la localizacion. La salida se lee directamente de la atencion cruzada final del decoder, lo que evita la decodificacion autorregresiva de coordenadas y sus problemas asociados de cuantizacion y desalineacion.

El modelo es relevante para el desarrollo de agentes GUI y sistemas de computer-use, donde la precision de localizacion es el cuello de botella principal. Reporta un 58,7 de Top-1 en ScreenSpot-Pro, frente al 26,8 del Qwen2.5-VL-7B-Instruct base y el 44,6 de GUI-Actor-7B, lo que supone una mejora sustancial en el estado del arte de la tarea segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (Qwen2.5-VL-7B) + cabeza IntentLoc: fusion visual dual con gating, encoder Transformer de 4 capas, decoder Crosshair Attention de 4 capas y lectura por atencion cruzada directa |
| Parametros totales | 8.919.069.200 (~8,9B; ~7B backbone + ~0,63B cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | other (pesos para uso de investigacion; el codigo es MIT; hereda los terminos de Qwen2.5-VL-7B-Instruct) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen2.5-VL-7B-Instruct y le anade una cabeza de deteccion compuesta por una fusion visual dual con gating, un encoder Transformer de 4 capas, un decoder Crosshair Attention de 4 capas con 8 cabezas de atencion y un mecanismo de lectura por atencion cruzada directa. La instruccion se transforma en una consulta semantica mediante un token placeholder (`<|pointer_start|>`, `<|pointer_pad|>`, `<|pointer_end|>`) cuyo estado oculto de la ultima capa alimenta la cabeza, que lo convierte en una distribucion sobre parches de la imagen. La inferencia es un unico forward pass del VLM; la clase del modelo no soporta `generate()`, sino que expone la funcion `locate()`.

El entrenamiento se realizo en dos etapas sobre 8 GPU H20 con DeepSpeed ZeRO-3. La etapa 1 (warm start) entrena solo la cabeza IntentLoc y los embeddings de los nuevos tokens con el VLM congelado, con learning rate 5e-5, scheduler coseno y 3% de warmup, usando GUI-Actor-Data una vez y una perdida combinada de KL sobre parches mas 0,1 veces la perdida de crosshair. La etapa 2 (SFT conjunto) entrena todos los parametros con learning rate 5e-6 para el backbone, 1e-6 para la cabeza y 5e-5 para los modulos crosshair, scheduler lineal y 10% de warmup, sobre GUI-Actor-Data una vez mas anotaciones adicionales de grounding dos veces; la perdida es 1,0 LM + 0,5 patch + 0,1 crosshair. El batch global es de 64 y se entrena 1 epoca por etapa. Este checkpoint corresponde al paso 20.000 de 22.113 y usa cuatro capas encoder/decoder (la configuracion principal del articulo usa tres). GUI-Actor-Data contiene 1,25M muestras; las anotaciones adicionales cubren software profesional en chino e ingles y el subconjunto liberado, IntentLoc-Grounding-Data, tiene 78.853 muestras.

## Capacidades

- GUI grounding a nivel de intencion: localiza el elemento de interfaz sobre el que actuar dada una instruccion en lenguaje natural, devolviendo un punto de click normalizado y las crosshairs por capa del decoder.
- Deteccion de objetos sobre capturas de pantalla: el pipeline declarado es object-detection, con salida como distribucion sobre parches.
- Comprension visual de interfaces: hereda del backbone Qwen2.5-VL la capacidad de interpretar capturas de pantalla de alta resolucion.
- Soporte bilingue en ingles y chino, tanto en instrucciones como en el software cubierto por los datos de entrenamiento.
- Integracion en pipelines de agentes GUI y computer-use como modulo de localizacion previo a la accion.
- No soporta `generate()`: la interfaz de uso es `locate()`, con un unico forward pass.
- No se documenta soporte de tool calling ni de razonamiento multi-paso mas alla de la localizacion.

## Casos de uso

- Automatizacion de tareas de escritorio: un agente recibe una instruccion como "abre el menu de ajustes" y usa `locate()` para obtener el punto de click sobre la captura de pantalla; la precision en ScreenSpot-Pro (58,7 Top-1) lo hace adecuado para entornos profesionales con interfaces densas.
- Agentes de computer-use en entornos empresariales: al cubrir software profesional en chino e ingles, puede integrarse en asistentes que operan aplicaciones ofimaticas y herramientas internas.
- Testing automatizado de interfaces: localizar elementos por intencion ("el boton de guardar") en lugar de por selector CSS permite generar pruebas de UI robustas ante cambios de layout.
- Asistencia a personas con movilidad reducida: traduccion de instrucciones verbales en clicks concretos sobre la pantalla, con salida de coordenadas normalizadas directamente utilizables.
- RPA (automatizacion robotica de procesos): sustituto o complemento de selectores fragiles en flujos que cruzan aplicaciones de escritorio y web.
- Evaluacion comparativa de modelos de grounding: el checkpoint y el benchmark Atypical-GUI-Bench permiten reproducir y extender la comparacion con GUI-Actor y Qwen2.5-VL fine-tuneado bajo el mismo protocolo.
- Investigacion en deteccion visual guiada por lenguaje: la arquitectura de Crosshair Attention y la lectura por atencion cruzada directa sirven como base para experimentos sobre localizacion sin decodificacion autorregresiva.

## Benchmarks y rendimiento

Top-1 en ScreenSpot-Pro (redimensionado a 3200x1800 px, protocolo GUI-Actor), segun la model card:

| Modelo | ScreenSpot-Pro (Top-1) |
|---|---:|
| Qwen2.5-VL-7B-Instruct | 26,8 |
| Qwen2.5-VL-7B-Finetuned (mismos datos) | 42,4 |
| GUI-Actor-7B | 44,6 |
| IntentLoc-GUI-7B (este checkpoint) | 58,7 |

El articulo reporta 49,2 para IntentLoc-GUI-7B entrenado solo con datos de GUI-Actor; este checkpoint, que anade las anotaciones extra y usa cuatro capas decoder, alcanza 58,7. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,8 GB solo para pesos, mas overhead de activaciones y cache; en la practica se recomienda disponer de 24 GB o mas.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue comodo; en consumer, RTX 4090 (24 GB) es el minimo practico en bfloat16.
- Cabe en GPU consumer de gama alta con 24 GB (RTX 4090, RTX 3090); no cabe en GPUs de 16 GB o menos sin cuantizacion, y no se documentan pesos cuantizados.
- Opciones de despliegue: la model card solo documenta inferencia con `transformers` y `flash_attention_2` a traves de la clase `IntentLocForConditionalGeneration` y la funcion `locate()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y `generate()` no esta soportado.
- Latencia y throughput: no disponible; la model card indica que la cabeza anade unos 0,6B de parametros y cierta latencia sobre el VLM puro, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntentLoc-GUI-7B | ~8,9B | no disponible | 58,7 | other (investigacion) | Hugging Face |
| GUI-Actor-7B | ~7B | no disponible | 44,6 | no disponible | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~7B | no disponible | 26,8 | no disponible (heredada de Qwen) | Hugging Face |
| Qwen2.5-VL-7B-Finetuned (mismos datos) | ~7B | no disponible | 42,4 | no disponible | no disponible |

## Limitaciones y advertencias

- Siempre predice una localizacion: no puede rechazar instrucciones no localizables, lo que genera falsos positivos en produccion.
- Los objetivos que ocupan solo unos pocos parches siguen siendo dificiles; la precision cae bruscamente para elementos muy pequenos en capturas de muy alta resolucion.
- La cabeza anade unos 0,6B de parametros y latencia sobre el VLM puro.
- Entrenado especificamente con datos de GUI grounding; no es un detector de objetos de proposito general.
- Solo soporta ingles y chino; no se documenta cobertura de otros idiomas.
- Los pesos liberados son para uso de investigacion; el uso comercial queda restringido por la licencia "other" y por los terminos heredados de Qwen2.5-VL-7B-Instruct.
- El articulo esta en revision y la informacion de citacion aun no esta publicada; el checkpoint usa cuatro capas encoder/decoder frente a las tres de la configuracion principal del articulo, y se entreno antes de finalizar el subconjunto de datos liberado.
- Riesgo de alucinacion de coordenadas ante instrucciones ambiguas o capturas fuera de distribucion; no se documentan sesgos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansunqi/IntentLoc-GUI-7B
- Codigo: https://github.com/fansunqi/IntentLoc
- Benchmark Atypical-GUI-Bench: https://huggingface.co/datasets/fansunqi/Atypical-GUI-Bench
- Datos de grounding liberados: https://huggingface.co/datasets/fansunqi/IntentLoc-Grounding-Data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Datos GUI-Actor: https://huggingface.co/datasets/cckevinn/GUI-Actor-Data
