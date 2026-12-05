# kognitiv-ai/swedish-pii-guard

## Resumen

Swedish PII guard es un modelo de clasificación de tokens (token-classification) especializado en la detección y el enmascarado de datos personales en texto en sueco. Lo desarrolla kognitiv-ai como un ajuste fino (fine-tune) del modelo openai/privacy-filter, y su función es localizar información personal antes de que el texto se envíe a un LLM, se escriba en un registro o se transmita a través de una herramienta externa.

El modelo cuenta con 1.399.494.512 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0. Detecta 11 etiquetas de entidades sensibles, entre ellas el número de identidad nacional sueco (personnummer y samordningsnummer), direcciones, teléfonos, correos electrónicos, cuentas bancarias, secretos (contraseñas, claves API, PIN) y direcciones IP. Su política de enmascarado excluye deliberadamente organizaciones, autoridades, lugares y fechas públicas, ya que no identifican a una persona física y suelen ser necesarios para el funcionamiento del LLM.

La relevancia del modelo radica en que cubre un hueco específico: la mayoría de filtros de privacidad open source están orientados al inglés, mientras que el sueco presenta particularidades como el personnummer con dígitos de control y nombres cortos o léxicamente ambiguos. El autor publica además los pesos, el dataset de entrenamiento y la receta completa, lo que facilita construir filtros equivalentes para otras lenguas nórdicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para token-classification (fine-tune de openai/privacy-filter) |
| Parametros totales | 1.399.494.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del clasificador de tokens openai/privacy-filter, reutilizando su mismo runtime de inferencia (opf). La salida es un etiquetado por token con 11 clases: las 8 del modelo base más `national_id`, `id_number` e `ip_address`. El postprocesado recomendado ajusta los límites de cada span a fronteras de palabra.

El entrenamiento se realizó íntegramente con datos sintéticos: no se usaron documentos reales ni datos personales. Varios LLM de pesos abiertos (Qwen3.6-35B-A3B, Qwen3.8-27B, DeepSeek-V4.1-Flash y GLM-5.2) generaron alrededor de 100.000 textos en sueco con huecos tipados en lugar de valores; esos huecos se rellenaron con pools de nombres y direcciones con dígitos de control válidos. Se añadieron filas programáticas para registros, firmas, textos con nombre primero y pares de contraste (por ejemplo, una fecha de lesión frente a una fecha de reunión), así como huecos negativos sin etiquetar (organizaciones, centralitas, fechas públicas). La receta fue `opf train`, 2 épocas, learning rate 5e-5, batch 16 y unas 340.000 filas. Los pesos finales son una media uniforme ("model soup") de tres ejecuciones con distintas semillas de orden de datos, que superó a cada ejecución individual.

## Capacidades

- Detección y enmascarado de datos personales en texto en sueco con 11 etiquetas.
- Reconocimiento de nombres completos, nombres sueltos, iniciales y genitivos ("Annas").
- Detección de personnummer y samordningsnummer con validación de dígitos de control.
- Identificación de números de pasaporte, tarjeta de identidad y números de paciente o historial.
- Detección de direcciones postales, teléfonos personales, correos electrónicos y URLs personales.
- Detección de cuentas bancarias, bankgiro/plusgiro, tarjetas, IBAN y números de cliente.
- Detección de fechas de nacimiento y fechas vinculadas a una persona concreta.
- Detección de secretos: contraseñas, claves API, tokens, PIN y códigos de un solo uso.
- Detección de direcciones IPv4 e IPv6.
- Distinción deliberada de entidades que no deben enmascararse: organizaciones, autoridades, lugares, números de organización, números de expediente, centralitas y buzones de rol.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un clasificador de tokens.

## Casos de uso

- Pasarela de privacidad previa a un LLM: el modelo se sitúa entre la aplicación y la API del modelo generativo para enmascarar personnummer, nombres y direcciones antes de enviar el prompt, reduciendo la exposición de datos personales en el proveedor.
- Redacción de registros y logs: se aplica sobre los mensajes antes de escribirlos en sistemas de observabilidad, de modo que los logs no almacenen teléfonos, correos ni secretos.
- Cumplimiento de protección de datos en atención al cliente: permite anonimizar transcripciones de chat o correo en sueco antes de su análisis o almacenamiento, manteniendo intactos los datos de la organización que el sistema necesita.
- Saneado de salidas de herramientas: cuando un agente invoca herramientas que devuelven texto libre, el modelo filtra la respuesta antes de reinyectarla en el contexto del LLM.
- Anonimización de corpus para investigación: aplicable a conjuntos de texto en sueco antes de su publicación o compartición, con la cautela de revisar manualmente los casos límite.
- Detección de fugas de secretos en pipelines: el modelo identifica claves API, tokens y PIN en texto sueco, útil como capa adicional en revisiones de código o documentación.
- Preprocesado para analítica de negocio: enmascara datos personales en informes y exportaciones para que los equipos de datos trabajen con texto sin identificadores directos.

