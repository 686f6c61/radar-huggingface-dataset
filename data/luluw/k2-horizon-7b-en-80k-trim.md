# luluw/K2-Horizon-7B-en-80k-trim

## Resumen

K2-Horizon-7B-en-80k-trim es una derivación con vocabulario recortado del modelo denso IFM/K2-Horizon-7B, publicada por el usuario luluw en Hugging Face. No se trata de un nuevo preentrenamiento ni de un fine-tuning: conserva la arquitectura y los pesos entrenados del modelo base, pero reduce el vocabulario del tokenizer de 250.624 a 81.920 entradas y recorta en consecuencia las dimensiones de las matrices de embedding y de la proyección de salida. El resultado es un modelo de 7.617.155.072 parámetros (~7,62B) frente a los ~9,00B del original, es decir, unos 864 millones de parámetros menos (aproximadamente un 17,07% de reducción).

La motivación del recorte es la eficiencia de memoria, no la velocidad de generación. Al reducir el tamaño de las matrices dependientes del vocabulario se disminuye el peso del checkpoint y el uso de VRAM asociado a esas capas, pero el coste computacional de las capas transformer no cambia y no cabe esperar un aumento del throughput por tokens por segundo atribuible únicamente a este recorte. La selección de tokens retenidos prioriza inglés, lenguajes de programación (Python, Shell, SQL, JSON, YAML, Markdown), notación matemática y LaTeX, y caracteres técnicos como operadores ASCII, letras griegas, flechas y caracteres de dibujo de cajas.

El modelo está pensado para chat y generación de texto en inglés, ingeniería de software y razonamiento matemático. Se distribuye con licencia Apache 2.0 y formato safetensors, y mantiene intactos los tokens especiales, de chat, de razonamiento y de tool-calling, así como la plantilla de chat del modelo base. Es relevante para quienes despliegan K2-Horizon-7B en entornos con restricciones de memoria y trabajan exclusivamente en inglés y código, aunque conviene tener presente que no es un sustituto multilingüe del tokenizer original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia K2-Horizon, `k2_horizon`) |
| Parametros totales | 7.617.155.072 (~7,62B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16 en el repo) |
| Idiomas soportados | Ingles (prioritario); cobertura secundaria de codigo y notacion matematica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `trust_remote_code=True`) |
| Vocabulario del tokenizer | 81.920 tokens (original: 250.624) |
| Parametros eliminados | 863.764.480 (~864M, ~17,07%) |
| Tamano del repo | 15,2 GB |
| Tipo de tokenizer | BPE byte-level podado (vocabulario y reglas de merge) |
| Modelo base | IFM/K2-Horizon-7B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del K2-Horizon-7B original: un transformer denso con el código de modelado propio de la familia (`custom_code`, `trust_remote_code=True`). Esta derivación no altera las capas transformer ni reentrena pesos; únicamente modifica el tokenizer y las dimensiones dependientes del vocabulario. El tokenizer resultante es un BPE byte-level podado en el que se han eliminado tanto entradas de vocabulario como reglas de merge; el texto que contiene tokens eliminados se representa con piezas retenidas más pequeñas y el tokenizer no introduce un token `<unk>` para esos casos.

Las filas de la matriz de embedding correspondientes a los tokens retenidos se copiaron directamente de la matriz entrenada original, y las filas equivalentes de `lm_head` se copiaron igualmente cuando los embeddings de salida no están atados. Estas filas no se reentrenaron durante el procedimiento de recorte. La selección de tokens retenidos se guió por una mezcla de datos concreta: inglés (0,4), Python (0,1), código multilingüe (0,1), instrucciones de código (0,05), razonamiento sobre código (0,1), código de Stack (0,05), código local (0,07), MetaMathQA (0,04), OpenR1-Math (0,06) y chat (0,05). Las fuentes incluyen FineWeb-2 English, CodeParrot Python, Magicoder, CodeFeedback, OpenCodeReasoning, MetaMathQA, OpenR1-Math-220k y ejemplos de chat. Los detalles de preentrenamiento y midtraining del modelo base (número de tokens, composición exacta del dataset, uso de RLHF/DPO) no se detallan en la información disponible para esta derivación.

## Capacidades

- Generación de texto y conversación en inglés, con plantilla de chat idéntica a la del modelo base.
- Razonamiento matemático, incluyendo notación LaTeX, operadores ASCII y caracteres griegos, gracias a la retención prioritaria de estos tokens.
- Generación y razonamiento sobre código en Python, Shell, SQL, JSON, YAML y Markdown.
- Modo de razonamiento con `reasoning_effort="high"`, heredado de las prácticas recomendadas del modelo base.
- Soporte de tool calling / function calling: se conservan los tokens especiales de llamada a herramientas y los parsers de razonamiento y tool-call del modelo original.
- Soporte de tokens de razonamiento y thinking (etiquetas think) preservados del modelo base.
- Capacidades multilingües limitadas: el vocabulario está centrado en inglés; lenguas con alfabetos no latinos (CJK, cirílico, árabe, índicas, tailandés, hebreo) no están priorizadas.

