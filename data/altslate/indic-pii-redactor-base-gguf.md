# altslate/indic-pii-redactor-base-GGUF

## Resumen

`altslate/indic-pii-redactor-base-GGUF` es la version cuantizada en formato GGUF del modelo `altslate/indic-pii-redactor-base`, un encoder de 306.939.648 parametros (~307M) especializado en deteccion y redaccion de datos personales indios (PII) para su uso con llama.cpp. Lo publica el usuario altslate el 27 de diciembre de 2026 y esta pensado para enmascarar informacion sensible antes de escribir logs, hacer analitica o enviar texto a un LLM, con ejecucion local, incluso en CPU.

El modelo cubre 16 tipos de entidad: Aadhaar, PAN, GSTIN, IFSC, UPI ID, cuenta bancaria, telefono, voter ID, pasaporte, permiso de conducir, numero de vehiculo, codigo PIN, nombre, direccion, correo electronico y fecha de nacimiento. Soporta ingles, hindi, hinglish, marathi, bengali, tamil, telugu, gujarati y kannada. No es un modelo conversacional: llama.cpp ejecuta el encoder y devuelve un vector por token, y un cliente Python (`redact.py`) aplica las ultimas capas y convierte esos vectores en etiquetas.

Es relevante ahora porque la deteccion de PII en textos indios e hinglish es un problema poco cubierto por los NER multilingues genericos, y este modelo ofrece una alternativa Apache-2.0 de 307M ejecutable en hardware modesto. El propio autor advierte, sin embargo, que el rendimiento en nombres es debil (69% en ingles, 14% en escritura nativa y mixta en el benchmark IndicPIIDetX), por lo que recomienda complementarlo o usar CobuildX Indic PII 58M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (transformer) usado como extractor de rasgos por token; la model card no detalla la arquitectura interna |
| Parametros totales | 306.939.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens configurados en servidor (`-c 8192`); entrenado con hasta 256 tokens |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | en, hi, mr, bn, ta, te, gu, kn (ademas de hinglish, segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`indic-pii-redactor-base-Q8_0.gguf`, `indic-pii-redactor-base-F16.gguf`), mas `head.npz` y `redact.py` |

## Arquitectura y entrenamiento

La model card describe el modelo como un encoder de 307M parametros que en llama.cpp se ejecuta con `--embedding --pooling none`, devolviendo un vector por token. Las capas finales se distribuyen aparte en `head.npz` y se aplican desde el cliente `redact.py` para convertir esos vectores en etiquetas de token-classification. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Como innovacion practica, el formato permite inferencia local de un clasificador de PII sin GPU: con el archivo Q8_0 en 4 hilos de CPU ARM (NVIDIA DGX Spark) y cliente incluido, un mensaje de mediana 167 caracteres tarda una mediana de 38 ms (95% por debajo de 107 ms). El modelo esta entrenado con secuencias de hasta 256 tokens, por lo que documentos largos deben dividirse en pasajes. Si el servidor devuelve numeros invalidos, `redact.py` se detiene con error para no dar por limpio un texto que no lo esta.

## Capacidades

- Deteccion de 16 tipos de PII india: Aadhaar, PAN, GSTIN, IFSC, UPI ID, cuenta bancaria, telefono, voter ID, pasaporte, permiso de conducir, numero de vehiculo, codigo PIN, nombre, direccion, correo electronico y fecha de nacimiento.
- Redaccion de texto devolviendo el texto con etiquetas entre corchetes (por ejemplo, `Mera PAN [PAN] hai, call [PHONE]`) o posiciones (`spans`) de cada entidad.
- Cobertura multilingue: ingles, hindi, hinglish, marathi, bengali, tamil, telugu, gujarati y kannada.
- Clasificacion por token (token-classification) con precision de caracteres.
- Cliente Python (`redact.py`) que solo requiere numpy y habla con un servidor llama-server.
- No es un modelo de chat y no ofrece generacion de texto, tool calling, razonamiento ni capacidades de agente.

