# AdarshSingh7647/Eklav-4B-Reranker

## Resumen

Eklav-4B-Reranker (publicado en la model card como Eklav-Passage-4B) es un modelo de reranking de pasajes en modo pointwise, obtenido por ajuste fino supervisado de Qwen/Qwen3-4B. Lo desarrolla AdarshSingh7647 y se asocia al articulo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). Resuelve la segunda etapa de un pipeline de recuperacion de informacion: dado un par consulta-pasaje, el modelo emite un razonamiento y termina con un veredicto `true` o `false`, de modo que la relevancia se calcula como la probabilidad del token `true` en esa posicion final.

La innovacion no esta en la arquitectura, que es la de Qwen3-4B sin cambios (transformer denso de aproximadamente 4.022 millones de parametros), sino en el procedimiento de entrenamiento. En lugar de supervisar la cadena de pensamiento completa, se introduce en el prompt la primera mitad del razonamiento del profesor (con las frases de veredicto eliminadas) y la perdida se aplica unicamente al veredicto final. Segun el articulo, esta receta supera al ajuste fino con cadena de pensamiento estandar del mismo tamano: 31,5 frente a 29,3 de nDCG@10 medio en BRIGHT.

Es relevante ahora porque demuestra que el razonamiento elicitado por el profesor puede transferirse a un modelo de 4B con un coste de inferencia contenido, y porque la familia incluye variantes de 0,6B a 32B con recetas comparables, lo que permite escalar el reranker segun el presupuesto de latencia. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada en la model card; el ejemplo de uso configura `max_model_len=20000` |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en safetensors sin cuantizar; el modelo base Qwen3-4B admite cuantizaciones de la comunidad) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado tras LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso con atencion por rotacion posicional y modo de pensamiento nativo. Sobre esa base se aplica un ajuste fino con LoRA de rango 32 y alpha 64 en todas las capas lineales, tasa de aprendizaje 1e-4 con decaimiento coseno y 5 % de calentamiento, batch efectivo de 128, precision bf16, dos epocas y un corte de 2.500 tokens. El repositorio contiene el modelo fusionado, no los adaptadores.

La innovacion central es la receta Eklav: al prompt de entrenamiento se le inyecta la primera mitad del razonamiento generado por el profesor, con las oraciones de veredicto eliminadas, y la perdida se calcula exclusivamente sobre el token final de veredicto (`true` o `false`). La variante principal de este repositorio usa un prefijo filtrado del 50 %; la coleccion incluye ablaciones con prefijos del 10 %, 25 %, 75 % y 100 %, ademas de controles de longitud, de posicion y de peso de perdida sobre la mitad restante. En inferencia no se utiliza ningun contexto de profesor: el modelo genera su propio razonamiento entre etiquetas think y emite el veredicto.

## Capacidades

- Reranking pointwise de pasajes: puntua la relevancia de un par consulta-pasaje mediante la probabilidad del token `true` en el veredicto final.
- Razonamiento explicito antes del veredicto, delimitado por etiquetas think, lo que permite auditar la decision.
- Generacion de texto y conversacion multiturno heredadas del modelo base Qwen3-4B.
- Soporte de plantilla de chat con `apply_chat_template` y activacion del modo de pensamiento mediante `enable_thinking=True`.
- Extraccion de logprobs en la posicion del veredicto, pensada para integrarse en pipelines de recuperacion.
- Capacidades multilingues: no documentadas especificamente para este ajuste; las del modelo base no se detallan en la informacion disponible.
- Tool calling y function calling: no documentados para este ajuste.
- Capacidades de agente multi-paso: no documentadas para este ajuste.
- Vision y audio: no soportados.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con busqueda vectorial o BM25, el modelo reordena los candidatos puntuando cada par consulta-pasaje con la probabilidad de `true`, lo que mejora la precision del contexto entregado al generador.
- Busqueda empresarial sobre documentacion interna: se puede desplegar con vLLM sobre un corpus de manuales o wikis y filtrar los pasajes irrelevantes antes de que lleguen al modelo de respuesta.
- Busqueda cientifica y tecnica: los resultados por dominio de BRIGHT (45,5 en Bio, 45,8 en Earth, 39,9 en Psych) lo hacen adecuado para recuperacion especializada donde los terminos de la consulta no coinciden literalmente con el pasaje.
- Filtrado de candidatos en sistemas de preguntas y respuestas: el veredicto binario con razonamiento intermedio permite descartar pasajes antes de una etapa de generacion costosa, reduciendo tokens de contexto.
- Auditoria de decisiones de recuperacion: al generar un razonamiento explicito antes del veredicto, el equipo puede revisar por que un pasaje se considero relevante, algo util en dominios regulados.
- Evaluacion y ajuste de motores de busqueda: el modelo sirve como juez de relevancia para construir conjuntos de etiquetas y medir la calidad de un recuperador existente.
- Despliegue con latencia contenida en entornos con GPU de gama media: con 4B parametros y cuantizacion de 8 o 4 bits, el coste por par consulta-pasaje es sensiblemente menor que el de un reranker de 14B o 32B.

