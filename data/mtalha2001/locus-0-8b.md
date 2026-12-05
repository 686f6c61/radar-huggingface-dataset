# MTalha2001/LOCUS-0.8B

## Resumen

Locus-0.8B es un modelo de grounding visual especializado que localiza una expresion referencial en una imagen y devuelve su caja delimitadora, o bien responde que el objeto no esta presente. Lo desarrolla MTalha2001 y se construye sobre Qwen/Qwen3.5-0.8B, al que se anade una cabeza de cajas pequena y se aplica un ajuste fino completo del modelo de lenguaje y del merger de vision. El modelo resuelve el problema de la comprension de expresiones referenciales (referring expression comprehension) con un enfoque poco habitual: decodificacion especulativa sobre los propios tokens de coordenadas.

La receta, denominada Locus (Locate Once, Check Until Settled), prellena la imagen una sola vez y ejecuta cada expresion como una rama corta sobre el prefijo cacheado. La cabeza de cajas redacta la caja en una pasada y el modelo verifica en paralelo todos los tokens de coordenadas mediante iteracion de Jacobi hasta que el borrador deja de cambiar. Con aceptacion exacta, la caja devuelta coincide con la respuesta greedy del propio modelo, alcanzada en unas pocas pasadas en lugar de un paso de decodificacion por token.

