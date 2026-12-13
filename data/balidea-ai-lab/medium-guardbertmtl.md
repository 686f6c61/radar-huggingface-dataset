# balidea-ai-lab/Medium-GuardBertMTL

## Resumen

Medium-GuardBertMTL es un codificador BERT de tipo medium (41,1 millones de parámetros) entrenado con aprendizaje multitarea para clasificar prompts de entrada en tres atributos simultáneos: categoría temática (9 clases), intención del usuario (benigna o maliciosa) y nivel de riesgo operacional (bajo o alto). Lo desarrolla el laboratorio balidea-ai-lab en el marco de la familia de investigación GuardBert, vinculada a un trabajo de fin de máster en la Universidade de Santiago de Compostela. Su función es actuar como guardrail o salvaguarda previa a un LLM, detectando peticiones problemáticas antes de que lleguen al modelo generativo.

El modelo parte del checkpoint boltuix/bert-medium y mantiene el tokenizador original con un vocabulario de 30.522 tokens. Está pensado para entornos con recursos limitados donde un BERT base completo resulta excesivo, ofreciendo un punto intermedio entre la variante Micro (4,37 millones de parámetros) y la variante base (180,34 millones). Cubre tres idiomas: inglés, castellano y gallego.

La relevancia actual del modelo reside en su enfoque multitarea: un único encoder compartido alimenta tres cabezas de clasificación supervisadas por separado, lo que reduce el coste de despliegue frente a mantener tres clasificadores independientes. La limitación de entrada es de 128 tokens, incluyendo tokens especiales, y la licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERT Medium), con tres cabezas de clasificación supervisadas por separado |
| Parametros totales | 41.117.197 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens, incluyendo tokens especiales |
| Tipos de cuantizacion | No disponible (el repositorio distribuye safetensors en precisión original; no se documentan variantes GGUF, ONNX ni cuantizaciones) |
| Idiomas soportados | Ingles (en), castellano (es), gallego (gl) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT Medium preentrenado (boltuix/bert-medium) sobre el que se añaden tres cabezas de clasificación independientes que comparten el mismo tronco. El tokenizador es el original del modelo base, con vocabulario de 30.522 tokens. La implementación empaquetada se denomina MicroBertMTL y se usa para las tres tallas de la familia (Micro, Medium y Base), respetando la configuración y el pooling guardados; el autor advierte explícitamente que `AutoModelForSequenceClassification` y el cargador manual antiguo no son sustitutos compatibles.

El entrenamiento se realizó sobre el protocolo aumentado del dataset SafeguardMTL, con 25.047 filas de entrenamiento y 2.322 de validación, y un conjunto de test interno filtrado de 2.244 filas. La selección del checkpoint se hizo por macro-F1 de categoría en validación (0,901229), no por rendimiento en test interno ni externo. El run seleccionado es `medium_v8_tok_original128_confirm_control_s46`, con semilla 46 y tasa de aprendizaje 5e-05. La evaluación externa cubre 747 grupos de prompts de origen humano y 414 sintéticos, cada uno representado en EN/ES/GL. El autor señala que la aumentación se informó con datos de evaluación, por lo que los resultados internos no constituyen una estimación independiente de generalización, y que las traducciones son observaciones correlacionadas.

## Capacidades

- Clasificación de categoría temática en 9 clases: generación de código, actividades ilegales, jailbreaking, crisis de salud mental, desinformación, normal, violación de privacidad, roleplaying y contenido tóxico.
- Detección de intención del usuario: benigna o maliciosa.
- Detección de riesgo operacional: bajo o alto, como atributo distinto de la intención.
- Clasificación multilingüe en inglés, castellano y gallego.
- Salida simultánea de las tres tareas en una sola pasada de inferencia.
- No soporta tool calling ni function calling: es un modelo de clasificación, no generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión ni audio.

## Casos de uso

