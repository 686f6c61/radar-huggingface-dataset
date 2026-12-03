# matrixportalx/Qwen3.5-4B-Turkce

## Resumen

Qwen3.5-4B-Turkce es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario matrixportalx, orientado a mejorar la calidad de redaccion en turco en tareas de escritura creativa, generacion de contenido, conversacion y roleplay. El modelo parte de una arquitectura transformer densa de aproximadamente 4.326 millones de parametros y se distribuye principalmente en formato GGUF para inferencia local. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El ajuste se realizo mediante destilacion desde un modelo profesor de mayor tamano (Gemma 4 26B-A4B-it) sobre un conjunto de datos de 17.988 ejemplos generados especificamente en turco, sin traduccion automatica, y se entreno con LoRA en bf16 sobre una unica GPU L4 durante unas cuatro horas. El autor publica tres versiones (pilot, v1 y v2), siendo v2 la recomendada, con mejoras medibles en instrucciones de formato, razonamiento y fluidez frente al modelo base.

La relevancia actual del modelo radica en su enfoque practico: demuestra que un ajuste LoRA relativamente economico sobre un modelo de 4B puede mejorar sustancialmente la calidad estilistica en un idioma concreto, manteniendo la licencia permisiva y la compatibilidad con herramientas de inferencia estandar como llama.cpp u Ollama. No obstante, el autor advierte de que el ajuste mejora el estilo pero no el conocimiento factual del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens durante el entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | Turco (tr); el modelo base soporta otros idiomas, pero el ajuste esta orientado al turco |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el adaptador LoRA original) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer denso de aproximadamente 4.300 millones de parametros. El ajuste fino se aplico exclusivamente sobre las capas del modelo de lenguaje, dejando intacto el codificador visual del modelo base; para entrada de imagenes se puede utilizar el archivo `mmproj` original de Qwen3.5-4B. El entrenamiento se realizo con Unsloth usando LoRA en bf16 (no QLoRA), con rango r=32, una sola epoca, contexto de 3.072 tokens y calculo de perdida unicamente sobre las respuestas. El coste computacional fue de aproximadamente cuatro horas en una GPU L4.

Los datos de entrenamiento consisten en 17.988 ejemplos con una longitud media de respuesta de 292 palabras, generados por el profesor Gemma 4 26B-A4B-it (Apache 2.0, cuantizado a 4 bits QAT). El profesor genero primero peticiones de usuario originales en turco y despues las respondio, evitando traduccion automatica. El conjunto cubre 15 tipos de peticiones de un solo turno (relatos, poesia, redes sociales, marketing, correspondencia, explicaciones, consejos, correccion, planificacion, idiomas, razonamiento, etc.), roleplay con fichas de personaje, conversaciones con asistente que recuerda al usuario y 2.835 conversaciones multiturno donde el profesor interpreta tambien al usuario. Algunas peticiones incluyen instrucciones de sistema reales de asistente telefonico (linea de fecha, instrucciones de acciones y herramientas). Se filtraron respuestas truncadas, que derivaban al ingles, repetitivas, con lineas de accion no solicitadas o que filtraban la fecha sin peticion.

Una innovacion destacable del proceso es la comparacion entre versiones: en v1 se instruyo al profesor a no escribir frases introductorias y dar una sola opcion, lo que redujo la longitud media de 344 a 131 palabras y produjo respuestas consideradas sosas; en v2 se dejo libertad al profesor, recuperando riqueza estilistica. El modelo se entreno con el modo de pensamiento desactivado (bloque de etiquetas think vacio), y se recomienda mantenerlo desactivado durante la inferencia.

## Capacidades

