# AgnostAI/agnost-pii

## Resumen

Agnost PII es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) dentro de trazas de agentes de IA y pipelines de observabilidad OpenTelemetry. Lo desarrolla AgnostAI y se publica bajo licencia MIT. Es un fine-tune de `jhu-clsp/ettin-encoder-32m`, un encoder de estilo ModernBERT de tan solo 32 millones de parámetros, lo que lo convierte en un modelo apto para ejecución en CPU y con un coste de inferencia muy bajo.

El problema que resuelve es concreto: los agentes de IA generan trazas que contienen argumentos de tool-calls, resultados de SQL, stack traces, volcados de `.env` y transcripciones de voz. Antes de enviar esos datos a un backend de trazabilidad (Braintrust, Langfuse, un colector OTLP), es necesario eliminar el PII que contienen. Agnost PII se coloca delante del exportador como un span processor y redacta esos datos de forma determinista, combinando el modelo neuronal con una capa de validadores (Luhn, mod-97 para IBAN, forma de SSN/JWT y familias de prefijos de claves secretas).

La relevancia actual del modelo radica en su relación calidad/tamaño: con 32M de parámetros reporta un F2 de 0,99 en el subconjunto `agent_traces` de su benchmark interno, frente al 0,80 del mejor competidor abierto (~460M de parámetros) y a 0,01 del valor de referencia de Claude. Se distribuye en formato safetensors y ONNX, con soporte declarado para 15 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder estilo ModernBERT (base `jhu-clsp/ettin-encoder-32m`) |
| Parametros totales | 32.043.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base es de contexto largo, sin cifra concreta en la informacion) |
| Tipos de cuantizacion | no disponible (se distribuye safetensors y ONNX; el autor no detalla cuantizaciones) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, sv, tr, ru, ja, ko, zh, hi |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Agnost PII es un fine-tune de un encoder de la familia ModernBERT (`jhu-clsp/ettin-encoder-32m`, MIT, inglés, contexto largo) para clasificación de tokens en esquema BIOES sobre 8 categorías de PII. El modelo se acompaña de una capa determinista de validadores que comprueba checksums y formas (Luhn, mod-97 para IBAN, forma de SSN/JWT) y reconoce alrededor de 20 familias de prefijos de claves secretas. Según la model card, el release se construye a partir del checkpoint interno `ettin32m_r17`.

El entrenamiento se realizó sobre un dataset construido desde cero por el autor, no sobre las etiquetas de un dataset público de PII reutilizado. Las fuentes declaradas son `nvidia/Nemotron-PII`, `gretelai/synthetic_pii_finance_multilingual` y `gretelai/gretel-pii-masking-en-v1`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (no disponible). Sí menciona que el benchmark interno completo, con las familias `openpii_en` y `openpii_multi` y 17 checkpoints de rondas anteriores, no se publica en el repositorio de Hugging Face.

## Capacidades

- Detección y redacción de PII mediante clasificación de tokens BIOES sobre 8 categorías.
- Redacción en modo máscara o pseudonimización reversible con preservación de formato.
- Validación determinista complementaria: Luhn, mod-97 (IBAN), forma de SSN/JWT y prefijos de claves secretas.
- Integración con OpenTelemetry mediante `otel.span_processor.PIIRedactingSpanProcessor`, colocado delante del exportador de spans.
- Procesamiento de argumentos de tool-calls, JSON anidado, logs, stack traces, volcados de `.env` y transcripciones de voz.
- Port a TypeScript/Node (`agnost-pii`) a través de la exportación ONNX incluida en el repositorio.
- Soporte multilingüe declarado para 15 idiomas (en, de, fr, es, it, pt, nl, pl, sv, tr, ru, ja, ko, zh, hi).
- No se menciona soporte de tool calling, agentes autónomos, visión, audio ni modo de razonamiento: es un modelo de clasificación, no generativo.

## Casos de uso

