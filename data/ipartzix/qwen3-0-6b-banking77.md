# ipartzix/qwen3-0.6b-banking77

## Resumen

Qwen3-0.6B fine-tuned for Banking77 intent classification es un modelo derivado de Qwen/Qwen3-0.6B, desarrollado por el usuario ipartzix, especializado en la clasificación de intenciones en mensajes de clientes bancarios sobre el conjunto de datos Banking77. El modelo se obtiene mediante un ajuste fino con LoRA sobre el modelo base y posteriormente fusiona los pesos adaptados en los pesos originales, dando como resultado un checkpoint único de 596 millones de parámetros listo para inferencia directa con la librería transformers.

El problema que resuelve es concreto: dado un mensaje de un cliente de banca (por ejemplo, una consulta sobre una tarjeta o una transferencia), el modelo devuelve una de las 77 etiquetas de intención definidas por Banking77. Frente a alternativas de API propietarias, el autor reporta una precisión del 91,25 % sobre 400 mensajes de test reservados, frente al 77,75 % de Gemini 3.5 Flash-Lite evaluado con las 77 etiquetas en el prompt sobre los mismos mensajes. Es relevante para equipos que necesiten un clasificador de intenciones ligero, desplegable en local, con licencia Apache 2.0 y sin dependencia de servicios externos.

El modelo conserva la arquitectura y el contexto del Qwen3-0.6B original, aunque la model card no detalla la longitud de contexto efectiva tras el ajuste. El repositorio ocupa 1,2 GB y el modelo se distribuye en formato safetensors, con soporte para text-generation-inference y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors sin cuantizar) |
| Idiomas soportados | no disponible (la model card no los declara; Banking77 esta en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante LoRA sobre el conjunto PolyAI/banking77 (licencia CC BY 4.0). Tras el entrenamiento, los adaptadores LoRA se fusionan en los pesos base, por lo que el checkpoint publicado es un modelo denso estándar sin adaptadores separados. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset más allá de Banking77, ni si se aplicaron técnicas de RLHF o DPO; tampoco se detalla la configuración del LoRA (rango, alpha, capas objetivo).

La innovación técnica destacable es de tipo práctico: el autor fija un formato de prompt estricto que debe respetarse para obtener el comportamiento esperado. El prompt es "Classify the banking customer message into one intent." seguido de "Message: <mensaje>" y "Intent:", y el modelo responde con un único nombre de intención y se detiene. Además, la model card advierte de dos etiquetas con peculiaridades de formato que deben mapearse antes de comparar: `Refund_not_showing_up` (con R mayúscula) y `reverted_card_payment?` (con signo de interrogación final). El autor reconoce que los resultados provienen de una sola semilla de entrenamiento y 400 mensajes, por lo que diferencias de uno o dos puntos deben tratarse como ruido.

## Capacidades

- Clasificación de intenciones bancarias en 77 categorías definidas por Banking77 a partir de mensajes de clientes en inglés.
- Generación de texto restringida a una etiqueta de intención seguida de parada, gracias al formato de prompt fijado durante el ajuste.
- Razonamiento limitado al ámbito de la tarea: el modelo está especializado y no se describe como un asistente generalista.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no declaradas; el dataset de entrenamiento es en inglés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento automático de tickets de soporte bancario: el modelo recibe el texto del cliente y devuelve la intención, que se usa para dirigir el ticket al equipo o flujo adecuado; su tamaño de 596 M parámetros permite ejecutarlo en CPU o GPU modesta.
- Clasificación previa a un LLM generativo: se usa como primer filtro para etiquetar la consulta y decidir qué plantilla de respuesta o qué base de conocimiento consultar, reduciendo coste frente a enviar todo a un modelo grande.
- Análisis de voz del cliente transcrita: al ser un modelo pequeño y de baja latencia, puede clasificar transcripciones en tiempo casi real dentro de un pipeline de atención telefónica.
- Etiquetado de datasets internos: sirve para pre-anotar grandes volúmenes de mensajes bancarios con las 77 intenciones y revisar después solo los casos de baja confianza.
- Despliegue en local o en el borde para entidades financieras con requisitos de soberanía del dato: al no depender de una API externa y tener licencia Apache 2.0, el texto del cliente no sale de la infraestructura propia.
- Monitorización de motivos de contacto: agregar las intenciones predichas a lo largo del tiempo para detectar picos de consultas sobre un producto o incidencia concretos.
- Evaluación comparativa de clasificadores: el autor lo emplea como referencia local frente a modelos propietarios sobre el mismo conjunto de 400 mensajes de test.

## Benchmarks y rendimiento

| Modelo | Tarea | Precision |
|---|---|---|
| ipartzix/qwen3-0.6b-banking77 | Banking77, 400 mensajes de test reservados | 91,25 % |
| Gemini 3.5 Flash-Lite (77 etiquetas en el prompt) | Mismos 400 mensajes | 77,75 % |

El autor advierte que los resultados provienen de una sola semilla de entrenamiento y 400 mensajes, por lo que diferencias de uno o dos puntos porcentuales deben considerarse ruido. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,2 GB para los pesos (596 M parámetros), más overhead de activaciones y caché KV; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- En cuantización de 8 bits o 4 bits el modelo ocuparía aproximadamente 0,6 GB y 0,3 GB respectivamente, aunque el autor no publica versiones cuantizadas; habría que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU moderna sirve; para máximo throughput, A100, H100 o L40S; para desarrollo, RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060.
- Cabe en CPU: al ser un modelo de 0,6 B, la inferencia en CPU es viable para volúmenes moderados.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag del repo) y endpoints compatibles; no se documenta explícitamente soporte de vLLM, llama.cpp u Ollama, aunque al ser un transformer estándar en safetensors es probable que se puedan convertir.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ipartzix/qwen3-0.6b-banking77 | 596 M | no disponible | Clasificacion de intenciones Banking77 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible en esta ficha | Modelo generativo generalista | Apache 2.0 | Hugging Face |
| Gemini 3.5 Flash-Lite | no disponible | no disponible | Modelo propietario via API | Propietaria | API de Google |

La comparación con Gemini 3.5 Flash-Lite procede de la evaluación del propio autor sobre los mismos 400 mensajes de test, con el modelo propietario recibiendo las 77 etiquetas en el prompt. No se dispone de comparaciones con otros clasificadores específicos de Banking77 en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea y un único dominio (intenciones bancarias de Banking77); no debe usarse como asistente generalista.
- El prompt debe coincidir exactamente con el formato documentado; variaciones pueden degradar la precisión o producir salidas no válidas.
- Dos etiquetas tienen formato atípico (`Refund_not_showing_up` y `reverted_card_payment?`) y deben mapearse antes de comparar resultados.
- Los resultados se basan en una sola semilla y 400 mensajes; la diferencia frente a alternativas puede no ser estadísticamente significativa.
- El dataset de entrenamiento es en inglés; no se declaran capacidades multilingües y el rendimiento en castellano es desconocido.
- Riesgo de alucinación: al ser un modelo generativo, puede producir etiquetas que no pertenezcan a la lista de 77 intenciones si el prompt no se respeta; conviene validar la salida contra el conjunto de etiquetas.
- Sesgos: no se documenta ningún análisis de sesgos; al entrenarse sobre un dataset bancario en inglés, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el dataset Banking77 tiene licencia CC BY 4.0 y el modelo base Qwen3-0.6B es Apache 2.0; conviene revisar las condiciones de atribución del dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ipartzix/qwen3-0.6b-banking77
- Código y resultados: https://github.com/ipartzix/banking-intent-intelligence
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
