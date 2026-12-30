# EastonS/qwen3-1.7b-conlang-r6

## Resumen

EastonS/qwen3-1.7b-conlang-r6 es un ajuste fino del modelo Qwen3-1.7B orientado a la traduccion de lenguas construidas (conlangs) a partir de ejemplos minimos, sin gramatica ni vocabulario explicitos. Lo desarrolla el usuario EastonS y se distribuye en Hugging Face con licencia Apache 2.0. El modelo hereda la arquitectura transformer densa de Qwen3-1.7B (1.764.615.168 parametros) y anade un pequeno conjunto de neuronas extra calculadas directamente (un 2,6 % mas de parametros) que se activan para este tipo de tareas.

El problema que aborda es el razonamiento linguistico in-context: a partir de una lista numerada de frases en una lengua inventada con su traduccion al ingles, el modelo debe inferir las reglas morfosintacticas y traducir una frase nueva. Es relevante para investigacion en razonamiento in-context, edicion de modelos (model editing) y evaluacion de modelos pequenos, pues logra mejoras notables sobre su version base v3 sin reentrenar los pesos originales.

La ficha corresponde a la version r6 sobre EastonS/qwen3-1.7b-conlang-v3, con formato transformers/safetensors y etiquetas que incluyen razonamiento, puzzles e in-context-learning. El modelo trabaja principalmente en ingles y su rendimiento es aun moderado: la propia model card advierte que se equivoca mas veces de las que acierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen3-1.7B) con neuronas extra anadidas mediante edicion de modelos |
| Parametros totales | 1.764.615.168 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible explicitamente; la model card muestra `--max-model-len 8192` en el ejemplo de vLLM |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (idioma documentado: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano del repo 3,5 GB, pipeline text-generation, modelo base EastonS/qwen3-1.7b-conlang-v3 (finetune), creado el 2026-12-30.

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con 1.764.615.168 parametros. Segun la model card, la mejora de la version r6 se logro **sin reentrenar los pesos de v3**: todos los pesos de v3 permanecen intactos y se anadio un conjunto pequeno de neuronas extra (un 2,6 % mas de parametros) calculadas directamente (enfoque de model editing), que se activan de forma automatica en este tipo de puzzles.

El ajuste se asocia al dataset EastonS/conlang-translation-puzzles y a un proceso de aprendizaje por refuerzo/rejilla descrito en el repositorio de codigo del autor (conlang-rl). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de partida ni la presencia de RLHF o DPO. El prompt esperado sigue un formato: ejemplos numerados, frase objetivo y una ultima linea con la etiqueta answer; el modelo produce etiquetas think antes de la respuesta.

## Capacidades

- Traduccion de lenguas construidas a partir de ejemplos (aprendizaje in-context sin gramatica explicita).
- Traduccion de conlangs cuando se proporciona gramatica y lista de palabras (con rendimiento similar a v3).
- Razonamiento paso a paso en modo thinking (etiquetas think).
- Generacion de texto conversacional en ingles.
- Respuesta dentro de etiquetas answer para evaluacion exacta.
- Capacidad de extraer reglas morfosintacticas (orden de palabras, casos, tiempos) a partir de pares frase-traduccion.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multistep en la informacion disponible.

## Casos de uso

- Evaluacion de razonamiento linguistico: usar el modelo como banco de pruebas para medir capacidad de inferencia de reglas gramaticales a partir de minimos ejemplos, con exactitud comparable entre configuraciones.
- Investigacion en model editing: reproducir la metodologia para anadir habilidades especificas a modelos pequenos sin reentrenar los pesos base, comparando neuronas extra frente a ajuste completo.
- Filtrado y scoring en pipelines linguisticos: emplear el modelo para clasificar o priorizar frases candidatas en tareas de traduccion de lenguas inventadas dentro de un dataset.
- Demos educativas sobre morfologia y orden de constituyentes: integrar el prompt de ejemplo en notebooks para mostrar como se infieren reglas de una lengua desconocida.
- Desarrollo de juegos y puzzles linguisticos: generar o verificar soluciones a puzzles de conlang a partir de listas de ejemplos.
- Prototipado de asistentes de documentacion de lenguas: usar el modelo para proponer hipotesis sobre estructura de una lengua a partir de datos de campo, siempre con revision humana.
- Comparativas academicas: emplear el modelo como linea base en estudios sobre in-context learning en modelos de ~1,7B frente a modelos mas grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros; exactitud exact-match):

