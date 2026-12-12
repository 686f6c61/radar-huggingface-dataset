# DICPlay/RusMind-Sokol-4.7

## Resumen

RusMind Sokol 4.7 es un modelo de lenguaje de 8.953.803.264 parametros (unos 8,9 mil millones) desarrollado por DICPlay, una empresa rusa, y publicado en Hugging Face bajo la identificacion DICPlay/RusMind-Sokol-4.7. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-9B, orientado especificamente al idioma ruso, la cultura rusa, la historia de Rusia, la legislacion de la Federacion Rusa y las tareas de razonamiento y uso de herramientas. Forma parte de la familia RusMind, que incluye otros modelos como Zernyshko, Malysh, Momentum, Vspyshka y Znanie.

El modelo incorpora un modo de razonamiento (etiquetas think) que le permite descomponer la tarea en pasos antes de responder. Segun la model card, esta orientado a ejecucion local sin conexion y se distribuye tanto en formato safetensors como en GGUF para su uso con llama.cpp, LM Studio y Ollama. Su propuesta de valor es ofrecer un rendimiento competitivo en el benchmark ruso MERA v2 frente a modelos mucho mas grandes, manteniendo un tamano que puede ejecutarse en hardware de consumo.

La relevancia actual del modelo radica en su posicion declarada como numero 1 entre los modelos de menos de 10 mil millones de parametros en MERA v2, con una puntuacion de 0,279, superando segun el autor a GigaChat 3.5 Ultra (432 mil millones de parametros), T-pro (33 mil millones) y Llama 4 Maverick (400 mil millones). La licencia es propia (rusmind-license), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, tag qwen3_5_text) |
| Parametros totales | 8.953.803.264 (unos 8,9 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); niveles concretos no disponibles |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | rusmind-license (license: other) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer Qwen/Qwen3.5-9B, identificado en los tags como qwen3_5_text. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion) mas alla de su origen en la familia Qwen3.5. Tampoco se especifica si emplea tecnicas como decodificacion especulativa o atencion lineal.

En cuanto al entrenamiento, la model card indica que el ajuste se realizo sobre datos propios de la compania, combinando datos sinteticos y fuentes abiertas: leyes, manuales de historia, hechos y fuentes culturales rusas. El objetivo declarado es reforzar el conocimiento del idioma ruso, la historia de Rusia, las regiones y el marco legal de la Federacion Rusa, ademas de las capacidades de razonamiento, comprension de contexto y uso de herramientas. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ruso e ingles con enfasis en correccion ortografica y puntuacion en ruso.
- Razonamiento multi-paso mediante modo de pensamiento (etiquetas think) antes de emitir la respuesta.
- Resolucion de tareas de logica, sentido comun y problemas de varios pasos.
- Uso de herramientas y llamada a funciones (tool calling / function calling).
- Ejecucion de instrucciones complejas con multiples requisitos simultaneos.
- Comprension de personajes, contextos narrativos, adivinanzas y antonimos.
- Conocimiento especializado de historia y cultura de Rusia, regiones, pueblos y legislacion rusa.
- Capacidad de trabajo sin conexion (offline) en equipos locales.
- Soporte de conversacion multi-turno (tag conversational).

## Casos de uso

- Atencion al cliente en ruso: el modelo puede gestionar conversaciones multi-turno y responder con correccion ortografica y gramatical, adecuado para empresas que operan en el mercado rusoparlante y necesitan un asistente local sin dependencia de la nube.
- Asistencia legal basica en el marco de la Federacion Rusa: gracias a su entrenamiento con legislacion rusa, puede ayudar a redactar borradores, resumir normativa o responder consultas sobre procedimientos, siempre con supervision humana.
- Generacion y revision de textos en ruso: correccion ortografica, puntuacion y estilo en documentos corporativos, articulos o comunicaciones internas.
- Agentes automatizados con tool calling: integracion en flujos que requieren llamar a APIs o funciones externas, aprovechando su capacidad declarada para invocar herramientas y ejecutar instrucciones complejas.
- Educacion y divulgacion historica: explicacion de historia y cultura rusas, util para plataformas educativas o contenidos divulgativos dirigidos a publico rusoparlante.
- Despliegue en entornos aislados o con requisitos de soberania de datos: al ejecutarse offline con llama.cpp u Ollama, encaja en organizaciones que no pueden enviar informacion a servicios externos.
- Prototipado rapido de asistentes conversacionales en local: su tamano de unos 8,9 mil millones de parametros permite iterar en estaciones de trabajo con GPU de consumo.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark MERA v2 (Multimodal Evaluation for Russian-language Architectures), gestionado por el Alianza en el ambito de la inteligencia artificial rusa. La model card reporta los siguientes resultados:

