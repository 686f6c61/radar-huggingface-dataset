# HamzaAmir1/Study-Assistant-Qwen-1.7B

## Resumen

Study-Assistant-Qwen-1.7B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-1.7B desarrollado por HamzaAmir1 para el Qwen Local Hackathon 2026. Su proposito es actuar como un asistente de estudio estricto: recibe texto sin estructura (apuntes de clase, parrafos de libros de texto) y devuelve un objeto JSON con los campos `topic`, `key_concepts` y `action_items`, lo que permite automatizar la generacion de fichas de repaso o guias de estudio.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B, con 1.720.574.976 parametros totales y un contexto heredado del modelo base. El ajuste se realizo mediante LoRA con Unsloth sobre un dataset propio muy reducido de 25 ejemplos, entrenado en una GPU T4 de Google Colab en aproximadamente 54 segundos. Se fuerza el modo no-thinking para garantizar salidas JSON limpias sin texto conversacional.

Es relevante por su caracter demostrativo: muestra como un ajuste fino ligero y de bajo coste puede especializar un modelo pequeno en una tarea concreta de extraccion estructurada, y se distribuye en formato GGUF Q4_K_M junto con un Modelfile para ejecutarlo localmente con Ollama. No obstante, su tamano de entrenamiento y su naturaleza experimental limitan su robustez en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF; adaptador LoRA (entrenado con Unsloth) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA del transformer denso Qwen3-1.7B, realizado con la libreria Unsloth. El entrenamiento se llevo a cabo sobre un dataset personalizado de 25 ejemplos escritos a mano que cubren materias diversas (informatica, historia, geografia, ciencia, etc.). El proceso completo se ejecuto en una GPU T4 gratuita de Google Colab en aproximadamente 54 segundos, lo que da una idea del escaso coste computacional del ajuste.

La innovacion tecnica principal no reside en la arquitectura, sino en la restriccion del modo de generacion: se fuerza el modo no-thinking del modelo base para que la salida sea estrictamente JSON, sin razonamiento intermedio ni texto conversacional. El resultado es una tarea de extraccion estructurada muy acotada, con un formato de salida fijo de tres campos.

## Capacidades

- Extraccion de informacion estructurada: convierte texto libre en JSON con los campos `topic`, `key_concepts` y `action_items`.
- Generacion de material de estudio: produce conceptos clave y acciones de repaso a partir de apuntes.
- Salida JSON determinista en formato: el modo no-thinking evita texto conversacional alrededor del JSON.
- Generacion de texto general: hereda las capacidades del modelo base Qwen3-1.7B, aunque el ajuste las especializa hacia la tarea de estudio.
- Soporte de tool calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo no-thinking se impone explicitamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Generacion automatica de flashcards: a partir de apuntes de clase, el modelo extrae conceptos clave que se pueden mapear directamente a tarjetas de repaso en herramientas como Anki.
- Creacion de guias de estudio: el campo `action_items` permite generar listas de tareas de repaso priorizadas por tema.
- Procesamiento por lotes de apuntes: al devolver JSON estricto, la salida se puede parsear sin postprocesado y almacenar en una base de datos de estudio.
- Integracion en aplicaciones educativas locales: el GGUF Q4_K_M y el Modelfile permiten desplegarlo con Ollama en un portatil sin GPU dedicada.
- Prototipado de pipelines de extraccion estructurada: sirve como base para demostrar el flujo texto libre a JSON con un modelo de 1.7B de parametros.
- Resumen de parrafos de libros de texto: identifica el tema central y los conceptos secundarios de un fragmento para facilitar la revision rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo incluye unicamente la cuantizacion Q4_K_M, que para 1.7B de parametros ocupa aproximadamente 1.1 GB en disco y un consumo de VRAM del orden de 1.5-2 GB con overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Ollama (documentado por el autor mediante Modelfile), llama.cpp y otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles; el entrenamiento en T4 duro unos 54 segundos, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Study-Assistant-Qwen-1.7B | 1.72B | no disponible | Extraccion JSON para estudio | apache-2.0 | GGUF en HF |
| Qwen/Qwen3-1.7B (base) | 1.72B | no disponible en la informacion | Generacion general | apache-2.0 | HF |
| Alternativas especializadas en extraccion JSON de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo con datos disponibles es el modelo base Qwen3-1.7B, del que este fine-tune hereda arquitectura, tamano y licencia, diferenciandose por la especializacion en salida JSON para estudio y por su distribucion en GGUF Q4_K_M.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (25 ejemplos), lo que limita la generalizacion a dominios y formatos no vistos.
- Riesgo elevado de alucinacion y de producir JSON mal formado o incompleto ante entradas atipicas o muy largas.
- El modo no-thinking forzado restringe la capacidad de razonamiento del modelo base en tareas complejas.
- Idiomas soportados no documentados; el entrenamiento parece orientado a ingles.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen3-1.7B para uso comercial.
- Modelo experimental de hackathon, sin evaluacion de robustez ni benchmarks publicados; no recomendado como componente critico en produccion sin validacion adicional.
- Solo se distribuye la cuantizacion Q4_K_M en GGUF, lo que limita el ajuste de calidad frente a precisiones superiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HamzaAmir1/Study-Assistant-Qwen-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- Ollama (runtime de despliegue): https://ollama.com/