## Benchmarks y rendimiento

Resultados publicados en el articulo, medidos como nDCG@10 multiplicado por 100 en el conjunto BRIGHT (12 dominios):

| Metrica | Eklav-4B-Reranker | Std-SFT-Passage-4B |
|---|---|---|
| BRIGHT media (12 dominios) | 31,5 | 29,3 |

Desglose por dominio de Eklav-4B-Reranker (nDCG@10 x100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 45,5 | 45,8 | 27,9 | 39,9 | 25,6 | 31,3 | 32,3 | 26,3 | 29,9 | 7,4 | 26,8 | 39,9 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este ajuste.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 8-9 GB solo para pesos, mas cache KV; el repositorio ocupa 8,1 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4,5-5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas para produccion: A100 40/80 GB, H100 o L40S para servir con concurrencia alta; una RTX 4090 (24 GB) cubre el modelo en bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y, con cuantizacion de 4 bits, en tarjetas de 8-12 GB.
- Opciones de despliegue: vLLM (el ejemplo oficial usa `LLM` con `max_model_len=20000` y `SamplingParams` con `logprobs=20`), TGI (la model card incluye la etiqueta `text-generation-inference`) y llama.cpp u Ollama si se generan pesos GGUF, no incluidos en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste por consulta depende de la longitud del razonamiento generado, con un limite practico de 4.096 tokens de generacion en el ejemplo oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT medio (nDCG@10 x100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-4B-Reranker | 4,02B | No especificado (ejemplo con 20.000) | 31,5 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-4B | 4,02B | No especificado | 29,3 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | 8B (aproximado) | No especificado | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Eklav-Passage-0.6B | 0,6B (aproximado) | No especificado | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

Las variantes de 8B, 9B, 14B y 32B de la misma coleccion permiten escalar en calidad a cambio de VRAM y latencia, pero sus puntuaciones no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en reranking pointwise; su uso como generador de proposito general no ha sido evaluado tras el ajuste.
- El rendimiento cae de forma marcada en dominios matematicos y de razonamiento formal: 7,4 en AoPS y 25,6 en Rob frente a 45,8 en Earth. No es un reranker homogeneo entre dominios.
- Riesgo de alucinacion en el razonamiento intermedio: el veredicto se deriva de un unico token, pero la cadena previa puede contener afirmaciones incorrectas sobre el pasaje.
- La puntuacion depende de la extraccion de logprobs en la posicion del veredicto; un truncamiento prematuro de la generacion invalida la puntuacion.
- El contexto maximo no esta documentado en la model card; el valor de 20.000 del ejemplo es una configuracion de despliegue, no una especificacion garantizada.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni cobertura linguistica del ajuste.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B.
- El modelo tiene un volumen de descargas bajo (405) y ningun "like", por lo que la validacion por parte de la comunidad es limitada.
- El identificador del repositorio (Eklav-4B-Reranker) no coincide con el nombre usado en la model card (Eklav-Passage-4B); conviene fijar la revision concreta al desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-4B-Reranker
- Articulo: https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante estandar comparable: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-4B
- Variante de 8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Variante de 0.6B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-0.6B
- Variante de 14B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-14B
- Variante de 32B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-32B
- Ablacion con prefijo del 25 %: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Reranking de tablas: https://huggingface.co/AdarshSingh7647/Eklav-Table-8B
