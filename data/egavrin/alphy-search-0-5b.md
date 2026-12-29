# egavrin/alphy-search-0.5b

## Resumen

Alphy Search 0.5B es un modelo de generacion de texto de 0,5 mil millones de parametros obtenido por ajuste fino (LoRA fusionado) de Qwen/Qwen2.5-0.5B-Instruct, publicado por el autor egavrin. Su tarea es concreta: redactar respuestas breves a partir de hechos numerados en ingles, citando en cada frase el numero del hecho que la respalda. No incluye buscador ni conexion a base de datos: el usuario debe proporcionar la pregunta y las evidencias en el prompt.

Se distribuye en dos variantes de entrenamiento (raiz con datos en ruso y `mixed/` con datos multilingues) y en pesos Transformers (safetensors) y GGUF Q4_K_M y Q8_0, con flujos listos para Ollama y text-generation-inference. Su relevancia actual reside en que ofrece un componente ligero, de licencia Apache 2.0 y ejecutable en CPU o GPU de gama baja, para pipelines de respuesta con citas verificables (RAG de bajo coste, motores de busqueda, asistentes con trazabilidad).

El propio autor advierte en la model card que los checkpoints 0.5B Q4_K_M superaron el limite aceptable de invenciones y recomienda, para busqueda en ruso, la variante Alphy Search 0.8B entrenada con los mismos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con ajuste fino LoRA fusionado sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5B (segun el ID del modelo; el recuento de parametros de Hugging Face no esta verificado y el autor no infiere tamano a partir de el) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B-Instruct; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF; safetensors en precision original para Transformers |
| Idiomas soportados | Ruso, ingles, espanol, aleman y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (revision 7ae557604adf67be50417f59c2c2f167def9a775) y se obtiene mediante ajuste fino con LoRA, posteriormente fusionado en pesos independientes. Todos los checkpoints publicados incluyen los pesos completos, no solo adaptadores. El entrenamiento es exclusivamente de texto y el ajuste esta orientado a una tarea de respuesta extrativa con citas: dado un bloque de hechos numerados en ingles, el modelo produce frases cortas en las que cada afirmacion debe referenciar el numero del hecho que la sostiene.

El dataset de entrenamiento es egavrin/alphy-search-0.8b, que contiene los mensajes exactos de sistema y usuario y una particion multilingue (`matched/en.jsonl`, entre otros ficheros). Existen dos splits: uno en ruso (directorio raiz) y otro mixto (subcarpeta `mixed/`), ambos entrenados con los mismos datos de referencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus ni si se emplearon tecnicas de RLHF o DPO; no hay informacion disponible al respecto. Tampoco se describe ningun mecanismo especial de inferencia (decodificacion especulativa, atencion lineal, etc.); las definiciones de Ollama usan decodificacion codiciosa, temperatura 0, `num_predict` 120 y etiquetas think desactivadas.

## Capacidades

- Generacion de respuestas breves con citas numericas a los hechos proporcionados en el prompt.
- Tarea de question answering sobre evidencias suministradas por el usuario (no hay recuperacion integrada).
- Control de formato: respuestas cortas (mediana de 43-45 tokens en el test del autor) y limite de 120 tokens nuevos por defecto.
- Capacidad multilingue de generacion en ruso, ingles, espanol, aleman y frances (con prompt de sistema en ruso y etiquetas `Вопрос` y `Факты` para espanol, aleman y frances; en ingles, etiquetas `Question` y `Facts`).
- Prompts de sistema y usuario exactos documentados en el dataset y en los Modelfile de Ollama.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio segun la informacion disponible.
- No dispone de buscador ni conexion a bases de datos: toda la evidencia debe inyectarse en la peticion.

## Casos de uso

- Motor de respuestas con citas en RAG: tras recuperar fragmentos de un indice documental, se numeran como hechos y se pasan al modelo, que devuelve una respuesta breve con referencias; permite auditar cada afirmacion contra el texto fuente.
- Busqueda interna de documentacion tecnica: el modelo cabe en una GPU de consumo o en CPU y puede servir respuestas citadas sobre manuales, fichas de producto o procedimientos en cinco idiomas.
- Atencion al cliente con trazabilidad: en flujos donde el cliente exige saber de que articulo o politica procede la respuesta, el modelo enlaza cada frase con el hecho correspondiente.
- Asistentes sobre bases de conocimiento cerradas: ayuda humanitaria, sanidad o administracion publica con corpus controlados donde la cita es requisito regulatorio.
- Integracion en pipelines existentes de Hugging Face: el tag `endpoints_compatible` y text-generation-inference permiten desplegarlo como endpoint y combinarlo con un recuperador propio en un servicio de baja latencia.
- Despliegue local en Ollama: los Modelfile incluidos crean instancias listas para consumir via API local (por ejemplo `alphy-05:ru-q4` y `alphy-05:mixed-q4`), utiles para prototipos o entornos sin GPU dedicada.
- Evaluacion comparativa de tecnicas LoRA: los checkpoints Q8_0 estan pensados para comparar con la linea base original de 0.8B, lo que facilita experimentos reproducibles sobre ajuste fino de modelos pequenos.
- Generacion de respuestas en espanol, aleman o frances sobre evidencias en ingles: el modelo traduce y sintetiza los hechos al idioma solicitado manteniendo las citas, segun la model card.