## Benchmarks y rendimiento

Resultados publicados por el autor. Todos los conjuntos son en sueco, con spans ajustados a palabras y no usados en entrenamiento. El conjunto GPT contiene unas 300 muestras por partición (negocio, salida de herramientas, chat y noticias). Webbnyheter y SUCX3 son corpus públicos de NER en sueco (CC BY 4.0).

| Modelo | F1 conjunto GPT | Recall de personas, Webbnyheter | Recall de personas, SUCX3 | Organizaciones / lugares enmascarados erróneamente, SUCX3 |
|---|---:|---:|---:|---|
| openai/privacy-filter (base) | 0,70 | 0,56 | 0,41 | no disponible |
| OpenMed/privacy-filter-multilingual-v2 | 0,69 | 0,84 | 0,75 | 30% / 31% |
| emiemimi/privacy-filter-multilingual-500 | 0,73 | 0,79 | 0,68 | 33% / 46% |
| Swedish PII guard | 0,92 | 0,90 | 0,80 | 23% / 13% |

Recall por tipo de entidad en el conjunto de desarrollo GPT: aproximadamente 100% en personnummer, cuentas bancarias, tarjetas, IBAN, teléfonos, correos, URLs, direcciones, fechas de nacimiento e IP; en torno al 98% en secretos, incluidos PIN; 91% en nombres; 84% en fechas vinculadas a personas; y 72% en números de pasaporte, tarjeta de identidad y paciente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.399 millones de parámetros, en fp16 requiere aproximadamente 2,8 GB solo para los pesos; en fp32, unos 5,6 GB. El repositorio ocupa 30,8 GB, lo que sugiere que incluye múltiples artefactos además de los pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia en fp16; una RTX 4090, A100 o H100 ofrece margen sobrado y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: el runtime oficial es opf (OpenAI Privacy Filter). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, dado que es un clasificador de tokens y no un modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 conjunto GPT (sueco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swedish PII guard | 1.399.494.512 | no disponible | 0,92 | Apache 2.0 | Hugging Face |
| openai/privacy-filter | no disponible | no disponible | 0,70 | no disponible | Hugging Face |
| OpenMed/privacy-filter-multilingual-v2 | no disponible | no disponible | 0,69 | no disponible | Hugging Face |
| emiemimi/privacy-filter-multilingual-500 | no disponible | no disponible | 0,73 | no disponible | Hugging Face |

Los dos modelos multilingües comparados tienen políticas de etiquetado distintas (por ejemplo, OpenMed enmascara todas las fechas), por lo que sus filas son indicativas y no directamente equiparables.

## Limitaciones y advertencias

- Los nombres en prosa corrida se escapan entre un 10% y un 20% de las veces, especialmente nombres cortos o léxicamente comunes (Sol, Ek, Lo) y apellidos usados solos.
- Las organizaciones y los lugares en texto periodístico se enmascaran en exceso con frecuencia (13%–23% en SUCX3).
- Los números de documentos de identidad (pasaporte, tarjeta, paciente) son el tipo más débil, con aproximadamente un 72% en el conjunto de desarrollo del autor.
- Palabras ambiguas pueden enmascararse erróneamente: el pronombre "Hans" tratado como nombre, o una fecha pública escrita sin año ("den 1 januari").
- No es un detector de categorías especiales del RGPD: salud, etnia, religión y similares son contexto, no spans, y no se enmascaran.
- La evaluación se hizo solo con texto sintético y periodístico; no se probó con documentos empresariales reales, por lo que conviene validar su salida con datos propios antes de usarlo en producción.
- El modelo está entrenado exclusivamente para sueco; su uso con otras lenguas no está soportado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kognitiv-ai/swedish-pii-guard
- Dataset de entrenamiento: https://huggingface.co/datasets/kognitiv-ai/swedish-pii-guard-data
- Receta de entrenamiento: https://huggingface.co/kognitiv-ai/swedish-pii-guard/tree/main/recipe
- Política de enmascarado: https://huggingface.co/kognitiv-ai/swedish-pii-guard/blob/main/recipe/POLICY.md
- Runtime opf: https://github.com/openai/privacy-filter
- Modelo base: https://huggingface.co/openai/privacy-filter
- Modelo comparable OpenMed: https://huggingface.co/OpenMed/privacy-filter-multilingual-v2
- Modelo comparable emiemimi: https://huggingface.co/emiemimi/privacy-filter-multilingual-500
