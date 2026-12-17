# AgnostAI/agnost-pii

## Resumen

Agnost PII es un modelo de clasificación de tokens (token classification) de 32 millones de parámetros desarrollado por AgnostAI, especializado en la detección y redacción de información personal identificable (PII) en trazas de agentes de IA y trazas de OpenTelemetry. Fine-tunea el encoder `jhu-clsp/ettin-encoder-32m` con etiquetado BIOES sobre ocho categorías: nombres, correos electrónicos, teléfonos, direcciones, números de identificación, secretos, identificadores en línea y fechas de nacimiento.

El modelo está pensado para ejecutarse en CPU dentro del propio pipeline del usuario, lo que lo hace adecuado para sanitizar prompts, completions, argumentos de tool calls, resultados SQL, stack traces y volcados de `.env` antes de que lleguen a un backend de observabilidad o analítica. Su relevancia actual radica en que ofrece una alternativa ligera (32M parámetros) con un F2 de 0,89 en su benchmark propio, comparable a modelos de referencia mucho más grandes como Claude Haiku u Opus en la tarea de redacción de PII.

La distribución incluye pesos PyTorch en safetensors, modelos ONNX (fp32 e int8 mixto de 51 MB) y los paquetes `agnost-pii` para Python y JavaScript/TypeScript que añaden decodificación por ventana deslizante, umbrales por categoría, validadores deterministas (Luhn, IBAN, JWT, prefijos de API keys) y redacción consciente de JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base `jhu-clsp/ettin-encoder-32m`) con cabeza de token classification BIOES |
| Parametros totales | 32.043.681 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (PyTorch y ONNX), int8 mixto (ONNX, 51 MB), int8 naive (ONNX, no recomendado) |
| Idiomas soportados | Inglés (principal); multilingüe declarado: de, fr, es, it, pt, nl, pl, sv, tr, ru, ja, ko, zh, hi |
| Licencia | MIT (© Agnost Tech Inc.) |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-32m`, un encoder de la familia ModernBERT de 32 millones de parámetros, y se fine-tunea para clasificación de tokens con esquema BIOES sobre ocho categorías de PII. La inferencia se complementa con decodificación por ventana deslizante, umbrales de confianza por categoría (definidos en `thresholds.json`) y una capa de validadores deterministas (Luhn, IBAN, JWT, prefijos de API keys) que se distribuye en los paquetes `agnost-pii`.

El entrenamiento utilizó aproximadamente 117.000 documentos procedentes de trazas sintéticas de agentes, chat, logs y negativos difíciles generados internamente; trazas reales de benchmarks públicos de agentes y logs públicos del agente de GitHub Copilot (CC-BY-4.0), etiquetados internamente; y texto reetiquetado de Nemotron-PII (CC-BY-4.0) y dos datasets de Gretel (Apache-2.0). Los datos se deduplicaron contra el conjunto de evaluación y no se empleó ningún dato de `ai4privacy`. Se reservaron repositorios y familias de tareas no vistas para evaluación.

## Capacidades

- Detección y redacción de PII en ocho categorías: nombres, correos electrónicos, teléfonos, direcciones, números de identificación, secretos, identificadores en línea y fechas de nacimiento.
- Clasificación de tokens a nivel de carácter con etiquetado BIOES.
- Redacción consciente de JSON y pseudonimización reversible mediante los paquetes `agnost-pii`.
- Integración con OpenTelemetry como span processor para sanitizar trazas antes de enviarlas a backends de observabilidad.
- Procesamiento de argumentos de tool calls, resultados SQL, stack traces, volcados de `.env` y transcripciones.
- Ejecución en CPU (aproximadamente 20 ms por 1.000 caracteres en fp32 con PyTorch) y en GPU (aproximadamente 6 ms por 1.000 caracteres).
- Soporte multilingüe declarado para 15 idiomas, aunque el rendimiento validado es principalmente en inglés.
- Validadores deterministas complementarios (Luhn, IBAN, JWT, prefijos de API keys) que reducen falsos positivos y falsos negativos.

## Casos de uso

- **Sanitización de trazas de agentes antes de observabilidad**: el modelo detecta PII en argumentos de tool calls, resultados de herramientas y transcripciones, y el span processor de OpenTelemetry redacta esos campos antes de que las trazas lleguen a un backend de analítica o logging. Es adecuado porque está diseñado específicamente para trazas de agentes y se ejecuta en CPU dentro del propio pipeline.
- **Redacción de prompts y completions en LLM gateways**: integrado como paso previo o posterior en un gateway de LLM, permite enmascarar correos, teléfonos, nombres y secretos en las peticiones y respuestas. Los 20 ms por 1.000 caracteres en CPU permiten mantener latencias bajas sin depender de GPU.
- **Limpieza de logs de aplicaciones y stack traces**: antes de enviar logs a un sistema centralizado, el modelo identifica identificadores en línea, números de identificación y secretos en stack traces y volcados de `.env`, reduciendo el riesgo de fuga de credenciales.
- **Enmascaramiento de resultados SQL**: en pipelines de análisis o replicación de datos, el modelo puede redactar columnas con PII en resultados de consultas antes de que se almacenen en un data lake o se compartan con terceros.
- **Pseudonimización reversible para entornos de desarrollo y staging**: los paquetes `agnost-pii` permiten sustituir PII por tokens reversibles, de modo que los equipos puedan depurar con datos realistas sin exponer información personal.
- **Cumplimiento de privacidad en pipelines de CI/CD**: como paso de preprocesado en pipelines que generan artefactos de depuración o informes de fallos, el modelo redacta PII antes de publicar esos artefactos.
- **Filtrado de datos para entrenamiento o evaluación de modelos**: antes de construir datasets de fine-tuning o evaluación con trazas reales, el modelo permite eliminar PII de forma consistente y auditable.

## Benchmarks y rendimiento

Evaluación sobre 1.400 documentos de seis fuentes, con puntuación a nivel de carácter. F2 (clean) excluye datasets de la misma familia que los datos de entrenamiento del modelo.

| Redactor | Recall | Precision | F2 | F2 (clean) | F2 (agent traces) | Params |
|---|---|---|---|---|---|---|
| Claude Haiku 5.5 (referencia) | 96% | 75% | 0.88 | 0.88 | 1.00 | — |
| Claude Opus 5.5 (referencia) | 95% | 75% | 0.87 | 0.87 | 1.00 | — |
| **Agnost PII** | **96%** | **78%** | **0.89** | **0.86** | **0.99** | **32M** |
| OpenMed PII SuperClinical 434M | 91% | 62% | 0.80 | 0.80 | 0.77 | 434M |
| NVIDIA GLiNER-PII | 88% | 63% | 0.79 | 0.79 | 0.75 | ~460M |
| OpenAI Privacy Filter | 88% | 59% | 0.77 | 0.77 | 0.71 | — |
| GLiNER2-PII (Fastino) | 80% | 68% | 0.74 | 0.74 | 0.80 | — |
| Presidio (spaCy lg) | 69% | 50% | 0.61 | 0.61 | 0.54 | — |

En trazas reales de agentes no vistas (ejecuciones de benchmarks públicos de agentes y logs reales del agente de GitHub Copilot, etiquetados según la política del autor), el F2 es 0,96 con 97% de precisión. La tabla completa con 17 redactores y la metodología por dataset está en `docs/TECHNICAL.md#benchmark`.

