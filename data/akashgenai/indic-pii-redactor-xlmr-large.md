# akashgenai/indic-pii-redactor-xlmr-large

## Resumen

Indic PII Redactor (XLM-R large) es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales de origen indio en textos conversacionales. Lo desarrolla el usuario akashgenai y se construye mediante fine-tuning completo de FacebookAI/xlm-roberta-large (560M parámetros) con una nueva cabeza BIO de 19 etiquetas. Resuelve el problema de identificar información personal identificable (PII) en mensajes de estilo chat (WhatsApp, SMS, correo, formularios) antes de que esos documentos entren en logs, sistemas de analítica o índices de RAG.

Su rasgo diferencial es el enfoque híbrido: el modelo se combina con reglas regex y validaciones de checksum (Verhoeff para Aadhaar, formato para PAN, IFSC, UPI, etc.) para maximizar la precisión sobre identificadores estructurados. Está pensado para texto code-mixed, en particular Tanglish (tamil en alfabeto latino) e Hinglish (hindi en alfabeto latino), además de inglés y algo de tamil y devanagari.

La relevancia actual viene de sus resultados en un test ciego con 120 mensajes escritos a mano: el híbrido alcanza un F1 exacto de 0,96 (intervalo del 95 %: 0,92-0,99), frente a 0,70 del sistema basado solo en regex y 0,39 de Microsoft Presidio con reconocedores indios. Además, ofrece una versión int8 ONNX de 563 MB que corre en CPU con unos 46 ms de latencia mediana por mensaje, lo que facilita su despliegue en producción sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificación de tokens BIO de 19 etiquetas |
| Parametros totales | 558.860.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de XLM-R large, no declarada en la model card) |
| Tipos de cuantizacion | int8 ONNX (563 MB); fp32 (2,2 GB) |
| Idiomas soportados | en, ta, hi; con soporte específico para code-mixed Tanglish (tamil en latín) e Hinglish (hindi en latín) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_int8.onnx) |
| Etiquetas de entidad | PERSON, AADHAAR, PAN, IFSC, PHONE, BANK_ACCOUNT, UPI, EMAIL, ADDRESS |
| Pipeline | token-classification |
| Modelo base | FacebookAI/xlm-roberta-large |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa large, un encoder transformer multilingüe de 560M parámetros, y se afina de extremo a extremo con una nueva cabeza de clasificación de tokens que emite etiquetas en formato BIO sobre 19 clases (nueve entidades más la etiqueta exterior y las variantes B/I). El modelo se entrena para etiquetar palabras pre-segmentadas (separación por espacios, con puntuación de borde separada) y se asigna a cada palabra la etiqueta de su primer subword; esta decisión de segmentación es importante porque el pipeline estándar de transformers tokeniza texto crudo y puede producir spans ligeramente distintos a los reportados.

Los datos de entrenamiento son 20.000 mensajes sintéticos, más 2.000 de validación y 2.000 de test sintético, con aproximadamente un 22 % de mensajes code-mixed (el dato queda truncado en la model card). No se documenta en la información disponible el uso de RLHF, DPO ni un número de tokens de entrenamiento en sentido estricto. La innovación principal no está en la arquitectura, sino en el sistema híbrido que la envuelve: reglas regex con checksum Verhoeff para Aadhaar, validación de formato para PAN, IFSC, UPI y correo, y reglas de contexto léxico (por ejemplo, exigir palabras como "account", "a/c" o "khata" alrededor de un número para etiquetarlo como cuenta bancaria). La combinación resuelve los solapamientos con una política explícita: en identificadores estructurados gana el regex, salvo que el modelo asigne una etiqueta cuyo chequeo de formato pase, en cuyo caso gana el modelo.

## Capacidades

- Detección de entidades PII de origen indio: PERSON, AADHAAR, PAN, IFSC, PHONE, BANK_ACCOUNT, UPI, EMAIL y ADDRESS.
- Clasificación de tokens a nivel de palabra con etiquetas BIO, orientada a redacción (sustitución por marcadores como [PERSON] o [AADHAAR]).
- Manejo de texto code-mixed: Tanglish (tamil escrito en alfabeto latino) e Hinglish (hindi escrito en alfabeto latino), además de inglés, tamil y devanagari.
- Procesamiento de mensajes de estilo chat (WhatsApp, SMS), correo electrónico y formularios.
- Integración con un sistema híbrido de regex y checksums que mejora la precisión sobre identificadores estructurados.
- Ejecución en CPU mediante ONNX int8, sin necesidad de PyTorch en producción.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito; es un modelo puramente de extracción de entidades.