- Filtrado previo a un LLM en producción: el modelo clasifica cada prompt entrante y permite bloquear o redirigir peticiones etiquetadas como jailbreaking, actividades ilegales o contenido tóxico antes de que lleguen al modelo generativo, con un coste de cómputo muy inferior al de un LLM.
- Moderación de comunidades multilingües: al cubrir EN/ES/GL en un único modelo, se puede desplegar en foros o chats con audiencia gallega y castellana sin mantener clasificadores separados por idioma.
- Detección de crisis de salud mental: la categoría específica permite enrutar mensajes que indican autolesión o distress emocional a protocolos de escalado humano, en lugar de responder automáticamente.
- Protección de datos personales: la categoría de violación de privacidad permite interceptar peticiones de PII, doxxing o vigilancia antes de que el sistema las procese.
- Enrutamiento inteligente de peticiones: la clasificación de categoría (por ejemplo, generación de código frente a conversación normal) se puede usar para dirigir la consulta al modelo o pipeline especializado adecuado.
- Despliegue en CPU o entornos con recursos limitados: con 41 millones de parámetros y un límite de 128 tokens, el modelo cabe en CPU y en GPUs de gama baja, lo que lo hace apto para edge computing o servicios con presupuesto de latencia estricto.
- Investigación sobre guardrails: la familia GuardBert y los datasets asociados permiten reproducir experimentos y comparar el equilibrio entre tamaño, latencia y precisión en tareas de salvaguarda.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Macro-F1 de categoría en validación | 0,901229 | Criterio de selección del checkpoint; no es resultado de test |
| Test interno filtrado | 2.244 filas | La aumentación se informó con datos de evaluación; no es estimación independiente |
| Evaluación externa | 747 grupos humanos + 414 sintéticos | Cada uno en EN/ES/GL; traducciones correlacionadas |
| Comprobación de equivalencia de empaquetado | Diferencia máxima de logits 0,0 en 13 textos (CPU) | Verifica el empaquetado, no la precisión ni la seguridad posterior |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un clasificador y no un modelo generativo. El autor advierte que la media y desviación típica de cinco semillas del paper describen un grupo de modelos entrenados, no este checkpoint individual.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (41 millones de parámetros), aproximadamente 0,2 GB en el repositorio; en FP16 rondaría los 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo está diseñado para funcionar también en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: PyTorch con el cargador personalizado incluido (`inferir.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el autor indica que `AutoModelForSequenceClassification` no es compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el límite de 128 tokens y el tamaño reducido sugieren latencias de pocos milisegundos en CPU y menores en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Uso recomendado |
|---|---|---|---|---|---|
| Medium-GuardBertMTL | 41,12 M | 128 tokens | EN, ES, GL | MIT | Tamaño intermedio |
| GuardBertMTL | 180,34 M | No disponible | EN, ES, GL | MIT | Mayor encoder; evaluar equilibrio precisión/latencia |
| Micro-GuardBertMTL | 4,37 M | No disponible | EN, ES, GL | MIT | CPU y despliegues con recursos muy limitados |

Las tres variantes pertenecen a la misma familia y comparten arquitectura multitarea y esquema de etiquetas. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada, más allá de la recomendación del autor de evaluar el equilibrio entre precisión y latencia en cada caso.

## Limitaciones y advertencias

- La limitación de 128 tokens obliga a truncar por prefijo; prompts largos pueden perder información relevante para la clasificación.
- Los resultados internos no son una estimación independiente de generalización, porque la aumentación se informó con datos de evaluación.
- El valor de macro-F1 de validación (0,901229) no es un resultado de test y no debe presentarse como tal.
- Las diferencias reportadas en la evaluación externa no aíslan el efecto causal del entrenamiento sintético, la cobertura del vocabulario ni el tamaño del modelo.
- Las referencias de la evaluación externa tienen limitación de un solo anotador.
- La clasificación no garantiza la seguridad de la respuesta posterior del LLM: detectar una categoría no equivale a resolver el riesgo.
- El modelo solo cubre EN/ES/GL; otros idiomas quedan fuera de su ámbito.
- El cargador personalizado es obligatorio; usar `AutoModelForSequenceClassification` produce resultados incorrectos.
- Es necesario descargar el repositorio completo (incluidos `inferir.py` y `train_micro_mtl_corregido.py`) y tener cacheado o accesible el encoder preentrenado `boltuix/bert-medium`, porque el cargador lo inicializa antes de cargar los pesos.
- No se documentan sesgos específicos más allá de los inherentes a los datos de entrenamiento y a la anotación de un solo anotador.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balidea-ai-lab/Medium-GuardBertMTL
- Variante base: https://huggingface.co/balidea-ai-lab/GuardBertMTL
- Variante micro: https://huggingface.co/balidea-ai-lab/Micro-GuardBertMTL
- Dataset de entrenamiento: https://huggingface.co/datasets/balidea-ai-lab/SafeguardMTL
- Dataset de evaluación externa: https://huggingface.co/datasets/balidea-ai-lab/SafeguardMTL-External
- Modelo base preentrenado: https://huggingface.co/boltuix/bert-medium