Latencia: aproximadamente 20 ms por 1.000 caracteres en CPU de portátil (PyTorch fp32) y aproximadamente 6 ms en GPU de portátil.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo fp32 ocupa aproximadamente 128 MB de pesos (32M parámetros × 4 bytes); el ONNX int8 mixto ocupa 51 MB. La memoria total en inferencia es mínima y puede ejecutarse íntegramente en CPU.
- **GPU recomendadas**: no requiere GPU. Funciona en cualquier CPU moderna; en GPU, cualquier tarjeta con al menos 1 GB de VRAM es suficiente (RTX 4090, A100, H100 no son necesarias).
- **Cabe en consumer GPU**: sí, en cualquier GPU de consumo, e incluso en CPU sin GPU dedicada.
- **Opciones de despliegue**: paquetes `agnost-pii` (Python y JavaScript/TypeScript), `transformers` con `AutoModelForTokenClassification`, ONNX Runtime (fp32 o int8 mixto), integración como span processor de OpenTelemetry.
- **Latencia y throughput estimados**: aproximadamente 20 ms por 1.000 caracteres en CPU de portátil con PyTorch fp32 y aproximadamente 6 ms por 1.000 caracteres en GPU de portátil.

## Comparativa con modelos similares

| Modelo | Params | Enfoque | F2 (clean) | F2 (agent traces) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Agnost PII** | 32M | Encoder token classification + validadores | 0.86 | 0.99 | MIT | Hugging Face, PyPI, npm |
| NVIDIA GLiNER-PII | ~460M | GLiNER zero-shot NER | 0.79 | 0.75 | No disponible en la información | No disponible en la información |
| OpenMed PII SuperClinical 434M | 434M | Modelo clínico de PII | 0.80 | 0.77 | No disponible en la información | No disponible en la información |
| GLiNER2-PII (Fastino) | No disponible | GLiNER2 | 0.74 | 0.80 | No disponible en la información | No disponible en la información |
| Presidio (spaCy lg) | No disponible | Reglas + NER spaCy | 0.61 | 0.54 | No disponible en la información | No disponible en la información |