| Benchmark / metrica | RusMind Sokol 4.7 | Referencia comparada |
|---|---|---|
| MERA v2 (puntuacion global) | 0,279 | Qwen3.5-9B: 0,186; Gemma 4 E4B: 0,170; GigaChat 3.5 Ultra: 0,249; T-pro: 0,196; Gemma 4 26B: 0,279 |
| MERA v2 (razonamiento) | 0,459 | GigaChat 3.5 Ultra: 0,429 |
| MERA v2 (comprension de personas) | 0,300 | T-pro: 0,249 |
| MERA v2 (cultura de Rusia) | 0,277 | T-pro: 0,233 |
| MERA v2 (tareas agenticas) | no disponible (valor numerico); se declara 2,5 veces superior a GigaChat 3.5 Ultra | GigaChat 3.5 Ultra |
| MERA v2 (instrucciones complejas) | no disponible (valor numerico); se declara 4 veces mas preciso que T-pro | T-pro |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Las cifras de MERA proceden de la propia model card y del ranking publico citado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 8,9 mil millones de parametros, en FP16 requeriria aproximadamente 18 GB de VRAM; en cuantizacion de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar buen funcionamiento en A100, H100, RTX 4090, RTX 3090 y GPUs con 16 GB o mas en cuantizaciones bajas.
- Compatibilidad con GPU de consumo: si, previsiblemente en tarjetas con 8-24 GB de VRAM segun la cuantizacion GGUF empleada.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama (mencionados en la model card y en los resultados de busqueda); vLLM y TGI no se citan explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Sokol 4.7 | 8,9 mil millones | no disponible | 0,279 | rusmind-license (propietaria) | Hugging Face, safetensors y GGUF |
| Qwen3.5-9B (base) | 9 mil millones (aprox.) | no disponible | 0,186 | no disponible en la informacion | Hugging Face |
| GigaChat 3.5 Ultra | 432 mil millones | no disponible | 0,249 | propietaria | servicio de Sber |
| T-pro (T-Bank) | 33 mil millones | no disponible | 0,196 | propietaria | servicio de T-Bank |
| Gemma 4 26B | 26 mil millones | no disponible | 0,279 | no disponible en la informacion | Google |

La comparativa se basa exclusivamente en las cifras de MERA v2 citadas en la model card; no se dispone de datos de otros benchmarks ni de especificaciones de contexto para los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento esta centrado en fuentes rusas oficiales, manuales de historia y legislacion de la Federacion Rusa, lo que puede introducir sesgos culturales y politicos en las respuestas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion incorrecta, especialmente en materia legal o historica; requiere verificacion humana en contextos criticos.
- Limitaciones de idioma: solo se declaran ruso e ingles; el rendimiento en otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible, por lo que no puede confirmarse su comportamiento en documentos muy largos.
- Restricciones de licencia: la licencia rusmind-license es propia y distinta de las licencias abiertas habituales; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial. La model card indica un contacto para licencias de organizacion.
- Caveats para produccion: las cifras de rendimiento proceden del propio autor y del benchmark MERA v2; no se han verificado de forma independiente en otros conjuntos de evaluacion. La ausencia de datos sobre contexto, cuantizaciones concretas y latencia limita la planificacion de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Demo y servicio: https://rusmind.ru
- Ranking MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo de la familia RusMind Zernyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo de la familia RusMind Malysh: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo de la familia RusMind Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo de la familia RusMind Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo de la familia RusMind Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor en Telegram: https://t.me/DanKirillin
- Contacto del autor en MAX: https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