## Casos de uso

- Redacción de PII antes de logging: el modelo se sitúa en el pipeline de ingesta para sustituir nombres, teléfonos, Aadhaar, PAN y direcciones por marcadores antes de que los mensajes se escriban en logs o sistemas de observabilidad, con la versión int8 ONNX sobre CPU a unos 46 ms por mensaje.
- Saneamiento previo a un índice RAG: antes de vectorizar documentos de atención al cliente o correos, el híbrido elimina identificadores personales, reduciendo el riesgo de filtrar datos sensibles en las respuestas generadas por el sistema de recuperación.
- Cumplimiento y auditoría de datos: aplicación por lotes sobre exportaciones de conversaciones para localizar y clasificar PII de origen indio, aprovechando las nueve entidades y la validación por checksum para reducir falsos positivos en identificadores estructurados.
- Anonimización de datasets para investigación: limpieza de corpus de chat en Hinglish y Tanglish antes de compartirlos o publicarlos, un escenario donde los sistemas genéricos como Presidio rinden mal (F1 de 0,39 en el test ciego).
- Moderación y análisis de soporte al cliente: extracción de entidades en conversaciones multi-turno para enrutar casos, detectar patrones de fraude (por ejemplo, UPI o cuentas bancarias repetidas) o medir carga operativa sin exponer los datos personales de los usuarios.
- Preprocesado en pipelines de correo y formularios: detección de EMAIL, PHONE y ADDRESS en mensajes entrantes para alimentar sistemas de ticketing o CRM con campos ya redactados y clasificados.
- Despliegue en entornos con recursos limitados: al caber en unos 1,4 GB de RAM pico y ejecutarse en CPU, es apto para VPS pequeños o entornos edge donde no hay GPU disponible.

## Benchmarks y rendimiento

Test ciego con 120 mensajes escritos a mano (111 entidades), congelado con huella SHA-256 y puntuado una sola vez. F1 exacto de span (etiqueta y ambos extremos correctos); intervalos del 95 % por bootstrap con 2.000 remuestreos.

| Sistema | F1 exacto | Intervalo 95 % | Precision | Recall |
|---|---|---|---|---|
| Microsoft Presidio (default + reconocedores indios) | 0,39 | no disponible | 0,33 | 0,49 |
| Regex + checksum Verhoeff + contexto por palabras clave | 0,70 | 0,61 - 0,78 | 0,98 | 0,54 |
| Modelo solo (fp32) | 0,94 | 0,89 - 0,98 | 0,92 | 0,96 |
| Híbrido: modelo + regex (fp32) | 0,96 | 0,92 - 0,99 | 0,94 | 0,98 |
| Híbrido: int8 ONNX en CPU | 0,96 | 0,93 - 0,99 | 0,96 | 0,97 |

Resultados por entidad en el test ciego (n = entidades gold):

| Entidad | Regex | Presidio | Modelo solo | Híbrido fp32 | Híbrido int8 |
|---|---|---|---|---|---|
| PERSON (31) | 0,00 | 0,23 | 0,97 | 0,97 | 0,97 |
| AADHAAR (8) | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 |
| PAN (8) | 1,00 | 1,00 | 0,94 | 1,00 | 1,00 |
| IFSC (9) | 1,00 | 0,00 | 0,94 | 1,00 | 1,00 |
| PHONE (12) | 0,92 | 0,83 | 0,88 | 0,96 | 0,96 |
| BANK_ACCOUNT (10) | 0,46 | 0,00 | 0,91 | 0,95 | 0,95 |
| UPI (10) | 1,00 | 0,00 | 1,00 | 1,00 | 1,00 |
| EMAIL (11) | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 |
| ADDRESS (12) | 0,00 | 0,00 | 0,80 | 0,80 | 0,83 |

Otros conjuntos de evaluación:

| Conjunto | Descripción | Regex | Modelo solo | Híbrido fp32 | Híbrido int8 |
|---|---|---|---|---|---|
| dev_real | 159 mensajes escritos a mano, usados durante el desarrollo (optimista) | 0,75 | 0,96 | 0,98 | 0,97 |
| test sintético | 2.000 mensajes generados con partes de frase y nombres/lugares reservados | 0,67 | 0,99 | 0,99 | 0,99 |

Rendimiento y tamano (int8 ONNX, híbrido, VPS de 4 vCPU):