- Redacción de trazas de agentes antes de la observabilidad: el modelo se sitúa como span processor OTLP y elimina PII de los argumentos de tool-calls y payloads JSON antes de que lleguen a Braintrust, Langfuse o un colector, con un coste de 5,8 ms por 1k caracteres en GPU y 20,9 ms en CPU.
- Saneado de resultados de SQL en pipelines de datos: los resultados de consultas que contienen emails, teléfonos o identificadores se redactan antes de registrarse en logs o de enviarse a un backend de trazabilidad.
- Limpieza de stack traces y logs de aplicación: detección de rutas, tokens y credenciales embebidas en mensajes de error antes de su almacenamiento o compartición.
- Protección de volcados de `.env` y secretos: la capa de validadores reconoce familias de prefijos de claves secretas, lo que permite filtrar credenciales en herramientas de diagnóstico y soporte.
- Redacción de transcripciones de voz en asistentes: las transcripciones generadas por pipelines de voz pueden contener nombres, direcciones o teléfonos; el modelo los detecta y enmascara antes de persistirlos.
- Cumplimiento de privacidad en frameworks de agentes no Python: el port TypeScript/Node vía ONNX permite aplicar la misma redacción en frameworks de agentes basados en Node sin depender de Python.
- Enmascaramiento previo a evaluación o depuración: permite compartir trazas con terceros o con equipos internos sin exponer datos personales, manteniendo la estructura del JSON para conservar la utilidad de la traza.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un subconjunto público de 1.400 documentos y 6 datasets (`agent_traces`, `pii_trace`, `nemotron`, `gretel_finance`, `spy_legal`, `spy_medical`). La columna F2 (agent_traces) es la métrica del dominio objetivo del modelo.

| Redactor | Recall | Precision | F2 | F2 (agent_traces) | Parametros | ms/1k chars | Licencia |
|---|---|---|---|---|---|---|---|
| Claude Haiku 5.5 (referencia) | 96% | 75% | 0,88 | 1,00 | propietario | ~2.317 | API propietaria |
| Claude Opus 5.5 (referencia) | 95% | 75% | 0,87 | 1,00 | propietario | ~2.280 | API propietaria |
| Agnost PII (`ettin32m_r17` + validadores) | 96% | 77% | 0,90 | 0,99 | 32M | 5,8 (GPU) / 20,9 (CPU) | MIT |
| OpenMed PII SuperClinical 434M | 91% | 62% | 0,80 | 0,77 | 434M | 121 | Apache-2.0 |
| NVIDIA GLiNER-PII | 88% | 63% | 0,79 | 0,75 | ~460M | 228 | NVIDIA Open Model |
| OpenAI Privacy Filter | 88% | 59% | 0,77 | 0,71 | no disponible | 212 | Apache-2.0 |
| OpenMed privacy-filter-multilingual-v2 | 93% | 60% | 0,81 | 0,69 | no disponible | 121 | Apache-2.0 |
| OpenMed privacy-filter-nemotron-v2 | 91% | 61% | 0,80 | 0,69 | no disponible | 130 | Apache-2.0 |
| DeBERTa-v3 ai4privacy (Isotonic) | 93% | 49% | 0,75 | 0,72 | no disponible | 51 | CC-BY-NC-4.0 |
| GLiNER2-PII (Fastino) | 80% | 68% | 0,74 | 0,80 | no disponible | 99 | Apache-2.0 |
| Knowledgator GLiNER-PII large | 80% | 65% | 0,74 | 0,77 | no disponible | 199 | Apache-2.0 |
| Rampart (solo modelo) | 72% | 72% | 0,69 | 0,67 | no disponible | 13 | CC-BY-4.0 |
| urchade gliner_multi_pii-v1 | 78% | 54% | 0,68 | 0,71 | no disponible | 107 | Apache-2.0 |
| Piiranha v1 | 62% | 75% | 0,63 | 0,59 | no disponible | 53 | CC-BY-NC-ND-4.0 |
| Presidio (por defecto, spaCy lg) | 69% | 50% | 0,61 | 0,54 | no disponible | 13 | MIT |
| Rampart (reglas + modelo) | 70% | 37% | 0,58 | 0,62 | no disponible | 13 | CC-BY-4.0 |
| Regex baseline | 45% | 59% | 0,45 | 0,66 | no disponible | 0 | no disponible |

