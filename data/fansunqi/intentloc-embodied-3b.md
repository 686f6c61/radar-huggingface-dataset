# fansunqi/IntentLoc-Embodied-3B

## Resumen

IntentLoc-Embodied-3B es un modelo de vision-lenguaje (VLM) especializado en localizacion de objetos por expresion referencial (*referring-expression grounding*) en imagenes naturales, con salida en forma de punto (pointing). Lo desarrolla Sunqi Fan y un equipo academico (Tsinghua, Shanghai AI Laboratory) y se presenta en el articulo *IntentLoc: Reframing GUI Grounding as Intent-Level Object Detection* (arXiv:2612.32063), siendo esta la variante para imagenes naturales del modelo hermano IntentLoc-GUI-7B.

El problema que resuelve es la deteccion a nivel de intencion: dada una imagen y una frase como "pass me the glue stick", devuelve las coordenadas del objeto al que la frase se refiere. Parte del backbone Qwen2.5-VL-3B-Instruct (3.905 millones de parametros totales en pesos) al que se anade una cabeza de deteccion compuesta por una fusion visual dual con puerta, un encoder de 3 capas, un decoder de Crosshair Attention de 3 capas y un modulo DCAR (*Direct Cross-Attention Readout*).

Su relevancia radica en que supera a modelos especializados de embodied AI como Embodied-R1 en el benchmark RoboRefIt 2K (88,40 % frente a 85,58 %), con un modelo de solo 3.905 millones de parametros y un unico forward pass en inferencia, lo que lo hace viable en hardware modesto para agentes roboticos y manipulado de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM encoder-decoder sobre Qwen2.5-VL-3B-Instruct con cabeza propia: fusion visual dual con puerta, encoder de 3 capas, decoder Crosshair Attention de 3 capas y DCAR |
| Parametros totales | 3.905.208.334 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_pixels del procesador: 1.605.632) |
| Tipos de cuantizacion | No disponible; precision de referencia bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | other (pesos para uso en investigacion; codigo bajo MIT; hereda los terminos de Qwen2.5-VL-3B-Instruct) |
| Formato de pesos | safetensors (libreria transformers; repo de 7,8 GB) |

Datos adicionales de la arquitectura: 8 cabezas de atencion; distribucion objetivo isotropica gaussiana con sigma = 1,5 parches centrada en el punto anotado; tokens especiales adicionales `<|pointer_start|>`, `<|pointer_pad|>` y `<|pointer_end|>`.

## Arquitectura y entrenamiento

La arquitectura mantiene el backbone Qwen2.5-VL-3B-Instruct y le acopla un modulo de localizacion por intencion. El VLM codifica la instruccion en una *query* semantica a nivel de intencion mediante exponentes de los tokens de marcador (`<|pointer_start|>`, `<|pointer_pad|>`, `<|pointer_end|>`). Un detector encoder-decoder permite que esa query interaccione con las caracteristicas visuales, y Crosshair Attention enfoca progresivamente la zona objetivo. Finalmente, DCAR convierte los logits de la ultima atencion cruzada en una distribucion sobre parches cuyo centroide es la prediccion de punto. La inferencia es un unico forward pass y no usa `generate()` sino la funcion `locate()`.

El entrenamiento se realiza en dos fases sobre 2 x NVIDIA H20 con DeepSpeed ZeRO-3, usando el split de entrenamiento de RoboRefIt (35.000 expresiones referenciales de escenas interiores desordenadas, 66 categorias de objetos):

- Fase 1 (warm start): solo se entrena la cabeza de IntentLoc y los embeddings de los nuevos tokens, con el VLM congelado. 2.188 pasos / 1 epoca, learning rate 5e-5 con coseno y 3 % de warmup. Perdida: KL sobre parches + 0,1 x crosshair.
- Fase 2 (SFT conjunto): se entrenan todos los parametros. 2.188 pasos / 1 epoca, learning rate 5e-6 para el backbone, 1e-6 para la cabeza y 5e-5 para los modulos crosshair, con decaimiento lineal y 10 % de warmup. Perdida: 1,0 x LM + 0,5 x parche + 0,1 x crosshair.

El uso de una distribucion objetivo gaussiana en lugar de la distribucion uniforme sobre caja que sirve para GUI grounding es clave: con un objetivo uniforme, la misma receta solo alcanza 71,4 % en RoboRefIt, porque los objetivos en imagenes naturales son pequenos y a menudo curvos.

## Capacidades

- Localizacion por expresion referencial en imagenes naturales: dada una imagen y una frase en ingles, devuelve un punto normalizado (0, 0) en la esquina superior izquierda.
- Salida de pointing en un unico forward pass mediante la funcion `locate()` del paquete IntentLoc.
- Comprension de instrucciones en ingles (unico idioma declarado).
- Razonamiento espacial de bajo nivel: distingue el objeto referido entre multiples objetos de escenas interiores desordenadas.
- Capacidad heredada del backbone Qwen2.5-VL-3B-Instruct para procesar imagenes a resolucion nativa, limitada por el parametro `max_pixels` del procesador (1.605.632 para este checkpoint).
- No soporta `generate()`; no es un modelo de conversacion generativa, sino un detector-puntero.

## Casos de uso

