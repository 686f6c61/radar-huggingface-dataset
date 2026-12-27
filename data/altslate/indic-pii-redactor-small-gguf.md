# altslate/indic-pii-redactor-small-GGUF

## Resumen
`indic-pii-redactor-small-GGUF` es la version cuantizada en formato GGUF del modelo `altslate/indic-pii-redactor-small`, un modelo de 141 millones de parametros desarrollado por altslate para la deteccion y redaccion de datos personales (PII) de India en texto en ingles, hindi y hinglish. Su proposito es actuar como filtro previo de privacidad: enmascarar numeros de identidad, telefonos, correos, direcciones y nombres antes de que el texto se registre en logs, se envie a plataformas de analitica o se pase a un LLM externo.

El modelo cubre 16 tipos de entidad (Aadhaar, PAN, GSTIN, IFSC, UPI ID, cuenta bancaria, telefono, voto, pasaporte, carnet de conducir, matricula, codigo PIN, nombre, direccion, email y fecha de nacimiento) mediante token classification. La version GGUF permite ejecutarlo con llama.cpp, incluso en CPU, con un peso de 164 MB en Q8_0 y 296 MB en F16.

Es relevante ahora porque ofrece una alternativa Apache-2.0 ejecutable en local para un nicho poco cubierto (identificadores administrativos indios), pero su propio autor advierte en la model card de diciembre de 2026 de un debil rendimiento en la deteccion de nombres sobre el benchmark indicativo IndicPIIDetX, por lo que conviene evaluarlo con ese caveat antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para token classification (NER); cuantizado a GGUF para llama.cpp |
| Parametros totales | 140.493.696 (141M) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | Entrenado hasta 256 tokens; el servidor llama.cpp se lanza con -c 8192, pero se recomienda trocear documentos |
| Tipos de cuantizacion | Q8_0 (164 MB), F16 (296 MB) |
| Idiomas soportados | Ingles, hindi (incluye texto hinglish); otros idiomas indios en el modelo base `indic-pii-redactor-base` |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas `head.npz` y `redact.py` para las capas finales |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de 141M de parametros especializado en token classification (NER) para PII india. En GGUF se ejecuta con llama.cpp en modo embedding (`--embedding --pooling none`), que devuelve un vector por token; las capas finales del modelo y la conversion a etiquetas se aplican en un cliente Python externo (`redact.py`, que solo requiere numpy). Este diseno implica que el fichero GGUF no funciona como modelo de chat en Ollama o LM Studio por si solo: necesita el cliente para cerrar la inferencia.

El autor indica que el modelo se entreno con secuencias de hasta 256 tokens y que no se apoyo en los benchmarks publicos indiapii-bench e ylemis para entrenar, aunque si los uso para detectar debilidades. El detalle completo de datos de entrenamiento, composicion del dataset y si hubo ajuste por RLHF/DPO no esta disponible en la informacion proporcionada. La cuantizacion a Q8_0 y F16 conserva practicamente el rendimiento del original en PyTorch, segun la tabla de la model card.

## Capacidades
- Deteccion de 16 tipos de entidad PII india: Aadhaar, PAN, GSTIN, IFSC, UPI ID, cuenta bancaria, telefono, voto, pasaporte, carnet de conducir, matricula, codigo PIN, nombre, direccion, email y fecha de nacimiento.
- Salida a nivel de token/span: devuelve posiciones y etiquetas (`Redactor.spans`) o texto enmascarado (`Redactor.redact`, con marcas como `[PAN]` o `[PHONE]`).
- Soporte de ingles, hindi y texto mixto hinglish (vocabulario latino y devanagari).
- Uso en local y en CPU: la inferencia no requiere GPU ni servicio en la nube.
- No es un modelo generativo ni de chat: no produce texto libre, solo etiquetas.
- No tiene tool calling, agentes, vision ni audio.
- Funciona como componente de pipeline de redaccion en Python (cliente HTTP contra `llama-server`, o llamada directa desde el modulo `redact`).