Agnost PII destaca por combinar un tamaño muy reducido (32M frente a 434M–460M de los alternativas GLiNER) con el mejor F2 en el benchmark del autor, además de una licencia MIT permisiva y distribución en múltiples formatos (PyTorch, ONNX, paquetes Python y JS).

## Limitaciones y advertencias

- **Sesgo hacia el inglés**: el modelo es English-first. En un pequeño conjunto de estrés multilingüe de trazas de agentes (alemán, francés, español, portugués, japonés, hindi), el F2 es 0,97 frente a 0,99 en trazas en inglés. No está validado para tráfico no inglés al mismo nivel de calidad.
- **Riesgo de alucinación y falsos positivos**: nombres de marcas y de asistentes al inicio de frase ("Claude is…") se marcan ocasionalmente como nombres. Las direcciones con marcadores de unidad inusuales se dividen a veces en dos spans.
- **Cobertura de fechas limitada**: solo se redactan fechas de nacimiento y fechas de eventos privados, no todas las fechas.
- **Cuantización**: los archivos ONNX cuantizados intercambian algo de recall por tamaño; el fp32 por defecto no lo hace. El int8 naive no se recomienda.
- **Uso en entornos regulados**: no está validado como único control en flujos de redacción clínica o legal regulados.
- **Licencia**: MIT para el modelo; los datos de terceros conservan sus propias licencias (ver `THIRD_PARTY_LICENSES.md`).
- **Dependencia de la capa de postprocesado**: el autor recomienda usar los paquetes `agnost-pii` en lugar de un pipeline `transformers` desnudo, ya que los umbrales, la decodificación y los validadores son una parte importante de la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/AgnostAI/agnost-pii
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Paquete Python: https://pypi.org/project/agnost-pii/
- Paquete JavaScript/TypeScript: https://www.npmjs.com/package/agnost-pii
- Documentación técnica y benchmark: `docs/TECHNICAL.md#benchmark` (en el repositorio del modelo)
- Licencias de terceros: `THIRD_PARTY_LICENSES.md` (en el repositorio del modelo)
