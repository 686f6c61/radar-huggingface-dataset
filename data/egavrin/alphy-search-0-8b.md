# egavrin/alphy-search-0.8b

## Resumen

Alphy Search 0.8B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B desarrollado por el usuario egavrin, publicado en Hugging Face bajo licencia Apache 2.0. Su tarea específica es la generación de respuestas breves y fundamentadas a partir de una lista numerada de hechos en inglés, con citas explícitas a cada hecho que respalda cada afirmación. No es un buscador ni tiene conexión con bases de datos: el usuario debe aportar tanto la pregunta como el conjunto de evidencias en el prompt.

El modelo se distribuye en tres checkpoints derivados del mismo dato de entrenamiento en ruso y mixto: un LoRA fusionado en la raíz del repositorio, una variante con entrenamiento mixto en el directorio `mixed/` y un ajuste completo (full fine-tune) en `full/`, que según la evaluación del autor obtiene el mejor resultado en ruso (131/170 respuestas útiles, 0/33 invenciones y una mediana de 27 tokens). El repositorio incluye pesos en safetensors y convertidores GGUF (Q4_K_M y Q8_0) junto con Modelfiles para Ollama.

Es relevante ahora porque representa un ejemplo de modelo pequeño (0.8B parámetros) especializado en una tarea concreta —respuesta extractiva con citas y control de invenciones—, con un protocolo de evaluación explícito y reproducible en un caso de uso muy demandado en sistemas RAG: forzar al LLM a responder solo con base en la evidencia proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen3.5-0.8B (familia Qwen3.5) |
| Parametros totales | 0.8B (según denominación del autor, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q8_0; safetensors en precisión original no especificada |
| Idiomas soportados | ruso, inglés, español, alemán, francés (etiquetas declaradas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se entrena mediante ajuste supervisado sobre un dataset propio (egavrin/alphy-search-0.8b) orientado a una tarea textual: dada una pregunta y una lista numerada de hechos en inglés, generar una respuesta corta donde cada frase cita el hecho que la respalda. El autor distribuye tres variantes: un LoRA fusionado entrenado con datos en ruso (raíz), un LoRA fusionado con datos mixtos (`mixed/`) y un ajuste completo también sobre datos en ruso (`full/`). No se documenta el volumen de tokens de entrenamiento, la composición exacta del dataset más allá de la división rusa y mixta, ni si se empleó RLHF o DPO; el pipeline declarado es question-answering con citas, y todos los checkpoints incluyen pesos independientes.

El uso está pensado para modo sin razonamiento explícito: los Modelfiles fijan `temperature=0`, `num_predict=120` y desactivan el modo de pensamiento (el autor indica "thinking is off" y en el ejemplo de la API se pasa `"think": False`). No se añade conectividad con motores de búsqueda; la evidencia debe suministrarse en cada petición. El prompt de producción recomendado está en ruso con etiquetas `Вопрос` y `Факты`; para responder en español, alemán o francés se mantiene ese prompt ruso y las etiquetas, y para inglés se utiliza el prompt y las etiquetas en inglés (`Question` y `Facts`).

## Capacidades

- Generación de respuestas breves y extractivas a partir de hechos proporcionados en el prompt.
- Citado explícito de la evidencia en cada frase de la respuesta.
- Control de invenciones orientado a un objetivo declarado de como máximo tres invenciones sustantivas por conjunto de 33 preguntas.
- Respuesta directa y relevante a la pregunta solicitada.
- Cambio de idioma de respuesta entre ruso, inglés, español, alemán y francés mediante prompts y etiquetas adecuados.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor indica que el pensamiento está desactivado.
- Modo de razonamiento explícito (etiquetas think): la plantilla de chat y el ejemplo de Ollama lo contemplan pero se recomienda desactivarlo.
- Capacidades de visión, audio o multimodalidad: no disponible para esta versión, aunque la etiqueta pipeline del repo incluye `image-text-to-text` heredada del modelo base.

## Casos de uso

- Sistemas RAG con cita obligatoria: integrado como última fase de un pipeline de recuperación, el modelo recibe la pregunta junto con los fragmentos numerados recuperados y devuelve una respuesta de pocas decenas de tokens con cada frase anclada a un hecho, reduciendo el riesgo de respuestas no sustentadas.
- Asistentes de preguntas y respuestas sobre documentación técnica: en un chat de soporte interno donde la base documental se recupera dinámicamente, el modelo produce respuestas concisas (mediana de 27-36 tokens) aptas para interfaces donde la brevedad importa.
- Verificación de afirmaciones (fact-checking): servir como componente extractivo que, dada una afirmación y una lista de pruebas, devuelve una sentencia con cita a la evidencia que la sostiene o la contradice, aprovechando el bajo número de invenciones observado en la evaluación del autor.
- Resúmenes con trazabilidad: transformar una lista de hechos en un párrafo breve donde cada oración apunta al hecho original, útil en informes de cumplimiento o auditoría en los que cada afirmación debe ser rastreable.
- Atención al cliente de bajo coste en ruso o inglés: desplegado en Ollama o en una GPU consumer, el modelo responde a preguntas frecuentes alimentadas con respuestas predefinidas y mantiene las citas a la fuente, con coste de cómputo muy inferior al de un modelo de mayor tamaño.
- Asistente multilingüe para usuarios en España (español) o mercados europeos: el prompt ruso con etiquetas `Вопрос`/`Факты` admite preguntas en español, alemán y francés, por lo que puede reutilizarse para respuestas breves sobre catálogos o fichas de producto.
- Evaluación comparativa de variantes cuantizadas: los archivos Q4_K_M y Q8_0 y las tres variantes de checkpoint permiten medir el impacto de la cuantización y del tipo de ajuste (LoRA fusionado frente a full) en la tasa de invenciones y la utilidad de las citas.

## Benchmarks y rendimiento

Resultados publicados por el autor con el J4_K_M (Q4_K_M), con juicio realizado por DeepSeek Flash sobre respuestas sin identificar el modelo. La columna "Respuestas útiles citadas" mide respuestas útiles a 170 preguntas rusas respondibles; "Invenciones en test" y "Tokens medianos en test" proceden de un conjunto separado de 33 preguntas. Los objetivos del autor son como máximo tres invenciones sustantivas y una mediana de 60 tokens.

| Directorio | Entrenamiento | Método | Respuestas útiles citadas | Invenciones en test | Mediana de tokens |
|---|---|---|---|---:|---:|
| raíz | Ruso | LoRA fusionado | 115/170 | 2/33 | 29 |
| `mixed/` | Mixto | LoRA fusionado | 108/170 | 5/33 | 36 |
| `full/` | Ruso | Ajuste completo | 131/170 | 0/33 | 27 |

Adicionalmente, el autor informa que el LoRA ruso (raíz) respondió correctamente 85 de 100 preguntas en inglés emparejadas, frente a 78 del LoRA mixto y 74 del ajuste completo. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar; el informe de evaluación (REPORT.md) del repositorio compara estos checkpoints con el Qwen3.5-0.8B original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el modelo declara 0.8B parámetros, por lo que el requisito teórico depende del formato y la cuantización seleccionada. No se dispone de medidas del autor.
- El autor no detalla las GPU utilizadas para evaluación o despliegue; únicamente se documenta que las variantes GGUF Q4_K_M y Q8_0 pueden ejecutarse con Ollama en local.
- La compatibilidad con GPU de consumo concretas (RTX 4090, RTX 3090, Apple Silicon) no está documentada. Dado el tamaño nominal de 0.8B, es razonable esperar que quepa en GPU de consumo, pero no se han publicado cifras verificables de VRAM.
- Opciones de despliegue documentadas: Ollama (Modelfile incluido para cada checkoint, con `temperature=0`, `num_predict=120` y modo de pensamiento desactivado) y Transformers 5.27.1 o compatible con `AutoModelForCausalLM` y `AutoTokenizer`; para `mixed/` y `full/` se indica usar `subfolder`.
- Otros motores habituales (vLLM, llama.cpp directo, TGI) no están documentados en la información disponible.
- Latencia y throughput: no disponibles. El autor menciona únicamente la longitud mediana de las respuestas (27-36 tokens) en las pruebas de evaluación.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos externos en la información disponible; el autor compara las tres variantes propias entre sí y con una línea base correspondiente al Qwen/Qwen3.5-0.8B original. En la siguiente tabla se resumen los datos relevantes de las variantes presentes en el repositorio.

| Modelo | Parámetros | Contexto | Respuestas útiles citadas | Invenciones en test | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Alphy Search 0.8B (raíz, LoRA ruso) | 0.8B | no disponible | 115/170 | 2/33 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Alphy Search 0.8B (`mixed/`) | 0.8B | no disponible | 108/170 | 5/33 | Apache 2.0 | Hugging Face |
| Alphy Search 0.8B (`full/`) | 0.8B | no disponible | 131/170 | 0/33 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (línea base) | 0.8B | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |
| Alphy Search 0.5B (otro tamaño, mismo dataset) | 0.5B | no disponible | no disponible | no disponible | no disponible | Hugging Face (egavrin/alphy-search-0.5b) |

## Limitaciones y advertencias

- El modelo no realiza búsqueda ni accede a bases de datos: la calidad de la respuesta depende íntegramente de la evidencia suministrada en el prompt y de su correcta numeración.
- La evaluación se basa en un juez LLM (DeepSeek Flash) sin identificar el modelo; el propio autor advierte de que un juez automático puede pasar por alto errores. La muestra de 33 preguntas para invenciones es pequeña.
- No se documenta el sesgo del modelo ni la composición demográfica o temática del dataset de entrenamiento.
- La longitud de contexto no está publicada; el ejemplo de Ollama fija `num_predict=120`, y el protocolo de evaluación supone respuestas cortas (mediana de 27-36 tokens). Las respuestas largas o complejas no han sido evaluadas.
- El prompt de producción por defecto está en ruso y las etiquetas `Вопрос` y `Факты` deben conservarse también para responder en español, alemán o francés; alterar ese formato puede reducir la calidad. El autor indica que el mejor rendimiento en inglés se logra con el LoRA ruso (raíz) usando el prompt inglés.
- El modo de pensamiento está desactivado en los Modelfiles entregados; no hay datos sobre el rendimiento con razonamiento explícito activado.
- La etiqueta `image-text-to-text` del repositorio procede de metadatos y no refleja una capacidad multimodal verificada: el autor indica explícitamente que el entrenamiento es solo de texto y que los GGUF contienen el modelo de texto.
- El alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño exacto de los pesos ni la VRAM a partir de esa cifra.
- El repositorio ocupa 9.3 GB en total al incluir tres checkpoints y múltiples GGUF; descargar solo la variante necesaria.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B debe ser revisado por separado para confirmar sus condiciones aplicables.
- En el momento de redactar esta ficha el repositorio registra 0 descargas y 0 likes, por lo que la validación por la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/egavrin/alphy-search-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/egavrin/alphy-search-0.8b
- Informe de evaluación: https://huggingface.co/egavrin/alphy-search-0.8b/blob/main/REPORT.md
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Otro tamaño (0.5B) con el mismo dataset: https://huggingface.co/egavrin/alphy-search-0.5b
- GGUF Q4_K_M del ajuste completo: https://huggingface.co/egavrin/alphy-search-0.8b/resolve/main/full/alphy-qwen3.5-0.8b-Q4_K_M.gguf?download=true
- Modelfile del ajuste completo: https://huggingface.co/egavrin/alphy-search-0.8b/resolve/main/full/Modelfile?download=true
- GGUF Q4_K_M del LoRA ruso (raíz): https://huggingface.co/egavrin/alphy-search-0.8b/resolve/main/alphy-qwen3.5-0.8b-Q4_K_M.gguf?download=true
- GGUF Q4_K_M del LoRA mixto: https://huggingface.co/egavrin/alphy-search-0.8b/resolve/main/mixed/alphy-qwen3.5-0.8b-Q4_K_M.gguf?download=true
- Ejemplos emparejados en inglés del dataset: https://huggingface.co/datasets/egavrin/alphy-search-0.8b/blob/main/matched/en.jsonl
