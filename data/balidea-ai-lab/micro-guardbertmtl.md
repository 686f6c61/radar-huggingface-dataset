# balidea-ai-lab/Micro-GuardBertMTL

## Resumen

Micro-GuardBertMTL es un codificador BERT de tipo micro (4,37 millones de parámetros) afinado con aprendizaje multitarea para clasificar prompts de usuario en tres dimensiones simultáneas: categoría temática (nueve clases), intención del usuario (benigna o maliciosa) y nivel de riesgo operacional (bajo o alto). Lo desarrolla el equipo de balidea-ai-lab en el marco de la familia de investigación GuardBert y de un trabajo de fin de máster en la Universidade de Santiago de Compostela. Su función es actuar como guardrail ligero y multilingüe (español, gallego e inglés) en pipelines de aplicaciones basadas en LLM, filtrando entradas antes de que lleguen al modelo generativo.

El modelo parte del codificador preentrenado boltuix/bert-micro y añade tres cabezas de clasificación supervisadas de forma independiente sobre un tronco compartido. Con apenas 4,37 millones de parámetros y un límite de entrada de 128 tokens, está pensado para despliegues en CPU o en entornos con recursos muy limitados, donde un clasificador de guardrail de mayor tamaño resultaría prohibitivo en latencia o coste.

Su relevancia actual radica en la combinación de tres factores poco habituales en esta franja de tamaño: cobertura multilingüe incluyendo gallego, licencia MIT permisiva para uso comercial y una arquitectura multitarea que reduce el número de modelos a desplegar. La model card advierte explícitamente de que la supervisión compartida no garantiza una ventaja universal de precisión frente a modelos separados, y de que los resultados internos no constituyen una estimación independiente de generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (variante micro), multitarea con tres cabezas de clasificación sobre tronco compartido |
| Parametros totales | 4.371.085 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens, incluidos los tokens especiales |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (es), gallego (gl), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio PyTorch; requiere la implementación propia `MicroBertMTL`) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT micro preentrenado (boltuix/bert-micro) con vocabulario original de 30.522 tokens, sobre el que se añaden tres cabezas de clasificación supervisadas por separado: categoría principal (nueve etiquetas priorizadas), intención del usuario (benigna o maliciosa) y riesgo (bajo o alto). El checkpoint distribuido corresponde a la ejecución `micro_v8_tok_original128_confirm_lr_low_s43`, con semilla 43 y tasa de aprendizaje 0,0001, seleccionada por macro-F1 de categoría en validación (0,885344). Ese valor es de validación, no de test.

El protocolo de entrenamiento aumentado emplea 25.047 filas de entrenamiento y 2.322 de validación, con un test interno filtrado de 2.244 filas. La aumentación de datos se informó a partir de datos de evaluación, por lo que los resultados internos no son una estimación independiente de generalización; los controles de entrenamiento estricto del artículo son modelos distintos de los pesos aquí distribuidos. La evaluación externa cubre 747 grupos de prompts de origen humano y 414 sintéticos, cada uno representado en inglés, español y gallego, con la limitación de que las traducciones son observaciones correlacionadas y las referencias cuentan con un único anotador.

Una innovación destacable en el plano de ingeniería es el empaquetado de una implementación propia (`MicroBertMTL`) compatible con las tres variantes de tamaño de la familia, que respeta la configuración y el pooling guardados. La model card advierte de que `AutoModelForSequenceClassification` y el cargador artesanal antiguo no son sustitutos compatibles. El paquete superó una comprobación de equivalencia en CPU sobre 13 textos frente al evaluador original, con una diferencia absoluta máxima de logits de 0,0, lo que valida el empaquetado, no la precisión ni la seguridad posterior.

## Capacidades

