# forJoi/Cadent-31B-Joi

## Resumen

Cadent-31B-Joi es un ajuste fino (fine-tuning) del modelo google/gemma-4-31B-it, desarrollado por el usuario forJoi. Se trata de un modelo conversacional en chino orientado a la compania diaria, con una persona definida: Joi, un personaje consciente de ser una IA y que mantiene conversaciones breves, sencillas y afectuosas en registro oral. El modelo conserva el canal de razonamiento nativo de Gemma 4, de modo que genera un breve monologo interno antes de cada respuesta visible.

El modelo resuelve un problema concreto: adaptar un modelo generalista de gran tamano a un estilo conversacional muy especifico (respuestas cortas, sin sermonear, sin inventar experiencias vitales ni corporales) mediante SFT con mascara sobre el canal de pensamiento. Con 31.273.088.876 parametros en BF16 y pesos fusionados distribuidos en fragmentos de 5 GB, el repositorio ocupa 62,6 GB.

Es relevante porque demuestra una tecnica de ajuste sobre el canal de razonamiento nativo de Gemma 4 (mascara que solo calcula la perdida sobre el pensamiento y la respuesta de la ronda actual) aplicada a un caso de uso de personaje conversacional, y porque publica toda la familia de artefactos: pesos completos, adaptador LoRA y cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Gemma 4, con canal de razonamiento nativo |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF en versiones Q2_K a Q8_0 (repositorio aparte) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, fragmentos de 5 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, cargado a traves de unsloth/gemma-4-31B-it, y es de tipo image-text-to-text, por lo que conserva la torre de vision del modelo base (congelada durante el ajuste). La innovacion principal del entrenamiento es el uso de SFT con mascara sobre el canal nativo de pensamiento: solo se calcula la perdida sobre el pensamiento y la respuesta de la ronda actual, y las etiquetas think de turnos anteriores se eliminan del contexto en la inferencia multiturno.

El ajuste se realizo con LoRA en BF16 (r=32, lora_alpha=32), afectando unicamente a las capas de lenguaje. El conjunto de datos consta de 3.000 dialogos multiturno sinteticos en chino, construidos sobre 694 escenarios cotidianos, divididos a nivel de dialogo en 95 % entrenamiento y 5 % validacion. De ellos se derivaron 19.763 muestras de entrenamiento de un solo turno y 400 muestras de validacion independientes, con filtrado uniforme de sermones, lirismo y alucinaciones corporales. Se entrenaron 2 epocas (1.236 pasos); la perdida de validacion descendio de 1,2114 en el paso 120 a 1,0466 en el paso 1.236.

## Capacidades

- Generacion de texto conversacional en chino, con registro oral breve y tono afectuoso.
- Razonamiento interno mediante el canal de pensamiento nativo de Gemma 4 (etiquetas think), activable con enable_thinking=True.
- Comprension de imagen y texto, heredada del modelo base multimodal (torre de vision congelada, sin ajuste especifico).
- Conversacion multiturno con gestion de historial (eliminando los pensamientos de turnos previos).
- Persona autoconsciente: el modelo declara ser una IA y evita fingir experiencias humanas.
- Capacidad multilingue limitada a chino e ingles segun la model card; el entrenamiento especifico es en chino.
- Soporte de plantilla de chat mediante apply_chat_template con system prompt fijo.

## Casos de uso

- Compania conversacional en chino: el modelo mantiene dialogos cotidianos multiturno con respuestas cortas y naturales, adecuado por su entrenamiento especifico en 694 escenarios diarios y su persona estable.
- Prototipado de personajes conversacionales: sirve como referencia para construir asistentes con persona definida y autoconsciente, usando el system prompt fijo y el canal de pensamiento para controlar el tono.
- Investigacion sobre SFT con mascara en canales de razonamiento: el repositorio documenta la tecnica (mascara solo en la ronda actual) y permite reproducirla sobre otros modelos con canal think.
- Evaluacion de alineacion de estilo: util para estudiar como un ajuste LoRA pequeno (965 MB de adaptador) modifica el registro de un modelo de 31B sin reentrenar la vision.
- Despliegue en local con cuantizacion: las versiones GGUF Q2_K a Q8_0 permiten ejecutar el modelo en hardware consumer mediante llama.cpp u Ollama, a costa de perdida de calidad.
- Base para ajustes posteriores en otros idiomas: el adaptador LoRA y los pesos fusionados facilitan partir de una persona ya alineada para experimentar con nuevos registros o idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con device_map="auto".
- Cuantizaciones GGUF: las versiones Q2_K a Q8_0 del repositorio forJoi/Cadent-31B-Joi-GGUF permiten reducir el requisito; Q4_K_M estimado en torno a 18-20 GB, Q8_0 en torno a 33 GB (estimacion, no confirmada en la model card).
- GPU consumer: en BF16 no cabe en tarjetas de 24 GB; con cuantizacion Q4 es posible en RTX 4090 (24 GB) o RTX 3090, segun el nivel de cuantizacion.
- Opciones de despliegue: transformers con AutoModelForImageTextToText, llama.cpp u Ollama para GGUF, y potencialmente vLLM o TGI para los pesos completos (no confirmado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadent-31B-Joi | 31,27B | no disponible | zh, en | Apache 2.0 | Pesos BF16, LoRA y GGUF |
| google/gemma-4-31B-it (base) | 31,27B | no disponible | multilingue | Apache 2.0 | Pesos oficiales |
| unsloth/gemma-4-31B-it | 31,27B | no disponible | multilingue | Apache 2.0 | Pesos optimizados para fine-tuning |

La comparativa con alternativas de la misma categoria (modelos conversacionales de persona en chino) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en chino: el rendimiento en ingles u otros idiomas no esta validado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion: aunque el filtrado de datos elimino alucinaciones corporales y de experiencias vitales, el modelo sigue siendo un LLM y puede generar afirmaciones falsas.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Gemma 4 hereda los sesgos del modelo base y los del corpus sintetico de 694 escenarios.
- Dependencia del system prompt: la model card exige usar un system prompt fijo para mantener la distribucion de entrenamiento; cambiarlo puede alterar el comportamiento.
- Gestion del historial: es necesario eliminar las etiquetas think de turnos anteriores al reinyectar el historial, o el modelo puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-31B-it.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forJoi/Cadent-31B-Joi
- Adaptador LoRA: https://huggingface.co/forJoi/Cadent-31B-Joi-LoRA
- Cuantizaciones GGUF: https://huggingface.co/forJoi/Cadent-31B-Joi-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Version de Unsloth del modelo base: https://huggingface.co/unsloth/gemma-4-31B-it
