# neigezhu/llm-redact-detector-base

## Resumen

llm-redact-detector-base es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) y datos sensibles en texto multilingüe, con el objetivo de redactarlos antes de enviar peticiones a modelos de lenguaje externos. Lo desarrolla el autor independiente neigezhu y se construye mediante fine-tuning sobre FacebookAI/xlm-roberta-base, un transformer encoder multilingüe. La versión documentada es la v0.2, publicada en diciembre de 2026.

El modelo resuelve un problema concreto de seguridad y cumplimiento: evitar la fuga de datos sensibles (nombres, identificadores, números de teléfono, direcciones y otras categorías) cuando una aplicación envía texto a una API de LLM de terceros. Detecta 25 tipos de fragmentos sensibles mapeados a 51 etiquetas en formato BIO, y está pensado para combinarse con reglas deterministas dentro del gateway llm-redact, que fusiona las predicciones del modelo con reglas para producir la redacción final.

Con 277 millones de parámetros, siete idiomas declarados (chino, inglés, alemán, español, francés, japonés y coreano) y licencia Apache 2.0, es un componente ligero y desplegable en CPU mediante ONNX. Su relevancia actual radica en que aborda la prevención de pérdida de datos (DLP) en pipelines de LLM con un enfoque híbrido modelo más reglas, y publica métricas de evaluación detalladas en varios conjuntos de datos, incluyendo resultados de cobertura de redacción sobre peticiones reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), clasificación de tokens |
| Parámetros totales | 277.492.275 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de inferencia con solapamiento de 64 tokens) |
| Tipos de cuantización | INT8 (ONNX publicado); pesos safetensors en precisión original |
| Idiomas soportados | zh, en, de, es, fr, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un encoder transformer multilingüe, y se ajusta para la tarea de token classification con 51 etiquetas en esquema BIO que cubren 25 tipos de fragmentos sensibles. La inferencia se realiza sobre ventanas de 512 tokens con un solapamiento de 64 tokens, lo que permite procesar documentos más largos por segmentos. El gateway de referencia decodifica las etiquetas BIO originales, usa la puntuación mínima de token dentro del span y aplica umbrales por clase congelados, además de trabajar con desplazamientos en bytes UTF-8.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables habitualmente a un encoder de clasificación). Sí indica que la versión v0.2 sustituye al profesor r2 respecto a base v0.1 y que los pesos de la variante mini no cambian. La evaluación se realizó con el modelo INT8 ONNX sobre ONNX Runtime 1.31.1 en CPU con 4 hilos, y el motor de reglas empleado fue llm-redact v0.1.0 en un commit concreto. La innovación principal no está en la arquitectura, sino en el enfoque híbrido de fusión de reglas y modelo con umbrales por clase y en la publicación de métricas de cobertura de redacción (completa, parcial y sin cambios) además del F1 estricto.

## Capacidades

- Detección de PII y datos sensibles: identifica 25 tipos de fragmentos sensibles mediante 51 etiquetas BIO, incluyendo identificadores de empleado y cliente, números de teléfono, direcciones y otras categorías.
- Clasificación de tokens multilingüe: cubre chino, inglés, alemán, español, francés, japonés y coreano.
- Integración con reglas deterministas: pensado para combinarse con el motor llm-redact, que fusiona predicciones del modelo con reglas para la redacción final.
- Umbrales por clase: incluye un archivo thresholds.json con umbrales congelados por tipo de entidad para filtrar predicciones.
- Procesamiento de documentos largos: ventana de 512 tokens con solapamiento de 64 para cubrir textos extensos.
- Despliegue en CPU: pesos ONNX INT8 para inferencia sin GPU.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente; es exclusivamente un detector de spans.

## Casos de uso

- Pasarela de redacción previa a APIs de LLM: interceptar peticiones salientes y sustituir PII antes de enviarlas a un proveedor externo, usando el modelo junto con reglas para maximizar la cobertura. Es adecuado por su enfoque híbrido y sus métricas de cobertura publicadas.
- Cumplimiento de protección de datos en atención al cliente: detectar identificadores de cliente y empleado en transcripciones o tickets antes de procesarlos con un LLM, reduciendo el riesgo de fuga de datos personales.
- DLP en pipelines de datos multilingües: procesar lotes JSONL de documentos en varios idiomas y marcar o redactar spans sensibles antes de su almacenamiento o envío.
- Anonimización de datasets para investigación: limpiar corpus con datos personales antes de compartirlos o usarlos en entrenamiento, apoyándose en la detección por tipos de entidad.
- Auditoría de logs y prompts: revisar prompts y registros históricos para localizar datos sensibles que se hayan podido enviar a servicios externos.
- Filtrado en aplicaciones de chat con LLM: redactar en tiempo real los mensajes del usuario antes de reenviarlos al modelo, con despliegue en CPU que evita depender de GPU.
- Preprocesado para pipelines de evaluación de seguridad: generar versiones redactadas de conjuntos de prueba para medir fugas de PII en sistemas de IA.

## Benchmarks y rendimiento

