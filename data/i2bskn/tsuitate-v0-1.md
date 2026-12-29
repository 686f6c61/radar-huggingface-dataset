# i2bskn/tsuitate-v0.1

## Resumen

Tsuitate (衝立) v0.1 es un modelo de clasificación de tokens (token classification) para la detección de información personal identificable (PII) en texto japonés. Lo desarrolla i2bskn y está construido sobre `sbintuitions/modernbert-ja-70m`, un base model de la arquitectura ModernBERT de unos 70 millones de parámetros. Su objetivo concreto es enmascarar prompts y mensajes de chat antes de enviarlos a un LLM externo, ejecutándose en CPU sin necesidad de GPU.

El modelo está pensado para un caso de uso muy específico: privacidad en el preprocesamiento de pipelines de IA. Detecta 15 categorías de PII (nombres, direcciones, teléfonos, correos, números de My Number, pasaporte, tarjeta de crédito, números de cuenta bancaria, entre otros) y devuelve posiciones de inicio y fin en caracteres junto con la categoría de cada entidad. Según la evaluación publicada por el autor, en un conjunto retenido de 150 prompts sintéticos deja sin enmascarar un 1,3 % del PII en documentos pegados, frente a un 10,4 %-38,8 % de tres modelos comparados.

Su relevancia actual radica en el tamaño (281 MB de pesos, ~70M parámetros), la latencia (~13 ms por ejemplo en CPU Apple M6 con PyTorch) y una licencia Apache-2.0 que permite uso comercial. Está etiquetado como compatible con endpoints de Hugging Face y su repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base: sbintuitions/modernbert-ja-70m) |
| Parametros totales | 70.165.671 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventanas con desplazamiento de 256 tokens para textos más largos) |
| Tipos de cuantizacion | no disponible (el modelo se publica en safetensors; la evaluación comparativa usó inferencia en CPU con PyTorch) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `sbintuitions/modernbert-ja-70m` para la tarea de token classification (NER de PII). ModernBERT es una arquitectura transformer encoder con atención de longitud variable que permite contextos más largos y mejor rendimiento que BERT clásico; en esta variante japonesa el backbone tiene aproximadamente 70 M de parámetros. La cabeza de clasificación produce etiquetas por token que el paquete `tsuitate` agrupa y postprocesa para devolver spans de PII con su categoría.

Los datos de entrenamiento declarados son dos datasets: `nvidia/Nemotron-PII-Japan` y `globis-university/aozorabunko-clean`. No se publican en la model card el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (en realidad, para un modelo discriminativo de clasificación de tokens no son de aplicación habitual; el detalle de la función de pérdida y de la estrategia de entrenamiento no está disponible). La innovación técnica más destacable es el pipeline de postprocesado del paquete `tsuitate`: la model card advierte explícitamente de que usar la `pipeline` de Transformers directamente no reproduce los números de evaluación, porque la evaluación incluye el postprocesado del paquete.

## Capacidades

- Detección de PII en japonés en 15 categorías evaluadas: `PERSON`, `ADDRESS`, `POSTAL_CODE`, `DATE_OF_BIRTH`, `PHONE_NUMBER`, `EMAIL_ADDRESS`, `CREDIT_CARD_NUMBER`, `BANK_ACCOUNT_NUMBER`, `MY_NUMBER`, `PASSPORT_NUMBER`, `DRIVERS_LICENSE_NUMBER`, `HEALTH_INSURANCE_NUMBER`, `PENSION_NUMBER`, `RESIDENCE_CARD_NUMBER` y `MEMBER_ID`.
- Categorías adicionales emitidas fuera de la evaluación principal: `ORGANIZATION`, `SECRET`, `ACCOUNT_HANDLE` e `IP_ADDRESS`.
- Salida estructurada por entidad: posición de inicio y fin en caracteres, etiqueta de categoría y texto de la entidad.
- Enmascarado directo: la función `mask` reemplaza las entidades detectadas por la etiqueta o por un patrón configurable (por ejemplo `■■■`).
- Procesamiento de textos largos mediante ventanas de 512 tokens con desplazamiento de 256 tokens.
- Diseñado para entradas mixtas: instrucciones cortas, documentos pegados y texto combinado con código o logs.
- Ejecución en CPU sin GPU, con ~13 ms por ejemplo en MediaTek... no: en Apple M6 según la model card (CPU, PyTorch, media sobre el conjunto de evaluación).
- No es un modelo generativo: no produce texto libre ni permite tool calling o razonamiento multi-paso.