| Evaluacion | Dataset | Metrica | Valor |
|---|---|---|---|
| Traduccion de lenguas inventadas | Conlang Translation Puzzles, 240-puzzle benchmark | Exact-match accuracy (%) | 19,3 |
| Traduccion de lenguas inventadas | Conlang Translation Puzzles, 2.176 puzzles nuevos | Exact-match accuracy (%) | 22,8 |

Comparaciones adicionales reportadas en la model card (siempre segun el autor):

| Escenario | v3 | r6 (este modelo) |
|---|---|---|
| Ejemplos solo (800 puzzles nuevos) | 5,2 % | 18,6 % |
| Ejemplos solo (272 otros puzzles, frente a 4B) | 7,7 % (4B) | 15,8 % |
| Con gramatica dada (1.888 puzzles) | 39,7 % | 39,8 % |
| Todos los puzzles (3.776) | 21,3 % | 22,7 % (+1,4 puntos, IC 95 % +0,8 a +2,0) |
| Con gramatica (1.888) | 39,7 % | 39,8 % (+0,2, IC 95 % −0,7 a +1,0) |
| Ejemplos solo (1.888) | 2,9 % | 5,5 % (+2,6, IC 95 % +1,9 a +3,4) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.764 millones de parametros en fp16 se situa en torno a 3,5 GB de pesos mas overhead de activaciones (estimacion orientativa). En el repositorio hay 3,5 GB de safetensors.
- GPU recomendadas: cualquier GPU con al menos ~4-6 GB de VRAM en fp16; no requiere A100 ni H100. En consumer GPU cabe en tarjetas tipo RTX 3060 12 GB o superiores; en 8 GB puede requerir atencion y lote reducidos.
- Cabe en consumer GPU: si, previsiblemente en modelos con 6-8 GB o mas de VRAM.
- Opciones de despliegue: transformers (ejemplo oficial), vLLM (`vllm serve EastonS/qwen3-1.7b-conlang-r6 --max-model-len 8192`), text-generation-inference (tag `text-generation-inference`, `endpoints_compatible`). No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.
- Ajustes de generacion sugeridos por el autor: `do_sample=True`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `max_new_tokens=2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (puzzles con ejemplo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B Conlang r6 (este) | 1,76B | 8192 (ejemplo vLLM) | 18,6 % (800 puzzles nuevos); 22,8 % (2.176 puzzles) | Apache 2.0 | HF, transformers, vLLM, TGI |
| EastonS/qwen3-1.7b-conlang-v3 (base) | ~1,7B (sin neuronas extra) | No disponible | 5,2 % (800 puzzles); 21,3 % (3.776) | Apache 2.0 | HF |
| EastonS/qwen3-4b-conlang | ~4B | No disponible | 7,7 % (272 puzzles) | No disponible en la informacion | HF |

Referencia cualitativa: en el escenario de ejemplos solo, r6 supera a v3 y al modelo 4B de la misma familia segun los datos del autor; con gramatica dada, r6 iguala practicamente a v3 (39,8 % frente a 39,7 %).

## Limitaciones y advertencias

- El propio autor advierte: "Check its answers: it is wrong more often than right". La exactitud es del ~19-23 % en los benchmarks principales, insuficiente para uso productivo sin supervision humana.
- Riesgo de alucinacion alto en la inferencia de reglas gramaticales; el modelo puede producir traducciones plausibles pero incorrectas.
- El modelo esta documentado solo para ingles y para puzzles con formato especifico (ejemplos numerados + frase + peticion con etiquetas answer); fuera de ese formato el rendimiento no esta garantizado.
- Las neuronas extra se activan para estos puzzles; no se documenta su comportamiento en otras tareas ni posibles efectos colaterales.
- Los resultados estan declarados por el autor y marcados como no verificados (`verified: false`).
- No se documentan cuantizaciones (GGUF/AWQ/GPTQ) ni soporte oficial en llama.cpp/Ollama.
- No se documentan sesgos especificos, pero al provenir de Qwen3 hereda los del modelo base.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribucion y avisos.
- Uso recomendado para investigacion, demos y evaluacion, no como sistema unico en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-conlang-r6
- Modelo base v3: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3
- Hermano mayor 4B: https://huggingface.co/EastonS/qwen3-4b-conlang
- Demo en Spaces (ejecuta v3): https://huggingface.co/spaces/EastonS/read-an-invented-language
- Coleccion de todos los modelos conlang: https://huggingface.co/collections/EastonS/conlang-small-models-that-read-invented-languages-6b32dbf20444e0ac9af36de8
- Codigo de puzzles y scoring: https://github.com/EastonSell/conlang-rl
- Dataset de puzzles: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
