# mokolabs/moko-japanese-pii-redactor

## Resumen

moko-japanese-pii-redactor es un modelo de clasificación de tokens especializado en la detección de información personal identificable (PII) en texto japonés. Lo desarrolla mokolabs y se construye sobre el encoder `tohoku-nlp/bert-base-japanese-v3`, afinado para etiquetar diez categorías de PII (nombre, dirección, código postal, teléfono, correo electrónico, cuenta bancaria, My Number, tarjeta de crédito, pasaporte y fecha de nacimiento) mediante un esquema BIO de 21 etiquetas.

El modelo se distribuye exclusivamente en formato ONNX (opset 14) dentro de un repositorio de 0,4 GB, lo que facilita su despliegue en entornos de inferencia ligeros sin dependencia de PyTorch. Su relevancia práctica radica en el contexto regulatorio japonés de protección de datos: permite anonimizar o enmascarar PII antes de almacenar o procesar texto, algo crítico en sectores como banca, sanidad o atención al cliente.

La característica más destacable de la model card es su honestidad metodológica: el autor publica dos evaluaciones, una sobre datos sintéticos (donde el modelo alcanza F1 estricto de 1,0000, un resultado engañoso por la facilidad del conjunto) y otra sobre 201 frases escritas a mano (F1 estricto de 0,7401), que refleja mejor el rendimiento real. El modelo se entrenó con 13.784 líneas de PII sintética, sin datos personales reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base japonés, `tohoku-nlp/bert-base-japanese-v3`) |
| Parámetros totales | no disponible (el modelo base BERT base ronda los 110 M, dato no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_len de entrenamiento) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 14) |

## Arquitectura y entrenamiento

El modelo parte del encoder `tohoku-nlp/bert-base-japanese-v3` y se afina como clasificador de tokens con 21 etiquetas BIO que cubren 10 tipos de PII. La entrada es `input_ids` / `attention_mask` / `token_type_ids`; la salida son logits por token que se decodifican a spans mediante una función `decode_bio_spans` incluida en el repositorio. El tokenizador es `BertJapaneseTokenizer`, que requiere las dependencias `fugashi` y `unidic-lite`.

El entrenamiento se realizó sobre 13.784 líneas de PII sintética (12.584 de entrenamiento, 600 de validación, 600 de test), con 3 épocas, learning rate 2e-5, batch de 16, semilla 42 y longitud máxima de 256, ejecutado en un MacBook Pro con backend Apple MPS. No se emplearon datos personales reales. La selección del modelo se hizo únicamente sobre validación y el test se reservó para la comprobación final. No se documenta RLHF ni DPO, al tratarse de una tarea de etiquetado supervisado.

## Capacidades

- Detección de PII en texto japonés en 10 categorías: PERSON, ADDRESS, POSTAL_CODE, PHONE, EMAIL, BANK_ACCOUNT, MY_NUMBER, CREDIT_CARD, PASSPORT y BIRTHDATE.
- Clasificación de tokens con esquema BIO de 21 etiquetas y decodificación a spans por posición de carácter.
- Inferencia en formato ONNX, compatible con runtimes ligeros sin PyTorch.
- Procesamiento de texto con tokenizador japonés (fugashi + unidic-lite).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado, no generativo.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Anonimización previa a almacenamiento: el modelo etiqueta nombres, direcciones y teléfonos en registros de clientes antes de persistirlos en bases de datos, reduciendo la exposición de PII en reposo. Conviene combinarlo con reglas para los tipos numéricos.
- Cumplimiento normativo en banca: detección de cuentas bancarias y My Number en comunicaciones internas para cumplir con las obligaciones japonesas de protección de datos financieros.
- Enmascarado de correos en atención al cliente: aunque el modelo es débil en EMAIL (F1 0,476), puede usarse como segunda capa tras una expresión regular para capturar correos embebidos en texto libre.
- Preprocesado de datasets para investigación: limpieza de corpus japoneses antes de publicarlos o de entrenar otros modelos, filtrando nombres y direcciones.
- Redacción de documentos sanitarios: detección de nombres de pacientes y fechas de nacimiento en notas de recepción médica antes de compartirlas con terceros.
- Filtrado en pipelines de logging: integración como paso de preprocesado que marca spans de PII en logs de aplicaciones antes de enviarlos a sistemas de observabilidad.
- Detección de pasaportes y tarjetas en formularios: identificación de números de documento en texto de solicitudes; para tarjetas de crédito debe complementarse con reglas, dado el F1 de 0,000 en la evaluación manual.

## Benchmarks y rendimiento