La version v1.1 (noviembre de 2026) incorpora respuestas de "no esta en la imagen", mejora notable en objetos pequenos y un entrenamiento ampliado con filas sin objetivo, de contraste de categoria, de objetivo pequeno e intercambio de sustantivos, ademas de aumentacion de oclusion, zoom, texto y cambios fotometricos. El modelo tiene 765,5 millones de parametros, licencia Apache-2.0 y esta pensado exclusivamente para consultas de grounding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-0.8B) con cabeza de cajas anadida y verificador de coordenadas por iteracion de Jacobi |
| Parametros totales | 765.512.517 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`); el codificador de vision, tokenizer y pesos restantes se descargan de Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer multimodal con codificador de vision y merger, y le anade una cabeza de cajas que redacta la caja delimitadora en una sola pasada. La innovacion principal es el esquema de verificacion: el borrador de la cabeza se renderiza como los tokens de coordenadas que el modelo escribiria y el modelo los verifica en paralelo mediante iteracion de Jacobi hasta la convergencia. Con `accept=1.0` el resultado es exactamente la respuesta greedy del modelo; con `accept=0.5` se usa aceptacion tipica, que reduce el numero de pasadas a costa de no ser exactamente greedy. El modelo exige GPU CUDA para inferencia.

El entrenamiento consistio en un ajuste fino completo del modelo de lenguaje y del merger de vision con lr 1e-5, cabeza y verificador entrenados conjuntamente, durante 48.000 pasos con lotes de 4 imagenes x 4 expresiones. Los datos son las particiones de entrenamiento de RefCOCO, RefCOCO+ y RefCOCOg, mas un 15% de filas adicionales: expresiones sin objetivo de gRefCOCO y filas de contraste de categoria, objetivo pequeno e intercambio de sustantivos construidas a partir de anotaciones de instancias de COCO-2017. Se aplica aumentacion con oclusores de COCO pegados (p = 0,3), zoom-out (0,15), reformulacion de la peticion (0,1) y cambios fotometricos (0,15). Toda imagen presente en cualquier particion de evaluacion se elimina de todas las particiones de entrenamiento.

## Capacidades

- Grounding visual: localiza una expresion referencial en una imagen y devuelve la caja `[x0, y0, x1, y1]` en pixeles.
- Respuesta de ausencia: detecta expresiones sin objetivo y responde "no esta en la imagen" (`no_target=True`, `box=None`), con un 56,5% de acierto en las expresiones sin objetivo de gRefCOCO en v1.1.
- Procesamiento por lotes de expresiones sobre una misma imagen: la imagen se prellena una vez y cada expresion se ejecuta como rama corta sobre el prefijo cacheado.
- Decodificacion especulativa con verificacion exacta o tipica (`accept=1.0` / `accept=0.5`) y modo de solo borrador (`verify=False`).
- Reproduccion de CUDA graphs para formas de imagen ya vistas (`graphs=True`), que reduce la latencia.
- Capacidad de grounding sobre objetos pequenos, mejorada en v1.1, especialmente con una segunda pasada a 1024².
- No es un modelo de proposito general: solo responde consultas de grounding; otras preguntas deben dirigirse al modelo base.

## Casos de uso

- Anotacion automatica de datasets de deteccion: dado un conjunto de imagenes y expresiones en lenguaje natural, el modelo genera cajas delimitadoras para preetiquetar datos de entrenamiento, con la ventaja de que la verificacion exacta garantiza que la caja coincide con la decodificacion greedy del modelo.
- Sistemas de busqueda visual por descripcion: un usuario describe un objeto ("el hombre de la camisa roja") y el modelo devuelve su ubicacion en la imagen; el prellenado unico de la imagen permite evaluar varias expresiones sobre la misma foto con coste reducido.
- Asistencia a personas con discapacidad visual: localizacion de objetos descritos verbalmente en el campo de vision de una camara, con respuesta de ausencia cuando el objeto no aparece.
- Robotica e interaccion fisica: localizacion de objetos referenciados por instrucciones en lenguaje natural para tareas de manipulacion, aprovechando la capacidad de responder "no esta" cuando el objeto no es visible.
- Moderacion y analisis de contenido visual: localizacion de elementos descritos por politicas (por ejemplo, "el cartel con texto ofensivo") en imagenes subidas por usuarios.
- Control de calidad en comercio electronico: verificacion de que el producto descrito en la ficha aparece en la imagen y localizacion de su posicion para recortes o catalogacion.
- Evaluacion de modelos de grounding: uso como linea base reproducible con verificacion exacta y metricas publicadas sobre RefCOCO/+/g.

## Benchmarks y rendimiento

Resultados medios sobre las 8 particiones val y test de RefCOCO / RefCOCO+ / RefCOCOg, a 640² pixeles. "Passes" es la media de pasadas secuenciales por expresion.

| Salida | Acc@0.5 | Acc@0.75 | Acc@0.9 | Passes |
|---|---|---|---|---|
| Cabeza (una pasada) | 87,28 | 75,12 | 47,25 | 1 |
| Verificado, exacto (greedy) | 86,11 | 75,59 | 53,75 | 7,11 |
| Verificado, tipico (α = 0,5) | 86,74 | 76,05 | 53,64 | 3,28 |
| v1.0, verificado, exacto | 87,05 | 75,93 | 53,10 | 6,68 |

Referencia en las mismas filas: Jag-0.8B (cabeza de regresion) 88,16 / 76,51 / 48,76; LocateAnything-3B (tokens de caja) 88,68 / 80,82 / 65,55.

A traves de `ground`:

| Metrica | v1.0 | v1.1 |
|---|---|---|
| Ref-L4 val, objetivos menores del 2% de la imagen, Acc@0.5, a 640² | 10,0 | 27,7 |
| La misma metrica a 1024² | 20,8 | 37,0 |
| Expresiones sin objetivo de gRefCOCO respondidas "no esta en la imagen" | 0,0% | 56,5% |

Latencia en una RTX A6000, batch 1, RefCOCO testA a 640², media de ms por peticion: 318 sin graphs, 201 con `graphs=True` en una forma de imagen vista por primera vez, 70 una vez que las formas se repiten.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 765,5 millones de parametros en bf16 los pesos ocupan aproximadamente 1,5 GB, mas el codificador de vision y el cache de activaciones. El repo pesa 3,1 GB.
- GPU recomendadas: el autor reporta latencias en una RTX A6000; se requiere GPU CUDA. Por tamano, cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4060 Ti de 16 GB.
- Cabe en GPU de consumo: si, por el tamano del modelo, aunque no se publican mediciones en esas tarjetas.
- Opciones de despliegue: el modelo se usa a traves de la libreria propia `locus.hub` (`from_pretrained`, `ground`), con soporte de CUDA graphs. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; el formato safetensors y la dependencia de CUDA limitan las alternativas.
- Latencia y throughput: 70-318 ms por peticion en RTX A6000 segun el modo, con batch 1 y 640².

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Acc@0.5 (media RefCOCO) | Acc@0.9 | Licencia |
|---|---|---|---|---|---|
| Locus-0.8B v1.1 (verificado exacto) | 0,77 B | Cabeza de cajas + verificacion por Jacobi | 86,11 | 53,75 | Apache-2.0 |
| Jag-0.8B | 0,8 B | Cabeza de regresion | 88,16 | 48,76 | no disponible |
| LocateAnything-3B | 3 B | Tokens de caja | 88,68 | 65,55 | no disponible |

Locus-0.8B ofrece precision comparable a Jag-0.8B en Acc@0.5 y mejor en Acc@0.9, con la ventaja de la respuesta de ausencia y la verificacion exacta, a costa de mas pasadas por expresion. LocateAnything-3B, con casi cuatro veces mas parametros, supera a ambos en todas las metricas.

## Limitaciones y advertencias

- La precision en RefCOCO es ligeramente inferior a la de v1.0 (86,11 frente a 87,05 en Acc@0.5 verificado exacto).
- Los objetos pequenos siguen siendo el punto debil: 27,7 de Acc@0.5 en objetivos menores del 2% de la imagen a 640²; una segunda pasada a 1024² ayuda (37,0).
- La respuesta "no esta en la imagen" solo se acierta en el 56,5% de las expresiones sin objetivo de gRefCOCO; el resto recibe una caja.
- La verificacion es mas lenta que la cabeza sola y que una cabeza de regresion pura.
- La exactitud se refiere a la decodificacion greedy de este modelo; en bf16 se mantiene hasta el redondeo que tambien hace diferir dos ejecuciones greedy con formas de lote distintas.
- El modelo solo responde consultas de grounding; otras preguntas deben dirigirse al modelo base.
- Requiere GPU CUDA; no se documenta soporte para CPU ni para backends de inferencia alternativos.
- Idioma: solo ingles.
- Licencia Apache-2.0 para los pesos, derivados de Qwen/Qwen3.5-0.8B (Apache-2.0); las anotaciones de entrenamiento son RefCOCO/+/g y gRefCOCO sobre imagenes COCO, cuyos terminos deben revisarse para uso comercial.
- Riesgo de alucinacion: el modelo puede devolver una caja para una expresion sin objetivo cuando no detecta la ausencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MTalha2001/LOCUS-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de codigo: no disponible (la model card menciona `pip install -e <code repo>` y un `CHANGELOG.md` sin URL)
- Paper: no disponible
- Demo: no disponible
