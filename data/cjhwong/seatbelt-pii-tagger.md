# cjhwong/seatbelt-pii-tagger

## Resumen

seatbelt-pii-tagger 2026.12.1 es un etiquetador de tokens (token classification) de 35 millones de parámetros desarrollado por el usuario CJHwong, pensado para detectar datos personales (PII) y secretos en texto. Está afinado a partir del modelo base microsoft/Multilingual-MiniLM-L12-H384 y soporta inglés, chino simplificado (zh-Hans) y chino tradicional (zh-Hant).

El modelo se orienta específicamente a texto de desarrolladores: prompts, respuestas de agentes, llamadas a herramientas y salidas de herramientas de agentes de programación. Se distribuye en dos formatos de despliegue principales: un grafo ONNX int8 de 35,6 MB para CPU y un paquete Core ML fp16 de 69 MB para la Apple Neural Engine. Además, incluye un segundo modelo pequeño ("judge", `judge.int8.onnx`) que revisa los secretos que ninguna regla ha detectado.

Su relevancia práctica radica en su uso como hook por prompt que marca datos personales y secretos antes de que el texto salga de la máquina. Con 35 millones de parámetros y latencias de milisegundos en CPU, es una alternativa ligera frente a modelos de PII de mayor tamaño, con una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: microsoft/Multilingual-MiniLM-L12-H384) con cabeza de clasificación de tokens BIOES de 73 clases |
| Parametros totales | 35.449.033 (35M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de hasta 400 caracteres; el paquete Core ML rellena (pad) a 64, 128, 256 o 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp16 (Core ML), fp32 (ONNX y safetensors) |
| Idiomas soportados | Inglés (en), chino simplificado (zh-Hans), chino tradicional (zh-Hant) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.int8.onnx, model.onnx), Core ML (model.mlpackage), judge.int8.onnx |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en un transformer tipo BERT, construido sobre microsoft/Multilingual-MiniLM-L12-H384. La cabeza de clasificación usa el esquema BIOES (Begin, Inside, End, Single, Outside) sobre 18 tipos de entidad, lo que da 73 clases en total (18 tipos × 4 etiquetas BIOES + Outside). Los 18 tipos cubren: `person`, `email`, `phone`, `address`, `date` (solo fecha de nacimiento), `url`, `account_number`, `secret`, `national_id`, `passport`, `license_plate`, `username`, `nhi_card`, `company_id`, `driver_license`, `medical_license`, `military_id` y `household_no`.

Los datos de entrenamiento provienen de varios conjuntos publicados: nvidia/Nemotron-PII, ai4privacy/pii-masking-openpii-1.5m, Wismut/nym-pii-multilingual-data, gretelai/synthetic_pii_finance_multilingual, gretelai/gretel-pii-masking-en-v1 y un conjunto propio del autor (CJHwong/seatbelt-pii-tagger-data). No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. El autor indica que el código permite reconstruir el modelo mediante `reproduce.sh`.

Como innovación destacable, el pipeline de inferencia no usa solo la red: divide el texto en ventanas de hasta 400 caracteres, decodifica las puntuaciones de tokens en spans de caracteres, aplica una cadena de reglas que descarta figuras públicas, lugares, URLs de documentación, buzones compartidos e identificadores de código, y finalmente un modelo "judge" independiente (ONNX int8, ~3 ms por valor) revisa los secretos que ninguna regla detectó.

## Capacidades

- Detección de PII en texto con 18 tipos de entidad mediante etiquetado BIOES.
- Detección de secretos en prosa: contraseñas, PIN, códigos de un solo uso, claves de API, tokens de acceso y códigos de seguridad de tarjeta.
- Detección de identificadores regionales de Taiwán: número de tarjeta del seguro nacional de salud (健保卡號), número de negocio (統一編號), número de hogar (戶號) y número de identidad nacional (身分證字號).
- Soporte multilingüe limitado a inglés, chino simplificado y chino tradicional.
- Procesamiento por ventanas de hasta 400 caracteres, con inferencia independiente por ventana.
- Ejecución en CPU (ONNX int8) y en Apple Neural Engine (Core ML fp16).
- Integración como hook por prompt en el proyecto agent-seatbelt.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso

- Hook de privacidad en agentes de programación: el modelo se ejecuta como paso previo al envío de prompts, respuestas de agente, llamadas a herramientas y salidas de herramientas, marcando PII y secretos antes de que el texto abandone la máquina. Es adecuado por su baja latencia (0,4 ms por ventana en Neural Engine, 1,4 ms en CPU) y su tamaño reducido.
- Protección de secretos en texto libre: detecta contraseñas, claves de API y tokens de acceso escritos en frases naturales (por ejemplo, "pegué X en el chat"), un caso que la versión 2026.12 no cubría bien y que la 2026.12.1 recupera hasta un 94 % de detección en prueba ciega.
- Filtrado de datos personales en documentación técnica y registros: al procesar ventanas de hasta 400 caracteres y aplicar una cadena de reglas que descarta figuras públicas y URLs de documentación, reduce falsos positivos en textos con identificadores de código.
- Cumplimiento en flujos de desarrollo con datos de usuarios: puede integrarse en pipelines internos para marcar correos, teléfonos, direcciones y números de cuenta antes de almacenar o compartir registros.
- Despliegue en portátiles Apple: el paquete Core ML fp16 se ejecuta en la Neural Engine con 0,4 ms por ventana, lo que permite usarlo en local sin GPU dedicada.
- Despliegue en servidores sin GPU: el grafo ONNX int8 de 35,6 MB funciona en CPU, lo que facilita su inclusión en contenedores ligeros o entornos con recursos limitados.
- Detección de identificadores taiwaneses en aplicaciones localizadas: cubre tarjeta NHI, número de negocio, número de hogar y número de identidad nacional, útil para flujos de atención al cliente en Taiwán.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con OpenAI Privacy Filter, Redact model, Redact hook y NVIDIA GLiNER-PII. "Ours" indica un conjunto construido para este modelo; "Public" indica un conjunto publicado.