## Casos de uso

- Enmascarado previo a logs y analitica: antes de persistir mensajes de usuario o trazas de aplicacion, el modelo detecta Aadhaar, PAN, telefonos y correos y los sustituye por etiquetas, evitando almacenar datos personales bajo la licencia Apache-2.0.
- Anonimizacion de prompts antes de llamar a un LLM: se redacta el texto del usuario en local con `redact.py` y se envia al modelo generativo solo el texto con marcadores como `[PAN]` o `[PHONE]`.
- Atencion al cliente por chat en hindi o hinglish: el modelo reconoce numeros de telefono y documentos en mensajes mixtos de escritura latina y devanagari, con latencia mediana de 38 ms por mensaje de ~167 caracteres en CPU.
- Cumplimiento normativo en backend de pagos o banca: detecta IFSC, UPI ID, cuentas bancarias y GSTIN en formularios o logs de transacciones antes de exportarlos a sistemas de analitica.
- Procesado por lotes en CPU sin GPU: con Q8_0 (341 MB) y llama-server en modo embedding se pueden procesar documentos divididos en pasajes de hasta 256 tokens en servidores sin acelerador.
- Prefiltrado de PII en datasets de investigacion: identificar y redactar datos personales en corpus de texto indio antes de aplicar tecnicas de anonimizacion adicionales o publicar el dataset.
- Integracion como paso de saneamiento en pipelines CI/CD de aplicaciones: comprobar que fixtures y logs de pruebas no contienen datos personales antes de empaquetar artefactos.

## Benchmarks y rendimiento

| Modelo | indiapii (F1) | ylemis (F1) |
|---|---|---|
| our small (141M) | 0.972 | 0.961 |
| este modelo (base, 307M) | 0.952 | 0.983 |
| Kavach-PII-270M (F16) | 0.933 | 0.992 |
| PII-Tracer (0.6B, F16) | 0.920 | 0.927 |

Resultados en las mitades de desarrollo de `indiapii-bench` y `ylemis`, precision por caracteres en los tipos cubiertos por cada modelo. El modelo ofrece la misma puntuacion en F16 y Q8_0 que la version original en PyTorch: 0.998 de recall y 0.994 de precision en el conjunto de desarrollo ingles/hindi/hinglish (500 mensajes), 0.984 / 0.987 en el conjunto de seis lenguas (300), 0.859 / 0.983 con nombres no vistos (300), y 0.952 / 0.983 de F1 en indiapii y ylemis respectivamente.

Benchmark IndicPIIDetX (desarrollo, ocho idiomas, 1.282 documentos, 14 tipos, evaluado el 27 de diciembre de 2026):

| Modelo | Precision / recall / F1 | Nombres ingles | Nombres nativos y mixtos | Nombres romanizados | Documentos sin PII con falsos positivos |
|---|---|---|---|---|---|
| Este modelo | 0.733 / 0.514 / 0.604 | 69% | 14% | 27% | 54% |
| CobuildX Indic PII 58M | 0.948 / 0.920 / 0.934 | 99% | 89% | 100% | 17% |
| Chitragupta | 0.891 / 0.975 / 0.931 | 100% | 100% | 99% | 53% |
| Kavach-PII-270M | 0.878 / 0.729 / 0.797 | 95% | 74% | 88% | 11% |

Segun el autor, la deteccion de numeros de identificacion, telefonos, correos y direcciones se mantiene bastante mejor que la de nombres, pero en nombres es debil.

## Requisitos de hardware