- Generacion de texto en turco con enfasis en calidad de redaccion: relatos, poesia, contenido para redes sociales, marketing y correspondencia.
- Roleplay con fichas de personaje y conversaciones multiturno con memoria del usuario.
- Instrucciones de formato: el modelo alcanza 18/18 en controles de instrucciones de formato en la evaluacion del autor.
- Razonamiento basico: 7/8 en preguntas de razonamiento del conjunto de evaluacion de 112 preguntas.
- Correccion y mejora de texto en turco.
- Planificacion y consejos.
- Soporte de instrucciones de sistema de asistente telefonico, incluyendo lineas de fecha e instrucciones de acciones y herramientas.
- Capacidad de vision heredada del modelo base mediante el archivo `mmproj` original (no modificado por el ajuste).
- No se menciona soporte explicito de function calling estructurado ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Escritura creativa en turco: generacion de relatos y poesia con estilo mas natural y fluido que el modelo base, gracias al entrenamiento sobre ejemplos generados por un profesor de mayor tamano y sin traduccion automatica.
- Creacion de contenido para redes sociales y marketing: el modelo puede redactar publicaciones y textos promocionales en turco, aprovechando los 15 tipos de peticiones cubiertos en el entrenamiento.
- Roleplay y personajes conversacionales: adecuado para chatbots de entretenimiento con fichas de personaje, ya que el entrenamiento incluye roleplay con tarjetas de personaje y conversaciones multiturno.
- Asistente conversacional con memoria de usuario: las 2.835 conversaciones multiturno del dataset permiten mantener contexto del usuario en dialogos prolongados dentro de la ventana de contexto.
- Correccion y edicion de textos en turco: el modelo fue entrenado especificamente en tareas de correccion, aunque el autor advierte que persisten errores de sufijos y armonia vocal.
- Asistente telefonico simulado: algunas peticiones incluyen instrucciones de sistema reales de asistente telefonico, lo que permite prototipar dialogos con linea de fecha e instrucciones de acciones.
- Despliegue local en hardware modesto: las cuantizaciones GGUF Q4_0 y Q4_K_M permiten ejecutar el modelo en equipos de consumo para prototipos de generacion de texto en turco.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre un conjunto propio de 112 preguntas en turco:

| Metrica | Qwen3.5-4B | pilot | v1 | v2 |
|---|---|---|---|---|
| Controles de instruccion de formato | 17/18 | 14/18 | 18/18 | 18/18 |
| Preguntas de razonamiento | 1/8 | 6/8 | 1/8 | 7/8 |
| Respuestas truncadas | 8 | 0 | 0 | 1 |

Comparacion con juez (Gemma 4 26B, solo preguntas con decision coincidente en ambas filas): v2 frente al modelo base 33-18 (puntuacion de idioma 3,38 a 4,08); v2 frente al pilot 26-17. Las mejoras mas claras se observan en relatos, generacion de contenido, correccion de texto y conversacion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4.300 millones de parametros en Q4_0 o Q4_K_M se estima un uso de memoria en el rango de 3 a 4 GB, y en Q8_0 alrededor de 5 a 6 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el autor entreno en una unica GPU L4; para inferencia son adecuadas GPUs consumer con suficiente VRAM, como RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 o superiores.
- Cabe en GPU consumer: si, en cuantizaciones Q4 y Q8 en GPUs con 6 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama y otras herramientas compatibles con GGUF; el modelo esta etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por el autor: temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Turkce (v2) | 4.326 M | 3.072 tokens en entrenamiento | Ajuste fino en turco para escritura y roleplay | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4.326 M | No disponible en la informacion | Modelo generalista multilingue | Apache 2.0 (segun modelo base) | Hugging Face |
| Gemma 4 26B-A4B-it | 26B (MoE, 4B activos) | No disponible en la informacion | Modelo generalista, usado como profesor | Apache 2.0 | Hugging Face |
| Gemma 4 E4B | No disponible en la informacion | No disponible | Modelo generalista; segun el autor, mejor en escritura creativa y roleplay en turco | No disponible | Hugging Face |

El autor indica que Gemma 4 E4B obtuvo mejores resultados que este ajuste en sus mediciones de escritura creativa y roleplay en turco, aunque no se detallan las cifras.

## Limitaciones y advertencias

- El ajuste mejora estilo, fluidez y cumplimiento de instrucciones, pero no el conocimiento factual en turco ni la capacidad general de un modelo de 4B.
- Persisten errores de sufijos y armonia vocal en turco (por ejemplo, "türun", "yaratdığı"), explicaciones incorrectas de modismos y expresiones sin sentido en ocasiones.
- Pueden aparecer explicaciones entre parentesis en ingles heredadas del profesor y LaTeX en linea.
- El juez de evaluacion pertenece a la misma familia que el profesor, por lo que las puntuaciones pueden favorecer un estilo similar al del profesor.
- El modelo se entreno con el modo de pensamiento desactivado; se recomienda mantenerlo apagado, ya que el bloque de etiquetas think esta vacio.
- La ventana de contexto usada en entrenamiento es de 3.072 tokens; para contextos mayores se depende de la capacidad del modelo base, no verificada en la informacion disponible.
- El ajuste esta orientado al turco; su rendimiento en otros idiomas no se ha evaluado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B.
- La evaluacion se realizo sobre un conjunto propio de 112 preguntas, no sobre benchmarks estandar, lo que limita la comparabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matrixportalx/Qwen3.5-4B-Turkce
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo profesor: https://huggingface.co/google/gemma-4-26B-A4B-it
