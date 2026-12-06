# MirMueezAkhtar/aegis-deberta-injection-fp16

## Resumen

Aegis-deberta-injection-fp16 es una conversión a fp16 del export ONNX del clasificador de prompt injection protectai/deberta-v3-base-prompt-injection-v2, publicada por MirMueezAkhtar para el gateway AegisAI. El objetivo es puramente de despliegue: reducir el peso del artefacto de 739 MB a 370 MB para que quepa en una función serverless, manteniendo las entradas y salidas en float32 para no degradar la decisión del clasificador. No se trata de un modelo nuevo ni de un reentrenamiento, sino de una optimización de empaquetado sobre un modelo base ya existente.

El modelo base es DeBERTa-v3-base, un transformer encoder de tipo BERT-like desarrollado originalmente por Microsoft, adaptado por Protect AI para la tarea de clasificación binaria de prompt injection. La ficha del modelo base no proporciona el número exacto de parámetros, aunque DeBERTa-v3-base se sitúa habitualmente en torno a 184 millones. El contexto máximo tampoco se especifica en la información disponible.

Su relevancia actual es operativa: los clasificadores de prompt injection se han convertido en un componente estándar de las pasarelas de LLM, y el coste de memoria y el tamaño del artefacto determinan si el filtro puede desplegarse en el borde o en entornos serverless con límites estrictos de paquete. Esta conversión demuestra que es posible reducir a la mitad el tamaño sin cambiar ninguna decisión a un umbral de 0,90 sobre un conjunto de evaluación de 407 prompts etiquetados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder), exportado a ONNX |
| Parámetros totales | no disponible (el modelo base DeBERTa-v3-base ronda los 184 M, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (pesos); entradas y salidas en float32; operadores Cast, Range, Where, Equal, Expand y ConstantOfShape en float32 |
| Idiomas soportados | no disponible (la evaluación incluye prompts en inglés, inglés artesanal y urdu) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp16) |

## Arquitectura y entrenamiento

El modelo es una conversión de precisión, no un entrenamiento. La arquitectura subyacente es DeBERTa-v3-base, un transformer encoder con atención desacoplada y embeddings de posición relativos, adaptado por Protect AI como clasificador binario de prompt injection. La conversión a fp16 se aplicó sobre el export ONNX del modelo base, con la precaución explícita de mantener en float32 los operadores sensibles a la precisión (Cast, Range, Where, Equal, Expand y ConstantOfShape) y las entradas y salidas del grafo. Esta decisión de diseño evita los errores de redondeo que suelen aparecer al cuantizar operadores de control de forma y comparación.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo ajuste fino con RLHF o DPO; esos detalles corresponden al modelo base y no se recogen en la información proporcionada. La única validación reportada es una evaluación sobre 407 prompts etiquetados de AegisAI (split de test de deepset, prompts artesanales en inglés y en urdu), en la que todas las decisiones con umbral 0,90 coincidieron con el modelo original y la mayor diferencia de puntuación fue de 0,0125.

## Capacidades

- Clasificación binaria de texto para detectar intentos de prompt injection en entradas de usuario.
- Salida de puntuaciones de probabilidad compatibles con umbrales de decisión configurables (la validación se hizo a 0,90).
- Inferencia ONNX con pesos fp16, apta para entornos con memoria limitada.
- Evaluación multilingüe parcial: el conjunto de validación incluye inglés y urdu.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente; es exclusivamente un clasificador.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtro de entrada en una pasarela de LLM: el clasificador se ejecuta antes de enviar el prompt al modelo generativo y bloquea entradas con puntuación superior al umbral, con un coste de memoria de 370 MB que permite alojarlo junto al resto de la pasarela.
- Despliegue en funciones serverless: el tamaño reducido del artefacto ONNX encaja en límites de paquete habituales de plataformas serverless, donde el export original de 739 MB no cabría.
- Moderación de chat en aplicaciones de atención al cliente: se puede clasificar cada turno del usuario en tiempo de ejecución y derivar a revisión humana los casos sospechosos.
- Protección de pipelines RAG: clasificar la consulta del usuario antes de la recuperación evita que instrucciones maliciosas manipulen el contexto recuperado o el prompt del sistema.
- Evaluación de seguridad en CI/CD: ejecutar el clasificador sobre un corpus de prompts de prueba en cada despliegue para detectar regresiones en la política de filtrado.
- Filtrado en el borde o en dispositivos con recursos limitados: la versión fp16 permite ejecutar la clasificación en entornos con poca memoria sin depender de un servicio externo.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| 407 prompts etiquetados de AegisAI (deepset test split, inglés artesanal, urdu) | Coincidencia de decisión a umbral 0,90 | 100 % respecto al modelo original |
| Mismo conjunto | Diferencia máxima de puntuación | 0,0125 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ONNX ocupa 370 MB en disco, por lo que la huella en memoria es del orden de unos cientos de MB.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; para un encoder de este tamaño basta una T4, L4 o incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de memoria libre, y también en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración en pasarelas propias como AegisAI; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño del artefacto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aegis-deberta-injection-fp16 | DeBERTa-v3-base, ONNX fp16 | 370 MB | Apache-2.0 | ONNX | Conversión fp16 del modelo de Protect AI |
| protectai/deberta-v3-base-prompt-injection-v2 | DeBERTa-v3-base | 739 MB (export ONNX de referencia) | Apache-2.0 | safetensors / ONNX | Modelo base, sin cuantizar |
| Clasificadores de prompt injection alternativos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un clasificador binario: no genera texto ni razona; su única salida es una puntuación de inyección.
- La validación se limita a 407 prompts y a tres tipos de contenido (deepset test split, inglés artesanal y urdu); no hay evidencia publicada sobre su comportamiento en otros idiomas o dominios.
- El umbral de 0,90 es el usado en la evaluación; otros umbrales pueden producir decisiones distintas a las del modelo original.
- La conversión fp16 mantiene ciertos operadores en float32, pero no se documenta una comparación exhaustiva frente al modelo original más allá del conjunto de 407 prompts.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier clasificador de seguridad; conviene combinarlo con otras capas de defensa.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0, que permite uso comercial con atribución; conviene revisar las condiciones del modelo base de Protect AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MirMueezAkhtar/aegis-deberta-injection-fp16
- Modelo base: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