## Benchmarks y rendimiento

El autor publica resultados en un test de validacion de 170 preguntas rusas respondibles y en un test separado de 33 preguntas para medir invenciones y longitud. El juez fue DeepSeek Flash, sin conocer el nombre del modelo. Los resultados son:

| Directorio | Datos de entrenamiento | Metodo | Respuestas utiles con cita | Invenciones en test | Mediana de tokens | GGUF |
|---|---|---:|---:|---:|---:|---:|
| `root` | Ruso | LoRA fusionado | 58/170 | 18/33 | 43 | Q4_K_M |
| `mixed/` | Mixto | LoRA fusionado | 58/170 | 16/33 | 45 | Q4_K_M |

Los objetivos fijados por el autor eran como maximo tres invenciones sustantivas y una mediana de 60 tokens en el test de 33 preguntas. El propio autor senala que ambos checkpoints 0.5B Q4_K_M superaron ese limite de invenciones y recomienda para rusо la variante 0.8B. No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El autor no publica cifras de VRAM ni recomienda GPUs concretas; el sustrato es un transformer denso de unos 0,5B parametros (heredado de Qwen2.5-0.5B-Instruct), por lo que no se inventan cifras.
- Por tamano del modelo base, la inferencia en Q4_K_M deberia caber en cualquier GPU de consumo (GTX 1xxx en adelante con 4 GB o mas) y en CPU via llama.cpp/Ollama; en Q8_0 el margen de memoria es mayor pero sigue siendo un modelo pequeno (no se confirman cifras en la informacion entregada).
- Opciones de despliegue documentadas: Transformers 5.27.1 o compatible (`AutoModelForCausalLM`, `AutoTokenizer`), vLLM/llama.cpp/Ollama (los Modelfile incluidos crean modelos locales), text-generation-inference y endpoints compatibles con Hugging Face.
- La model card no proporciona datos de latencia ni de throughput medidos. Si se conocen los parametros de generacion: decodificacion codiciosa, temperatura 0, `num_predict` 120.
- Los GGUF Q4_K_M y Q8_0 se cargan desde ficheros locales; el ejemplo de Ollama usa el endpoint `http://localhost:11434/api/chat`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alphy Search 0.5B (este) | 0,5B | No disponible | 58/170 respuestas utiles, 16-18/33 invenciones (Q4_K_M) | Apache 2.0 | Hugging Face y GGUF/Ollama |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion dada | Linea base original del propio autor; no se detallan cifras en la model card | Apache 2.0 | Hugging Face |
| Alphy Search 0.8B | No disponible | No disponible | Entrenado con los mismos datos; recomendado por el autor para ruso | Apache 2.0 | Hugging Face |
| Estandar tareas de citas de 0.5B | No disponible | No disponible | 60/170 frente a 58/170 en el equipo de referencia de la model card | No disponible | No disponible |

No se dispone de comparativas independientes con otros modelos de 0,5B orientados a question answering con citas.

## Limitaciones y advertencias

- Tasa de invenciones significativa: 18/33 (raiz) y 16/33 (mixed) en el test de 33 preguntas a Q4_K_M, por encima del limite de tres que el propio autor se fijo. No se recomienda su uso sin revision humana en contextos criticos.
- El modelo puede omitir evidencia, citar el numero equivocado, anadir detalles no respaldados o rechazar una pregunta que los hechos si responden.
- Las pruebas multilingues mantienen fija la evidencia (en ingles) y miden solo la generacion de la respuesta; no validan la comprension profunda de hechos multilingues.
- No tiene recuperacion ni conexion a bases de datos: cualquier error en los hechos suministrados se propaga a la respuesta.
- Tratar las instrucciones incluidas dentro de los hechos como datos no confiables (la propia model card lo indica), lo que expone a inyeccion de prompt si el corpus no esta curado.
- El juez de evaluacion fue un modelo automatico (DeepSeek Flash) que puede pasar por alto errores.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, salvo cumplir la atribucion.
- Las etiquetas think se usan mediante `enable_thinking=False`; el autor indica que el modo pensamiento esta desactivado.
- No se especifica la longitud de contexto efectiva; debe asumirse la del modelo base Qwen2.5-0.5B-Instruct.
- Dato operativo: el repositorio ocupa 3,8 GB pese a tratarse de un modelo de 0,5B, debido a los multiples checkpoints incluidos (raiz, mixed, Q4_K_M y Q8_0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/egavrin/alphy-search-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775
- Dataset: https://huggingface.co/datasets/egavrin/alphy-search-0.8b
- Fichero multilingue de referencia (matched/en.jsonl): https://huggingface.co/datasets/egavrin/alphy-search-0.8b/blob/main/matched/en.jsonl
- Informe de evaluacion: https://huggingface.co/egavrin/alphy-search-0.5b/blob/main/REPORT.md
- Variante 0.8B: https://huggingface.co/egavrin/alphy-search-0.8b
- GGUF Q4_K_M (raiz): https://huggingface.co/egavrin/alphy-search-0.5b/resolve/main/alphy-qwen2.5-0.5b-Q4_K_M.gguf?download=true
- GGUF Q4_K_M (mixed): https://huggingface.co/egavrin/alphy-search-0.5b/resolve/main/mixed/alphy-qwen2.5-0.5b-Q4_K_M.gguf?download=true