| Conjunto | Origen | Métrica | Raw | + chain y judge | OpenAI Privacy Filter | Redact model | Redact hook | NVIDIA GLiNER-PII |
|---|---|---|---|---|---|---|---|---|
| tw_bench | público | typed F1 (mayor es mejor) | **0.845** | 0.844 | 0.684 | 0.336 | 0.376 | 0.593 |
| zh_bench | público | any overlap F1 (mayor es mejor) | **0.999** | **0.999** | 0.937 | 0.717 | no disponible | no disponible |

Además, la model card reporta métricas de la prueba ciega de detección de secretos en prosa entre versiones:

| Versión | Secretos detectados en prueba ciega (mayor es mejor) | IDs inocuos marcados (menor es mejor) |
|---|---|---|
| 2026.10 | 93 % | 75 % |
| 2026.12 | 82 % | 32 % |
| 2026.12.1 | 94 % | 11 % |

La model card también indica que los spans del paquete Core ML coinciden con los de la red PyTorch fp32 en todas las filas menos 93 de 33.479 comparadas (medido sobre 2026.10, con la misma forma de red).

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el grafo ONNX int8 ocupa 35,6 MB y el paquete Core ML fp16 ocupa 69 MB. El modelo completo en fp32 (safetensors) ronda los 142 MB de pesos (35,4M parámetros).
- GPU recomendadas: no requiere GPU. En Apple Silicon usa la Neural Engine; en el resto de entornos se ejecuta en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU sin aceleración, dado su tamaño.
- Opciones de despliegue: ONNX Runtime (model.int8.onnx o model.onnx con `PII_TAGGER_FP32=1`), Core ML en Apple Silicon, y PyTorch/transformers con `BertForTokenClassification.from_pretrained` usando `model.safetensors` y `config.json`. El servidor del hook se arranca con `bash hooks-pii/hook/run-server.sh tagger --port 9123`.
- Latencia: 0,4 ms por ventana en Neural Engine (mediana) y 1,4 ms por ventana en CPU con el grafo int8 (Apple M5 Pro, 400 ventanas de benchmark). El modelo judge tarda aproximadamente 3 ms por valor en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | tw_bench typed F1 | zh_bench any overlap F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| seatbelt-pii-tagger 2026.12.1 | 35M | Ventanas de 400 caracteres | 0.845 (raw) / 0.844 (+ chain y judge) | 0.999 | Apache 2.0 | Hugging Face y GitHub |
| OpenAI Privacy Filter | no disponible | no disponible | 0.684 | 0.937 | no disponible | no disponible |
| Redact model | no disponible | no disponible | 0.336 | 0.717 | no disponible | no disponible |
| Redact hook | no disponible | no disponible | 0.376 | no disponible | no disponible | no disponible |
| NVIDIA GLiNER-PII | no disponible | no disponible | 0.593 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo inglés, chino simplificado y chino tradicional. Cualquier otro idioma queda fuera de alcance.
- Tipos de entidad: solo cubre los 18 tipos listados. No detecta identificadores de empleado, direcciones IP, números de historia clínica, nombres de empresa, ocupaciones, edades ni otros cuasi-identificadores.
- No apto para usos que requieran recall completo, como anonimización legal. El propio autor lo declara fuera de alcance.
- Es un proyecto personal de aprendizaje, no un producto; no hay garantías de soporte ni de mantenimiento.
- Riesgo de falsos positivos y falsos negativos: en la prueba ciega de secretos en prosa, la versión 2026.12.1 marca un 11 % de IDs inocuos y detecta un 94 % de secretos; en código detecta algo menos de secretos que la versión 2026.12 y menos nombres que la 2026.10.
- La cadena de reglas descarta figuras públicas, lugares, URLs de documentación, buzones compartidos e identificadores de código, lo que puede eliminar entidades legítimas en algunos contextos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad.
- El modelo no es generativo: no soporta razonamiento, tool calling ni conversación multi-turno.
- El pipeline depende de ventanas de 400 caracteres; entidades que crucen el límite de una ventana podrían no detectarse correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/cjhwong/seatbelt-pii-tagger
- Repositorio GitHub: https://github.com/CJHwong/seatbelt-pii-tagger
- Notas de versión 2026.12.1: https://github.com/CJHwong/seatbelt-pii-tagger/blob/main/docs/release_2026.12.1.md
- Informe técnico: https://github.com/CJHwong/seatbelt-pii-tagger/blob/main/docs/technical_report.md
- Tablas de resultados: https://github.com/CJHwong/seatbelt-pii-tagger/experiments/compare/runs/tables.md
- Proyecto agent-seatbelt: https://github.com/CJHwong/agent-seatbelt
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Conjunto de datos propio: https://huggingface.co/datasets/CJHwong/seatbelt-pii-tagger-data