Resultados publicados en la model card (INT8 ONNX, ventana de 512 tokens con solapamiento de 64, F1 estricto por clase y frontera, evaluados a través del gateway llm-redact real):

| Conjunto de datos | Peticiones | Solo reglas | Solo modelo | Híbrido | Completa / parcial / sin cambios |
|---|---:|---:|---:|---:|---|
| v1 test | 5.640 | 12,63% | 91,85% | 89,52% | 12.953 / 265 / 2.292 |
| Gretel validation (IDs de empleado/cliente) | 5.000 | 0,00% | 51,33% | 51,58% | 1.725 / 12 / 276 |
| pii-bench-zh | 8.000 | 66,01% | 58,47% | 83,15% | 18.224 / 1.304 / 3.678 |
| Luna/Qwen (desarrollo) | 192 | 32,33% | 81,11% | 76,18% | 5.595 / 215 / 706 |
| WildChat (peticiones reales) | 2.000 | 3,14% | 0,86% | 1,07% | 78 / 25 / 128 |
| Gemini (conjunto sellado) | 894 | 31,80% | 73,76% | 65,79% | 5.243 / 239 / 692 |

Comparativa v0.1 a v0.2:

| Métrica | base v0.1 (cribado restringido) | base v0.2 | mini v0.1 (referencia) |
|---|---:|---:|---:|
| IDs sin cambios en Gretel (2.013 total, menor es mejor) | 1.885 | 276 | 884 |
| F1 estricto híbrido en v1 test | no medido | 89,52% | 27,65% |
| F1 estricto híbrido en pii-bench-zh | no medido | 83,15% | 63,57% |
| Peticiones limpias con sobremarcado (2.064, menor es mejor) | 15 / 2.064 (0,73%) | 44 / 2.064 (2,13%) | 250 / 2.064 (12,11%) |

En el conjunto limpio independiente, las reglas afectaron a 0 de 2.064 peticiones, mientras que el modelo y el híbrido afectaron a 44 de 2.064 (2,13%). Las 44 peticiones afectadas eran documentos, principalmente lecturas de instrumentos de medida clasificadas como teléfonos fijos.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU en la configuración publicada; el modelo ONNX INT8 se ejecuta en CPU. En precisión completa, los 277 millones de parámetros ocupan aproximadamente 1,1 GB en fp32 o unos 550 MB en fp16.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede alojar el modelo en fp16 o fp32 sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM en fp16.
- Opciones de despliegue: ONNX Runtime (configuración evaluada, con CPUExecutionProvider y 4 hilos), transformers pipeline, y descarga vía Hugging Face Hub o ModelScope. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de clasificación.
- Latencia y throughput: no disponibles de forma explícita; la evaluación usó ONNX Runtime en CPU con 4 hilos sobre ventanas de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| llm-redact-detector-base | 277 M | 512 tokens | Detección de PII (25 tipos) | Apache 2.0 | Hugging Face, ModelScope |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Encoder multilingüe general | MIT | Hugging Face |
| llm-redact-detector-mini | no disponible | no disponible | Detección de PII | Apache 2.0 | Hugging Face (referenciado) |

La model card no ofrece comparaciones directas con otros detectores de PII de terceros; los datos de mini v0.1 aparecen solo como referencia interna de versiones anteriores.

## Limitaciones y advertencias

- Sobremarcado en peticiones limpias: el modelo y el híbrido afectaron a un 2,13% de peticiones limpias, frente al 0,73% de la versión anterior con política de cribado restringido. El principal error son lecturas de instrumentos de medida clasificadas como teléfonos fijos.
- Rendimiento bajo en peticiones reales de WildChat: el F1 estricto híbrido fue del 1,07%, muy inferior al de los conjuntos sintéticos. Las etiquetas de referencia de WildChat provienen de acuerdo entre dos modelos y validación por reglas, no de anotación humana.
- Riesgo de alucinación de entidades: al ser un clasificador, puede marcar spans que no son PII (falsos positivos) o dejar pasar valores sensibles (falsos negativos), especialmente en dominios no representados en el entrenamiento.
- Dependencia de umbrales por clase: los resultados dependen de los umbrales congelados de thresholds.json; el pipeline de ejemplo con agregación simple no reproduce las puntuaciones del gateway formal.
- Limitación de contexto: ventana de 512 tokens con solapamiento de 64; los documentos muy largos requieren segmentación y pueden sufrir errores en las fronteras.
- Cobertura lingüística declarada de siete idiomas, pero la evaluación publicada se concentra en chino e inglés; el rendimiento en español, alemán, francés, japonés y coreano no está cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo; la redacción debe validarse en el contexto de cada despliegue.
- El repositorio tiene un uso muy bajo (20 descargas, 0 likes) y fue creado recientemente, por lo que la madurez y el mantenimiento a largo plazo no están contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neigezhu/llm-redact-detector-base
- Repositorio del gateway llm-redact: https://github.com/guangxiangdebizi/llm-redact
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset pii-bench-zh: https://huggingface.co/datasets/wan9yu/pii-bench-zh
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