Notas de la model card: la columna "F2 (clean)" excluye del promedio los datasets de la propia familia de entrenamiento del modelo; los tiempos en ms/1k chars de las filas superiores se midieron en una máquina de referencia distinta y más rápida, mientras que los del modelo propio provienen de hardware de desarrollo (RTX 4060 laptop / Ryzen 9 8945HS). En F2 limpio global, Claude Haiku supera ligeramente al modelo (0,88 frente a 0,87).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 32M de parámetros en fp32 los pesos ocupan aproximadamente 128 MB, y en fp16 alrededor de 64 MB (estimación a partir del recuento de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; el autor reporta mediciones en una RTX 4060 laptop.
- Cabe en cualquier GPU de consumo, incluida la gama integrada, y funciona en CPU: el autor reporta 20,9 ms por 1k caracteres en CPU con torch fp32 (Ryzen 9 8945HS).
- Opciones de despliegue: `transformers` (librería declarada), ONNX Runtime (exportación incluida en el repositorio) y el port TypeScript/Node. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,8 ms por 1k caracteres en GPU y 20,9 ms por 1k caracteres en CPU según el hardware de desarrollo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F2 (agent_traces) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnost PII | 32M | no disponible | 0,99 | MIT | Hugging Face, ONNX, port Node |
| NVIDIA GLiNER-PII | ~460M | no disponible | 0,75 | NVIDIA Open Model | Hugging Face |
| OpenMed PII SuperClinical 434M | 434M | no disponible | 0,77 | Apache-2.0 | Hugging Face |
| GLiNER2-PII (Fastino) | no disponible | no disponible | 0,80 | Apache-2.0 | Hugging Face |
| Presidio (spaCy lg) | no disponible | no disponible | 0,54 | MIT | open source |

La comparación se limita a los datos publicados en la model card; no se dispone de cifras de contexto ni de parámetros para varios competidores. Frente a los modelos abiertos de mayor tamaño, Agnost PII reporta mejor F2 en el dominio de trazas de agentes con aproximadamente una catorceava parte de los parámetros del mejor competidor abierto.

## Limitaciones y advertencias

- La model card advierte de que el modelo no está pensado, sin validación adicional, para flujos regulados clínicos o legales en los que los desacuerdos de etiquetado de tipo SPY o las carencias arquitectónicas conocidas sean inaceptables.
- El rendimiento en tráfico de producción no inglés no está garantizado al mismo nivel que en inglés; el autor lo señala explícitamente como limitación, pese a declarar 15 idiomas.
- Existe al menos un validador que está implementado pero no activo por defecto; la model card remite a la sección de limitaciones conocidas para el detalle.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, con una precisión reportada del 77% y un recall del 96% en el benchmark publicado.
- El benchmark publicado excluye dos familias (`openpii_en`, `openpii_multi`) por una licencia de dataset no resuelta y condicionada por entidad; el benchmark interno completo no se publica.
- Los tiempos de latencia del modelo se midieron en hardware de desarrollo distinto al de la máquina de referencia usada para los competidores, por lo que las comparaciones de velocidad entre filas no son directamente equivalentes.
- Licencia MIT para el modelo, pero la model card no aclara las restricciones de uso comercial derivadas de los datasets de entrenamiento; conviene revisar las licencias de `nvidia/Nemotron-PII` y de los datasets de Gretel antes de un despliegue comercial.
- El modelo es un encoder de clasificación: no genera texto ni razona; cualquier expectativa de uso como modelo generativo o agente queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AgnostAI/agnost-pii
- Repositorio del proyecto: https://github.com/AgnostAI/agnost-pii
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