## Casos de uso

- Enmascarado de prompts antes de llamar a un LLM externo: el modelo se integra en el cliente que prepara la petición y sustituye nombres, teléfonos, direcciones y números de identificación por etiquetas como `[PERSON]` o `[PHONE_NUMBER]` antes de enviar la petición a una API de terceros. Es el caso para el que se diseñó el modelo.
- Cumplimiento de normativa de privacidad en logs y telemetría: antes de almacenar logs de aplicación o mensajes de usuario, se ejecuta `detect`/`mask` para minimizar la exposición de datos personales; los 70M de parámetros y ~13 ms por ejemplo permiten procesar volúmenes altos en CPU sin añadir GPUs.
- Preprocesamiento de documentos de clientes en pipelines de chatbot empresarial: correos, actas de reunión, tablas y códigos pegados por el usuario; el estrato `pasted` de la evaluación cubre exactamente estos formatos largos y con estructura mixta.
- Redacción de datasets para entrenamiento y evaluación: antes de publicar o reutilizar un corpus japonés, se pasan los textos por el detector para anonimizar PII y reducir el riesgo legal de reidentificación.
- Filtro previo en sistemas de soporte y tickets: detectar identificadores de cliente (`MEMBER_ID`), números de cuenta y direcciones en el cuerpo del ticket para enrutarlo a un procedimiento más seguro o a un modelo local en lugar de un servicio externo.
- Uso en entornos sin GPU: portátiles, servidores de bajo coste o contenedores sin acelerador donde un modelo de PII más grande resultaría inviable; el modelo cabe en pocos cientos de MB de memoria y no requiere CUDA.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre un conjunto retenido de 150 ejemplos sintéticos. Se comparan cuatro modelos ejecutados en CPU de la misma máquina. Las categorías no soportadas por un modelo se excluyen del denominador de su tasa de fuga (5 categorías para Sumi, 3 para `pii-ja-ner-onnx`).

| Metrica | Tsuitate | pii-ja-ner-onnx | Sumi | Privacy Filter |
|---|---|---|---|---|
| Tasa de fuga en `pasted` | 1,3 % (11/850) | 10,4 % (84/805) | 22,6 % (180/798) | 38,8 % (330/850) |
| Tasa de fuga en `short` | 0 % (0/25) | 4,0 % (1/25) | 32,0 % (8/25) | 64,0 % (16/25) |
| Tasa de falsos positivos en negativos `short` | 0 % (0/23) | 13,0 % (3/23) | 21,7 % (5/23) | 0 % (0/23) |
| Tasa de falsos positivos en negativos `confusable` | 10,0 % (2/20) | 85,0 % (17/20) | 45,0 % (9/20) | 45,0 % (9/20) |
| Tasa de fuga de `PERSON` | 0,2 % (1/421) | 5,9 % (25/421) | 15,2 % (64/421) | 61,0 % (257/421) |
| Tasa de fuga de `MEMBER_ID` | 4,5 % (3/67) | 41,8 % (28/67) | 80,6 % (54/67) | 32,8 % (22/67) |
| Tasa de sobre-enmascarado | 3,0 % | 21,6 % | 8,8 % | 11,2 % |
| Tiempo de inferencia por ejemplo | 13 ms | 26 ms | 19 ms | 194 ms |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible: al tratarse de un modelo de clasificación de tokens, la evaluación se centra en métricas de detección de PII.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU ocupa aproximadamente 300 MB en float32 (pesos de ~281 MB más buffers de inferencia). En float16/bfloat16 la huella sería de unos 150 MB, aunque la model card no publica medidas de cuantización.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es ampliamente suficiente; también funciona en GPU de centros de datos (A100, H100) pero no es necesario.
- Cabe en cualquier consumer GPU y también en CPU sin acelerador; está pensado para correr en CPU.
- Opciones de despliegue: el paquete `tsuitate` sobre `transformers` (PyTorch) es la vía recomendada por el autor; también es compatible con endpoints de Hugging Face. La model card no menciona exportaciones a ONNX, GGUF ni soporte en llama.cpp/Ollama/TGI.
- Latencia y throughput estimados: ~13 ms por ejemplo en CPU Apple M6 con PyTorch (promedio sobre el conjunto de evaluación de 150 ejemplos). El throughput no se publica; a modo orientativo, 13 ms por ejemplo implica del orden de 70-80 ejemplos por segundo en un único hilo, pero el dato exacto no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Rendimiento comparado (tasa de fuga en `pasted`) |
|---|---|---|---|---|---|
| Tsuitate v0.1 | 70,2 M | 512 tokens (ventanas de 256) | Apache 2.0 | Clasificación de tokens | 1,3 % |
| NagaYu/sumi-ja-pii (Sumi) | no disponible | no disponible | no disponible | Detección de PII japonés (ONNX INT8 + reglas) | 22,6 % |
| ssl-jp/pii-ja-ner-onnx | no disponible | no disponible | no disponible | NER de PII (ONNX fp32) | 10,4 % |
| openai/privacy-filter | no disponible | no disponible | no disponible | Detección de PII (decodificación Viterbi) | 38,8 % |

