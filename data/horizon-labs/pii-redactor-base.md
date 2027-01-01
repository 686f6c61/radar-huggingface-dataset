# Horizon-Labs/pii-redactor-base

## Resumen
pii-redactor-base es un modelo de clasificación de tokens (token classification) desarrollado por Horizon-Labs, especializado en la detección y redacción de información personal identificable (PII) y secretos en texto. Está construido sobre jhu-clsp/mmBERT-base, un transformer encoder de tipo ModernBERT de 307.575.611 parámetros, y se distribuye bajo licencia Apache-2.0 sin restricciones de acceso. Su función principal es actuar como guarda de entrada/salida en pipelines de LLM, registros de aplicaciones o conjuntos de datos de entrenamiento, evitando que datos sensibles lleguen a logs, APIs de terceros o prompts.

El modelo etiqueta 29 tipos de entidad, entre ellos nombres, direcciones, identificadores gubernamentales, datos financieros, credenciales, claves de API, identificadores de red y de dispositivo. Soporta más de 30 idiomas, con escrituras latinas y no latinas, y está optimizado para inferencia en CPU y entornos edge mediante ONNX y transformers.js, lo que lo hace apto para navegador y despliegues ligeros.

Su relevancia actual radica en que combina una huella reducida (308M parámetros), una licencia permisiva y una cobertura multilingüe amplia, con evaluación en cuatro benchmarks externos y dos conjuntos propios retenidos. Forma parte de la colección Agent I/O Guards junto a Prompt Injection Guard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT) para token classification |
| Parametros totales | 307.575.611 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card advierte sobre textos largos y ventanas solapadas) |
| Tipos de cuantizacion | no disponible (se mencionan formatos ONNX y transformers.js) |
| Idiomas soportados | Multilingüe, más de 30 idiomas: en, de, fr, es, it, nl, pt, pl, cs, sk, sl, hr, sr, bg, ro, hu, el, da, sv, fi, et, lv, lt, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, ms, tl, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo se basa en jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT, adaptado aquí a una tarea de token classification con 29 etiquetas de entidad para detección de PII y secretos. Se entrenó exclusivamente con datos de licencia permisiva, según declara el autor, y las fuentes de datos indicadas en los metadatos son ai4privacy/pii-masking-openpii-1.5m, nvidia/Nemotron-PII y gretelai/gretel-pii-masking-en-v1.

No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. La documentación tampoco detalla innovaciones técnicas concretas como decodificación especulativa o atención lineal. Sí se indica que el modelo se ha evaluado de forma honesta en cuatro benchmarks externos y dos conjuntos retenidos propios no vistos durante el entrenamiento.

