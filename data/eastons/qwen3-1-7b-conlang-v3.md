# EastonS/qwen3-1.7b-conlang-v3

## Resumen

Qwen3-1.7B Conlang v3 es un ajuste fino del modelo Qwen3-1.7B de Alibaba Qwen, desarrollado por el usuario EastonS, especializado en traducir lenguas construidas (conlangs) que el modelo no ha visto durante el entrenamiento. La tarea consiste en recibir una gramatica escrita en ingles, un glosario y unos pocos ejemplos resueltos para, a partir de ellos, deducir la traduccion de una frase nueva mediante razonamiento paso a paso en contexto (in-context learning).

El modelo se presenta como un "small language model" de 1.720.574.976 parametros con pesos en safetensors y licencia Apache 2.0, entrenado con tecnicas de reinforcement learning (GRPO) y destilacion sobre dos conjuntos de datos propios: EastonS/conlang-translation-puzzles y EastonS/conlang-reasoning-traces. Su relevancia radica en que supera en exactitud a modelos mucho mayores en esta tarea concreta, manteniendo respuestas cortas (en torno a 400 tokens, razonamiento incluido) frente a los aproximadamente 4.600 tokens que necesita el modelo base.

El modelo esta pensado como herramienta acotada para linguistico-computacional, no como un asistente generalista: el propio autor advierte que se equivoca mas veces de las que acierta y recomienda verificar sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (base: Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existen versiones GGUF en repo aparte |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 3,5 GB) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del modelo Qwen3-1.7B, un transformer denso de 1,72 mil millones de parametros con etiquetas de razonamiento tipo think que el modelo base activa durante la generacion. El proceso de entrenamiento combina refuerzo con recompensa mediante GRPO (Group Relative Policy Optimization) y destilacion, segun las etiquetas y la documentacion del repositorio (codigo en https://github.com/EastonSell/conlang-rl). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

Los datos de entrenamiento proceden de dos conjuntos publicos del mismo autor: EastonS/conlang-translation-puzzles (rompecabezas de traduccion de lenguas inventadas con gramatica y glosario explicito) y EastonS/conlang-reasoning-traces (trazas de razonamiento paso a paso para resolver dichos rompecabezas). La innovacion destacable es el resultado del ajuste sobre esa tarea: el modelo aprende a interpretar reglas gramaticales nuevas en el prompt y a resolver la traduccion con cadenas de razonamiento mucho mas cortas que el modelo base, lo que reduce el coste de inferencia.

## Capacidades

- Traduccion de lenguas construidas (conlangs) no vistas, a partir de gramatica, glosario y ejemplos aportados en el prompt.
- Razonamiento paso a paso en contexto para deducir reglas gramaticales nuevas.
- Generacion de texto en ingles (unico idioma declarado).
- Traduccion inversa y ejercicios linguisticos basados en puzzles presentados en la propia model card.
- Capacidad de seguir instrucciones complejas y multi-restriccion dentro de un prompt largo.
- Razonamiento multi-paso con etiquetas think, con longitud de salida reducida (en torno a 400 tokens, razonamiento incluido).
- No hay soporte declarado de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Traduccion preliminar de borradores lingüisticos: para una conlang con gramatica documentada y glosario de decenas de palabras, el modelo puede producir una primera version de traduccion de frases nuevas que el linguista revisa y corrige, reduciendo el tiempo de trabajo manual.
- Estudio de aprendizaje en contexto en modelos pequenos: sirve para analizar como un transformer de 1,7B sigue reglas gramaticales explicitas (orden de palabras, afijos, concordancia) sin reentrenamiento.
- Comparacion de ajustes finos: al existir un benchmark publico en Kaggle (conlang-translation-puzzles), cualquier investigador puede evaluar su propio fine-tune contra este modelo y el Qwen3-1.7B original.
- Evaluacion de tecnicas de RL y destilacion: el modelo es un punto de referencia para medir si GRPO y la destilacion mejoran tareas de razonamiento simbolico en modelos menores de 2B parametros.
- Docencia y prototipos de lingüistica computacional: permite montar una demo interactiva (la del autor corre este modelo en un Space) para ilustrar conceptos de gramatica generativa y traduccion automatica basada en reglas aprendidas en contexto.
- Pruebas de eficiencia de inferencia: con salidas de en torno a 400 tokens frente a los aproximadamente 4.600 del modelo base, es un caso real para medir latencia y throughput en entornos de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (verificados: no) en el model-index:

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Traduccion de lenguas inventadas | Conlang Translation Puzzles, benchmark de 240 puzzles | Exact-match accuracy (%) | 17,7 |
| Traduccion de lenguas inventadas | Conlang Translation Puzzles, 2.176 puzzles nuevos | Exact-match accuracy (%) | 21,7 |

Comparaciones citadas en la model card (datos del autor, no verificados):

| Modelo | Benchmark de 240 puzzles (%) | Nuevos puzzles (%) |
|---|---|---|
| Qwen3-1.7B (original) | 0,4 | no disponible |
| GPT-5.4 nano | 1 | no disponible |
| GPT-5.4 mini | 4 | no disponible |
| Claude Haiku 4.5 | 13 | no disponible |
| Qwen3-4B (original) | no disponible | 3,0 |
| Qwen3-1.7B Conlang v3 (este modelo) | 17,7 | 19,7 |

Nota: el texto de la model card menciona 19,7% frente a 3,0% en 480 puzzles nuevos, mientras que el model-index declara 21,7% sobre 2.176 puzzles nuevos; los datos no coinciden entre si y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 3,5-4 GB solo para pesos, mas KV cache e overhead, aproximadamente 4-6 GB en total para contexto moderado.
- VRAM estimada en cuantizacion GGUF de 8 bits: en torno a 2 GB; en 4 bits, en torno a 1,2 GB (existen archivos GGUF publicados por el autor).
- GPU recomendadas: cualquier GPU con 6 GB o mas en bf16 (RTX 3060/4060, RTX 4090); en cuantizacion baja puede ejecutarse en GPU integradas o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier RTX de la ultima generacion y en GPUs de portatil recientes.
- Opciones de despliegue: transformers, vLLM, text-generation-inference (tag endpoints_compatible), llama.cpp y Ollama mediante el repo Qwen3-1.7B Conlang v3 GGUF.
- Latencia y throughput: no disponibles de forma oficial; la model card solo indica que la salida media es de unos 400 tokens frente a unos 4.600 del modelo base, lo que implica aproximadamente 11 veces menos tokens generados por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en conlangs (benchmark 240) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B Conlang v3 | 1,72B | no disponible | 17,7% | Apache 2.0 | Hugging Face (este modelo) |
| Qwen3-1.7B (base) | 1,7B | no disponible | 0,4% | Apache 2.0 | Hugging Face |
| Qwen3-4B Conlang (hermano mayor) | 4B | no disponible | no disponible | no disponible | Hugging Face (EastonS/qwen3-4b-conlang) |
| Qwen3-4B (base) | 4B | no disponible | no disponible (3,0% en nuevos puzzles) | Apache 2.0 | Hugging Face |
| Claude Haiku 4.5 | no disponible | no disponible | 13% | propietaria | API de Anthropic |
| GPT-5.4 mini | no disponible | no disponible | 4% | propietaria | API de OpenAI |

## Limitaciones y advertencias

- Tasa de exactitud baja (17,7%-21,7%): el modelo se equivoca mas veces de las que acierta, segun advertencia explicita del autor.
- Entrenado y evaluado en un unico idioma declarado (ingles); no hay soporte multilingue documentado.
- No se declaran datos sobre sesgos; al ser un fine-tune de Qwen3-1.7B, hereda los sesgos del modelo base.
- Riesgo de alucinacion alto en el dominio: el modelo puede inventar reglas gramaticales o traducciones plausibles pero incorrectas, por lo que toda salida debe revisarse.
- La longitud de contexto del modelo base no se detalla en la ficha del repositorio; los puzzles de ejemplo son largos (gramatica, glosario y varios ejemplos), por lo que contextos muy cortos pueden degradar el rendimiento.
- Los resultados de benchmarks son autoinformados y no verificados ("verified: false"), y existe una discrepancia entre 19,7% y 21,7% segun la fuente dentro del mismo repositorio.
- Licencia Apache 2.0: permite uso comercial, pero la utilidad practica fuera de tareas conlang es limitada.
- Recomendaciones del autor: usar el modelo para borradores, estudio de seguimiento de reglas y comparacion de fine-tunes, y verificar siempre las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3
- Hermano mayor (Qwen3-4B Conlang): https://huggingface.co/EastonS/qwen3-4b-conlang
- Version GGUF para Ollama: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3-GGUF
- Demos en vivo (Spaces): https://huggingface.co/spaces/EastonS/read-an-invented-language
- Coleccion de modelos conlang: https://huggingface.co/collections/EastonS/conlang-small-models-that-read-invented-languages-6b32dbf20444e0ac9af36de8
- Codigo de entrenamiento (RL con GRPO): https://github.com/EastonSell/conlang-rl
- Dataset de puzzles: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
