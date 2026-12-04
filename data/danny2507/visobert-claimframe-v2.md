# danny2507/visobert-claimframe-v2

## Resumen

ViSoBERT Claim Frame V2 (también conocido como FraudWeave Guardian) es un modelo de clasificación de tokens y texto en vietnamita desarrollado por el usuario danny2507 para la detección de mensajes fraudulentos y suplantación de identidad en chats. Se construye sobre el encoder `uitnlp/visobert` y añade cinco cabeceras de predicción que analizan una única mensaje de chat y devuelven información estructurada sobre entidades, rol del emisor, acciones solicitadas, tácticas de presión y tipo de señuelo.

El modelo no decide por sí mismo si un mensaje es fraudulento: extrae una representación estructurada del mensaje (el "claim frame") y la decisión final de advertir al usuario recae en reglas implementadas en el proyecto FraudWeave Guardian, presentado al MoMo Tech Contest 2026. Esta separación entre extracción de información y decisión es relevante porque permite auditar y actualizar la lógica de negocio sin reentrenar el modelo.

Con 0,4 GB de pesos y un contexto máximo de 192 tokens, es un modelo compacto orientado a inferencia de baja latencia en un dominio muy específico: mensajes SMS y de chat en vietnamita con posibles intentos de estafa. Su licencia es de competición e investigación, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: uitnlp/visobert) con 5 cabeceras de clasificación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens (max_length según labels.json) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | research-competition (other) |
| Formato de pesos | safetensors (claim-frame.safetensors) + config.json + tokenizer |

## Arquitectura y entrenamiento

El modelo parte del encoder `uitnlp/visobert` y añade cinco cabeceras sobre la representación del token de clasificación o sobre la secuencia completa, según la tarea: `ner` (etiquetado BIO con ORG, ROLE, PERSON, PROGRAM), `voice` (etiqueta única entre speaks_as, mentions, forwards_or_asks_verify, none), `action` (multietiqueta con 8 acciones posibles), `pressure` (multietiqueta con 5 tácticas) y `lure` (etiqueta única entre none y 12 tipos de señuelo). Los pesos se guardan en `claim-frame.safetensors` y corresponden al módulo `ClaimFrame` del repositorio `fraudweave_guardian`.

El entrenamiento se realizó sobre 79.316 mensajes sintéticos generados con Qwen 180B FP8 a partir de patrones reales de SMS, más 3.633 mensajes del conjunto de desarrollo V2. Los nombres de organizaciones en los conjuntos de test son inventados y no se incluyen datos personales reales. No se especifica en la información disponible si hubo RLHF, DPO ni el número exacto de tokens de entrenamiento. Los ficheros del encoder y tokenizer se guardaron con transformers 4.57 y deben cargarse con versiones inferiores a la 5.

## Capacidades

- Etiquetado de entidades nombradas (NER) en formato BIO para organizaciones, roles, personas y programas.
- Clasificación del rol del emisor: habla como una organización, la menciona, reenvía o pide verificación, o ninguno.
- Detección multietiqueta de acciones solicitadas: hacer clic en enlace, llamar a un número, añadir contacto, transferir dinero, dar OTP o credenciales, instalar app, enviar documentos personales, responder o confirmar.
- Detección multietiqueta de tácticas de presión: urgencia, amenaza, secreto, autoridad, recompensa.
- Clasificación del tipo de señuelo entre 12 categorías de estafa más la clase `none`.
- Procesamiento de mensajes individuales de chat o SMS en vietnamita.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo de extracción, no un generador.
- Capacidad multilingüe limitada al vietnamita.

## Casos de uso

- Filtrado de SMS entrantes en una app de mensajería: el modelo procesa cada mensaje y devuelve las cinco cabeceras para que una capa de reglas decida si mostrar una advertencia al usuario.
- Moderación de chats en plataformas de pago: detección de mensajes que piden transferencias, OTP o instalación de apps, combinando las cabeceras `action` y `pressure`.
- Enriquecimiento de colas de revisión humana: los mensajes con lure distinto de `none` y pressure alta se enrutan a un analista, reduciendo el volumen manual.
- Generación de alertas explicables: las entidades extraídas (ORG, ROLE, PERSON, PROGRAM) permiten construir un resumen del mensaje sospechoso para el usuario final.
- Investigación académica sobre fraude en vietnamita: el modelo y su taxonomía sirven como línea base para comparar detectores de suplantación.
- Integración en un pipeline de reglas tipo FraudWeave Guardian: el modelo actúa como extractor y las reglas del repositorio aplican umbrales y políticas de advertencia.
- Análisis retrospectivo de conversaciones: procesar lotes de mensajes históricos para identificar patrones de estafa y alimentar sistemas de reputación.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas por etiqueta sobre el conjunto de desarrollo V2 y sobre un conjunto V1 reducido:

| Cabecera | Métrica | Valor |
|---|---|---|
| lure | F1 por etiqueta (5 tipos presentes en V2 dev) | 0,91–0,97 |
| voice | F1 por etiqueta | 0,90–0,96 |
| lure | Cobertura de 7 tipos adicionales | solo evaluados en 84 mensajes V1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB en FP32 para un encoder base de este tamaño (0,4 GB de pesos); en FP16 o int8 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, T4, A10 o superiores son suficientes.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (versión inferior a 5), con posibilidad de exportar a ONNX o usar en pipelines de Hugging Face; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por mensaje en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa con otros detectores de fraude en vietnamita o con el propio `uitnlp/visobert` sin fine-tuning no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| visobert-claimframe-v2 | no disponible | 192 | research-competition | Hugging Face |
| uitnlp/visobert (base) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado mayoritariamente con texto sintético generado por Qwen 180B FP8, lo que puede introducir un sesgo hacia estilos de escritura artificiales y reducir el rendimiento en mensajes reales.
- La cabecera `lure` falla en algunos mensajes de estilo real; el propio autor advierte que no debe usarse sola para tomar decisiones públicas.
- Siete tipos de señuelo (cambio de fondo o beneficiario, familiar, depósito comercial, empleo falso, inversión, préstamo y otros) solo se han evaluado en 84 mensajes del conjunto V1, por lo que su F1 es poco fiable.
- El contexto máximo de 192 tokens limita el análisis a mensajes cortos; conversaciones multi-turno o mensajes largos requieren truncado o segmentación.
- Solo soporta vietnamita; no hay capacidades multilingües.
- Licencia `research-competition`: no está permitido el uso comercial sin autorización expresa del autor.
- La licencia del modelo base `uitnlp/visobert` no está declarada en su model card, lo que añade incertidumbre legal sobre la redistribución.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en las etiquetas; el modelo no genera texto, pero sus predicciones pueden ser incorrectas y deben validarse con reglas y revisión humana.
- No se han publicado evaluaciones de sesgo demográfico ni de robustez frente a adversarial examples.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danny2507/visobert-claimframe-v2
- Modelo base: https://huggingface.co/uitnlp/visobert
- Repositorio FraudWeave Guardian: https://github.com/danny2507/fraudweave-guardian
- Concurso MoMo Tech Contest 2026: no disponible enlace directo en la información proporcionada.
