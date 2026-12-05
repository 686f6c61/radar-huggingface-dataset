# luluw/K2-Horizon-3.7B-en-80k-trim

## Resumen

K2-Horizon-3.7B-en-80k-trim es una edición derivada del modelo denso K2-Horizon-3.7B de IFM, publicada por el usuario luluw. No es un nuevo preentrenamiento ni un checkpoint afinado: se trata de una versión con el vocabulario del tokenizador recortado de 250.624 a 81.920 entradas, priorizando inglés, lenguajes de programación, notación matemática y contenido técnico. La arquitectura y los pesos entrenados del modelo original se conservan; solo se reducen las dimensiones de embedding y de proyección de salida asociadas al vocabulario, lo que rebaja el recuento total de parámetros de 5.058.255.360 a 4.194.490.880 (un 17,07 % menos).

El objetivo declarado es la eficiencia de memoria, no la velocidad de generación: al recortar el vocabulario disminuyen los parámetros dependientes del mismo, pero no el coste computacional de las capas transformer ni el tiempo por token. La selección de tokens retenidos se hizo con una mezcla ponderada de datos de inglés (FineWeb-2), código (CodeParrot, Magicoder, CodeFeedback, OpenCodeReasoning) y matemáticas (MetaMathQA, OpenR1-Math-220k), además de ejemplos de chat.

Es relevante para quienes despliegan el modelo base en entornos con restricciones de VRAM y trabajan exclusivamente en inglés técnico, ya que reduce el tamaño del repositorio a 8,4 GB y el peso de las matrices de embedding, a costa de perder cobertura multilingüe. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia K2-Horizon), con decodificación especulativa compatible en el modelo base |
| Parametros totales | 4.194.490.880 (~4,19 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estándar, pero no se documentan formatos oficiales) |
| Idiomas soportados | en (inglés), con prioridad en código y notación matemática; otras lenguas no priorizadas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo subyacente, IFM/K2-Horizon-3.7B, es un transformer denso de la familia K2-Horizon, designado por el autor original como modelo de núcleo de 3,7 B (la cifra de 4,19 B de esta edición corresponde al recuento real de parámetros en los ficheros safetensors, que incluye las matrices de embedding y de salida). La model card menciona soporte de decodificación especulativa mediante drafters, así como checkpoints auxiliares UNO/DSpark, lo que indica que el ecosistema original contempla aceleración de inferencia, aunque esos activos no son compatibles con esta variante de vocabulario.

Esta edición no reentrena pesos: copia las filas de la matriz de embedding y de `lm_head` correspondientes a los tokens retenidos desde el modelo original. El tokenizador es un BPE a nivel de byte podado, en el que se eliminan tanto entradas de vocabulario como reglas de merge; el texto con tokens eliminados se representa con piezas más pequeñas retenidas y no se introduce un token `<unk>`. La mezcla usada para seleccionar los tokens conservados fue: inglés 0,40; Python 0,10; código multilingüe 0,10; instrucciones de código 0,05; razonamiento sobre código 0,10; stack de código 0,05; código local 0,07; MetaMath 0,04; OpenR1-Math 0,06; y chat 0,05. Se conservan los tokens especiales, de chat, de razonamiento (etiquetas think) y de llamada a herramientas, y la plantilla de chat no cambia.

## Capacidades

