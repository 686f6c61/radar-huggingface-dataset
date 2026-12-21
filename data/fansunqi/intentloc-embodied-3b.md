# fansunqi/IntentLoc-Embodied-3B

## Resumen

IntentLoc-Embodied-3B es un modelo de vision-lenguaje (VLM) especializado en *referring-expression grounding* sobre imagenes naturales: dado un enunciado en lenguaje natural ("pass me the glue stick") y una imagen, devuelve un punto (coordenada normalizada) sobre el objeto al que se refiere la frase. Lo desarrolla el autor fansunqi como parte del trabajo *IntentLoc: Reframing GUI Grounding as Intent-Level Object Detection*, y es la variante para imagenes naturales del modelo hermano IntentLoc-GUI-7B, orientado a interfaces graficas.

El modelo parte del backbone Qwen2.5-VL-3B-Instruct (3.905.208.334 parametros totales, repo de 7,8 GB en safetensors, precision bfloat16) y le anade una cabeza detectora encoder-decoder con mecanismos propios: fusion visual dual con gating, un encoder de 3 capas, un decoder de 3 capas con Crosshair Attention y una lectura final por Direct Cross-Attention Readout (DCAR) que convierte los logits de atencion cruzada en una distribucion sobre parches cuyo centroide es la prediccion.

Su relevancia actual esta en el ambito de la IA encarnada (embodied AI) y la robótica asistida: sustituye el paradigma de grounding clasico basado en cajas por una deteccion a nivel de intencion con salida puntual, y reporta un 88,40 % de acierto punto-en-region en el split de test oficial RoboRefIt 2K, por delante de Embodied-R1 (85,58 %) y del backbone zero-shot (74,90 %). La licencia es "other" y los pesos liberados son solo para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen2.5-VL-3B-Instruct + cabeza detectora encoder-decoder (fusion visual dual con gating, encoder de 3 capas, decoder de 3 capas con Crosshair Attention, lectura DCAR) |
| Parametros totales | 3.905.208.334 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | en |
| Licencia | other (pesos solo para investigacion; el codigo es MIT; hereda los terminos de Qwen2.5-VL-3B-Instruct) |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de la model card: 8 cabezas de atencion, distribucion objetivo gaussiana isotropa con sigma = 1,5 parches centrada en el punto anotado, y tokens extra `<|pointer_start|>`, `<|pointer_pad|>` y `<|pointer_end|>` para el mecanismo de token placeholder. El procesador limita la entrada a `max_pixels` = 1.605.632.

## Arquitectura y entrenamiento

La arquitectura combina un backbone VLM congelado en la primera fase y una cabeza detectora especifica. El VLM codifica la instruccion en una *consulta semantica a nivel de intencion*; un encoder-decoder detector permite que esa consulta interactue con las caracteristicas visuales, la Crosshair Attention enfoca progresivamente el objetivo y la Direct Cross-Attention Readout transforma los logits finales de atencion cruzada en una distribucion sobre parches cuya media ponderada da el punto predicho. La inferencia es un unico forward pass: se anade el token placeholder al prompt, su estado oculto de la ultima capa se convierte en la consulta semantica y la cabeza produce la distribucion. El metodo `generate()` no esta soportado; se usa `locate()`.

El entrenamiento se hizo en dos fases sobre 2 GPU NVIDIA H20 con DeepSpeed ZeRO-3, usando el split de entrenamiento de RoboRefIt (35.000 expresiones referentes de escenas interiores desordenadas). Fase 1 (warm start): se entrenan la cabeza IntentLoc y los embeddings de los nuevos tokens con el VLM congelado, 2.188 pasos / 1 epoca, learning rate 5e-5 coseno con 3 % de warmup, batch global 16, perdida KL sobre parches + 0,1 x perdida de crosshair. Fase 2 (SFT conjunto): todos los parametros, 2.188 pasos / 1 epoca, learning rate 5e-6 para el backbone, 1e-6 para la cabeza y 5e-5 para los modulos crosshair, lineal con 10 % de warmup, batch global 16, perdida 1,0 x LM + 0,5 x patch + 0,1 x crosshair. Un hallazgo tecnico relevante: el objetivo gaussiano (en lugar de la distribucion uniforme sobre cajas usada en GUI grounding) es lo que hace funcionar la arquitectura en imagenes naturales; con el objetivo uniforme la misma receta solo alcanza el 71,4 % en RoboRefIt.

## Capacidades

- Localizacion por expresion referente (*referring-expression grounding*) sobre imagenes naturales: devuelve un punto normalizado (0,0 en la esquina superior izquierda) sobre el objeto referido.
- Deteccion a nivel de intencion: interpreta frases de accion e intencion ("pass me the glue stick") y no solo etiquetas de objeto.
- Salida puntual mediante distribucion sobre parches con centroide, en lugar de cajas delimitadoras.
- Inferencia en un unico forward pass con un token placeholder; sin generacion autoregresiva (`generate()` no soportado).
- Soporte multilingue limitado al ingles (idioma declarado: en).
- No dispone de tool calling, function calling ni modo de razonamiento explicito documentados.
- No es un detector generalista: no enumera ni cuenta instancias y no puede abstenerse.

## Casos de uso

