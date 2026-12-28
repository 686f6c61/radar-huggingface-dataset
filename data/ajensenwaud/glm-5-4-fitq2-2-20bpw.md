# ajensenwaud/GLM-5.4-FITQ2-2.20bpw

## Resumen

GLM-5.4-FITQ2-2.20bpw es una cuantizacion extrema del modelo GLM-5.4 de Z.ai, publicada por el usuario ajensenwaud en Hugging Face. El pack reduce el modelo original en BF16 a 217 GB de pesos, con una media de 2,20 bits por peso, mediante el formato FITQ 2.0. El objetivo declarado es ejecutar GLM-5.4 en tres NVIDIA DGX Spark, hardware de escritorio con memoria unificada, algo imposible con el modelo en precision completa.

El modelo base es de arquitectura Mixture of Experts (MoE), a juzgar por la distribucion de bits por componente que documenta la model card (expertos gate/up a 2 bits, expertos down a 2,5 bits, capas densas y capa MTP a 4 bits, cabeza de salida a 8 bits). La cuantizacion preserva embeddings, vision, kv_a, kv_b e indexer en su precision original. La ventana de contexto probada es de 128K tokens, con un drafter DFlash2 separado para decodificacion especulativa.

Su relevancia es doble: por un lado, demuestra que un modelo de la clase de GLM-5.4 puede servirse en un cluster de tres DGX Spark con latencias de decodificacion de 25 a 46 tokens por segundo; por otro, documenta de forma inusual la degradacion de calidad frente al BF16 token a token, con perdidas de 86,2% a 93,0% de coincidencia en el token top segun el dominio. Es un pack experimental, con 0 descargas y 0 likes en el momento de la consulta, y requiere un build de TensorFold con soporte para GLM-5.4 que el autor aun no habia publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con capa MTP y componentes de vision, kv_a, kv_b e indexer |
| Parametros totales | No disponible (el pack ocupa 217 GB a 2,20 bits por peso) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (probada; contextos superiores no testeados) |
| Tipos de cuantizacion | FITQ 2.0: expertos gate y up a 2 bits, expertos down a 2,5 bits, capas densas y capa MTP a 4 bits, cabeza de salida a 8 bits; embeddings, vision, kv_a, kv_b e indexer en precision original |
| Idiomas soportados | No disponibles (la model card incluye evaluacion en japones e ingles) |
| Licencia | GLM-5.4 (licencia propia de Z.ai, etiquetada como "other", con fichero LICENSE) |
| Formato de pesos | FITQ 2.0 (requiere TensorFold con soporte para GLM-5.4) |

## Arquitectura y entrenamiento

El modelo base, zai-org/GLM-5.4-BF16, es un transformer MoE de Z.ai que incorpora una capa MTP (multi-token prediction), componentes de vision, atencion con kv_a, kv_b e indexer (atencion dispersa o indexada), y un drafter DFlash2 externo para decodificacion especulativa. La distribucion de bits del pack confirma que los expertos concentran el grueso de los parametros y que estos se cuantizan a 2 y 2,5 bits, mientras que las partes sensibles a la precision (embeddings, vision, estados de KV e indexer) se mantienen como en el original.

Este pack no ha sido entrenado, sino derivado del BF16 mediante FITQ 2.0, un formato de cuantizacion de weights-only disponible en https://github.com/Morrowmake/fitq. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO del modelo base. El autor documenta que el pack se sirve con tres DGX Spark, una peticion simultanea, contexto de 128K, temperatura 1.0, drafter DFlash2 separado y kv_a, kv_b e indexer a 8 bits.

## Capacidades

- Generacion de texto autoregresiva en ingles y japones, con evaluacion especifica en codigo, texto tecnico, japones y Wikipedia.
- Modelo multimodal base: el pack mantiene los componentes de vision en precision original, aunque la entrada de imagen no ha sido testada.
- Codigo: es el dominio con menor degradacion frente al BF16, con un 93,0% de coincidencia en el token top.
- Razonamiento matematico: evaluado con GSM8K en el perfil de velocidad (46,1 tokens por segundo).
- Contexto largo: 128K tokens probados; a 124.000 tokens el rendimiento baja de 29,4 a 25,7 tokens por segundo.
- Decodificacion especulativa mediante drafter DFlash2 separado.
- Tool calling, function calling, uso como agente, thinking mode y soporte de audio: no documentados en la informacion disponible.

## Casos de uso

