# F1k80/nlp-gateway-qwen3-1.7b-pii-lora

## Resumen

`nlp-gateway-qwen3-1.7b-pii-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3-1.7B para la extracción literal de entidades personales (PERSON, EMAIL, PHONE, ADDRESS, CASE_REF y FINANCIAL_ID) en inglés, árabe y texto mixto. Lo desarrolla el usuario F1k80 como componente de una pasarela local de atención al cliente para un minorista ficticio, y no como servicio de anonimización autónomo. El adaptador devuelve objetos JSON con los campos type, text y occurrence, y está pensado para integrarse en un flujo más amplio con detección basada en reglas, mapeo de slots por caso y validación de respuestas.

El modelo es relevante porque aborda un caso de uso muy concreto y sensible en producción: detectar datos personales en conversaciones bilingües de soporte antes de que salgan del entorno local. Con solo 1.700 millones de parámetros en el modelo base y un adaptador de aproximadamente 17,4 millones de parámetros entrenables, el coste de despliegue es bajo y permite ejecución en GPU de consumo. La licencia Apache 2.0 y el formato safetensors facilitan su integración en pipelines existentes.

El adaptador se entrenó con QLoRA en NF4, rango 16 y alpha 32, sobre un corpus de 1.937 elementos de entrenamiento (3.874 vistas de prompt) y 300 de desarrollo, con una longitud de secuencia de 1.536 tokens. Los resultados medidos muestran una mejora sustancial en la extracción exacta de spans tipados respecto al modelo base, aunque el rendimiento en árabe sigue siendo limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) con adaptador LoRA acoplado mediante PEFT |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); adaptador LoRA con 17.432.576 parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el entrenamiento usó un presupuesto de secuencia de 1.536 tokens |
| Tipos de cuantizacion | QLoRA NF4 durante el entrenamiento; el adaptador es compatible con cuantizaciones del modelo base (no se detallan en la información) |
| Idiomas soportados | inglés (en), árabe (ar) y texto mixto inglés-árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); requiere los pesos del modelo base Qwen/Qwen3-1.7B en revisión 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (rango 16, alpha 32) entrenado con QLoRA en cuantización NF4 sobre el modelo base Qwen3-1.7B, fijado a la revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. El entrenamiento se realizó durante 1 época con un presupuesto de secuencia de 1.536 tokens, 243 pasos de optimizador reales y 17.432.576 parámetros entrenables. La pérdida de entrenamiento fue de 0,04333 y la de validación de 0,03494.

El corpus combina tres fuentes: ventanas filtradas en inglés del dataset `gretelai/synthetic_pii_finance_multilingual`, ventanas en árabe del dataset `mabahboh/sitr-arabic-pii` y mensajes de plantilla de un dominio de equipo ficticio. En total, 1.937 elementos de entrenamiento (3.874 vistas de prompt) y 300 de desarrollo. La metodología de separación, las revisiones fijadas de las fuentes y el alcance de la anotación se documentan en el DATA_CARD del repositorio del proyecto.

Como innovación técnica destacable, el adaptador está diseñado para trabajar con decodificación restringida y validación de offsets exactos del texto fuente, de modo que las predicciones se puedan verificar contra el texto original. El proyecto también incluye un evaluador A/B con el mismo modelo base, prompt, decodificación restringida y casos, variando solo la activación del adaptador.

## Capacidades

- Extracción literal de entidades personales tipadas: PERSON, EMAIL, PHONE, ADDRESS, CASE_REF y FINANCIAL_ID.
- Salida estructurada en JSON con objetos type, text y occurrence.
- Procesamiento de texto en inglés, árabe y mezcla de ambos idiomas en el mismo turno.
- Soporte para conversaciones multiturno: el benchmark de evaluación cubre 100 casos y 180 turnos de entrada.
- Integración con decodificación restringida y validación de spans exactos contra el texto fuente.
- Diseñado para encajar en un flujo híbrido con detector basado en reglas, interpretación de slots local, mapeos por caso y validación de respuestas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Redacción segura de respuestas en atención al cliente: el adaptador detecta y marca datos personales en el mensaje entrante antes de que un sistema de plantillas genere la respuesta, lo que permite enmascarar o sustituir esos spans en el borrador local.
- Enrutado de tickets con datos sensibles: al extraer CASE_REF y FINANCIAL_ID de conversaciones bilingües, el sistema puede clasificar y derivar el caso al equipo adecuado sin exponer identificadores en claro en los logs.
- Cumplimiento de privacidad en soporte financiero: la extracción de EMAIL, PHONE y FINANCIAL_ID permite construir un registro auditable de qué datos personales aparecieron en cada conversación y en qué turno.
- Soporte bilingüe inglés-árabe en mercados mixtos: el adaptador está entrenado para texto mixto, lo que resulta útil en conversaciones donde el cliente alterna idiomas dentro del mismo mensaje.
- Preprocesado para anonimización en pipelines locales: el JSON de salida con type, text y occurrence se puede usar como entrada de un módulo de sustitución por tokens o placeholders antes de enviar el texto a otros componentes.
- Evaluación de calidad de extracción en un gateway propio: el benchmark congelado de 100 casos y 180 turnos permite comparar el adaptador contra el modelo base en el mismo prompt y configuración de decodificación.
- Prototipado de asistentes de soporte con datos ficticios: el adaptador se puede cargar sobre el modelo base con Transformers y PEFT para experimentar con prompts de extracción versionados y validación de offsets.

## Benchmarks y rendimiento

Resultados de extracción medidos sobre el benchmark congelado de 100 casos y 180 turnos de entrada (coincidencia exacta de spans tipados):

| Extractor | Casos | Turnos | Precision | Recall | Micro F1 | Macro F1 |
|---|---:|---:|---:|---:|---:|---:|
| Base | 100 | 180 | 65,65 % | 27,22 % | 38,48 % | 36,17 % |
| Adaptado | 100 | 180 | 73,71 % | 58,54 % | 65,26 % | 64,52 % |

Desglose por idioma:

| Idioma | Micro F1 base | Micro F1 adaptado | Recall adaptado |
|---|---:|---:|---:|
| Árabe | 32,18 % | 38,58 % | 29,23 % |
| Inglés | 44,68 % | 85,71 % | 88,64 % |
| Mixto | 37,65 % | 61,86 % | 55,56 % |

Extracción exacta por turno: 45/180 antes de la adaptación y 82/180 después. Extracción estricta de todos los turnos: 8/100 y 28/100 casos. Cambio emparejado: +20,0 puntos porcentuales (intervalo bootstrap al 95 % por caso: +11,0 a +30,0 puntos).

Evaluación completa de la pasarela híbrida adaptada: 60,12 % de micro F1 en spans tipados sobre el mismo benchmark; 6/180 acciones de turno coincidentes; 0/100 casos estructurales de la pasarela superados. Los 100 casos entraron en revisión manual. La repetición produjo cero borradores y cero intentos de llamada externa, por lo que la utilidad de los borradores y la fuga por llamada no se midieron.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 4 bits el peso baja a alrededor de 1 GB. El adaptador LoRA añade unos 17,4 millones de parámetros, con impacto mínimo en memoria.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con contexto moderado; GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 son suficientes. En entornos de servidor, A100, H100 o L40S ofrecen margen amplio, aunque el modelo es pequeño para ese hardware.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB o más, especialmente con cuantización de 4 u 8 bits.
- Opciones de despliegue: Transformers con PEFT para cargar el adaptador sobre el modelo base; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI para servir el modelo base fusionado con el adaptador en producción. La información proporcionada no detalla configuraciones concretas de despliegue.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nlp-gateway-qwen3-1.7b-pii-lora (este) | 1,7 B base + 17,4 M adaptador | no disponible (entrenado con 1.536 tokens) | Extracción de PII bilingüe en inglés y árabe | Apache 2.0 | Hugging Face, PEFT |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Gretel synthetic PII finance (dataset, no modelo) | no aplica | no aplica | Datos sintéticos de PII financiera en inglés | no disponible | Hugging Face Datasets |
| Sitr Arabic PII (dataset, no modelo) | no aplica | no aplica | Datos de PII en árabe | no disponible | Hugging Face Datasets |

No se dispone de datos de benchmarks de modelos comparables de extracción de PII en la información proporcionada. La comparación directa más relevante es contra el propio modelo base Qwen3-1.7B, cuyos resultados en el mismo benchmark aparecen en la sección de benchmarks.

## Limitaciones y advertencias

- Identificadores no vistos, variantes ortográficas del árabe, categorías sensibles no soportadas y una interpretación incorrecta del estado local pueden provocar fallos de extracción.
- El recall medido en árabe es bajo (29,23 % en el adaptador), lo que constituye una limitación sustancial; el adaptador no debe usarse por sí solo para aprobar divulgaciones en entornos reales.
- El modelo es experimental y requiere validación y supervisión humana.
- El benchmark fue revisado en primaria antes del congelado y después por un segundo miembro del equipo en un proceso de consenso compartido (89 casos sin cambios y 11 correcciones adjudicadas); no se trata de un acuerdo independiente ciego.
- La memorización de pesos no se ha evaluado y el uso con información personal real queda fuera del alcance del proyecto.
- Los resultados del extractor no garantizan la corrección completa del flujo de trabajo ni constituyen una garantía de privacidad.
- En la evaluación completa de la pasarela híbrida, 0/100 casos estructurales fueron superados y la repetición produjo cero borradores, por lo que la utilidad en producción no está demostrada.
- La liberación incluye solo el adaptador, su tokenizador y configuración, y evidencia agregada; no incluye textos crudos de entrenamiento o test, predicciones, objetos pickle, secretos ni registros privados de revisores.
- Aunque la licencia es Apache 2.0, el uso con datos personales reales está fuera del alcance declarado y debe validarse de forma independiente.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/F1k80/nlp-gateway-qwen3-1.7b-pii-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto: https://github.com/F1k80/NLP_Project
- DATA_CARD del proyecto: https://github.com/F1k80/NLP_Project/blob/main/DATA_CARD.md
- Instrucciones de demostración local: https://github.com/F1k80/NLP_Project/blob/main/README.md#3-run-the-local-demonstration-windows
- Evidencia de evaluación completa del sistema: https://github.com/F1k80/NLP_Project/blob/ecda322bd6c46a2cf180cbb0d7fc43cb8dcfb777/verification/verified_full_system_evidence.json
- Estado de la segunda revisión: https://github.com/F1k80/NLP_Project/blob/main/verification/second_review_status.json
- Commit con benchmark congelado de preentrenamiento: https://github.com/F1k80/NLP_Project/commit/33024cc22163da82ff46c7d0c9544bbb344e81a4
- Dataset Gretel synthetic PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Sitr Arabic PII: https://huggingface.co/datasets/mabahboh/sitr-arabic-pii
