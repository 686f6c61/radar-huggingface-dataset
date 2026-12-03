# BiteCloud/qmd-query-expansion-vh-1.7B-gguf

## Resumen

QMD Query Expansion VH 1.7B es un modelo de expansion de consultas (query expansion) para el motor de busqueda hibrida QMD, desarrollado por BiteCloud. Su funcion es tomar una consulta de busqueda del usuario y generar una o dos consultas reescritas (etiqueta `vec:`) junto con un pasaje hipotetico (etiqueta `hyde:`), que se embeben y se usan en la recuperacion junto a la consulta original para encontrar documentos redactados con vocabulario distinto al de la consulta.

Tecnicamente es un fine-tune LoRA de Qwen/Qwen3-1.7B (1.720.574.976 parametros), distribuido en formato GGUF y con licencia Apache 2.0. Comparte base y tamano con el modelo de expansion por defecto de QMD (tobil/qmd-query-expansion-1.7B), lo que permite comparaciones directas, pero no es un reemplazo directo: usa un prompt y un formato de salida distintos y requiere un contrato de servicio especifico.

Su relevancia radica en que la seleccion de los objetivos de entrenamiento se hizo por recuperacion medida (de 6.223 consultas de partida se retuvieron 1.017 solo porque mejoraban la recuperacion), y en que el modelo elimina las lineas de palabras clave (`lex:`) presentes en el modelo por defecto, que segun sus ablaciones no aportaban a la busqueda hibrida. El resultado es una mejora de Recall@30 y nDCG@10 frente al modelo por defecto en los cinco benchmarks evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), fine-tune LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (recomendada), F16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros, y se obtiene mediante un fine-tune LoRA orientado a una tarea generativa concreta: producir un pasaje hipotetico y una o dos reescrituras de la consulta en un formato fijo. La model card no detalla la composicion del dataset base de Qwen3 ni el numero de tokens de entrenamiento del fine-tune.

La innovacion principal esta en la construccion del conjunto de entrenamiento: se partio de 6.223 consultas y solo se retuvieron 1.017 objetivos, cada uno porque mejoraba de forma medible la recuperacion de su consulta. Ademas, se eliminaron las lineas de palabras clave (`lex:`) que emite el modelo por defecto, ya que las ablaciones mostraron que suprimirlas sube el nDCG@10 en 1,4 pp sin reranker y que las lineas de palabras clave escritas por el modelo profesor tampoco mejoraban la recuperacion hibrida. El modelo no emite lineas `lex:`. El prompt implicito y la cuantizacion Q4_K_M cuestan aproximadamente 1 pp de nDCG@10 en FiQA, por lo que el contrato de servicio publicado excluye ambos.

## Capacidades

- Generacion de un pasaje hipotetico (etiqueta `hyde:`) de tipo documental, con una longitud mediana de 109 palabras frente a las 21 del modelo por defecto.
- Generacion de una o dos consultas reescritas (etiqueta `vec:`) para busqueda vectorial.
- Redaccion de pasajes sin plantilla fija: 0 % de pasajes que reformulan la consulta con una plantilla fija, frente al 54 % del modelo por defecto.
- Especializacion en expansion de consultas para recuperacion de informacion; no esta orientado a generacion de texto general.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Busqueda hibrida en produccion: el modelo se integra en la ruta de recuperacion de QMD para generar pasajes y reescrituras que se embeben junto a la consulta original, mejorando el recall en documentos con vocabulario distinto; requiere aplicar el contrato de servicio del fork de QMD.
- Recuperacion sobre dominios financieros: en FiQA eleva Recall@30 de 0,624 a 0,656 (+3,2 pp), por lo que es adecuado para buscadores de contenido financiero y de inversion.
- Busqueda en documentacion cientifica: en SciFact mantiene Recall@30 en 0,939 y mejora nDCG@10 sin reranker en 5,5 pp frente al modelo por defecto, util para motores de literatura academica.
- Foros tecnicos y de soporte (CQADupStack): mejora Recall@30 en Android (+1,3 pp) y Webmasters (+2,6 pp), aplicable a buscadores internos de comunidades tecnicas.
- Busqueda sobre contenido reciente (FreshStack): con +5,3 pp de Recall@30 en un conjunto retenido, adecuado para escenarios donde la consulta y los documentos usan registros linguisticos distintos.
- Recuperacion sin reranker: cuando el coste de un reranker es prohibitivo, el modelo mejora nDCG@10 en 3,3 pp en FiQA y 3,2 pp en FreshStack frente al modelo por defecto, por lo que es una opcion para pipelines de baja latencia.
- Recuperacion de documentos ausentes: en 61 de las 433 consultas sin resultado relevante en el top 30, el modelo pasa a encontrar al menos un documento relevante, util para reducir busquedas fallidas.