- VRAM/tamano: Q8_0 ocupa 341 MB y F16 ocupa 629 MB; el repositorio completo ocupa 1.0 GB. La ejecucion en CPU es viable.
- CPU: medida una latencia mediana de 38 ms por mensaje (95% bajo 107 ms) con Q8_0 en 4 hilos ARM en NVIDIA DGX Spark, incluyendo cliente.
- GPU: no disponible; no se han publicado requisitos ni pruebas con GPU concretas.
- Consumer GPU: no hay datos especificos, aunque el tamano de los ficheros (341/629 MB) permite alojarlos sin dificultad en cualquier GPU de consumo.
- Despliegue: llama-server con `--embedding --pooling none -c 8192 -b 8192 -ub 8192`, mas el cliente `redact.py` (solo requiere numpy y huggingface_hub para la descarga). Ollama y LM Studio no pueden usar estos ficheros por si solos porque no funciona como modelo de chat.
- Longitud de pasaje: dividir documentos largos en pasajes, ya que el modelo se entreno con hasta 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | F1 indiapii | F1 ylemis | F1 IndicPIIDetX | Notas |
|---|---|---|---|---|---|---|
| Este modelo (base, 307M, GGUF) | 307M | Apache-2.0 | 0.952 | 0.983 | 0.604 | 16 tipos, debil en nombres |
| altslate indic-pii-redactor-small | 141M | Apache-2.0 | 0.972 | 0.961 | no disponible | mitad de tamano, menor recall |
| Kavach-PII-270M | 270M | licencia Gemma | 0.933 | 0.992 | 0.797 | 52 tipos, incluye organizaciones |
| PII-Tracer | 0.6B | no disponible | 0.920 | 0.927 | no disponible | modelo multilingue general |
| CobuildX Indic PII 58M | 58M | Apache-2.0 | no disponible | no disponible | 0.934 | muy fuerte en nombres |

Kavach-PII-270M obtiene mejor F1 en ylemis (0.992) y detecta organizaciones, pero su licencia es la de Gemma. PII-Tracer tiene muy alto recall pero oculta mas texto ordinario y no esta orientado especificamente a identificadores indios. CobuildX Indic PII 58M, aunque mucho mas pequeno, supera ampliamente a este modelo en IndicPIIDetX, especialmente en nombres.

## Limitaciones y advertencias

- La model card incluye un aviso explicito: no confiar en este modelo para detectar nombres. Solo encuentra el 69% de los nombres en ingles y el 14% en escritura nativa y mixta segun IndicPIIDetX.
- Alto ratio de falsos positivos en documentos sin PII: el 54% de los documentos sin datos personales son marcados con alguna entidad en IndicPIIDetX.
- No funciona como modelo de chat: Ollama y LM Studio no pueden usarlo por si solos, y hay que aplicar `head.npz` desde `redact.py`.
- Entrenado con hasta 256 tokens, por lo que textos largos deben dividirse en pasajes.
- Si el servidor devuelve numeros invalidos, el cliente lanza error y no devuelve el texto como si estuviera limpio.
- Rendimiento inferior en precision global en IndicPIIDetX (F1 0.604 frente a 0.934 de CobuildX Indic PII 58M), lo que supone un riesgo relevante en entornos regulados si se usa como filtro unico.
- No cubre organizaciones entre sus 16 etiquetas, a diferencia de Kavach.
- Licencia Apache-2.0, que permite uso comercial, a diferencia de Kavach-PII-270M con licencia Gemma.
- Los demas resultados presentados por el autor son de conjuntos de desarrollo, no de test finales.

## Enlaces

- Modelo GGUF: https://huggingface.co/altslate/indic-pii-redactor-base-GGUF
- Modelo base original: https://huggingface.co/altslate/indic-pii-redactor-base
- Modelo small: https://huggingface.co/altslate/indic-pii-redactor-small-GGUF
- CobuildX Indic PII 58M: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-58M
- Benchmark IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Benchmark indiapii: https://huggingface.co/datasets/maskflow-ai/indiapii-bench
- Benchmark ylemis: https://huggingface.co/datasets/Pranshurs/ylemis-india-pii-benchmark
- Kavach-PII-270M-GGUF: https://huggingface.co/inboxpraveen/Kavach-PII-270M-GGUF
- PII-Tracer-GGUF: https://huggingface.co/perplexity-ai/PII-Tracer-GGUF
