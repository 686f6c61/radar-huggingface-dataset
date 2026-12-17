# fansunqi/IntentLoc-Embodied-3B

## Resumen

IntentLoc-Embodied-3B es un modelo de vision-lenguaje (VLM) especializado en *referring-expression grounding* sobre imagenes naturales: dado un enunciado en lenguaje natural ("pass me the glue stick") y una imagen, devuelve un punto normalizado sobre el objeto al que se refiere la expresion. Lo desarrolla el autor fansunqi como variante para imagenes naturales de la familia IntentLoc, cuyo otro miembro es IntentLoc-GUI-7B, orientado a interfaces graficas. El modelo parte del backbone Qwen2.5-VL-3B-Instruct (3.905 millones de parametros totales, bfloat16) y le anade una cabeza detectora especifica.

La relevancia tecnica reside en el enfoque: en lugar de tratar el grounding como generacion de coordenadas, lo reformula como deteccion de objetos a nivel de intencion. Un token marcador en el prompt se convierte en una *query* semantica que interactua con las caracteristicas visuales mediante un decodificador con Crosshair Attention, y una lectura por atencion cruzada directa (DCAR) produce una distribucion sobre parches cuyo centroide es la prediccion. Con esta receta alcanza un 88,40 % de acierto punto-en-region en el split de test oficial de RoboRefIt 2K, frente al 74,90 % del Qwen2.5-VL-3B en zero-shot.

Es un modelo de nicho, de investigacion, con 20 descargas y sin likes en el Hub en el momento de la consulta, pensado para tareas de robotica encarnada y localizacion visual en escenas de interior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen2.5-VL-3B-Instruct con cabeza detectora: fusion visual dual con gating, encoder de 3 capas, decoder Crosshair Attention de 3 capas y DCAR |
| Parametros totales | 3.905.208.334 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen2.5-VL-3B-Instruct; el limite de pixeles del procesador es 1.605.632) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en |
| Licencia | other (pesos para uso en investigacion; codigo MIT; hereda los terminos de Qwen2.5-VL-3B-Instruct) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es Qwen2.5-VL-3B-Instruct. Sobre el se anade una cabeza con fusion visual dual con gating, un encoder de 3 capas, un decoder de Crosshair Attention de 3 capas con 8 cabezas de atencion y el modulo DCAR. Se introducen tres tokens especiales (pointer_start, pointer_pad y pointer_end) que actuan como marcador de posicion: el estado oculto de la ultima capa del token marcador se convierte en la query semantica de la instruccion. La supervision no es puntual sino una gaussiana isotropica con sigma = 1,5 parches centrada en el punto anotado; segun la model card, con una distribucion uniforme sobre la caja el mismo procedimiento solo llega al 71,4 % en RoboRefIt.

El entrenamiento se hizo en dos etapas sobre 2 GPU NVIDIA H20 con DeepSpeed ZeRO-3, usando el split de entrenamiento de RoboRefIt (35.000 expresiones referenciales de escenas interiores con desorden). La etapa 1 (warm start) congela el VLM y entrena la cabeza IntentLoc y los embeddings de los tokens nuevos, 2.188 pasos, learning rate 5e-5 con coseno y 3 % de warmup, batch global 16, con perdida KL sobre parches mas 0,1 veces la perdida de crosshair. La etapa 2 (SFT conjunto) entrena todos los parametros, 2.188 pasos, batch global 16, con learning rates diferenciados (backbone 5e-6, cabeza 1e-6, modulos crosshair 5e-5, decaimiento lineal y 10 % de warmup) y perdida combinada 1,0 LM + 0,5 parches + 0,1 crosshair. La inferencia es un unico forward pass; la clase del modelo no soporta `generate()`, hay que usar `locate()`.

## Capacidades

- Localizacion visual por expresion referencial: devuelve un punto normalizado (0,0 en la esquina superior izquierda) sobre el objeto al que se refiere la frase.
- Grounding de intencion a nivel de objeto, con un objetivo por expresion.
- Procesamiento de imagenes naturales a resolucion nativa, acotada por `max_pixels` del procesador (1.605.632 para este checkpoint).
- Integracion con el ecosistema transformers y compatible con text-generation-inference y endpoints.
- No soporta generacion de texto libre mediante `generate()`.
- No hay soporte documentado de tool calling, function calling, agentes, modo de razonamiento, audio ni vision mas alla de la localizacion.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Robotica de manipulacion en mesa: un brazo robotico recibe la instruccion verbal de un operario ("pass me the glue stick") y el modelo devuelve el punto en la imagen de la camara sobre el que debe dirigir la pinza; encaja con la naturaleza de RoboRefIt, escenas interiores con objetos apilados.
- Asistencia a personas con movilidad reducida: un sistema de control por voz traduce ordenes cotidianas en coordenadas sobre la vista de una camara montada en silla o exoesqueleto, aprovechando que el modelo acepta resolucion nativa sin reescalado.
- Automatizacion de picking en almacen de laboratorio o taller: dado un catalogo de expresiones por categoria de objeto, el modelo localiza el ejemplar solicitado en la bandeja capturada por una camara fija.
- Anotacion asistida de datasets de grounding: el modelo propone puntos candidatos para expresiones referenciales y un revisor humano los valida, reduciendo el coste de etiquetado en escenas de interior.
- Evaluacion comparativa de modelos de grounding: sirve como referencia de 3B parametros con un protocolo publico (punto-en-region sobre RoboRefIt 2K) para medir mejoras de otros VLM en la misma tarea.
- Modulo de percepcion en un pipeline de agentes encarnados: se invoca como paso intermedio que traduce una subtarea en lenguaje natural a un punto de la escena, y el planificador de alto nivel decide la accion siguiente.
- Demostraciones interactivas de grounding visual: con el codigo del repositorio y el ejemplo de `locate()`, se puede montar una demo que muestre el punto predicho sobre imagenes de cocina o escritorio.