- Robotica asistida en entornos domesticos: un brazo robotico recibe una orden hablada ("pass me the glue stick") y el modelo devuelve la coordenada del objeto en la imagen de la camara; el punto se usa para guiar la pinza. Es adecuado porque el entrenamiento en RoboRefIt cubre escenas interiores de mesa con 66 categorias de objeto.
- Manipulacion de objetos en cocinas y talleres: localizacion de utensilios pequenos en escenas desordenadas para planificadores de tareas de pick-and-place, aprovechando que la salida es un punto directamente utilizable como objetivo de agarre.
- Integracion en pipelines de agentes encarnados: el modelo actua como modulo de percepcion que traduce instrucciones de alto nivel en coordenadas de pixeles dentro de un bucle de control multi-paso.
- Evaluacion de modelos de grounding: como referencia reproducible en el protocolo Embodied-R1 (acierto punto-en-region) sobre el split RoboRefIt 2K, con 1768/2000 aciertos.
- Anotacion asistida de datos: generar puntos candidatos sobre objetos referidos para acelerar el etiquetado de datasets de grounding en imagenes interiores.
- Investigacion en grounding a nivel de intencion: base para comparar objetivos de distribucion (gaussiana frente a uniforme) y mecanismos de atencion cruzada en tareas de localizacion referencial.
- Interfaces de accesibilidad: dado un comando verbal y una imagen capturada, senalar en pantalla el objeto mencionado para usuarios con discapacidad motora, siempre que la escena sea de interior y el objeto este visible.

## Benchmarks y rendimiento

Precision punto-en-region (%) en el split de test oficial RoboRefIt 2K, siguiendo el protocolo de Embodied-R1 (una prediccion es correcta si el punto cae dentro de la region objetivo):

| Modelo | RoboRefIt 2K |
|---|---:|
| Qwen2.5-VL-3B (zero-shot) | 74,90 |
| Embodied-SFT | 83,85 |
| Embodied-R1 | 85,58 |
| IntentLoc-Embodied-3B | 88,40 |

Los valores de Qwen2.5-VL, Embodied-SFT y Embodied-R1 estan citados del paper de Embodied-R1. El checkpoint de IntentLoc-Embodied-3B obtiene 1768/2000. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 7,8 GB en bfloat16, por lo que la inferencia en bfloat16 requiere del orden de 8 GB de pesos mas activaciones y KV cache (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizo en 2 x NVIDIA H20 con DeepSpeed ZeRO-3; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos (3,9B en bfloat16) seria viable en GPU de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: transformers con el paquete `intentloc` del repositorio GitHub (funciones `load_model` y `locate`); el modelo esta etiquetado como compatible con text-generation-inference y endpoints, pero `generate()` no esta soportado por esta clase de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RoboRefIt 2K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntentLoc-Embodied-3B | 3,9B | no disponible | 88,40 | other (solo investigacion) | Hugging Face (fansunqi) |
| Embodied-R1 | no disponible | no disponible | 85,58 | no disponible | citado en la model card |
| Embodied-SFT | no disponible | no disponible | 83,85 | no disponible | citado en la model card |
| Qwen2.5-VL-3B-Instruct (zero-shot) | 3,9B (backbone) | no disponible | 74,90 | terminos de Qwen2.5-VL | Hugging Face (Qwen) |
| IntentLoc-GUI-7B | 7B (aproximado por nombre) | no disponible | no disponible (tarea GUI) | other | Hugging Face (fansunqi) |

La comparativa se limita a los datos publicados en la model card; no hay informacion sobre contexto, licencia ni disponibilidad de Embodied-R1 y Embodied-SFT mas alla de los resultados citados.

## Limitaciones y advertencias

- Localiza un unico objeto por expresion: no puede enumerar ni contar instancias.
- Entrenado en escenas interiores de mesa (RoboRefIt, 66 categorias de objeto); no es un detector de proposito general y las imagenes de exterior, medicas o de documentos quedan fuera de distribucion.
- Siempre devuelve un punto: no puede abstenerse cuando la expresion no corresponde a ningun objeto de la imagen, lo que genera falsos positivos silenciosos.
- Los objetivos pequenos y muy ocluidos son el principal modo de fallo.
- Licencia "other": los pesos liberados son solo para investigacion; el codigo es MIT; el modelo hereda los terminos de Qwen2.5-VL-3B-Instruct. El uso comercial requiere revisar esas condiciones.
- Los datos de entrenamiento y evaluacion (RoboRefIt) se redistribuyen por sus autores originales, no por este repositorio.
- Solo soporta ingles.
- No soporta `generate()`; la integracion debe hacerse mediante `locate()` y el paquete `intentloc`.
- No se deben pre-redimensionar las imagenes de entrada: se procesan a resolucion nativa acotada por `max_pixels` = 1.605.632.
- Riesgo de alucinacion: al no poder abstenerse, puede senalar objetos inexistentes o incorrectos con aparente confianza.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansunqi/IntentLoc-Embodied-3B
- Codigo: https://github.com/fansunqi/IntentLoc
- Paper: https://github.com/fansunqi/IntentLoc/blob/main/assets/IntentLoc_paper.pdf
- Pagina del proyecto: https://intentloc.vercel.app/
- Modelo hermano (GUI): https://huggingface.co/fansunqi/IntentLoc-GUI-7B
- Backbone: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