Nota: los parámetros, contexto y licencias de los tres modelos comparados no se detallan en la información proporcionada y se marcan como «no disponible» para no inferirlos.

## Limitaciones y advertencias

- Solo cubre japonés (etiqueta `ja`). No hay soporte declarado de otros idiomas.
- La evaluación se hizo sobre conjuntos sintéticos generados con plantillas; no hay datos publicados sobre rendimiento en texto real de producción ni sobre PII real de personas.
- La model card reconoce que el modelo aún tiene fugas en algunas categorías (menciona `MEMBER_ID` entre ellas); el fragmento disponible de la model card se corta en la lista concreta de categorías con fuga.
- La tasa de falsos positivos en negativos `confusable` es del 10 % (2/20): puede sobre-enmascarar texto que parece PII sin serlo (números de pedido, nombres de personajes públicos, etc.).
- Los resultados de la tabla de evaluación incluyen el postprocesado del paquete `tsuitate`. Usar directamente la `pipeline` de Transformers no reproduce los números: hay que instalar y usar `si el modelo usa el paquete`... el paquete `tsuitate` para obtener la evaluación publicada.
- No sustituye por completo una revisión humana en escenarios de alto riesgo regulatorio: la métrica de fuga del 1,3 % implica que una pequeña parte del PII puede circular sin enmascarar.
- Riesgo de alucinación no aplica como tal al ser un modelo discriminativo; el error correspondiente es falsos negativos (PII no detectado) y falsos positivos (sobrenmascarado).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (`nvidia/Nemotron-PII-Japan` y `globis-university/aozorabunko-clean`) si se reutilizan datos derivados.
- El repositorio tiene un historial muy reciente (creado en diciembre de 2026, actualizado en diciembre de 2026) y pocas descargas (65); no hay comunidad que haya validado los resultados de forma independiente.

## Enlaces

- [Hugging Face: i2bskn/tsuitate-v0.1](https://huggingface.co/i2bskn/tsuitate-v0.1)
- [Modelo base: sbintuitions/modernbert-ja-70m](https://huggingface.co/sbintuitions/modernbert-ja-70m)
- [Repositorio del paquete tsuitate](https://github.com/i2bskn/tsuitate)
- [Web del autor: i2bskn.com](https://i2bskn.com)
- [Dataset: nvidia/Nemotron-PII-Japan](https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan)
- [Dataset: globis-university/aozorabunko-clean](https://huggingface.co/datasets/globis-university/aozorabunko-clean)
- [Modelo comparado: NagaYu/sumi-ja-pii](https://huggingface.co/NagaYu/sumi-ja-pii)
- [Modelo comparado: ssl-jp/pii-ja-ner-onnx](https://huggingface.co/ssl-jp/pii-ja-ner-onnx)
- [Modelo comparado: openai/privacy-filter](https://huggingface.co/openai/privacy-filter)