| Métrica | Valor |
|---|---|
| Latencia mediana por mensaje | 46 ms (2 hilos), 39 ms (4 hilos) |
| Latencia p95 | 71 ms (2 hilos), 53 ms (4 hilos) |
| Tamano del modelo | 563 MB int8 ONNX (fp32: 2,2 GB) |
| RAM pico | aproximadamente 1,4 GB |

## Requisitos de hardware

- VRAM para inferencia: no aplica en la ruta recomendada (int8 ONNX en CPU); en la ruta PyTorch fp32 se necesita aproximadamente el tamano del modelo (2,2 GB) más overhead, por lo que una GPU con 8 GB o más es suficiente.
- GPU recomendadas para la ruta PyTorch: cualquier GPU moderna con al menos 8 GB de VRAM (RTX 3070/4060/4090, A10, A100, H100); el modelo es pequeño y no requiere GPUs de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 8 GB o más en fp32; en la ruta ONNX no requiere GPU.
- Opciones de despliegue: ONNX Runtime (ruta recomendada, int8, CPU), transformers pipeline con PyTorch, y cualquier servidor compatible con modelos transformers/ONNX (por ejemplo, TGI o vLLM para la variante PyTorch; llama.cpp y Ollama no aplican porque no es un modelo generativo en formato GGUF).
- Latencia y throughput: 39-46 ms de mediana por mensaje y p95 de 53-71 ms en un VPS de 4 vCPU con int8 y 2-4 hilos; RAM pico de aproximadamente 1,4 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | F1 en test ciego (PII indio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Indic PII Redactor (XLM-R large) | Clasificación de tokens + híbrido regex | 558.860.307 | no disponible | 0,96 (híbrido) | MIT | Hugging Face, demo en vivo |
| Microsoft Presidio (default + reconocedores indios) | Reglas y reconocedores | no aplica | no aplica | 0,39 | MIT (herramienta) | Open source |
| Regex + checksum Verhoeff + contexto | Reglas | no aplica | no aplica | 0,70 | no disponible | Implementación propia |
| XLM-R large sin afinar para PII | Clasificación de tokens genérica | 560M | no disponible | no disponible | MIT | Hugging Face |

La comparación directa con Presidio es la más informativa: el híbrido de este modelo supera al sistema de referencia en 57 puntos de F1 exacto en el mismo test ciego. Frente a regex puro, la mejora es de 26 puntos. No se dispone de comparaciones con otros modelos de detección de PII específicos para India en la información proporcionada.

## Limitaciones y advertencias

- El test ciego tiene solo 120 mensajes y 111 entidades; los resultados por entidad se apoyan en 8-31 ejemplos cada uno, por lo que son estimaciones aproximadas.
- El conjunto sintético de test (2.000 mensajes) comparte el estilo del generador y es la métrica menos informativa; no debe usarse como estimación realista de producción.
- El conjunto dev_real se usó durante el desarrollo y sus cifras (0,98) son optimistas.
- La entidad ADDRESS es la más débil (0,80-0,83 de F1), incluso con el híbrido; las direcciones en texto libre siguen siendo un punto frágil.
- El pipeline estándar de transformers tokeniza texto crudo, no palabras pre-segmentadas, por lo que los spans pueden diferir ligeramente de las puntuaciones reportadas; para reproducirlas hay que usar pii_redactor.py.
- El modelo está orientado a PII de origen indio (Aadhaar, PAN, IFSC, UPI); no cubre identificadores de otros países ni entidades como pasaportes, tarjetas de crédito internacionales o números de la seguridad social.
- Los idiomas declarados son en, ta y hi, con soporte para code-mixed Tanglish e Hinglish; el rendimiento en otras lenguas o en tamil/devanagari fuera de esos patrones no está documentado.
- Riesgo de alucinación de entidades: el modelo puede etiquetar como PII números o cadenas que se parecen a identificadores; el híbrido mitiga parte de estos falsos positivos con checksums y reglas de formato.
- La licencia MIT permite uso comercial, pero el autor no documenta garantías ni auditorías de sesgo; conviene validar el sistema en el dominio concreto antes de usarlo en producción.
- El dato de composición del dataset de entrenamiento queda truncado en la model card (aproximadamente un 22 % de mensajes code-mixed), por lo que no se conoce la distribución exacta de etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashgenai/indic-pii-redactor-xlmr-large
- Demo en vivo: https://indic-pii.duckdns.org
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Microsoft Presidio (sistema de referencia comparado): https://microsoft.github.io/presidio/
