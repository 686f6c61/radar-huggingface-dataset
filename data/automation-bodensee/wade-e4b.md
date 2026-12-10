# automation-bodensee/Wade-E4B

## Resumen

Wade E4B es un ajuste fino supervisado del modelo multimodal google/gemma-4-E4B-it, desarrollado por Automation Bodensee. Está diseñado como asistente local para tareas de oficina y correo electrónico, y se integra de forma nativa en la aplicación de gestión de correo MailSort, donde realiza clasificación de mensajes, detección de phishing, resúmenes y borradores de respuesta. Fuera de MailSort funciona como asistente general de oficina: resumir, responder, traducir, corregir y extraer tareas pendientes.

El modelo conserva la arquitectura multimodal del Gemma 4 E4B original (procesamiento de imagen y texto) y añade un ajuste LoRA de rango 32 y alpha 64 fusionado en los pesos base. Cuenta con 7.941.100.832 parámetros totales y un repositorio de 15,9 GB en precisión bf16. El entrenamiento se realizó íntegramente en local sobre una NVIDIA DGX Spark, sin APIs externas, con aproximadamente 8.200 ejemplos completamente sintéticos (15 millones de tokens).

La relevancia de Wade E4B reside en su enfoque de despliegue privado para flujos de trabajo de correo: los pesos son Apache 2.0, el modelo corre en hardware de consumo en cuantización Q8_0 (~8 GB) y prioriza respuestas cortas (152 tokens de media frente a 557 del modelo base), lo que se traduce en una velocidad entre 2 y 3 veces mayor por correo procesado. La versión v2 (diciembre de 2026) mejora sustancialmente la precisión en clasificación de prioridad y el cumplimiento del formato de respuesta de MailSort.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-E4B-it); ajuste LoRA fusionado |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible |
| Longitud de contexto | 12.288 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | bf16 (~15 GB), GGUF Q8_0 (~8 GB) con proyector de visión |
| Idiomas soportados | de, en (entrenamiento principal); respuestas de identidad en de, en, fr, es, it, pl, nl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

Wade E4B parte del modelo base google/gemma-4-E4B-it, un transformer multimodal que procesa entradas de imagen y texto. Sobre él se aplicó un ajuste LoRA de rango 32 y alpha 64 sobre todas las capas del modelo de lenguaje, dejando congelados los torres de visión y audio. El ajuste se fusionó posteriormente en los pesos base, de modo que el modelo resultante no requiere adaptadores separados. El entrenamiento se realizó con LLaMA-Factory, tasa de aprendizaje 1e-4 con decaimiento coseno, batch efectivo de 16, 2 épocas, contexto de 12.288 tokens y precisión bf16, sobre una única NVIDIA DGX Spark (GB10, 128 GB de memoria unificada).

Los datos de entrenamiento son aproximadamente 8.200 ejemplos totalmente sintéticos (15 millones de tokens), sin correos ni conversaciones reales de clientes. Se desglosan en 2.400 clasificaciones de correo (categoría, prioridad, indicador de phishing, confianza calibrada y resumen), 4.700 turnos de chat de MailSort (acciones con tarjetas de confirmación, resúmenes generales, memoria e identidad) y 1.200 tareas generales de oficina, mitad en alemán y mitad en inglés. Los correos, perfiles y respuestas fueron generados por un modelo maestro local (Gemma 4 31B) y filtrados con comprobaciones basadas en reglas: ausencia de nombres inventados, pares día de la semana/fecha correctos, marcadores correctos y coherencia de idioma. Todos los nombres, dominios, teléfonos e IBAN del dataset son ficticios.

## Capacidades

- Generación de texto y razonamiento conversacional en alemán e inglés, con respuestas de identidad en siete idiomas.
- Clasificación de correo: categoría, prioridad, indicador de phishing, confianza calibrada y resumen.
- Resumen de mensajes y extracción de tareas pendientes.
- Redacción de borradores de respuesta y corrección de textos.
- Traducción entre los idiomas soportados.
- Comprensión de imágenes y PDF a través de la torre de visión congelada del Gemma 4 original.
- Modo de razonamiento previo a la respuesta mediante etiquetas think al inicio del mensaje de sistema (desactivado por defecto en MailSort para clasificación).
- Soporte de conversaciones multi-turno con contexto de hasta 12.288 tokens.
- Integración con el formato de respuesta específico de MailSort (tarjetas de confirmación, marcadores de memoria).

## Casos de uso