## Benchmarks y rendimiento

Precision punto-en-region (%) en el split de test oficial RoboRefIt 2K, siguiendo el protocolo de Embodied-R1 (la prediccion es correcta si el punto cae dentro de la region objetivo). Los valores de Qwen2.5-VL, Embodied-SFT y Embodied-R1 estan citados del paper de Embodied-R1; este checkpoint obtiene 1768/2000.

| Modelo | RoboRefIt 2K |
|---|---:|
| Qwen2.5-VL-3B (zero-shot) | 74,90 |
| Embodied-SFT | 83,85 |
| Embodied-R1 | 85,58 |
| IntentLoc-Embodied-3B | 88,40 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 7,8 GB y los pesos estan en bfloat16 con 3.905 millones de parametros, lo que situa la carga de pesos en torno a 8 GB; el pico real depende de la resolucion de imagen procesada (hasta 1.605.632 pixeles), no cuantificada en la informacion disponible.
- GPU de entrenamiento documentadas: 2 x NVIDIA H20 con DeepSpeed ZeRO-3.
- GPU recomendadas para inferencia: no disponible. Por tamano de pesos, una GPU consumer de 16 GB o mas deberia poder cargar los pesos en bfloat16, aunque no hay confirmacion en la model card.
- Opciones de despliegue: transformers con el paquete `intentloc` del repositorio; la model card indica compatibilidad con text-generation-inference y endpoints. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. La inferencia es un unico forward pass, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RoboRefIt 2K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntentLoc-Embodied-3B | 3.905 M | no disponible | 88,40 | other (investigacion) | Hugging Face, 20 descargas |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | 74,90 (zero-shot) | licencia Qwen | Hugging Face |
| Embodied-R1 | no disponible | no disponible | 85,58 | no disponible | no disponible en la informacion |
| Embodied-SFT | no disponible | no disponible | 83,85 | no disponible | no disponible en la informacion |
| IntentLoc-GUI-7B | 7B (por nombre) | no disponible | no aplica (GUI) | other | Hugging Face |

La comparativa se limita a los datos del paper de Embodied-R1 citados en la model card; no se dispone de especificaciones de contexto, licencia ni disponibilidad de Embodied-R1 y Embodied-SFT.

## Limitaciones y advertencias

- Localiza un solo objeto por expresion; no enumera ni cuenta instancias.
- Entrenado en escenas interiores de sobremesa (RoboRefIt, 66 categorias de objeto); no es un detector de proposito general y las imagenes exteriores, medicas o de documentos quedan fuera de distribucion.
- Siempre devuelve un punto: no puede abstenerse cuando la expresion no corresponde a ningun objeto de la imagen.
- Los objetivos pequenos y muy ocluidos son el principal modo de fallo.
- No soporta `generate()`; hay que usar `locate()` y pasar `system_message=REG_SYSTEM_MESSAGE`. No se debe preescalar la imagen.
- Licencia "other": los pesos son para uso en investigacion, el codigo es MIT y se heredan los terminos de Qwen2.5-VL-3B-Instruct. Conviene revisar las condiciones antes de cualquier uso comercial.
- Los datos de entrenamiento y evaluacion (RoboRefIt) los redistribuyen sus autores originales, no este repositorio.
- El paper y la informacion de citacion estan pendientes de publicacion ("under review"), por lo que no hay referencia revisada por pares.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al devolver siempre un punto, existe el riesgo de senalar un objeto incorrecto con apariencia plausible.
- El modelo solo declara soporte de ingles.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/IntentLoc-Embodied-3B
- Codigo: https://github.com/fansunqi/IntentLoc
- Pagina del proyecto: https://intentloc.vercel.app/
- Modelo hermano (GUI): https://huggingface.co/fansunqi/IntentLoc-GUI-7B
- Backbone: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