## Benchmarks y rendimiento

Recall@30 en la ruta de busqueda estandar de QMD (recuperacion hibrida con reranker):

| Benchmark | Consultas | Sin expansion | Este modelo | Cambio |
|---|---|---|---|---|
| FiQA | 648 | 0,624 | 0,656 | +3,2 pp |
| SciFact | 300 | 0,936 | 0,939 | +0,3 pp |
| CQADupStack Android | 699 | 0,757 | 0,770 | +1,3 pp |
| CQADupStack Webmasters † | 506 | 0,673 | 0,699 | +2,6 pp |
| FreshStack † | 100 | 0,342 | 0,395 | +5,3 pp |

† Conjunto retenido: ninguna consulta de ese dataset se uso en entrenamiento. En negrita en la model card original los cambios estadisticamente significativos (bootstrap pareado al 95 %).

nDCG@10 con reranker frente al modelo por defecto (tobil/qmd-query-expansion-1.7B-gguf, revision 7816de0, Q8_0, prompt propio, decodificacion greedy):

| Benchmark | Modelo por defecto | Este modelo | Cambio |
|---|---|---|---|
| FiQA | 0,451 | 0,468 | +1,7 pp |
| SciFact | 0,752 | 0,769 | +1,7 pp |
| CQADupStack Android | 0,528 | 0,537 | +0,8 pp |
| CQADupStack Webmasters † | 0,446 | 0,452 | +0,6 pp |
| FreshStack † | 0,247 | 0,252 | +0,6 pp |

nDCG@10 sin reranker frente al modelo por defecto:

| Benchmark | Modelo por defecto | Este modelo | Cambio |
|---|---|---|---|
| FiQA | 0,378 | 0,411 | +3,3 pp |
| SciFact | 0,704 | 0,759 | +5,5 pp |
| CQADupStack Android | 0,497 | 0,505 | +0,8 pp |
| CQADupStack Webmasters † | 0,419 | 0,423 | +0,4 pp |
| FreshStack † | 0,158 | 0,190 | +3,2 pp |

Agregados sobre 2.253 consultas: 135 documentos relevantes mas llegan al top 30 (3.016 a 3.151), frente a 25 del modelo por defecto; el recall mejora en 156 consultas y empeora en 54; el nDCG@10 sube 0,4 pp con reranker y 1,0 pp sin reranker. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB para Q8_0 y 3,4 GB para F16, segun los tamanos de fichero publicados.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q8_0; A100, H100 o RTX 4090 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 y superiores); tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; el modelo esta etiquetado como compatible con endpoints; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo senala que Q4_K_M cuesta aproximadamente 1 pp de nDCG@10 en FiQA, por lo que recomienda Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 FiQA (con reranker) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiteCloud/qmd-query-expansion-vh-1.7B-gguf | 1,72 B | no disponible | 0,468 | Apache 2.0 | GGUF en Hugging Face |
| tobil/qmd-query-expansion-1.7B-gguf | 1,72 B (base Qwen3-1.7B) | no disponible | 0,451 | no disponible | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (base, sin fine-tune) | 1,72 B | no disponible | no aplica (no es modelo de expansion) | Apache 2.0 | safetensors y GGUF en Hugging Face |

Las cifras de nDCG@10 proceden de la model card del modelo evaluado y se midieron con la configuracion que mejor rendia para el modelo por defecto. No se dispone de datos de otros modelos de expansion de consultas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un reemplazo directo del modelo por defecto de QMD: usa un prompt y un formato de salida distintos y solo reproduce los resultados publicados bajo el contrato de servicio del fork de QMD.
- Solo soporta ingles; las consultas en otros idiomas no estan cubiertas.
- Es un modelo especializado en expansion de consultas; no debe usarse para generacion de texto general, razonamiento o codigo.
- La cuantizacion Q4_K_M reduce el nDCG@10 en aproximadamente 1 pp en FiQA; se recomienda Q8_0.
- Un prompt implicito tambien cuesta aproximadamente 1 pp de nDCG@10 en FiQA, por lo que el contrato de servicio es parte del rendimiento publicado.
- El recall empeora en 54 de las 2.253 consultas evaluadas, aunque mejora en 156; el comportamiento no es uniformemente positivo.
- No se han publicado datos sobre sesgos, riesgo de alucinacion en los pasajes generados ni limites de contexto.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BiteCloud/qmd-query-expansion-vh-1.7B-gguf
- Repositorio QMD: https://github.com/bingshuoguo/qmd
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo de expansion por defecto de QMD: https://huggingface.co/tobil/qmd-query-expansion-1.7B-gguf
