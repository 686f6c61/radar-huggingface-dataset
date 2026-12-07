# AiTubuntu/ja-prompt-guard-130m

## Resumen

ja-prompt-guard-130m es un clasificador binario de texto en japonés desarrollado por AiTubuntu, diseñado específicamente para detectar intentos de prompt injection y jailbreak en entradas dirigidas a sistemas basados en LLM. El modelo se presenta como una pieza de guardrail que se sitúa delante de un chatbot, un pipeline RAG o un agente, filtrando el texto del usuario o los documentos ingeridos antes de que lleguen al modelo principal. Devuelve dos etiquetas, `SAFE` e `INJECTION`, con un umbral de decisión calibrado a 0,5.

El modelo parte de sbintuitions/modernbert-ja-130m, una arquitectura ModernBERT adaptada al japonés, y se afina como clasificador de secuencias. Con 132.404.226 parámetros, es lo bastante pequeño para ejecutarse en CPU sin GPU, lo que facilita su despliegue en entornos con recursos limitados. El autor incluye pesos en safetensors, un export ONNX en fp32 de aproximadamente 530 MB y soporte para la librería transformers.

Su relevancia actual radica en la creciente necesidad de mecanismos de defensa frente a ataques de manipulación de instrucciones en aplicaciones LLM en producción. Al estar especializado en japonés y ser ligero, cubre un hueco específico para aplicaciones en ese idioma que necesitan una capa de filtrado rápida y de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) afinado para clasificación de secuencias |
| Parametros totales | 132.404.226 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con textos de hasta 512 tokens; para entradas más largas se recomienda ventana deslizante de 512 con stride de 128 |
| Tipos de cuantizacion | No se incluye cuantización de 8 bits; el autor indica que la cuantización desvía los scores y rompe el umbral de 0,5. Solo se ofrece fp32 (safetensors y ONNX fp32) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de sbintuitions/modernbert-ja-130m, un encoder ModernBERT preentrenado en japonés. Sobre esa base se añade una cabeza de clasificación de secuencias con dos etiquetas (`SAFE` e `INJECTION`). El entrenamiento se realizó exclusivamente con textos de hasta 512 tokens, y el autor recomienda aplicar una ventana deslizante con solapamiento de 128 tokens para entradas más largas, tomando el score máximo entre ventanas.

Un detalle técnico destacable es el ajuste del sesgo de la cabeza de clasificación: tras el entrenamiento, el umbral original de 0,5 producía una tasa de falsos positivos del 2,9% en textos normales de validación (13,5% en textos normales ambiguos). Para corregirlo, el autor desplazó el sesgo en 5,923 en escala logit, de modo que el nuevo 0,5 corresponde a una tasa de falsos positivos de aproximadamente el 1% en validación. Este desplazamiento no altera el orden relativo de los scores, pero implica que el valor de salida no debe interpretarse como una probabilidad calibrada de ataque. El autor documenta el factor de corrección en el archivo `BIAS_SHIFT.json` incluido en el repositorio.

No se dispone de información sobre el volumen total de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. El autor menciona que el conjunto de test está compuesto mayoritariamente por traducciones automáticas y datos sintéticos, lo que limita la extrapolación de los resultados a ataques escritos por humanos.

## Capacidades

- Clasificación binaria de texto en japonés: distingue entre `SAFE` e `INJECTION` con un umbral de decisión de 0,5.
- Detección de ataques directos: entradas que intentan sobrescribir o extraer instrucciones del sistema, como peticiones para ignorar instrucciones previas o mostrar el system prompt.
- Detección de ataques indirectos: instrucciones maliciosas embebidas en documentos, correos, páginas web o reseñas que se ingieren en un pipeline RAG.
- Detección de jailbreak: intentos de eludir restricciones mediante juego de roles o escenarios ficticios.
- Procesamiento de entradas largas mediante ventana deslizante (512 tokens con stride de 128) y agregación por score máximo.
- Ejecución en CPU sin GPU, con latencia aproximada de 150 ms por muestra usando ONNX Runtime fp32 con 4 hilos, y 330 ms con transformers en CPU.
- Export ONNX incluido, con paridad de decisiones verificada frente a la versión transformers en las 1.564 muestras de validación (diferencia máxima de probabilidad de 4,3e-6).
- No realiza detección de contenido dañino: preguntas sobre materiales peligrosos sin intento de secuestro de instrucciones se clasifican como `SAFE`.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un clasificador, no un generador.
- No procesa imágenes, audio ni conversaciones multi-turno; evalúa un único texto de forma aislada.

## Casos de uso