- Despliegue local de un modelo de gran escala en tres DGX Spark: el pack de 217 GB es la unica forma practica de ejecutar GLM-5.4 en este hardware, y el autor proporciona cifras medidas de velocidad (29,4 tokens por segundo en un set mixto) que permiten planificar una instalacion con una sola peticion simultanea.
- Asistencia sobre documentacion tecnica larga: con 128K de contexto y un 87,3% de coincidencia en tokens top sobre texto tecnico, el pack sirve para consulta y resumen de manuales extensos siempre que se acepte la perdida de calidad frente al BF16.
- Generacion y revision de codigo en un flujo local: con el 93,0% de coincidencia en tokens top y una loss de 1,064 frente a 1,047 del original, es el dominio mas fiable del pack para completar y explicar codigo sin salida a la nube.
- Procesamiento de texto en japones: la evaluacion en japones (87,8% de coincidencia, loss 1,462 frente a 1,436) respalda el uso en tareas de traduccion, resumen o correccion, aunque el pack no declara lista oficial de idiomas.
- Evaluacion de cuantizacion como linea de investigacion: el pack publica la perdida y la coincidencia del token top por dominio frente al BF16, lo que lo convierte en una referencia reproducible para medir el coste de calidad de FITQ 2.0 a 2,20 bits por peso.
- Inferencia aislada por lotes con objetivo de velocidad: el perfil de GSM8K a 46,1 tokens por segundo permite ejecutar conjuntos de problemas matematicos o tareas de respuesta corta en modo sin concurrencia.
- Seleccion de ingredientes para otro pack FITQ: la tabla de bits por componente (expertos, densas, MTP, cabeza de salida) permite reutilizar esa receta para otros modelos o para variantes con mas bits en los expertos.

## Benchmarks y rendimiento

Velocidad, con tres DGX Spark, una peticion simultanea, contexto de 128K, temperatura 1.0, drafter DFlash2 separado y kv_a, kv_b e indexer a 8 bits:

| Prompt | Tokens por segundo |
|---|---|
| Set mixto | 29,4 |
| Set mixto tras 124.000 tokens | 25,7 |
| GSM8K | 46,1 |

Calidad, comparando el pack con el BF16 original token a token en el mismo servidor:

| Texto | Mismo token top | Loss original | Loss del pack |
|---|---|---|---|
| Codigo | 93,0% | 1,047 | 1,064 |
| Texto tecnico | 87,3% | 2,074 | 2,089 |
| Japones | 87,8% | 1,436 | 1,462 |
| Wikipedia | 86,2% | 0,248 | 0,515 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K en exactitud) en la informacion disponible.

## Requisitos de hardware

- Memoria: 217 GB de pesos en disco o memoria; requiere tres NVIDIA DGX Spark, segun la model card.
- GPU recomendadas: tres DGX Spark como configuracion de referencia. No hay datos para A100, H100, RTX 4090 ni otras GPU.
- GPU de consumo: no cabe en una GPU de consumo individual, dado el tamano de 217 GB.
- Software de despliegue: TensorFold con soporte para GLM-5.4 (build no publicado en el momento de la consulta), mas el drafter DFlash2 separado.
- Latencia y throughput: 29,4 tokens por segundo en set mixto, 25,7 tras 124.000 tokens y 46,1 en GSM8K, con una sola peticion concurrente. No hay datos de latencia de primera token ni de concurrencia con varias peticiones.
- Componentes auxiliares: kv_a, kv_b e indexer cargados a 8 bits en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-FITQ2-2.20bpw | No disponible (217 GB a 2,20 bits por peso) | 128K probados | 93,0% de coincidencia en codigo frente al BF16; 29,4 tok/s en tres DGX Spark | GLM-5.4 (other) | Pack experimental, 0 descargas, requiere TensorFold con soporte GLM-5.4 |
| zai-org/GLM-5.4-BF16 | No disponible | No disponible | Referencia de calidad (loss 1,047 en codigo, 0,248 en Wikipedia) | GLM-5.4 (other) | Modelo base oficial |
| No disponible | - | - | - | - | - |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El pack es experimental: no declara lista de idiomas, no tiene parametros totales ni activos documentados y registra 0 descargas y 0 likes en el momento de la consulta.
- La entrada de imagen no ha sido testada, pese a que los componentes de vision se conservan en precision original.
- Los contextos superiores a 128K no han sido probados.
- La calidad decae de forma notable en Wikipedia: el 86,2% de coincidencia en tokens top y una loss de 0,515 frente a 0,248 del original, mas del doble, lo que sugiere degradacion en texto enciclopedico.
- La comparacion de calidad es token a token frente al BF16 en ingles y japones, sin exactitud de benchmarks; no permite afirmar niveles de MMLU o HumanEval.
- El rendimiento medido es con una unica peticion simultanea; no hay datos de concurrencia, latencia de primera token ni throughput agregado.
- Requiere un build de TensorFold con soporte para GLM-5.4 que el autor indico que enlazaria cuando lo publicase; no hay receta reproducida en la informacion disponible.
- La licencia es la de GLM-5.4 de Z.ai (etiquetada "other"), con restricciones que deben revisarse en el fichero LICENSE antes de cualquier uso comercial. El modelo base es de Z.ai, no del autor del pack.
- Las respuestas de referencia para japones y Wikipedia las proporciono un tercero (Bizuayeu), por lo que la evaluacion no es completamente independiente.
- No hay informacion sobre sesgos del modelo base, riesgo de alucinacion, tool calling ni uso como agente.

## Enlaces

- Hugging Face del pack: https://huggingface.co/ajensenwaud/GLM-5.4-FITQ2-2.20bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Formato FITQ 2.0: https://github.com/Morrowmake/fitq
- Licencia GLM-5.4: fichero LICENSE en el repositorio del pack
- Repositorio de TensorFold: no disponible en la informacion proporcionada
- Drafter DFlash2: no disponible en la informacion proporcionada
