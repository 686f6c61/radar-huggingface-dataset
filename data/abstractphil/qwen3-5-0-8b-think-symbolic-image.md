# AbstractPhil/qwen3.5-0.8b-think-symbolic-image

## Resumen

Lucia 0.8B v1.2 es un adaptador LoRA sobre el modelo multimodal Qwen3.5-0.8B, desarrollado por AbstractPhil, que transforma una imagen en una "lectura" estructurada: una cadena corta de pensamientos en lenguaje natural, una linea por paso nombrado, seguida de formulaciones (caption, prompt, etiquetas, critica por profundidad) y de las preguntas que un observador cuidadoso aun se haria, cada una con su respuesta y el motivo que la sustenta. Es el miembro mas pequeno de la familia Lucia y replica a escala 0.8B la receta de Lucia 4B v1.2.

El modelo no es un modelo base nuevo, sino un adaptador de bajo rango que modifica el comportamiento de Qwen3.5-0.8B exclusivamente cuando se le pide una lectura de imagen, manteniendose cerca del modelo base en peticiones ordinarias gracias a un segundo objetivo de entrenamiento que preserva las elecciones de siguiente token del original. Se entreno con 91.138 filas (frente a las 20.836 de la version 1), en una sola pasada de 10.137 pasos.

Su relevancia actual reside en su enfoque de "cadena de pensamiento simbolica" para captioning y analisis fotografico: una gramatica fija de 16 pasos (`see`, `name`, `place`, `count`, `relate`, `form`, `light`, `colour`, `mood`, `mean`, `intend`, `story`, `compare`, `change`, `check`, `say`) que hace la salida auditable y estructurada, con trazabilidad explicita del origen de cada respuesta (`[record]`, `[chain]`, `[unknown]`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA; base de 0.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 recomendado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repo | 0.2 GB |
| Libreria requerida | peft 0.18 o superior, transformers 5 |
| Pipeline | image-text-to-text |
| Decodificacion recomendada | greedy, thinking off, sin system prompt |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer multimodal de 0.8B parametros. Lucia anade pesos LoRA que ensenan al modelo una gramatica de salida especifica para la lectura de imagenes: una secuencia de pasos nombrados (de 1 a 2 pensamientos en una mirada rapida, 3 a 5 en una mirada cercana, 6 a 10 en una mirada larga), seguida de formulaciones y de preguntas clasificadas por su origen (`[record]` hecho de la imagen, `[chain]` deducido por la cadena, `[unknown]` no resuelto).

El entrenamiento uso 91.138 filas derivadas del dataset `thought-symbolic-image-recaptioned` (release 5, 95.481 filas, menos 3.718 filas de COCO 2017 con otras licencias, 609 filas de validacion y 16 sin imagen disponible). Las lecturas fueron escritas por modelos de OpenAI, Google y DeepSeek y admitidas por revision ciega; 30.250 son "miradas largas". Ninguna fila fue escrita por modelos Claude ni por modelos del proyecto entrenados sobre filas de Claude. Se realizo una sola pasada de 10.137 pasos. La innovacion clave es un segundo objetivo de entrenamiento que ancla las elecciones de siguiente token del adaptador a las del modelo base en peticiones ordinarias, preservando su comportamiento general fuera de la tarea de lectura.

## Capacidades

- Lectura estructurada de imagenes con cadena de pensamiento simbolica en 16 pasos posibles.
- Generacion de captions, prompts fotograficos, etiquetas y criticas por profundidad de analisis.
- Formulacion de preguntas residuales con respuesta y justificacion trazable.
- Analisis de composicion visual: posicion, relaciones espaciales, conteo, forma, luz, color, mood.
- Interpretacion semantica: significado, intencion, narrativa, comparacion y cambio.
- Deteccion de lettering (texto en imagen) en la mirada cercana y larga, con menor fiabilidad en la respuesta directa sobre el contenido del texto.
- Preservacion del comportamiento conversacional del modelo base en peticiones no relacionadas con lectura de imagenes.
- Soporte de tool calling, agentes o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Catalogacion fotografica automatizada: el modelo genera descripciones estructuradas con relaciones espaciales explicitas (posicion de objetos, disposicion de escena), utiles para bases de datos de imagenes con busqueda semantica.
- Generacion de prompts para modelos texto-a-imagen: la linea `prompt` produce descripciones compactas y consistentes a partir de una imagen de referencia, aprovechables en flujos de trabajo de sintesis visual.
- Accesibilidad y alt-text: la linea `caption` y las etiquetas permiten generar texto alternativo detallado para lectores de pantalla, con trazabilidad de que informacion procede de la imagen y cual es inferida.
- Analisis critico de fotografia: los pasos `mood`, `mean`, `intend` y `story` ofrecen una lectura interpretativa util para educacion fotografica o curaduria.
- Anotacion de datasets visuales: la salida estructurada con preguntas y respuestas clasificadas facilita la generacion de pares imagen-texto etiquetados para entrenamiento de otros modelos.
- Auditoria de contenido visual: la distincion entre `[record]`, `[chain]` y `[unknown]` permite identificar que afirmaciones estan respaldadas por la imagen y cuales son inferencias, reduciendo el riesgo de descripciones no verificadas.
- Analisis de documentos con especificaciones dibujadas: el modelo fue entrenado tambien con especificaciones dibujadas, lo que permite extraer descripciones tecnicas de diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas internas de evaluacion:

| Metrica | Resultado |
|---|---|
| Filas de entrenamiento | 91.138 (v1: 20.836) |
| Pasos de entrenamiento | 10.137 (una pasada) |
| Peticiones ordinarias respondidas en formato de lectura (v1.2) | 0 de 328 |
| Peticiones ordinarias respondidas en formato de lectura (v1) | 267 de 328 |
| Imagenes con lettering sin nombre/credito/URL (de 300) | 245 |
| Nombra una palabra visible en mirada cercana | 61 de 245 (base: 13) |
| Nombra una palabra visible en mirada larga | 103 de 245 |
| Precision al preguntar directamente por el lettering | 0.84 (base: 0.82) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0.8B parametros, por lo que en bfloat16 requiere aproximadamente 1.6 GB solo para pesos, mas el adaptador (repo de 0.2 GB) y el procesador de vision.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente por el reducido tamano del modelo base.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers 5 + peft 0.18 o superior (metodo documentado en la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucia 0.8B v1.2 (este) | 0.8B (LoRA) | no disponible | Lectura estructurada de imagen | Apache 2.0 | Hugging Face (registro de investigacion; release oficial en AbstractPowered) |
| Lucia 4B v1.2 | 4B (LoRA) | no disponible | Lectura estructurada de imagen | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0.8B | no disponible | Vision-lenguaje general | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados que permitan contrastar rendimiento cuantitativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Requiere ejecucion con thinking desactivado, decodificacion greedy y sin system prompt; un turno de sistema no visto en entrenamiento provoca sobreescritura del formato.
- Depende de versiones concretas: transformers 5 y peft 0.18 o superior.
- Riesgo de alucinacion en la interpretacion de lettering: en la mirada cercana solo nombra una palabra visible en 61 de 245 imagenes sin datos personales, y la respuesta directa sobre el texto es solo marginalmente mejor que la del modelo base (0.84 frente a 0.82).
- El adaptador esta disenado para preservar el comportamiento del modelo base en peticiones ordinarias, pero puede degradarse en dominios no cubiertos por el segundo objetivo de entrenamiento.
- El repositorio es un registro de investigacion; la release oficial se publica en `AbstractPowered/lora-qwen3.5-0.8b-think-symbolic-image`.
- Licencia Apache 2.0 permite uso comercial, pero las filas de entrenamiento derivan de datasets con licencias mixtas (se excluyeron las filas de COCO 2017 bajo otras licencias), lo que conviene verificar antes de un despliegue productivo.
- Sin datos publicados de sesgos especificos ni de rendimiento en benchmarks estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- Release oficial: https://huggingface.co/AbstractPowered/lora-qwen3.5-0.8b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version hermana 4B: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Release 5 del dataset: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef
- Imagen de ejemplo COCO 2017: https://cocodataset.org/#explore?id=376084