## Casos de uso
- Filtrado de logs de backend: antes de escribir o enviar a un sistema de logging, se pasa cada linea por `Redactor.redact` para enmascarar PAN, Aadhaar, telefonos y emails; es adecuado porque corre en CPU con unos 24 ms de mediana por mensaje de 167 caracteres.
- Pre-procesado de prompts hacia LLMs externos: interceptar el texto del usuario y sustituir identificadores indios por marcadores antes de enviarlo a una API de terceros, reduciendo la exposicion de PII.
- Analitica y transcripciones de soporte al cliente: limpiar registros de conversaciones en hindi o hinglish antes de agregarlos en herramientas de BI; el modelo cubre el codigo mixto habitual en estos entornos.
- Cumplimiento en formularios y tickets: capa de revision en una aplicacion web para marcar automaticamente campos con Aadhaar, PAN o GSTIN antes de almacenarlos o compartirlos.
- Anonimizacion de datasets en investigacion: preparar corpus para publicacion o entrenamiento enmascarando telefonos, correos y direcciones con el modelo en Q8_0, que se ejecuta en hardware modesto.
- Pasarela de moderacion de privacidad en pipelines de CI/CD: como parte de un job que revisa fixtures o datos de prueba antes de un despliegue, se detecta y bloquea texto con identificadores indios.
- Servicio local de redaccion en entornos con requisitos de residencia de datos: desplegar `llama-server` en una maquina interna sin salida a internet y exponer el servicio HTTP a aplicaciones internas.

## Benchmarks y rendimiento

Resultados de la model card (corresponden al modelo en F16 y Q8_0 comparados con el original en PyTorch, sobre conjuntos de desarrollo):

| Metrica | original (PyTorch) | F16 | Q8_0 |
|---|---|---|---|
| Dev propio (500 mensajes) recall / precision | 0,974 / 0,995 | 0,974 / 0,995 | 0,973 / 0,995 |
| Falsos positivos en mensajes sin PII | 0% | 0% | 0% |
| indiapii (969 textos) F1 | 0,972 | 0,972 | 0,972 |
| ylemis (4.462 textos) F1 | 0,961 | 0,961 | 0,960 |

Comparacion en GGUF sobre las mitades de desarrollo de indiapii-bench y ylemis (F1 a nivel de caracter en los tipos que cubre cada modelo):

| Modelo | indiapii (P / R / F1) | ylemis (P / R / F1) |
|---|---|---|
| Este modelo (small, 141M) | 0,963 / 0,981 / 0,972 | 0,993 / 0,931 / 0,961 |
| Base 307M | 0,912 / 0,997 / 0,952 | 0,968 / 0,998 / 0,983 |
| Kavach-PII-270M (F16) | 0,900 / 0,968 / 0,933 | 0,999 / 0,985 / 0,992 |
| PII-Tracer (0,6B, F16) | 0,854 / 0,998 / 0,920 | 0,865 / 0,999 / 0,927 |

Benchmark IndicPIIDetX (split de desarrollo, 376 documentos en ingles y hindi, 14 tipos, script oficial):

| Modelo | Precision / recall / F1 | Nombres hallados (ingles) | Nombres en script nativo y mixto | Nombres romanizados | Docs sin PII con algo marcado |
|---|---|---|---|---|---|
| Este modelo | 0,866 / 0,494 / 0,629 | 42% | 7% | 20% | 26% |
| CobuildX Indic PII 58M | 0,957 / 0,965 / 0,961 | 99% | 95% | 100% | 19% |
| Chitragupta | 0,899 / 0,984 / 0,940 | 100% | 99% | 100% | 50% |
| Kavach-PII-270M | 0,905 / 0,821 / 0,861 | 95% | 78% | 90% | 11% |

Latencia: mediana de 24 ms por mensaje (mediana 167 caracteres), 95% por debajo de 79 ms, con Q8_0 en 4 hilos de CPU ARM (NVIDIA DGX Spark) incluyendo el cliente.