- Robotica de manipulado en interiores: un brazo robotico recibe una orden natural como "pass me the glue stick" y el modelo devuelve el punto sobre el objeto, que se convierte en objetivo de agarre para el planificador de movimiento. Es adecuado porque resuelve grounding en un solo paso y con latencia de un forward pass.
- Asistentes para personas con movilidad reducida: un dispositivo de ayuda doméstica interpreta peticiones verbales y senala objetos en la imagen de la camara para guiar la mano o un brazo asistido.
- Generacion de datos para entrenamiento de politicas embodied: usar el modelo como etiquetador de pares (imagen, expresion) en escenas interiores para generar puntos de referencia automaticamente y ampliar datasets de manipulacion.
- Verificacion de escena en agentes multi-paso: dentro de un bucle de planificacion, el agente identifica un objeto concreto en la imagen de estado antes de ejecutar una accion (coger, abrir, mover).
- Anotacion asistida de datasets de object grounding: el modelo propone puntos sobre objetos a partir de descripciones en lenguaje natural, reduciendo el coste de etiquetado manual en dominios de mesa interior.
- Interfaces de seleccion visual para aplicaciones de escritorio en escenas capturadas con camara web: seleccionar un objeto real por descripcion ("the red mug") en lugar de por coordenadas.
- Investigacion en comparacion de metodos de grounding: al ser un checkpoint publicado con su pipeline reproducible (repo IntentLoc) y baseline Embodied-R1 en RoboRefIt 2K, sirve como referencia para evaluar nuevos encabezados de localizacion.

## Benchmarks y rendimiento

Precision point-in-region (%) en el split de test oficial RoboRefIt 2K, siguiendo el protocolo de Embodied-R1 (la prediccion es correcta si el punto cae dentro de la region objetivo):

| Modelo | RoboRefIt 2K (%) |
|---|---:|
| Qwen2.5-VL-3B (zero-shot) | 74,90 |
| Embodied-SFT | 83,85 |
| Embodied-R1 | 85,58 |
| IntentLoc-Embodied-3B | 88,40 |

El checkpoint puntua 1768/2000. Los numeros de Qwen2.5-VL, Embodied-SFT y Embodied-R1 estan citados del articulo de Embodied-R1. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no se evalua en tareas generativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. En bfloat16 con 3.905 millones de parametros, el peso ocupa aproximadamente 7,8 GB (tamano del repo), por lo que se necesita este margen mas la memoria de las activaciones de vision; una estimacion razonable es un rango de 8-12 GB, pero no consta una medicion oficial.
- GPU recomendadas: no disponibles en la informacion. El entrenamiento se realizo en 2 x NVIDIA H20, lo que no debe confundirse con requisitos de inferencia.
- Cabeza en consumer GPU: no hay confirmacion explicita en la informacion disponible.
- Opciones de despliegue: la model card especifica transformers con el paquete `intentloc` y `transformers` (pipeline declarado: object-detection). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo no usa `generate()` y requiere la funcion `locate()`.
- Latencia y throughput: no disponibles. La inferencia es un unico forward pass de modelo 3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RoboRefIt 2K (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntentLoc-Embodied-3B | 3.905.208.334 | No disponible | 88,40 | other (investigacion) | Hugging Face, repo IntentLoc |
| Embodied-R1 | No disponible | No disponible | 85,58 | No disponible en la informacion | Citado en articulo de Embodied-R1 |
| Embodied-SFT | No disponible | No disponible | 83,85 | No disponible en la informacion | Citado en articulo de Embodied-R1 |
| Qwen2.5-VL-3B-Instruct (zero-shot) | No disponible en la informacion | No disponible | 74,90 | Licencia Qwen (heredada) | Hugging Face |
| IntentLoc-GUI-7B (hermano, GUI) | 7B (segun nomenclatura) | No disponible | No disponible | other | Hugging Face |

Comparativa relevante: IntentLoc-Embodied-3B consigue 88,40 % frente a 85,58 % de Embodied-R1 y 74,90 % del backbone base sin ajuste, siendo un modelo de 3.905M parametros. El hermano GUI esta orientado a localizacion en interfaces graficas y no es directamente comparable en RoboRefIt.

## Limitaciones y advertencias

- Localiza un solo objeto por expresion; no enumera ni cuenta instancias.
- Entrenado en escenas de mesa interior de RoboRefIt (66 categorias de objetos): no es un detector de proposito general; imagenes de exterior, medicas o de documentos estan fuera de distribucion.
- Siempre devuelve un punto: no puede abstenerse cuando la expresion no corresponde a ningun objeto de la imagen.
- Los objetivos pequenos y fuertemente ocluidos son el principal modo de fallo.
- Solo soporta ingles.
- Licencia "other": los pesos publicados son para uso en investigacion; el codigo es MIT, pero el modelo hereda los terminos de licencia de Qwen2.5-VL-3B-Instruct. Hay que revisar esos terminos antes de cualquier uso comercial.
- Los datos de entrenamiento y evaluacion (RoboRefIt) se redistribuyen por sus autores originales, no por este repositorio.
- No soporta `generate()`: hay que usar `locate()` del paquete intentloc; no pre-redimensionar la imagen (entrada a resolucion nativa, limitada por `max_pixels` = 1.605.632).
- El prompt debe incluir `system_message=REG_SYSTEM_MESSAGE`; en caso contrario el comportamiento no esta garantizado.
- Instalacion previa del repo: `git clone https://github.com/fansunqi/IntentLoc`, `pip install -r requirements.txt && pip install -e .`.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/IntentLoc-Embodied-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Modelo hermano (GUI): https://huggingface.co/fansunqi/IntentLoc-GUI-7B
- Paper (arXiv): https://arxiv.org/abs/2612.32063
- Hugging Face Papers: https://huggingface.co/papers/2612.32063
- PDF del paper: https://github.com/fansunqi/IntentLoc/blob/main/assets/IntentLoc_paper.pdf
- Codigo: https://github.com/fansunqi/IntentLoc
- Pagina del proyecto: https://intentloc.vercel.app/