## Casos de uso

- Asistencia de programación en producción: el modelo puede generar y razonar sobre código Python, Shell y SQL, y su soporte de tool calling permite integrarlo en pipelines de CI/CD o en asistentes de revisión de código que invocan herramientas externas.
- Generación de documentación técnica y Markdown: la retención de tokens de Markdown, JSON y YAML lo hace adecuado para producir README, esquemas de configuración y documentación estructurada en inglés.
- Razonamiento matemático y resolución de problemas: con vocabulario orientado a LaTeX y notación matemática, sirve para tareas de matemáticas paso a paso y para generar explicaciones con fórmulas.
- Chat de atención al cliente en inglés: la plantilla de chat y el modo de razonamiento permiten conversaciones multi-turno; la ventana de contexto efectiva debe confirmarse contra el modelo base, ya que no se especifica en esta ficha.
- Agentes multi-paso con herramientas: los tokens de tool-call y los parsers conservados permiten construir agentes que alternan razonamiento y llamadas a funciones dentro de un mismo flujo.
- Despliegue con restricciones de memoria: al recortar ~864M de parámetros dependientes del vocabulario, el checkpoint pesa menos y ocupa menos VRAM en las capas de embedding y salida, lo que resulta útil en entornos donde el margen de memoria es ajustado y el uso es exclusivamente inglés y código.
- Extracción y transformación de datos estructurados: la cobertura de JSON, YAML y SQL facilita tareas de parsing, generación de consultas y conversión de formatos en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos, y esta ficha no estima valores no publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo denso de ~7,62B en bfloat16 requiere del orden de 15-16 GB solo para pesos, a lo que hay que sumar caché KV y overhead del framework; en cuantización de 8 bits o 4 bits el requisito baja sustancialmente, pero no se documentan cuantizaciones oficiales para esta derivación.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10G, L4 con cuantización) y en A100/H100 para despliegues en bfloat16 con contexto largo.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bfloat16 con margen limitado, y con más holgura en cuantización de 8 o 4 bits; no confirmado oficialmente.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada. Otros frameworks (vLLM, TGI, llama.cpp, Ollama) no se mencionan en la información disponible y requerirían verificar compatibilidad con el código custom y con el vocabulario recortado.
- Latencia y throughput: no disponibles. El autor advierte explícitamente que el recorte de vocabulario no acelera la generación por sí mismo; el rendimiento depende de hardware, framework, longitud de secuencia, precisión y configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| luluw/K2-Horizon-7B-en-80k-trim | ~7,62B (denso) | No disponible | Apache 2.0 | Derivacion con vocabulario recortado a 81.920 tokens; enfoque ingles/codigo/matematicas |
| IFM/K2-Horizon-7B (base) | ~9,00B (denso) | No disponible | Apache 2.0 (segun esta derivacion) | Vocabulario completo de 250.624 tokens; soporta assets auxiliares como drafters de decodificacion especulativa |
| Otros modelos densos de ~7-8B | No disponible | No disponible | No disponible | No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada |

No se dispone de datos de rendimiento comparado entre esta derivación y el modelo base ni con alternativas de la misma categoría, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El recorte de vocabulario no acelera la generación: reduce memoria asociada a embeddings y proyección de salida, pero no el coste de las capas transformer.
- Los assets construidos para el vocabulario original de 250.624 tokens (drafters de decodificación especulativa, checkpoints UNO/DSpark u otros auxiliares) no son compatibles con esta variante de 81.920 tokens sin un mapeo de tokens y dimensiones coincidente.
- Los parsers de razonamiento y tool-call operan sobre cadenas de tokens; aunque la plantilla de chat y las cadenas se conservan, debe verificarse la compatibilidad con el framework y la versión exacta de despliegue.
- El texto en lenguas no priorizadas (CJK, cirílico, árabe, índicas, tailandés, hebreo) puede representarse con bytes crudos y piezas más pequeñas, generando secuencias más largas y posiblemente peor calidad; no es un sustituto multilingüe del tokenizer original.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fidelidad para esta derivación.
- Sesgos conocidos: no documentados en la información disponible; al estar orientado al inglés, puede reflejar sesgos del corpus angloparlante del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base IFM/K2-Horizon-7B y de los datasets empleados en la selección de tokens.
- La model card está truncada en la información proporcionada, por lo que podrían existir advertencias adicionales no recogidas aquí.
- Uso previsto restringido a inglés, código y matemáticas; el rendimiento en otros dominios no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luluw/K2-Horizon-7B-en-80k-trim
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Código de entrenamiento: https://github.com/ifm-ai/xllm
- Código de evaluación: https://github.com/ifm-ai/Eval360
- Navegador de datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
