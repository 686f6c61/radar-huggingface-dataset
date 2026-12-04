# AdarshSingh7647/Eklav-8B-Reranker-CotGen

## Resumen

Std-SFT-Passage-8B es un modelo de reranking pointwise de pasajes construido sobre Qwen3-8B mediante ajuste fino con LoRA. Lo desarrolla AdarshSingh7647 y forma parte de la familia EKLAV, presentada en el articulo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo resuelve un problema concreto: decidir si un pasaje es relevante para una consulta, emitiendo un razonamiento interno y una veredicto final `true` o `false`, cuya probabilidad en el ultimo token se usa como puntuacion de relevancia.

Es relevante porque sirve como linea base control del metodo EKLAV: comparte datos, receta de entrenamiento y tokenizador con Eklav-Passage-8B, pero la diferencia es que aqui la perdida se aplica sobre la traza de razonamiento completa del profesor (std-CoT, destilacion de traza completa), mientras que EKLAV supervisa solo la respuesta. Esto lo convierte en una referencia util para investigadores que quieran medir el efecto de la supervision de la traza.

El modelo tiene 8.190.735.360 parametros, licencia Apache 2.0, se distribuye en safetensors (repo de 16,4 GB) y esta pensado para servir con vLLM en flujos de recuperacion y reranking. Su rendimiento en BRIGHT es de 31,51 nDCG@10 x100 de media en 12 dominios, frente a 34,24 del modelo EKLAV emparejado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con ajuste fino LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=20000` y `max_tokens=4096` para la traza |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de Qwen3-8B, un transformer decoder-only denso, y se aplica un ajuste fino supervisado con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, learning rate 1e-4 con schedule coseno y 5% de warmup, batch efectivo de 128, precision bf16, dos epocas y un corte de 2.500 tokens. El repositorio contiene el modelo fusionado (LoRA mergeada). La innovacion metodologica del trabajo es el esquema de destilacion: en esta variante std-CoT la perdida se calcula sobre la traza de razonamiento completa del profesor mas el veredicto, a diferencia de EKLAV, que supervisa solo la respuesta. El modelo genera su razonamiento entre etiquetas think y termina con `true` o `false`; en inferencia no se utiliza el contexto del profesor.

El modelo se entrena como reranker pointwise: la relevancia se obtiene como la probabilidad del token `true` en la posicion final. La familia incluye ablaciones (Naive-SFT, control de posicion, std-CoT con longitud emparejada, pesos de perdida 1.0 y 0.3 sobre la mitad restante, prefijos de pista al 10/25/75/100%) y variantes con profesores alternativos (DeepSeek-R1 y gpt-oss-120b con 10.000 filas), lo que permite aislar el efecto de cada decision de diseno.

## Capacidades

- Reranking pointwise de pasajes: dado un par consulta-pasaje, emite un razonamiento y un veredicto binario de relevancia.
- Razonamiento explicito en modo thinking, con traza intermedia antes del veredicto.
- Puntuacion calibrada mediante logprobs del token final `true`, apta para ordenar candidatos.
- Generacion de texto conversacional heredada de Qwen3-8B (pipeline `text-generation`).
- Compatible con text-generation-inference y con el ecosistema transformers.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para esta variante.
- Capacidades multilingues: no documentadas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un retriever denso o BM25, el modelo reordena los candidatos puntuando cada pasaje con la probabilidad de `true`, mejorando la precision del contexto que se entrega al generador.
- Busqueda cientifica y tecnica: sus resultados en dominios de BRIGHT (45,25 en Bio, 43,13 en Earth, 43,37 en TheoT) lo hacen adecuado para reordenar literatura especializada donde los terminos de la consulta no coinciden literalmente con el pasaje.
- Filtrado de candidatos en motores de busqueda internos: la salida binaria con logprobs permite fijar umbrales de relevancia y descartar pasajes irrelevantes antes de etapas costosas.
- Evaluacion de sistemas de recuperacion: al ser la linea base control de EKLAV, sirve para reproducir experimentos y comparar metodos de supervision de trazas en investigacion.
- Reranking de tablas y contenido estructurado: la familia incluye variantes especificas (Eklav-Table-8B, Std-SFT-Table-8B) que cubren este escenario con la misma receta.
- Clasificacion de relevancia en moderacion o curaduria de contenido: el formato de veredicto booleano con razonamiento permite auditar por que un pasaje se considera relevante.
- Destilacion y generacion de datos de entrenamiento: las trazas producidas pueden reutilizarse para entrenar rerankers mas pequenos (la familia cubre 0,6B, 4B, 9B, 14B y 32B).

## Benchmarks y rendimiento

Resultados publicados en el articulo (nDCG@10 x100):

| Benchmark | Std-SFT-Passage-8B | Eklav-Passage-8B (emparejado) |
|---|---|---|
| BRIGHT media (12 dominios) | 31,51 | 34,24 |

Desglose BRIGHT por dominio (nDCG@10 x100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 45,25 | 43,13 | 29,27 | 35,77 | 24,18 | 30,53 | 34,92 | 21,59 | 33,45 | 9,66 | 26,96 | 43,37 | 31,51 |

Colecciones BEIR retenidas, sin reentrenamiento (tabla 24 del articulo):

| TREC-COVID | Touche-2020 | NFCorpus | SciFact | FiQA-2018 | DBPedia | SCIDOCS | Media |
|---|---|---|---|---|---|---|---|
| 88,96 | 24,99 | 36,02 | 74,6 | 38,43 | 43,07 | 17,85 | 46,27 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- Cuantizacion: no se publican versiones GGUF ni AWQ; habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con 24 GB en bf16 y contexto contenido; en GPUs de 16 GB requeriria cuantizacion no oficial.
- Despliegue: el ejemplo oficial usa vLLM con `max_model_len=20000`; tambien es compatible con text-generation-inference y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Std-SFT-Passage-8B (este) | 8,19B | no disponible | 31,51 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | 8,19B (Qwen3-8B) | no disponible | 34,24 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-4B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-14B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Las variantes de 4B y 14B pertenecen a la misma coleccion y comparten receta; sus puntuaciones no se detallan en la informacion proporcionada. No se dispone de comparacion con rerankers externos (por ejemplo, bge-reranker o Cohere Rerank) en la informacion disponible.

## Limitaciones y advertencias

- Inferior al modelo EKLAV emparejado en BRIGHT (31,51 frente a 34,24): es una linea base, no la variante recomendada para produccion.
- Rendimiento bajo en dominios de razonamiento matematico y logica (AoPS 9,66, Leet 21,59, Rob 24,18), lo que limita su uso en consultas tecnicas complejas.
- Resultados irregulares en BEIR: SCIDOCS 17,85 y Touche-2020 24,99 frente a TREC-COVID 88,96.
- Riesgo de alucinacion en la traza de razonamiento: el veredicto se basa en la probabilidad del token final, pero la justificacion intermedia puede ser incorrecta.
- Sesgos: no documentados en la model card; hereda los del corpus de entrenamiento y del modelo base Qwen3-8B.
- Idiomas soportados no declarados; el entrenamiento parece centrado en ingles, sin garantias para castellano.
- Longitud de contexto no declarada oficialmente; el ejemplo usa 20.000 tokens, insuficiente para pasajes muy largos o conversaciones extensas.
- Requiere gestionar el modo thinking (`enable_thinking=True`) y los tokens de parada para extraer correctamente el veredicto; un mal manejo invalida la puntuacion.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-8B-Reranker-CotGen
- Modelo emparejado Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Variante 4B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-4B
- Variante 14B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-14B
- Variante 32B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-32B
- Variante 0.6B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Articulo: https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
