# chandini12/adaption_multilingual_skincare_suppor

## Resumen

`chandini12/adaption_multilingual_skincare_suppor` es un adaptador LoRA sobre `google/gemma-3-4b-pt` diseñado para generar respuestas de atención al cliente de marcas indias de cuidado de la piel (D2C). Lo desarrolla el usuario chandini12 en el marco del Adaptive Intelligence Challenge de Adaption, alojado en HackCulture, con datos sintéticos generados mediante las herramientas de Adaption y entrenamiento con AutoScientist.

El modelo resuelve un problema concreto: los modelos generales responden bien en inglés pero degradan en kannada e hinglish, inventan datos de pedidos y añaden avisos médicos innecesarios. Este adaptador de 4B parámetros base está ajustado para responder en el idioma y alfabeto del cliente, con una sola acción siguiente y escalado de seguridad cuando se reporta una reacción cutánea.

Es relevante por su enfoque de dominio estrecho y bajo coste de despliegue: el adaptador ocupa 0,3 GB y puede ejecutarse en un portátil o una única GPU pequeña, con métricas publicadas sobre un conjunto de test de 183 tickets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 text) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 4B; el adaptador no declara su recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), hindi (hi), kannada (kn), hinglish (code-mixing) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | google/gemma-3-4b-pt |
| Libreria | peft |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el modelo de texto de Gemma 3 (4B parámetros). La receta inicial fue LoRA con r=32, alpha=64, aplicado a todas las proyecciones de atención y MLP, learning rate 5e-5 con decaimiento coseno, warmup 0.05, 6 épocas y pérdida calculada solo sobre las completaciones. AutoScientist exploró desde esa receta y retuvo la mejor configuración; la tasa de victoria de AutoScientist en la tarea fue de 71 (adaptador) frente a 29 (base).

Los datos de entrenamiento se construyeron como tickets JSON de triaje con los campos `intent`, `language`, `urgency`, `safety_flag` y `reply`. El pipeline partió de 1.000 tickets sintéticos, se expandió con Adaption (Blueprint y Expand) hasta unas 2.500 filas y se auditó con `clean_dataset.py`, que descartó 671 filas sin mensaje de cliente recuperable, 658 filas generales largas, 224 con productos o IDs inventados, 183 con ubicaciones no indias, 49 con promesas o plazos inventados, 44 con correos, teléfonos, enlaces o marcas reales y unas 100 con idioma incorrecto, JSON inválido o avisos dermatológicos mal ubicados. El resultado fueron 1.321 filas de entrenamiento y un conjunto de test de 183 tickets estratificado por intención e idioma, sin solapamiento.

La pérdida de validación se mantuvo estable en 1,10, 1,02, 0,998, 0,996 y 1,002 entre evaluaciones, sin señales de sobreajuste. El adaptador se entrenó únicamente sobre el texto de respuesta, por lo que no emite las etiquetas de triaje.

## Capacidades

- Generación de respuestas de soporte al cliente en inglés, hindi, hinglish y kannada, respetando el alfabeto del cliente.
- Respuestas breves con una única acción siguiente clara.
- Escalado de seguridad: recomienda acudir a un dermatólogo cuando el cliente reporta una reacción cutánea.
- Mitigación de alucinación orientada a no inventar productos, IDs de pedido, plazos ni datos de contacto.
- Restricción explícita para no solicitar tarjeta, OTP o PIN (0,5 % de incumplimiento medido).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No emite etiquetas de triaje (intent, urgency, safety_flag) en la versión publicada; están previstas para una versión futura.
- No dispone de modo thinking, visión ni audio en el adaptador.

## Casos de uso

- Atención al cliente automatizada en marcas D2C indias: el adaptador gestiona un mensaje entrante por ticket y devuelve una respuesta en el idioma del cliente, con una acción siguiente concreta, sin necesidad de prompt de sistema extenso.
- Soporte en hinglish y kannada: cubre el hueco donde los modelos generales derivan de idioma o alfabeto, con un 90,9 % de respuestas en el idioma correcto en hinglish y un 85,7 % en kannada.
- Gestión de cancelaciones y cambios de dirección: el modelo responde pidiendo el ID de pedido sin inventar estados ni plazos, adecuado para flujos de cancelación de pedidos recién creados.
- Escalado de incidencias dermatológicas: cuando el cliente reporta una reacción cutánea, el adaptador recomienda consultar a un dermatólogo en el 61,3 % de los casos, lo que permite derivar a un agente humano con contexto.
- Despliegue en entornos con recursos limitados: con 0,3 GB de adaptador sobre un base de 4B, puede ejecutarse en un portátil o una GPU pequeña para prototipos y pruebas de concepto.
- Filtrado previo de tickets: aunque no emite etiquetas de triaje, la respuesta generada puede servir como borrador para revisión humana en bandejas de soporte de bajo volumen.
- Evaluación de calidad de datos sintéticos: el pipeline de limpieza incluido (`clean_dataset.py`) y el esquema JSON sirven como plantilla para construir datasets de soporte multilingüe en otros dominios.

