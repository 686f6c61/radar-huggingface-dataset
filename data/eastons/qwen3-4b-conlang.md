# EastonS/qwen3-4b-conlang

## Resumen
qwen3-4b-conlang es un ajuste fino de Qwen/Qwen3-4B desarrollado por EastonS, orientado a la traduccion de lenguas construidas (conlangs) que el modelo no ha visto previamente. El modelo recibe la gramatica, un glosario y ejemplos de una lengua inventada, y debe resolver la traduccion paso a paso mediante razonamiento en contexto. Cuenta con 4.022.468.096 parametros en pesos completos, se distribuye en formato safetensors para transformers y su repo ocupa 8,1 GB.

La propuesta resulta relevante porque ataca una tarea donde los modelos generalistas fallan: el Qwen3-4B original solo acierta el 3,0 % de los puzzles nuevos, segun el autor, mientras este ajuste alcanza un 24,8 % en el benchmark de 240 puzzles. El autor indica que el reinforcement learning se realizo sobre un modelo de 1.7B y posteriormente se traslado a este modelo mayor. Esta especializacion lo convierte en una herramienta util para estudiar el seguimiento de reglas y el aprendizaje en contexto en modelos pequenos, mas que como traductor de produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B); no disponible mas detalle |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors en precision nativa (dtype="auto"); versiones GGUF publicadas en el repo EastonS/qwen3-4b-conlang-GGUF; no disponible detalle de niveles |
| Idiomas soportados | ingles (etiqueta language: en en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B, un transformer de 4B parametros con modo de razonamiento. El entrenamiento del ajuste se basa en destilacion de conocimiento y en reinforcement learning aplicado originalmente a un modelo de 1.7B (hermano pequeno Qwen3-1.7B Conlang v3), cuyos pesos de RL se trasladaron despues al modelo de 4B. El dataset asociado es EastonS/conlang-translation-puzzles, que contiene puzzles de traduccion de lenguas inventadas con gramatica, glosario y ejemplos few-shot.

La innovacion principal es el regimen de entrenamiento: en lugar de entrenar el RL directamente sobre el 4B, se entrena el 1.7B y se transfiere el comportamiento al modelo mayor, lo que segun el autor produce el mejor resultado de la familia. El modelo trabaja en un esquema de respuesta corta (unos 400 tokens incluyendo el razonamiento) y emplea etiquetas think para el proceso de razonamiento propio de Qwen3.

## Capacidades
- Traduccion de lenguas construidas no vistas a partir de gramatica, glosario y ejemplos en contexto.
- Razonamiento paso a paso antes de emitir la respuesta final (etiquetas think).
- Aprendizaje en contexto (in-context learning) para inferir reglas gramaticales a partir de pocos ejemplos.
- Resolucion de puzzles linguisticos con orden de palabras, prefijos, sufijos, concordancia y clausulas relativas.
- Generacion de texto conversacional en ingles, heredada del modelo base.
- Respuestas concisas: aproximadamente 400 tokens incluyendo razonamiento.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Traduccion borrador de conlangs: un linguista que ha definido la gramatica de una lengua artificial puede introducir las reglas y el glosario y obtener traducciones preliminares que luego revisa manualmente.
- Estudio de seguimiento de reglas en modelos pequenos: investigadores que analizan hasta que punto un transformer de 4B aplica de forma consistente reglas gramaticales explicitas dentro del prompt.
- Evaluacion comparativa de ajustes finos: el autor propone usarlo como referencia publica (dataset y benchmark en Kaggle) contra el que medir otros fine-tunes en la misma tarea.
- Generacion de datos linguisticos para worldbuilding: escritores y disenadores de juegos pueden generar frases de ejemplo en su conlang para materiales de ambientacion.
- Investigacion sobre distilacion y transferencia de RL: el traslado de RL de 1.7B a 4B sirve como caso de estudio metodologico.
- Docencia de linguistica y parsing: el modelo descompone frases con marcadores de caso y sufijos, lo que puede usarse como ejercicio interactivo de analisis morfosintactico.
- Pruebas de razonamiento en contexto: uso como caso de prueba de la capacidad de in-context learning bajo reglas novedosas.

## Benchmarks y rendimiento
Resultados declarados por el autor (metrica: exact-match accuracy, no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Traduccion de lenguas inventadas | Conlang Translation Puzzles, benchmark de 240 puzzles | Exact-match accuracy (%) | 24,8 |
| Traduccion de lenguas inventadas | Conlang Translation Puzzles, 2.176 puzzles nuevos | Exact-match accuracy (%) | 26,2 |

Comparaciones citadas en la model card (segundo dato del autor, extraido de la misma fuente):
- En los 240 puzzles del benchmark: GPT-5.4 nano 1 %, GPT-5.4 mini 4 %, Claude Haiku 4.5 13 %, este modelo 24,8 %.
- En 480 puzzles nuevos: Qwen3-4B original 3,0 %, Qwen3-1.7B Conlang v3 19,7 %, este modelo 24,0 % (cifra de la model card; en el model-index aparecen 26,2 % sobre 2.176 puzzles nuevos).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia orientativa, un modelo de 4B en fp16 ronda los 8-9 GB y en cuantizacion 4-bit alrededor de 2,5-3,5 GB (estimacion general, no publicada por el autor).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no se especifica, aunque por tamano de 4B es previsible en tarjetas con 8 GB o mas segun cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference, endpoints de Hugging Face y versiones GGUF para Ollama (repo EastonS/qwen3-4b-conlang-GGUF). vLLM y llama.cpp no se mencionan explicitamente, aunque el formato GGUF es compatible con llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles; el autor indica respuestas de unos 400 tokens incluyendo razonamiento.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (puzzles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EastonS/qwen3-4b-conlang | 4,02B | no disponible | 24,8 % (240 puzzles) / 26,2 % (2.176 nuevos) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | 3,0 % (480 puzzles nuevos) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B Conlang v3 | ~1,7B | no disponible | 19,7 % (480 puzzles nuevos) | no disponible | Hugging Face (Space demo) |

Los datos de GPT-5.4 nano (1 %), GPT-5.4 mini (4 %) y Claude Haiku 4.5 (13 %) provienen de la misma model card del autor.

## Limitaciones y advertencias
- El propio autor advierte que el modelo falla mas veces de las que acierta: la precision esta alrededor del 25 % en el benchmark, por lo que las respuestas deben verificarse manualmente.
- Los benchmarks son declarados por el autor y no estan verificados (campo verified: false).
- La evaluacion se limita a ingles como idioma de salida y entrada de instrucciones; no hay datos multilingues.
- No hay informacion publicada sobre longitud de contexto maxima ni sobre comportamiento con gramaticas muy extensas.
- No se documentan sesgos especificos; al heredar de Qwen3-4B puede arrastrar los sesgos del modelo base.
- Riesgo de alucinacion alto en la generacion de traducciones y en la inferencia de reglas no deducibles de los ejemplos.
- La licencia Apache 2.0 permite uso comercial, pero la fiabilidad actual no es adecuada para produccion sin supervision humana.
- Los datos del model-index (26,2 %) y la model card (24,0 % en 480 puzzles nuevos) presentan discrepancias de evaluacion que conviene verificar antes de citarlos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-4b-conlang
- Modelo hermano pequeno (Qwen3-1.7B Conlang v3): https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3
- Version GGUF para Ollama: https://huggingface.co/EastonS/qwen3-4b-conlang-GGUF
- Demo en vivo (Space, ejecuta el 1.7B v3): https://huggingface.co/spaces/EastonS/read-an-invented-language
- Coleccion de todos los modelos conlang: https://huggingface.co/collections/EastonS/conlang-small-models-that-read-invented-languages-6b32dbf20444e0ac9af36de8
- Codigo del entrenamiento RL: https://github.com/EastonSell/conlang-rl
- Dataset de puzzles: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