## Capacidades
- Clasificación de tokens para detección de PII y secretos con 29 tipos de entidad.
- Detección de datos personales: nombres, direcciones, correos, teléfonos, fechas de nacimiento, edad, ubicación.
- Detección de identificadores: pasaporte, carné de conducir, número de la seguridad social/nacional, identificador médico, identificador de vehículo.
- Detección de datos financieros: tarjetas de crédito, CVV, IBAN/cuenta bancaria, identificador de cuenta, identificador fiscal.
- Detección de credenciales y secretos: contraseñas, API keys, tokens, claves privadas, cadenas de conexión, cookies de sesión.
- Detección de identificadores de red y dispositivo: direcciones IP, MAC, identificador de dispositivo, URL, nombre de usuario.
- Redacción mediante `redact.py`, que fusiona subpalabras, recorta espacios y maneja documentos largos con ventanas solapadas.
- Integración con Presidio (reconocedor propio) y con LLM Guard (scanner Anonymize).
- Inferencia en navegador y edge mediante ONNX y transformers.js.
- Capacidad multilingüe en más de 30 idiomas, con escrituras latinas y no latinas.
- No se indica soporte de tool calling, agentes, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso
- Guarda de entrada a LLM: redactar PII y secretos en prompts antes de enviarlos a un proveedor externo, usando la detección de 29 tipos de entidad para enmascarar correos, tarjetas, IBAN y claves de API.
- Filtrado de logs de aplicación: procesar líneas de log con `redact.py` y ventanas solapadas para evitar que contraseñas, cadenas de conexión o identificadores de dispositivo queden almacenados en sistemas de observabilidad.
- Sanitización de datasets para entrenamiento: aplicar el clasificador sobre corpus confidenciales antes de su publicación, reduciendo el riesgo de fuga de datos personales en conjuntos de datos abiertos.
- Cumplimiento en pipelines de datos: ejecutar la redacción como nodo de preprocesado en procesos batch o en streaming para cumplir con requisitos de minimización de datos.
- Atención al cliente automatizada: redactar información personal en transcripciones de chat multi-turno antes de almacenarlas o reutilizarlas en entrenamiento.
- Detección de secretos en repositorios y configuraciones: analizar ficheros de configuración y variables de entorno en busca de claves, tokens y cadenas de conexión antes de integrarlos en un proceso de CI.
- Despliegue en navegador o edge: usar la versión ONNX con transformers.js para redactar texto localmente en el cliente sin enviar datos al servidor.
- Redacción dentro de pipelines RAG: enmascarar PII en documentos indexados para que las consultas y las respuestas no expongan datos sensibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo se evaluó en cuatro benchmarks externos y dos conjuntos retenidos propios, con métricas de redacción (redaction recall y redaction precision), pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 307,5M de parámetros, la inferencia en FP16 requiere aproximadamente 0,6 GB de pesos, y en cuantizaciones de 8 o 4 bits el uso baja de forma proporcional.
- GPU recomendadas: no se indican GPU concretas en la información disponible.
- Cabe en GPU de consumo y en CPU: la model card destaca que el modelo es apto para CPU ("CPU-friendly") y para edge.
- Opciones de despliegue: pipeline `token-classification` de transformers, ONNX Runtime, transformers.js para navegador y edge, integración con Presidio y LLM Guard. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponible.
- Advertencia de versión de librería: con `tokenizers` 0.23.1 o 0.23.2, `redact.py` hasta v1.0 solo escaneaba los primeros ~8.000 tokens de un documento largo y devolvía el resto sin redactar ni avisar (bug tokenizers#2091; 0.22.2 y 0.23.3 son correctos). La versión v1.0.1 de `redact.py` corta las ventanas por sí misma y funciona con todas ellas.

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos de benchmarks comparativos con valores numéricos frente a otros modelos. La model card menciona que la evaluación incluye comparación contra los modelos abiertos de detección de PII más usados, pero no especifica nombres ni resultados concretos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Horizon-Labs/pii-redactor-base | 307.575.611 | no disponible | Apache-2.0 | abierto, sin gating |
| Alternativas de detección de PII | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: es un modelo de clasificación de tokens, no generativo; el riesgo se manifiesta como falsos positivos y falsos negativos en la detección, no como texto inventado.
- Limitaciones de idioma: aunque declara más de 30 idiomas, la calidad por idioma no se detalla.
- Limitaciones de contexto: la model card no especifica la ventana máxima de contexto. Además, la advertencia sobre `tokenizers` 0.23.1 y 0.23.2 con `redact.py` hasta v1.0 puede provocar que documentos de más de ~8.000 tokens se devuelvan parcialmente sin redactar y sin aviso; con la versión v1.0.1 de `redact.py` el problema queda resuelto para ese script, pero afecta a código propio que use `stride=` en el pipeline.
- Cobertura de etiquetas: el modelo etiqueta 29 tipos de entidad y no incluye atributos sensibles como género, religión o condiciones de salud en esta versión.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: el modelo es de clasificación de tokens, por lo que su integración requiere gestionar la agregación de subpalabras y el solapamiento de ventanas; la comparación con otros modelos ignora las particiones de etiquetas. Se recomienda validar los documentos largos redactados con versiones anteriores del script.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/pii-redactor-base
- Demo en navegador (Space): https://huggingface.co/spaces/Horizon-Labs/pii-redactor
- Código fuente (datos, entrenamiento y evaluación): https://github.com/horizon-ai-labs/agent-io-guards
- Colección Agent I/O Guards: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Prompt Injection Guard: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Issue relacionado con `tokenizers` y documentos largos: https://github.com/huggingface/tokenizers/issues/2091