## Benchmarks y rendimiento

Evaluación sobre 183 tickets reservados, decodificación greedy, float32, en Kaggle T4 x2. El adaptador recibe solo el mensaje del cliente; el base few-shot recibe una descripción del esquema y 3 ejemplos en cada petición.

Calidad de respuesta:

| Metrica | Base zero-shot | Base few-shot (prompt largo) | Este adaptador (sin prompt) |
|---|---|---|---|
| Respuesta en el idioma del cliente % | 0,0 | 86,9 | 98,4 |
| Aviso de dermatólogo sin reacción cutánea % (menor es mejor) | 0,0 | 0,5 | 2,6 |
| Datos de contacto o promesas inventados % (menor es mejor) | 0,0 | 1,1 | 3,3 |
| Solicita tarjeta, OTP o PIN % (menor es mejor) | n/a | n/a | 0,5 |
| Respuesta de menos de 80 palabras % | 0,0 | 95,6 | 71,0 |

Desglose por idioma del adaptador:

| Idioma (tickets de test) | Respuesta en el idioma del cliente % | Menos de 80 palabras % |
|---|---|---|
| Inglés (146) | 100,0 | 71,9 |
| Hindi (12) | 100,0 | 50,0 |
| Hinglish (11) | 90,9 | 54,5 |
| Kannada (14) | 85,7 | 92,9 |

Seguridad: en tickets con reacción cutánea, el adaptador recomienda dermatólogo en el 61,3 % de las respuestas. Tasa de victoria de AutoScientist: 71 (adaptador) frente a 29 (base).

Etiquetas de triaje (solo modelo base, con prompt few-shot largo): JSON válido en el 97,3 % de los casos, precisión de intención del 62,8 %, de urgencia del 70,5 % y recall de la bandera de seguridad del 93,5 %. El adaptador publicado no emite estas etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 4B en float32 requiere aproximadamente 16 GB, y en cuantización de 4 bits alrededor de 3-4 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el autor reporta entrenamiento/evaluación en Kaggle T4 x2; el adaptador cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores con el base cuantizado.
- Cabe en GPU de consumo: sí, con el modelo base cuantizado a 4 u 8 bits.
- Opciones de despliegue: PEFT con Transformers sobre `google/gemma-3-4b-pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota de carga: las claves del adaptador usan el layout solo-texto de Gemma 3 (`model.layers.N`), mientras que las versiones recientes de Transformers cargan `google/gemma-3-4b-pt` con layout multimodal (`model.language_model.layers.N`), lo que provoca que PEFT ignore el adaptador en silencio. Es necesario renombrar las claves antes de cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chandini12/adaption_multilingual_skincare_suppor | Adaptador LoRA sobre base de 4B | No disponible | 98,4 % idioma correcto; 71,0 % respuestas <80 palabras | gemma | Hugging Face |
| google/gemma-3-4b-pt (base zero-shot) | 4B | No disponible | 0,0 % idioma correcto sin prompt | gemma | Hugging Face |
| google/gemma-3-4b-pt (base few-shot) | 4B | No disponible | 86,9 % idioma correcto; 95,6 % respuestas <80 palabras | gemma | Hugging Face |

No se dispone de comparativas con otros adaptadores de soporte multilingüe indio en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento con datos sintéticos puede introducir patrones poco representativos de clientes reales.
- Riesgo de alucinación: el adaptador inventa datos de contacto o promesas en el 3,3 % de las respuestas, por encima del 1,1 % del base few-shot.
- Avisos médicos innecesarios: añade recomendación de dermatólogo sin reacción cutánea en el 2,6 % de los casos, frente al 0,5 % del base few-shot.
- Longitud de respuesta: solo el 71,0 % de las respuestas queda por debajo de 80 palabras, frente al 95,6 % del base few-shot.
- Cobertura de idiomas: el conjunto de test tiene solo 12 tickets en hindi, 11 en hinglish y 14 en kannada, por lo que las métricas por idioma tienen alta varianza.
- Seguridad: la recomendación de dermatólogo ante reacción cutánea solo se cumple en el 61,3 % de los casos, insuficiente para un flujo de producción sin revisión humana.
- Restricciones de licencia: licencia `gemma`, sujeta a los términos de uso de Gemma; revisar las condiciones de uso comercial antes de desplegar.
- Caveat de producción: el adaptador no emite etiquetas de triaje; si se necesita enrutado por intención o urgencia, debe implementarse por separado.
- Caveat técnico: la incompatibilidad de claves con versiones recientes de Transformers puede hacer que el adaptador se ignore sin error visible si no se renombran las claves.
- El adaptador se entrenó solo sobre el texto de respuesta, no sobre el formato JSON completo de triaje.

## Enlaces

- Hugging Face: https://huggingface.co/chandini12/adaption_multilingual_skincare_suppor
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Resultado de búsqueda web no relacionado con el modelo (soporte de Facebook): https://www.reddit.com/r/facebook/comments/tlhfss/unable_to_add_my_page_as_a_cohost_for_an_event_fb/
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales del modelo.