Evaluación sobre 201 frases escritas a mano (333 entidades, valores ficticios, sin solapamiento con el conjunto de entrenamiento):

| Evaluación | strict F1 | Precisión / Recall | partial F1 | Sobreenmascarado (frases sin PII) |
|---|---|---|---|---|
| Modelo (handwritten) | 0,7401 | 0,724 / 0,757 | 0,8741 | 1,51 por 1.000 caracteres |
| Baseline por reglas | 0,4933 | 0,974 / 0,330 | 0,4933 | 2,26 por 1.000 caracteres |

F1 estricto por tipo de entidad (modelo / baseline por reglas):

| Tipo | Modelo | Reglas |
|---|---|---|
| PERSON (133) | 0,829 | 0,000 |
| ADDRESS (39) | 0,819 | 0,000 |
| BANK_ACCOUNT (21) | 0,864 | 0,000 |
| PASSPORT (12) | 0,828 | 0,000 |
| PHONE (43) | 0,783 | 0,976 |
| BIRTHDATE (24) | 0,679 | 0,615 |
| MY_NUMBER (12) | 0,686 | 0,909 |
| EMAIL (26) | 0,476 | 1,000 |
| POSTAL_CODE (12) | 0,364 | 0,957 |
| CREDIT_CARD (11) | 0,000 | 0,952 |

Evaluación sobre datos sintéticos (misma distribución que el entrenamiento):

| Conjunto | strict F1 | Precisión / Recall | Baseline reglas | Sobreenmascarado |
|---|---|---|---|---|
| Validación (600 líneas, 1.096 entidades) | 1,0000 | 1,000 / 1,000 | 0,5329 | 0,00 |
| Test (600 líneas, 1.132 entidades) | 1,0000 | 1,000 / 1,000 | 0,5559 | 0,00 |

El F1 de 1,0000 en sintético no refleja el rendimiento real, según advierte el propio autor, porque las frases de evaluación siguen la misma plantilla que los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un BERT base en ONNX, la inferencia cabe holgadamente en GPUs de consumo (estimación orientativa por debajo de 1 GB en fp32 para el encoder base, dato no confirmado en la información).
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entrenó en Apple MPS, lo que indica que no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo), con tokenizador `BertJapaneseTokenizer` (fugashi + unidic-lite). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| moko-japanese-pii-redactor | BERT base japonés v3 | Detección de PII (10 tipos) | 256 | Apache-2.0 | ONNX |
| Baseline por reglas (incluido en el repo) | — | Detección de PII | no aplica | — | código Python |
| tohoku-nlp/bert-base-japanese-v3 | BERT base | Modelo base de propósito general | 512 (típico) | no disponible en la información | safetensors / PyTorch |

No se dispone de datos sobre otros modelos especializados en detección de PII en japonés en la información proporcionada. La comparación más relevante es contra el baseline por reglas incluido en el propio repositorio, que supera al modelo en los tipos numéricos (teléfono, correo, código postal, tarjeta, My Number) pero falla por completo en nombres, direcciones, cuentas y pasaportes.

## Limitaciones y advertencias

- El F1 de 1,0000 en validación y test sintéticos es engañoso: los datos de evaluación se generaron con las mismas plantillas que el entrenamiento.
- En la evaluación manual (más representativa) el F1 estricto baja a 0,7401; el rendimiento en texto real de producción no se ha medido.
- El modelo falla sistemáticamente en tarjetas de crédito (F1 0,000 en la evaluación manual): los 2.049 ejemplos de entrenamiento empezaban por «4000», lo que provoca que números que no empiezan así se confundan con My Number o teléfonos.
- El correo electrónico se detecta mal: se separan los primeros caracteres y el modelo puede confundir la parte romanizada con un nombre de persona.
- El código postal se confunde con frecuencia con el teléfono o se fragmenta.
- Para teléfono, correo, código postal, tarjeta y My Number, el baseline por reglas supera al modelo; se recomienda combinar ambos enfoques.
- El sobreenmascarado en frases sin PII es de 1,51 entidades por 1.000 caracteres, lo que puede degradar texto legítimo.
- No debe usarse de forma aislada para eliminar PII de forma garantizada; el propio autor lo desaconseja.
- Entrenado solo con datos sintéticos; puede presentar sesgos derivados de las plantillas de generación.
- Contexto limitado a 256 tokens, insuficiente para documentos largos sin fragmentación.
- Licencia Apache-2.0: permite uso comercial, pero no hay garantías ni cláusulas de responsabilidad sobre la exactitud de la redacción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mokolabs/moko-japanese-pii-redactor
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