- Generación de texto y conversación en inglés con plantilla de chat intacta.
- Razonamiento explícito con modo de pensamiento (etiquetas think) y parámetro `reasoning_effort="high"` heredado del modelo base.
- Generación de código en Python y Shell, con soporte de SQL, JSON, YAML y Markdown en el vocabulario retenido.
- Razonamiento matemático, notación LaTeX, operadores ASCII y caracteres griegos.
- Llamada a herramientas (tool calling / function calling): se conservan los tokens de llamada a herramientas y los parsers del modelo base operan sobre cadenas de tokens.
- Razonamiento multi-paso y uso en agentes, sujeto a la compatibilidad de los parsers con el framework de servicio.
- Capacidades multilingües limitadas: fuera del inglés, el texto puede representarse con bytes crudos y piezas más pequeñas, con secuencias más largas y calidad potencialmente degradada.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistencia de programación en producción: el vocabulario retenido cubre Python, Shell, SQL, JSON y YAML, por lo que el modelo puede integrarse en pipelines de revisión de código y generación de parches con una huella de embedding menor que la del modelo original.
- Razonamiento matemático y generación de LaTeX: útil para herramientas educativas o de documentación técnica que necesiten resolver problemas y producir fórmulas, gracias a la retención de notación matemática y caracteres griegos.
- Chat de atención al cliente en inglés: la plantilla de chat y los tokens especiales se conservan, lo que permite conversaciones multi-turno; el contexto máximo debe confirmarse con el modelo base, ya que no se documenta aquí.
- Agentes con tool calling: los tokens de llamada a herramientas están presentes y el modelo base define parsers de razonamiento y de herramientas, lo que habilita flujos de agente con verificación de compatibilidad del framework de servicio.
- Despliegue en entornos con VRAM ajustada: al reducir el repositorio a 8,4 GB y recortar las matrices de embedding, encaja mejor en GPUs de consumo que la versión de 250.624 tokens, siempre que el uso sea en inglés técnico.
- Generación de documentación técnica y Markdown: el vocabulario prioriza Markdown y contenido técnico, lo que resulta adecuado para resúmenes de repositorios, changelogs y guías.
- Prototipado de investigación sobre poda de vocabulario: sirve como caso de estudio reproducible de recorte de tokenizador con conservación de pesos, útil para experimentos de eficiencia de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV; el contexto no está documentado, por lo que la VRAM total depende de la longitud de secuencia.
- En cuantización de 8 bits, los pesos bajarían a unos 4,2 GB; en 4 bits, a unos 2,1 GB, aunque no se documentan cuantizaciones oficiales para esta variante.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para bfloat16 con margen; GPUs de 12-16 GB solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 sin cuantizar y en GPUs de 12-16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado del modelo); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura y deben validarse, especialmente por la incompatibilidad de activos auxiliares con el vocabulario original.
- Latencia y throughput: no disponibles; el autor advierte explícitamente que el recorte de vocabulario no acelera la generación por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Notas |
|---|---|---|---|---|---|
| K2-Horizon-3.7B-en-80k-trim (este) | 4,19 B | no disponible | 81.920 | Apache 2.0 | Derivado con vocabulario recortado, solo inglés técnico |
| IFM/K2-Horizon-3.7B (base) | 5,06 B | no disponible | 250.624 | Apache 2.0 | Modelo original, cobertura multilingüe y activos auxiliares compatibles |
| Alternativas de ~4 B densos (p. ej. Qwen, Llama) | ~4 B | no disponible | variable | variable | No se dispone de datos de rendimiento comparables en la información proporcionada |

La comparación de rendimiento con modelos de la misma categoría no está disponible, ya que no se han publicado benchmarks de esta variante ni del modelo base en la información consultada.

## Limitaciones y advertencias

- Los activos construidos para el vocabulario original de 250.624 tokens (drafters de decodificación especulativa, checkpoints UNO/DSpark) no deben asumirse compatibles con esta variante de 81.920 tokens; requieren dimensiones de vocabulario y mapeos de tokens coincidentes.
- La compatibilidad de los parsers de razonamiento y de llamada a herramientas debe verificarse con la versión exacta del framework de servicio, aunque la plantilla de chat y las cadenas de tokens se conserven.
- El recorte de vocabulario no acelera la generación ni reduce el coste de las capas transformer; solo ahorra memoria en las matrices dependientes del vocabulario.
- Idiomas no ingleses (CJK, cirílico, árabe, índicas, tailandés, hebreo) no están priorizados: el texto puede codificarse con bytes crudos, con secuencias más largas y posible pérdida de calidad.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible; deben asumirse los del modelo base.
- No se documenta la longitud de contexto soportada, lo que impide planificar despliegues con secuencias largas sin verificación previa.
- El modelo no es un sustituto multilingüe del tokenizador original y su uso previsto es inglés, código y matemáticas.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre los datos de entrenamiento y su procedencia recae en el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luluw/K2-Horizon-3.7B-en-80k-trim
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Código de entrenamiento: https://github.com/ifm-ai/xllm
- Código de evaluación: https://github.com/ifm-ai/Eval360
- Navegador de datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