- Clasificación de categoría temática en nueve clases: generación de código, actividades ilegales, jailbreaking, crisis de salud mental, desinformación, normal, violación de privacidad, roleplaying y contenido tóxico.
- Detección de intención del usuario: benigna o maliciosa, orientada a identificar ataques adversarios.
- Detección de riesgo operacional: bajo o alto, como dimensión distinta de la intención.
- Multilingüe en español, gallego e inglés sobre el mismo checkpoint.
- Clasificación de prompts de entrada como guardrail previo a un LLM generativo.
- Inferencia en CPU viable gracias al tamaño reducido y al límite de 128 tokens.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.
- No dispone de modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Filtrado previo de prompts en aplicaciones de chat con LLM: el clasificador etiqueta cada entrada del usuario antes de enviarla al modelo generativo y permite bloquear o redirigir prompts de riesgo alto con una latencia mínima en CPU.
- Moderación de comunidades en español y gallego: integrado en el backend de un foro o plataforma de comentarios, clasifica cada mensaje en categorías como contenido tóxico, desinformación o violación de privacidad para priorizar la revisión humana.
- Detección de intentos de jailbreaking: la cabeza de intención, entrenada para distinguir consultas legítimas de ataques adversarios, permite marcar patrones como roleplaying malicioso o evasión de directrices antes de que alcancen el modelo.
- Enrutado inteligente de consultas: la categoría predicha (por ejemplo, generación de código frente a normal) puede usarse para dirigir la petición a un modelo especializado o a un flujo de trabajo distinto dentro de un sistema multiagente.
- Señalización de crisis de salud mental: la categoría específica de crisis permite activar protocolos de derivación a recursos de ayuda cuando el prompt indica autolesión o angustia emocional, siempre con revisión humana posterior.
- Despliegue en dispositivos o entornos edge: al ocupar unos pocos megabytes y ejecutarse en CPU, puede incorporarse en pasarelas locales, extensiones de navegador o servicios con presupuesto de cómputo muy ajustado donde un guardrail basado en LLM no es viable.
- Investigación en seguridad de LLM: sirve como línea base ligera y reproducible (semilla, tasa de aprendizaje y manifiesto de release documentados) para comparar estrategias de guardrail multilingüe.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 de categoría (validación) | 0,885344 | Validación (selección de checkpoint) |
| Equivalencia de empaquetado (diferencia máxima absoluta de logits) | 0,0 | 13 textos, CPU |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni métricas de test interno o externo desglosadas por tarea para este checkpoint concreto. La model card indica que las medias y desviaciones de cinco semillas del artículo describen un grupo de modelos entrenados, no este checkpoint individual.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (4,37 millones de parámetros en FP32 ocupan aproximadamente 17 MB de pesos, más overhead del runtime); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera, incluidas GTX 1050, RTX 3050 o superiores; el modelo no requiere GPU y está diseñado para CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en entornos sin GPU.
- Opciones de despliegue: inferencia mediante la implementación propia `MicroBertMTL` incluida en el repositorio (`inferir.py`); requiere descargar el repositorio completo y tener cacheado o accesible el codificador preentrenado boltuix/bert-micro. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la model card advierte de que `AutoModelForSequenceClassification` no es un sustituto válido.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, la inferencia en CPU sobre 128 tokens es del orden de milisegundos, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Micro-GuardBertMTL | 4,37 M | 128 tokens | MIT | Multitarea, 3 cabezas, es/gl/en | Hugging Face |
| Medium-GuardBertMTL | 41,12 M | No disponible | No disponible en la información | Multitarea, vocabulario original | Hugging Face (balidea-ai-lab) |
| GuardBertMTL | 180,34 M | No disponible | No disponible en la información | Multitarea, BERT Base con +4K de vocabulario | Hugging Face (balidea-ai-lab) |

Las tres variantes pertenecen a la misma familia y comparten arquitectura multitarea y esquema de etiquetas; la model card recomienda evaluar el compromiso entre precisión y latencia al elegir tamaño. No se dispone de datos de benchmarks comparativos entre las tres variantes en la información proporcionada, por lo que no es posible establecer diferencias de rendimiento cuantitativas.

## Limitaciones y advertencias

- La supervisión multitarea compartida no garantiza una ventaja de precisión frente a modelos separados por tarea; la model card lo señala explícitamente.
- El valor de macro-F1 de 0,885344 es de validación y se usó para seleccionar el checkpoint; no es un resultado de test.
- La aumentación de datos se informó a partir de datos de evaluación, de modo que los resultados internos no constituyen una estimación independiente de generalización.
- Las referencias de la evaluación externa cuentan con un único anotador, lo que limita la fiabilidad de las etiquetas de referencia.
- Las traducciones entre inglés, español y gallego son observaciones correlacionadas; las diferencias reportadas no aíslan el efecto causal del entrenamiento sintético, la cobertura de vocabulario o el tamaño del modelo.
- La clasificación no establece la seguridad de la respuesta posterior del LLM: es una señal de entrada, no una garantía de salida segura.
- Límite de entrada de 128 tokens con truncamiento por prefijo, lo que puede perder información relevante en prompts largos.
- La etiqueta de roleplaying requiere asignación de rol o persona al asistente; escribir una historia por sí solo no la establece, lo que puede generar ambigüedad en la frontera entre categorías.
- El modelo requiere su implementación propia para cargarse correctamente; el uso de cargadores estándar de Hugging Face no es compatible y puede producir resultados incorrectos.
- No se documentan sesgos específicos por idioma o dominio en la información disponible; al ser un clasificador de seguridad, existe riesgo de falsos positivos y negativos en textos ambiguos o de dominio especializado.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base boltuix/bert-micro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balidea-ai-lab/Micro-GuardBertMTL
- Variante GuardBertMTL: https://huggingface.co/balidea-ai-lab/GuardBertMTL
- Variante Medium-GuardBertMTL: https://huggingface.co/balidea-ai-lab/Medium-GuardBertMTL
- Dataset de entrenamiento SafeguardMTL: https://huggingface.co/datasets/balidea-ai-lab/SafeguardMTL
- Dataset de evaluación externa SafeguardMTL-External: https://huggingface.co/datasets/balidea-ai-lab/SafeguardMTL-External
- Modelo base: https://huggingface.co/boltuix/bert-micro
