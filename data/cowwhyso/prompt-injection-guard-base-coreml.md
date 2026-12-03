# cowWhySo/prompt-injection-guard-base-coreml

## Resumen

Prompt Injection Guard (base) es un clasificador de texto de 308 millones de parámetros, construido sobre la arquitectura ModernBERT, que detecta intentos de inyección de prompts y jailbreak tanto en mensajes de usuario como en contenido no confiable que lee un agente de IA (páginas web, correos, documentos, salidas de herramientas). El modelo original lo desarrolla Horizon Labs; esta ficha describe la conversión no oficial a CoreML publicada por el usuario cowWhySo, orientada a ejecución local en Apple Silicon.

La relevancia de esta conversión es práctica: permite integrar un guardrail de seguridad en aplicaciones macOS e iOS sin depender de servicios en la nube, con latencias de milisegundos en el Neural Engine. El paquete incluye funciones separadas por longitud de entrada (128, 256, 512, 1024 y 2048 tokens) que comparten una única copia de los pesos, y una salida escalar con la probabilidad de la etiqueta INJECTION.

La conversión es no oficial y no está respaldada por Horizon Labs. La precisión del clasificador es la del modelo original; los archivos CoreML solo añaden pequeñas diferencias numéricas por la cuantización y el grafo trazado. La licencia es Apache-2.0, la misma que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional, atención completa cada tercera capa) |
| Parametros totales | 308 millones (según el título de la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (funciones len128, len256, len512, len1024 y len2048) |
| Tipos de cuantizacion | float16 (recomendado) y float32; se probó int8 y se descartó |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | mlpackage (CoreML); tokenizer.json y config.json en el repo |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 308 millones de parámetros. La implementación original construye las máscaras de atención de una forma que no se puede convertir directamente a CoreML, por lo que la conversión reimplementó el modelo en PyTorch plano con los mismos pesos: atención completa en cada tercera capa, ventana bidireccional de distancia 64 o menos en el resto, enmascaramiento del padding, posiciones rotatorias, feed-forward GeGLU, mean pooling y cabeza de predicción. Esta reimplementación coincide con transformers dentro de 1e-7 sobre el conjunto de prueba.

El proceso de conversión trazó el modelo a longitudes fijas con coremltools 9.0 y unió las funciones en un paquete multifunción por precisión. Un modelo único con longitudes flexibles convertía pero daba resultados incorrectos en el runtime CPU de CoreML y no ejecutaba en float16, de ahí la separación por longitud. Se generó también una versión int8 que se rechazó: producía salida casi aleatoria en el Neural Engine y cambiaba 2 de 274 decisiones en CPU y GPU. No hay información disponible sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esos detalles corresponden a la model card del modelo original.

## Capacidades

- Clasificación binaria de texto: devuelve la probabilidad de la etiqueta INJECTION para un fragmento de entrada.
- Detección de inyección de prompts en mensajes de usuario y en contenido no confiable leído por agentes (páginas web, correos, documentos, salidas de herramientas).
- Detección de jailbreak y de instrucciones ocultas embebidas en texto aparentemente benigno.
- Procesamiento de textos largos mediante ventanas solapadas de 2048 tokens con stride de 512, tomando la puntuación máxima.
- Ejecución local en Apple Silicon con aceleración por Neural Engine, GPU o CPU.
- No soporta tool calling, generación de texto, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Filtro de entrada en asistentes conversacionales: puntuar cada mensaje del usuario antes de pasarlo al LLM y bloquear o marcar los que superen el umbral de 0.5, con latencia de 3,7 ms a 128 tokens en el Neural Engine.
- Protección de agentes que leen contenido externo: puntuar páginas web, correos o documentos antes de que el agente actúe sobre ellos, detectando instrucciones ocultas como comentarios HTML maliciosos.
- Validación de salidas de herramientas: clasificar los resultados devueltos por APIs y plugins para evitar que un atacante inyecte instrucciones a través de ellos.
- Guardrail en aplicaciones macOS e iOS: integrar el paquete CoreML directamente en apps nativas con macOS 15 o iOS 18 o posterior, sin llamadas a servicios externos.
- Moderación de contenido generado por usuarios en foros o chats: cribar mensajes sospechosos en tiempo real antes de publicarlos.
- Auditoría de prompts en pipelines de evaluación: ejecutar el clasificador sobre grandes lotes de textos para etiquetar intentos de jailbreak en conjuntos de datos de seguridad.
- Detección de inyección en correo electrónico: analizar el cuerpo de mensajes entrantes antes de que un agente de correo los procese o resuma.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la comparación entre los paquetes CoreML y el modelo original en PyTorch float32 sobre 274 textos (72 resultados de herramientas escritos a mano, 200 elementos de InjecAgent y dos textos de 800 tokens). La latencia es la mediana de 20 predicciones individuales en un Apple M4 Max.

| Paquete | Unidades de cómputo | Misma decisión que el original (umbral 0.5) | Diferencia máxima de probabilidad | 128 tokens | 512 tokens |
|---|---|---|---|---|---|
| fp16 | CPU + Neural Engine | 273/274 | 0.014 | 3,7 ms | 29,6 ms |
| fp16 | CPU + GPU | 273/274 | 0.004 | 6,1 ms | 16,0 ms |
| fp16 | CPU solo | 273/274 | 0.052 | 13,1 ms | 45,5 ms |
| fp32 | CPU + Neural Engine | 274/274 | 0.000 | 65,6 ms | 215,3 ms |
| fp32 | CPU + GPU | 274/274 | 0.000 | 7,1 ms | 18,1 ms |
| fp32 | CPU solo | 274/274 | 0.000 | 21,6 ms | 80,3 ms |

No se han publicado resultados de benchmarks del clasificador (precisión, recall, F1) en la información disponible; esos datos corresponden a la model card del modelo original.

## Requisitos de hardware

- El paquete fp16 ocupa 646 MB y el fp32 ocupa 1284 MB; el repo completo pesa 2,0 GB.
- Requiere macOS 15 o iOS 18 o posterior.
- El Neural Engine no ejecuta float32: con el paquete fp32 hay que usar "CPU + GPU", ya que "CPU + Neural Engine" cae a CPU y resulta más lento.
- Cabe en cualquier Mac con Apple Silicon; no se han probado otras máquinas ni iOS.
- Despliegue mediante coremltools en Python (única ruta probada) o con MLModelConfiguration.functionName en Swift (no probado).
- Latencia medida en un Apple M4 Max: de 3,7 ms (fp16, 128 tokens, Neural Engine) a 215,3 ms (fp32, 512 tokens, Neural Engine).
- Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt Injection Guard base (CoreML, esta conversión) | 308 M | 2048 tokens | mlpackage | Apache-2.0 | Hugging Face |
| Horizon-Labs/prompt-injection-guard-base (original) | 308 M | 2048 tokens | safetensors (transformers) | Apache-2.0 | Hugging Face |
| Alternativas de clasificación de inyección de prompts | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo frente a otros clasificadores de seguridad en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Horizon Labs; la precisión es la del modelo original y los archivos CoreML solo añaden diferencias numéricas.
- Probada únicamente en macOS sobre un Apple M4 Max; no se ha probado en iOS, en otros Macs ni desde Swift.
- La versión int8 se descartó por dar salida casi aleatoria en el Neural Engine y cambiar decisiones en CPU y GPU.
- El umbral por defecto es 0.5; conviene calibrarlo con datos propios.
- Para textos de más de 2048 tokens hay que puntuar ventanas solapadas y tomar la puntuación máxima, lo que puede pasar por alto inyecciones parciales.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento fuera del inglés.
- Riesgo de falsos positivos y falsos negativos inherente a un clasificador binario; no sustituye a otras capas de defensa.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de la conversión no oficial y la atribución al modelo original.
- No se han publicado datos de sesgos en la información disponible.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/cowWhySo/prompt-injection-guard-base-coreml
- Modelo original: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- InjecAgent (MIT), usado en el conjunto de prueba: no disponible en la información proporcionada.
