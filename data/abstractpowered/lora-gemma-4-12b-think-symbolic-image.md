# AbstractPowered/lora-gemma-4-12b-think-symbolic-image

## Resumen

Ulisse 12B v1.2 es un adaptador LoRA sobre google/gemma-4-12B-it desarrollado por AbstractPowered. Su funcion es concreta: dada una imagen, produce una "lectura" estructurada de la misma, compuesta por una cadena breve de pensamientos en lenguaje natural (un paso nombrado por linea), seguida de formulaciones alternativas (caption, prompt, tags, critica por niveles de profundidad) y, por ultimo, las preguntas que un observador atento aun se haria, cada una con su respuesta y el criterio que la resuelve. No es un modelo generalista, sino una utilidad especializada en captioning y analisis visual con razonamiento explicito.

El modelo pertenece a la linea Ulisse, la segunda familia de "thinking lookers" del proyecto junto a Lucia, y es el miembro de 12 mil millones de parametros sobre Gemma 4. La version 1.2 replica la receta de Ulisse E4B v1.2 sobre el modelo base de 12B: mismas filas de entrenamiento, una sola pasada y un objetivo secundario que mantiene al adaptador cerca del comportamiento del modelo base en peticiones de texto ordinarias. Se entreno con 91.138 filas (frente a las 20.836 de la version 1) a una tasa de aprendizaje de 5e-5.

Es relevante ahora porque ejemplifica una tendencia practica: adaptadores pequenos (0,6 GB de repositorio) que anaden una capacidad muy especifica sobre un modelo base grande, con licencia Apache 2.0 y sin necesidad de reentrenar el modelo completo. La ficha describe exclusivamente lo que la model card y los metadatos del repositorio declaran; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre google/gemma-4-12B-it |
| Parametros totales | 12 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors del adaptador) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre un transformer vision-language de 12 mil millones de parametros, gemma-4-12B-it. El adaptador no modifica la arquitectura del base: anade pesos de bajo rango que redirigen el comportamiento del modelo hacia la tarea de lectura de imagenes. El repositorio ocupa 0,6 GB, coherente con un adaptador y no con un modelo completo.

El entrenamiento uso 91.138 filas, correspondientes a la parte Apache 2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas), menos 3.718 filas de fotografias COCO 2017 bajo otras licencias, 609 filas de imagenes reservadas para evaluacion y 16 filas cuyas imagenes no estan disponibles en ningun almacen. Las filas son lecturas de fotografias DOCCI y COCO 2017, de obras de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas mediante revision ciega; 30.250 son "long looks". Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados sobre filas de Claude. Se realizo una sola pasada (10.137 pasos), frente a las dos pasadas de la version 1.

La innovacion tecnica destacable es el segundo objetivo de entrenamiento: mantiene las elecciones de siguiente palabra cerca de las de gemma-4-12B-it en peticiones ordinarias que el propio base respondio para esta version, de modo que el adaptador cambia la respuesta cuando se le pide una lectura y poco mas. Las peticiones ordinarias de entrenamiento (1.768, escritas por Qwen3.5-9B y Qwen3.5-4B en voz de usuario y respondidas por el base) son deliberadamente rudas: 963 terminan sin puntuacion de cierre y, de 30 revisadas a mano, solo 7 son peticiones completas. No se mencionan RLHF ni DPO.

## Capacidades

- Lectura estructurada de imagenes: genera una cadena de pensamientos en lenguaje natural con un paso nombrado por linea (por ejemplo, "see", "relate", "mood").
- Generacion de formulaciones alternativas: caption, prompt, tags y critica por niveles de profundidad.
- Generacion de preguntas de seguimiento con su respuesta y el criterio que la resuelve.
- Captioning de fotografias (DOCCI, COCO 2017) y de obras de arte (National Gallery of Art).
- Interpretacion de especificaciones dibujadas (diagramas sin imagen fotografica asociada).
- Conversacion multi-turno segun el tag `conversational`.
- Capacidad de razonamiento explicito tipo chain-of-thought aplicado a la percepcion visual.
- Conserva las capacidades generales del modelo base en peticiones de texto ordinarias gracias al objetivo secundario de entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Catalogacion de patrimonio artistico: el modelo puede generar descripciones y tags de obras de la National Gallery of Art, un dominio presente en sus datos de entrenamiento, lo que facilita indexacion y busqueda en colecciones digitales.
- Generacion de texto alternativo accesible: a partir de una fotografia genera un caption descriptivo y un prompt reutilizable, util para pipelines de accesibilidad web que necesitan descripciones consistentes.
- Anotacion de datasets de vision: produce tags y prompts estructurados que pueden servir como preetiquetado en la construccion de datasets de imagen-texto, reduciendo el trabajo manual.
- Analisis critico de imagenes para fotografia: la salida incluye critica por niveles de profundidad y observaciones de mood y relacion entre elementos, aplicable a herramientas de revision fotografica o asistencia editorial.
- Generacion de preguntas de verificacion: las preguntas de seguimiento con su respuesta y criterio permiten construir cuestionarios o comprobaciones de calidad sobre descripciones generadas por otros sistemas.
- Asistente de documentacion tecnica: la capacidad de interpretar especificaciones dibujadas permite generar descripciones textuales de diagramas para documentacion de producto.
- Moderacion y auditoria de descripciones: el modelo evita nombrar letreros con nombres de personas, creditos o direcciones web (245 de 300 imagenes con texto legible no contenian esos datos y el modelo los omitio en la mayoria de casos), lo que lo hace adecuado en flujos donde no se debe exponer informacion identificativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card aporta metricas propias de evaluacion sobre conjuntos reservados:

| Metrica | Resultado |
|---|---|
| Peticiones ordinarias respondidas en formato de lectura (held-out) | 0 de 373 (version 1: 47 de 373) |
| Imagenes con texto legible sin datos identificativos (de 300) | 245 |
| De esas 245, el "closer look" nombra una palabra visible | 77 (base: 207; "long look": 129) |
| Acierto al nombrar el texto del letrero cuando se pregunta directamente | 0,89 (base: 0,86) |
| Filas de entrenamiento | 91.138 |
| Pasos de entrenamiento | 10.137 (una pasada) |

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,6 GB, pero requiere cargar el modelo base gemma-4-12B-it completo para inferencia.
- VRAM estimada para el modelo base en precision completa (bf16): en torno a 24 GB solo para pesos, mas overhead de activaciones y cache KV; no se dispone de cifras oficiales.
- En cuantizacion de 8 bits el base ocuparia aproximadamente 12 GB; en 4 bits, en torno a 6-7 GB, aunque no se confirma compatibilidad del adaptador con cuantizacion.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) es el limite practico para consumer en bf16.
- Cabe en GPU consumer con cuantizacion (RTX 3090/4090, posibles 4080 con cuantizaciones agresivas), sujeto a verificacion.
- Opciones de despliegue: vLLM y TGI para servidores; llama.cpp y Ollama si se convierte el adaptador a GGUF (no confirmado); transformers con PEFT para carga directa del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ulisse 12B v1.2 | 12B (base) + LoRA | no disponible | Adaptador vision-language especializado | apache-2.0 | Hugging Face |
| Ulisse E4B v1.2 | E4B (base) + LoRA | no disponible | Adaptador de la misma familia | no disponible | Hugging Face |
| google/gemma-4-12B-it | 12B | no disponible | Modelo base vision-language generalista | no disponible | Hugging Face |

La comparativa con alternativas externas de captioning (BLIP-2, LLaVA, Qwen-VL) no puede establecerse con datos de la informacion proporcionada: no se han publicado resultados de benchmarks comparables.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion en la descripcion de imagenes: el modelo puede nombrar elementos no presentes, especialmente texto en letreros (nombra una palabra visible en 77 de 245 casos en el closer look, aunque mejora a 0,89 al preguntar directamente).
- El entrenamiento excluyo fotografias COCO 2017 sin licencia Attribution o sin restricciones de copyright conocidas, lo que limita la cobertura de dominios visuales.
- Las peticiones ordinarias de entrenamiento son de baja calidad (963 de 1.768 sin puntuacion de cierre; solo 7 de 30 revisadas son completas), lo que puede afectar la robustez ante instrucciones de texto mal formadas.
- El adaptador esta disenado para no alterar el comportamiento general del base; no debe esperarse mejora en tareas ajenas a la lectura de imagenes.
- La licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base google/gemma-4-12B-it, cuyos terminos no se detallan en la informacion disponible.
- No se dispone de datos sobre cuantizacion, contexto maximo ni latencia, lo que dificulta planificar un despliegue en produccion.
- El modelo es un adaptador: requiere descargar y cargar el base de 12B, con el coste de hardware asociado.
- La version 1.2 sustituye a la version 1 (tag `ulisse-v1`); conviene fijar el tag `ulisse-v1.2` para reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbstractPowered/lora-gemma-4-12b-think-symbolic-image
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Registro de investigacion: https://huggingface.co/AbstractPhil/gemma-4-12b-think-symbolic-image
- Manifiestos y hashes: https://huggingface.co/datasets/AbstractPowered/manifests
- Coleccion Think symbolic image: https://huggingface.co/collections/AbstractPowered/think-symbolic-image-6b0a6900a4b91c8cf5d4f3b4
- Dataset thought-symbolic-image-recaptioned: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset thought-symbolic-image-captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Ulisse E4B v1.2: https://huggingface.co/AbstractPhil/gemma-4-e4b-think-symbolic-image