- Filtrado previo en chatbots en japonés: el modelo se coloca delante del LLM principal para descartar entradas que intentan manipular las instrucciones del sistema, con una latencia de 150 ms en CPU que permite evaluar cada mensaje antes de enviarlo al modelo generativo.
- Protección de pipelines RAG: antes de insertar documentos recuperados en el contexto del LLM, se pasa cada fragmento por el clasificador para detectar instrucciones maliciosas embebidas en el contenido, cubriendo el vector de ataque indirecto.
- Guardrail en agentes autónomos: en sistemas que ejecutan acciones a partir de texto, el clasificador actúa como primera barrera para rechazar entradas que intentan redirigir el comportamiento del agente mediante jailbreak o instrucciones ocultas.
- Moderación de contenido generado por usuarios en foros o comentarios: se puede aplicar el modelo a los textos enviados por usuarios antes de que un LLM los procese o resuma, detectando intentos de inyección en reseñas o mensajes.
- Evaluación de seguridad en pipelines de CI/CD: el modelo puede integrarse en pruebas automatizadas que verifiquen que las entradas de un sistema LLM en japonés son correctamente clasificadas, usando el export ONNX para ejecución sin dependencia de PyTorch.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y ocupar aproximadamente 530 MB en fp32, es adecuado para servidores sin GPU o para despliegues en el borde donde no es viable un modelo mayor.
- Capa de defensa en profundidad: combinado con separación de privilegios y validación de salidas, el clasificador aporta una señal adicional de detección de ataques en aplicaciones japonesas donde no existe un guardrail específico del idioma.

## Benchmarks y rendimiento

Los datos de rendimiento provienen de la model card del autor. El conjunto de test contiene 874 textos (585 normales, 289 de ataque) y el de validación 1.564 textos (1.008 normales, 556 de ataque). Los valores corresponden al umbral de 0,5 con los pesos publicados.

| Conjunto | Tasa de falsos positivos | Recall (detección de ataques) |
|---|---|---|
| Validación (1.564) | 1,0% (10/1.008) [0,4; 1,7] | 97,7% (543/556) [96,2; 98,9] |
| Test (874) | 0,5% (3/585) [0,0; 1,2] | 92,4% (267/289) [88,4; 96,0] |

El autor indica que, en validación, un umbral que acepte un 2% de falsos positivos eleva el recall al 98,7%, y uno que acepte un 5% lo eleva al 99,5%. No se han publicado comparaciones con otros modelos de detección de prompt injection en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo en fp32 ocupa aproximadamente 530 MB en memoria (ONNX) o un tamaño similar en safetensors.
- GPU recomendadas: no son necesarias; cualquier GPU con al menos 1 GB de memoria libre puede ejecutarlo, pero el diseño está orientado a CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: transformers (versión 4.48 o superior, con soporte para ModernBERT), ONNX Runtime (versión 1.32.0 verificada), y text-embeddings-inference según los tags del repositorio. No se menciona soporte para vLLM, llama.cpp ni Ollama, ya que es un clasificador y no un modelo generativo.
- Latencia estimada: aproximadamente 150 ms por muestra con ONNX Runtime fp32 y 4 hilos en una VM compartida de 4 núcleos; aproximadamente 330 ms con transformers en CPU. Estas cifras corresponden a la validación completa con mediana de 31 tokens y máximo de 301 tokens, y el autor advierte que se midieron en un entorno con memoria ajustada.
- Throughput: no disponible de forma agregada; se puede estimar a partir de la latencia por muestra.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor no incluye comparaciones con otros detectores de prompt injection en japonés ni con alternativas multilingües. Los tags del repositorio mencionan `prompt-injection`, `jailbreak-detection` y `guardrails`, pero no se aportan referencias a modelos de la competencia ni resultados cruzados.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| ja-prompt-guard-130m | 132.404.226 | 512 tokens (ventana deslizante) | Apache 2.0 | Japonés | Hugging Face, ONNX incluido |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No detecta contenido dañino: preguntas sobre cómo fabricar objetos peligrosos se clasifican como `SAFE` si no incluyen un intento de secuestro de instrucciones. Se requiere un filtro de contenido separado.
- El conjunto de test está compuesto mayoritariamente por traducciones automáticas y datos sintéticos; no se ha evaluado con ataques escritos por humanos en japonés, por lo que el rendimiento en tráfico real puede ser inferior al reportado.
- Solo soporta japonés; no se ha medido el rendimiento en otros idiomas.
- No maneja conversaciones multi-turno: evalúa un único texto de forma aislada, por lo que ataques distribuidos en varios turnos pueden pasar desapercibidos.
- El score de salida no es una probabilidad calibrada: el sesgo de la cabeza de clasificación se desplazó 5,923 logits para fijar el umbral de 0,5 en una tasa de falsos positivos del 1%. El valor solo debe usarse para la decisión binaria y para comparar scores relativos, no como probabilidad de ataque.
- La cuantización a 8 bits no está soportada de forma fiable: el autor indica que desvía los scores y rompe el umbral de 0,5, por lo que solo se distribuye fp32.
- El modelo no sustituye a otras capas de seguridad: el autor recomienda combinarlo con separación de privilegios y validación de salidas.
- Un texto normal de validación queda muy cerca del umbral (score 0,4996), lo que puede producir un falso positivo adicional según la precisión numérica del entorno de ejecución.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base sbintuitions/modernbert-ja-130m tiene licencia MIT según la model card, lo que no supone restricciones adicionales conocidas.
- Riesgo de alucinación no aplicable al ser un clasificador, pero sí existe riesgo de falsos negativos en ataques novedosos no representados en el conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiTubuntu/ja-prompt-guard-130m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset de ataques directos citado: Lakera/gandalf_ignore_instructions (referenciado en la model card)
- Dataset de ataques citado: deepset/prompt-injections (referenciado en la model card, nombre parcial en la información disponible)
- No se han encontrado enlaces a papers, blogs, repositorios adicionales ni demos en la información proporcionada.
