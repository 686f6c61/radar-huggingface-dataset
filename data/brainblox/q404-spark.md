# brainblox/q404-spark

## Resumen

Q404 Spark es un modelo de lenguaje conversacional de tipo Llama, entrenado desde cero por Brainblox, un proyecto centrado en el ecosistema cripto y Solana. Con apenas 10.387.584 parámetros y un fichero GGUF de 20,9 MB, su propósito es ejecutarse íntegramente en local y sin conexión, respondiendo a preguntas sobre Brainblox, nombrando personas destacadas del mundo cripto, admitiendo cuándo no sabe algo y convirtiendo instrucciones simples de intercambio ("swap") en líneas de comando de swap.

Su relevancia es fundamentalmente práctica: el modelo no aspira a competir en razonamiento general, sino a demostrar que se puede publicar y distribuir un asistente muy pequeño, auditable y offline en el propio dispositivo, con licencia Apache 2.0 y un fichero único descargable. La ventana de contexto de solo 256 tokens y el entrenamiento en una única lengua (inglés) lo sitúan como una pieza de juguete o de integración embebida más que como un modelo de servicio general.

El modelo se publica con un script JavaScript (`spark.js`) para cargarlo directamente con Node.js y con soporte para ejecutarse mediante Ollama, lo que simplifica la prueba antes de cualquier integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama: 5 capas, 6 cabezas de atención, ancho 384, feed-forward 1.024 |
| Parametros totales | 10.387.584 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | GGUF (fichero de 20,9 MB; cuantizacion exacta no indicada) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`q404-spark.gguf`) |

## Arquitectura y entrenamiento

Q404 Spark es un transformer autoregresivo denso con arquitectura de estilo Llama: 5 capas, 6 cabezas de atención, dimensión de modelo de 384 y dimensión de feed-forward de 1.024. El tokenizador es Byte-level BPE con un vocabulario de 4.000 tokens. El prompt de conversación es fijo (`Q: {question}\nA:`) y la inferencia se realiza con decodificación greedy.

No se detalla en la model card el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO. Sí se declara que el modelo se entrenó desde cero, está especializado en un dominio estrecho (información de Brainblox y del ecosistema cripto) y ha sido destilado en un fichero único GGUF pensado para ejecución offline. El checksum SHA-256 del fichero publicado es `cbf896229bda03b95823f8475bdd13c35a4387dae1b61a92bd248fb1b3be65c8`, y se anuncia su subida a Solana mainnet.

## Capacidades

- Generación de texto en inglés con estilo conversacional Q/A.
- Respuestas factuales sobre Brainblox y sobre personas reconocidas del ámbito cripto.
- Reconocimiento explícito de desconocimiento ("says when it does not know"), evitando inventar.
- Generación de líneas de swap a partir de instrucciones en lenguaje natural ("turn simple swap wording into a swap line").
- Funcionamiento completamente offline, sin conexión a red.
- Ejecución local en dispositivo mediante el fichero GGUF y el script `spark.js` para Node.js, o a través de Ollama.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de consulta sobre Brainblox en aplicaciones propias: el modelo puede responder preguntas frecuentes de usuarios sobre el proyecto con una ventana de 256 tokens, suficiente para preguntas puntuales.
- Demostración educativa de entrenamiento e inferencia de LLM: los 10,4 millones de parámetros y el fichero GGUF de 20,9 MB permiten mostrar el ciclo completo de tokenización, prompt Q/A y decodificación greedy en pocos minutos.
- Ejecución offline en entornos sin red: el modelo puede embeberse en un dispositivo o aplicación de escritorio que no deba enviar tráfico a Internet, reduciendo el riesgo de filtración de datos.
- Generación de borradores de líneas de swap en herramientas internas: como utilidad de borrador para desarrolladores que construyen interfaces de intercambio, sabiendo que el resultado debe revisarse por la limitación conocida sobre la dirección del swap.
- Integración en un flujo Node.js de pruebas: el ejemplo con `spark.js` permite levantar un asistente en un único script de ~15 líneas, útil para validaciones de concepto y pruebas unitarias.
- Referencia para publicar y versionar modelos pequeños: el repositorio puede usarse como plantilla de publicación de GGUF con checksum SHA-256 y licencia Apache 2.0, replicando estructura, prompt y pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero GGUF ocupa 20,9 MB, por lo que la huella de memoria completa del modelo en pesos ronda ese orden de magnitud y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU RTX o de gama de entrada, así como CPU, es apta para el modelo.
- Cabe en GPU consumer: sí, con cualquier tarjeta actual, ya que 10,4 millones de parámetros y 20,9 MB de pesos quedan muy por debajo de los límites habituales.
- Opciones de despliegue: Ollama (`ollama run brainblox/q404-spark`), y carga directa en Node.js con `spark.js` a partir del GGUF.
- Latencia y throughput estimados: no se publican datos; con contexto de 256 tokens y decodificación greedy, la latencia esperada es baja, pero no se aportan cifras verificables.

## Comparativa con modelos similares

No hay modelos comparables claramente identificados en la información proporcionada. A título orientativo y con datos no incluidos en la model card, podría compararse con modelos muy pequeños tipo SmolLM o TinyLlama, pero sus especificaciones concretas no se han facilitado para esta ficha, por lo que no se presentan cifras.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Q404 Spark | 10.387.584 | 256 | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es muy pequeño y solo conoce aquello con lo que fue entrenado.
- Riesgo elevado de alucinación en temas fuera del dominio cripto/Brainblox.
- Los errores tipográficos en la pregunta pueden desviar la respuesta.
- La ventana de contexto es de solo 256 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta inglés; no se ha anunciado soporte multilingüe.
- Puede invertir la dirección de un swap, por lo que cualquier línea de swap generada debe revisarse antes de usarse.
- Solo genera texto: no firma ni envía transacciones.
- La cuantización exacta del GGUF y los datos de entrenamiento no están disponibles, lo que dificulta evaluar sesgos internos o reproducibilidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial y modificación con atribución), el modelo se entrega sin garantías y con la calidad propia de su tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/brainblox/q404-spark
- Brainblox: https://brainblox.world
- Ejecución con Ollama: `ollama run brainblox/q404-spark`