- Clasificación automática de correo entrante: el modelo asigna categoría y prioridad con una precisión del 99,1 % y 92,5 % respectivamente en el conjunto de prueba de MailSort, lo que permite enrutar mensajes en bandejas compartidas sin intervención manual.
- Detección de phishing en la bandeja de entrada: analiza el contenido y las señales del mensaje para emitir indicios de fraude (13 de 14 casos detectados en la prueba), útil como capa de aviso complementaria a un filtro real.
- Resumen de hilos largos: con 12.288 tokens de contexto puede condensar conversaciones de correo en dos o tres frases, con una media de 152 tokens de respuesta que reduce el coste de inferencia.
- Redacción de respuestas: genera borradores en alemán e inglés a partir del contexto del hilo, adecuado para asistencia en atención al cliente o secretaría.
- Asistente de oficina general: resumir documentos, corregir textos, extraer tareas pendientes y traducir entre los idiomas soportados, ejecutándose en local sin enviar datos a la nube.
- Procesamiento de facturas y documentos escaneados: la torre de visión permite extraer información de imágenes y PDF (8 de 10 aciertos en la prueba interna del autor), útil para digitalizar gastos o albaranes.
- Despliegue en puesto de trabajo sin conexión: al caber en ~8 GB en GGUF Q8_0, puede ejecutarse en un portátil o estación con GPU de consumo, lo que encaja en entornos con requisitos estrictos de privacidad.

## Benchmarks y rendimiento

Resultados del conjunto de prueba propio de MailSort (correos sintéticos, fuera del entrenamiento), todos los modelos en GGUF Q8_0 y mismas condiciones; clasificación promediada sobre 3 ejecuciones:

| Metrica | Gemma 4 E4B (base) | Wade v1 | Wade v2 |
|---|---|---|---|
| Categoría correcta (prompt corto) | 96,6 % | 98,3 % | 99,1 % |
| Prioridad correcta (prompt corto) | 45,9 % | 81,8 % | 92,5 % |
| Prioridad correcta (prompt completo) | 56,6 % | 88,1 % | 94,3 % |
| Phishing detectado (de 14, prompt corto) | 12,7 | 11,3 | 13,0 |
| Nombres inventados en resúmenes (por ejecución) | 0 | 3,0 | 0 |
| Formato de respuesta MailSort (41 casos) | 39 % | 56 % | 88 % |
| Identidad "I am Wade" en 7 idiomas | 0/21 | 7/21 | 21/21 |
| Longitud media de respuesta (tokens) | 557 | 222 | 152 |

Los benchmarks estándar (IFEval, GSM8K, MGSM-DE, Global-MMLU DE/EN, Belebele DE/EN, ARC-Challenge; base frente a v2, con lm-evaluation-harness) estaban en ejecución en el momento de publicar la model card y sus resultados se añadirán en una actualización posterior.

## Requisitos de hardware

- VRAM estimada: ~15 GB en bf16; ~8 GB en GGUF Q8_0 con proyector de visión.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) para entrenamiento e inferencia completa; A100 o H100 para despliegue en servidor con bf16.
- GPU de consumo: cabe en tarjetas con 12-16 GB de VRAM en Q8_0 (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090); en bf16 requiere 16 GB o más.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp, LM Studio, Ollama y servidores compatibles con endpoints.
- Latencia y throughput: el autor indica que las respuestas más cortas hacen a Wade entre 2 y 3 veces más rápido por correo que el modelo base en el mismo hardware; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Wade E4B | 7,94 B | 12.288 | Apache 2.0 | Asistente de correo y oficina, multimodal |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Apache 2.0 | Modelo general multimodal |
| Gemma 4 31B (maestro local) | no disponible | no disponible | no disponible | Modelo mayor usado para generar datos sintéticos |

No se dispone de datos de benchmarks estándar publicados para Wade E4B ni de comparaciones directas con otros ajustes de correo de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Marcador de memoria: en algunas preferencias implícitas el modelo responde "noted" pero omite la línea `[MEMORY+]`, por lo que MailSort no almacena la preferencia; el autor indica que está corregido en la v3 en entrenamiento.
- Emojis: la persona de MailSort incluye aproximadamente un emoji por respuesta, lo que también aparece en respuestas generales de oficina.
- Resúmenes muy largos (más de 50 correos en un mismo prompt) pueden omitir mensajes.
- Los avisos de phishing son una ayuda, no un producto de seguridad: se escaparon algunos señuelos de "documento compartido" y se produjo una falsa alarma en 159 clasificaciones; debe mantenerse un filtro de correo real.
- La comprensión de imagen y PDF proviene de la torre de visión congelada (no ajustada): 8/10 frente a 9/10 del modelo base en la prueba interna de imágenes.
- Puede cometer errores como cualquier LLM; no debe usarse para decisiones legales, médicas o financieras sin revisión humana.
- El entrenamiento principal cubre alemán e inglés; el resto de idiomas solo está validado para respuestas de identidad.
- El modelo base Gemma 4 E4B-it es Apache 2.0, por lo que el uso comercial está permitido, pero conviene revisar los términos del modelo base y del dataset sintético en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/automation-bodensee/Wade-E4B
- Versión GGUF: https://huggingface.co/automation-bodensee/Wade-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Perfil del autor de entrenamiento: https://huggingface.co/BrainDelay