## Requisitos de hardware
- VRAM/RAM estimada: Q8_0 ocupa 164 MB y F16 296 MB; en CPU puede ejecutarse con unos pocos cientos de MB de RAM.
- GPU recomendadas: no requiere GPU; cualquier GPU con capacidad para llama.cpp sirve, pero no se han publicado datos especificos de throughput en GPU (no disponible).
- Cabe en cualquier GPU consumer: incluso en tarjetas de <1 GB de VRAM o en CPU ARM, dada la ultima huella en memoria del fichero.
- Opciones de despliegue: `llama-server` con `--embedding --pooling none` y el cliente `redact.py`; el fichero GGUF no es directamente compatible con Ollama o LM Studio sin el cliente.
- Latencia estimada: 24 ms de mediana por mensaje de 167 caracteres en 4 hilos de CPU ARM con Q8_0.
- Tamanos de contexto: el servidor puede lanzarse con 8192 tokens, pero el autor recomienda trocear documentos porque el entrenamiento fue hasta 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 IndicPIIDetX | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `indic-pii-redactor-small-GGUF` (este) | 141M | Entreno 256 tokens | 0,629 (P 0,866 / R 0,494) | Apache-2.0 | GGUF + cliente Python |
| `CobuildX Indic PII 58M` | 58M | no disponible | 0,961 | Apache-2.0 | Hugging Face |
| `Chitragupta` | no disponible | no disponible | 0,940 | no disponible | Hugging Face |
| `Kavach-PII-270M` | 270M | no disponible | 0,861 (0,992 F1 en ylemis) | Licencia de Gemma | GGUF en Hugging Face |

Notas de la model card: Kavach cubre 52 tipos e incluye organizaciones (etiqueta ausente en este modelo) y rinde mejor en ylemis. PII-Tracer (0,6B) tiene mayor recall pero mas falsos positivos sobre texto corriente y no esta especializado en identificadores indios.

## Limitaciones y advertencias
- Debilidad en nombres: en IndicPIIDetX solo detecta el 42% de los nombres en ingles, el 7% en devanagari y hindi mixto y el 20% en romanizado. El autor recomienda complementarlo con otro detector de nombres para ese caso.
- Tasa de falsos positivos del 26% en documentos sin PII sobre IndicPIIDetX, lo que puede enmascarar texto legitimo en exceso.
- El propio autor indica que el benchmark IndicPIIDetX procede de los creadores de los modelos CobuildX y que parte de su texto de entrenamiento comparte modelo generador con el benchmark, lo que puede favorecerles; no obstante, reconoce la debilidad en nombres.
- No es un modelo de chat ni funciona directamente en Ollama o LM Studio: requiere `head.npz` y `redact.py` para cerrar la inferencia.
- Entrenado con secuencias de hasta 256 tokens: pasar documentos largos sin trocear reduce la calidad.
- Alcance linguistico limitado a ingles, hindi y hinglish; para marathi, bengali, tamil, telugu, gujarati o kannada recomienda el modelo `base`.
- Cobertura limitada de 16 tipos: no detecta organizaciones ni otras entidades que si cubren alternativas como Kavach.
- Si el servidor devuelve numeros invalidos, `redact.py` detiene la ejecucion en lugar de continuar, un comportamiento pensado para evitar falsos "limpios" pero que exige gestion de errores en produccion.
- Riesgo de alucinacion de etiquetas en texto no estructurado: al ser un clasificador, puede marcar entidades sin base real (reflejado en la tasa de falsos positivos).
- Licencia Apache-2.0, por lo que el uso comercial esta permitido; no obstante, las salidas del modelo sobre identificadores reales deben tratarse con la misma cautela que la PII original.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/altslate/indic-pii-redactor-small-GGUF
- Modelo base en Hugging Face: https://huggingface.co/altslate/indic-pii-redactor-small
- Modelo base multilingue: https://huggingface.co/altslate/indic-pii-redactor-base-GGUF
- Dataset IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Dataset indiapii-bench: https://huggingface.co/datasets/maskflow-ai/indiapii-bench
- Dataset ylemis: https://huggingface.co/datasets/Pranshurs/ylemis-india-pii-benchmark
- Modelo comparable CobuildX Indic PII 58M: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-58M
- Modelo comparable Kavach-PII-270M-GGUF: https://huggingface.co/inboxpraveen/Kavach-PII-270M-GGUF
- Modelo comparable PII-Tracer-GGUF: https://huggingface.co/perplexity-ai/PII-Tracer-GGUF
