# EastonS/qwen3-1.7b-conlang-r6-GGUF

## Resumen

Qwen3-1.7B Conlang r6 GGUF es una cuantización en formato GGUF de un ajuste fino del modelo Qwen3-1.7B orientado a un nicho muy específico: traducir lenguas construidas (conlangs) que el modelo no ha visto previamente. El desarrollo corre a cargo del usuario EastonS, que parte de su propio checkpoint `EastonS/qwen3-1.7b-conlang-r6` en bfloat16 y lo convierte con las herramientas de llama.cpp incluidas en Ollama 0.40.16, sin matriz de importancia. El repositorio contiene únicamente las variantes Q8_0 (1,9 GB) y Q6_K (1,5 GB), descargables y ejecutables en portátiles mediante Ollama o llama.cpp.

El problema que aborda es el aprendizaje en contexto de gramáticas y vocabularios inventados a partir de ejemplos numéricos o de una descripción gramatical, una tarea de razonamiento simbólico fuera de la distribución habitual de los modelos de lenguaje. En 800 puzles nuevos con solo ejemplos en alfabeto latino y traducción al inglés, el modelo completo alcanza un 18,6 % de aciertos exactos frente al 5,2 % de la versión anterior v3; el GGUF Q8_0 logra un 22,4 % sobre el conjunto total de 2.176 puzles.

Es relevante ahora porque demuestra que un modelo de 1,76 mil millones de parámetros puede adquirir una habilidad de razonamiento estructurado mediante entrenamiento por refuerzo, y que la cuantización a 8 y 6 bits no introduce una pérdida medible en esa tarea concreta. No obstante, es un especialista: sus tasas de acierto siguen siendo bajas en términos absolutos y no sustituye a Qwen3 para conversación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino sobre Qwen3-1.7B |
| Parametros totales | 1.764.615.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (1,9 GB) y Q6_K (1,5 GB); no se publica Q4_K_M |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-1.7B, una arquitectura transformer densa con 1.764.615.168 parámetros. El checkpoint base tiene capacidad de razonamiento por etiquetas think, heredada de la familia Qwen3, aunque la model card se centra en la tarea de traducción de lenguas construidas. El proceso de entrenamiento utilizado por el autor está documentado en el repositorio `github.com/EastonSell/conlang-rl`, que se centra en refuerzo (RL) sobre el dataset `EastonS/conlang-translation-puzzles`; la model card no detalla número de tokens, composición del dataset ni etapas de SFT/DPO.

La cuantización se generó a partir de los pesos en bfloat16 con las herramientas de llama.cpp de Ollama 0.40.16, sin matriz de importancia. El autor indica que no publicó una variante Q4_K_M porque la de v3 perdía aproximadamente 8 puntos, por lo que recomienda generar y evaluar cuantizaciones más agresivas antes de usarlas. La evaluación de los ficheros cuantizados se realizó con las mismas herramientas y sobre los mismos puzles que el modelo completo.

## Capacidades

- Traducción de lenguas construidas no vistas a inglés a partir de ejemplos numerados o de una gramática más un vocabulario.
- Aprendizaje en contexto (in-context learning) de reglas morfológicas y sintácticas presentadas en el propio prompt.
- Razonamiento paso a paso: el formato de respuesta sugerido pide explícitamente "Work it out step by step" y devolver la traducción dentro de las etiquetas de respuesta indicadas en el prompt.
- Generación de texto en inglés (etiqueta de idioma `en`).
- Compatible con endpoints tipo conversacional (`conversational`) y con texto de chat en llama.cpp/Ollama.
- Soporte de tool calling: no disponible.
- Capacidades de visión o audio: no disponibles.
- Capacidad de agentes multi-paso: no disponible más allá del razonamiento dentro de un único prompt.

## Casos de uso

- Investigación lingüística sobre lenguas artificiales: el modelo permite probar traducciones de gramáticas inventadas sin entrenar un traductor dedicado, siempre que se aporten ejemplos numerados o una descripción gramatical en el prompt.
- Evaluación de razonamiento simbólico en modelos pequeños: sirve como banco de pruebas reproducible (2.176 puzles documentados) para medir cuánto degrada una cuantización Q8_0 o Q6_K la capacidad de generalización.
- Generación de puzles de traducción para juegos o materiales didácticos: a partir de un conlang con reglas definidas, se pueden producir ejercicios donde el modelo ayude a validar o proponer traducciones antes de que un lingüista las revise.
- Herramientas de apoyo para creadores de mundos: escritores o diseñadores de juegos pueden pegar un glosario y frases de ejemplo de su idioma inventado para obtener una traducción orientativa al inglés con excepciones revisables.
- Despliegue local en portátil para experimentos educativos: con 1,9 GB en Q8_0 y 1,5 GB en Q6_K, se puede ejecutar con Ollama (`ollama run hf.co/EastonS/qwen3-1.7b-conlang-r6-GGUF:Q8_0`) o con `llama-server` en equipos sin GPU dedicada, útil en aulas o demostraciones sin conexión.
- Comparación con el checkpoint completo: dado que el autor publica intervalos de confianza del daño de cuantización, es útil como caso de estudio para calibrar qué cuantizaciones son aceptables en tareas de razonamiento en lugar de solo en generación abierta.

## Benchmarks y rendimiento

Los datos publicados provienen de la propia model card y miden acierto exacto en puzles de traducción (la respuesta debe coincidir literalmente con la referencia). Los ficheros pequeños se evaluaron con 1 intento por puzle y el modelo completo con 4; los intervalos son del 95 % con los puzles de un mismo idioma agrupados.

| Modelo | Tamano | Todos los puzles (2.176) | Con gramatica (1.088) | Solo ejemplos, latin a ingles (800) |
|---|---|---|---|---|
| GGUF Q8_0 | 1,9 GB | 22,4 % ± 1,8 | 39,4 % | 18,5 % ± 2,7 |
| GGUF Q6_K | 1,5 GB | 22,6 % ± 1,8 | 39,2 % | 17,5 % ± 2,6 |
| Completo (bfloat16) | 3,5 GB | 22,8 % ± 1,6 | 40,2 % | 18,6 % ± 2,3 |
| v3 (referencia del autor) | no disponible | no disponible | no disponible | 5,2 % |

Diferencia respecto al modelo completo, en puntos:

| Fichero | Todos los puzles | Solo ejemplos |
|---|---|---|
| Q8_0 | −0,4 (−1,4 a +0,6) | −0,1 (−2,3 a +2,1) |
| Q6_K | −0,2 (−1,2 a +0,9) | −1,1 (−3,2 a +1,0) |

Ninguno de los rangos excluye el cero, por lo que el autor no observa pérdida medible con Q8_0 ni con Q6_K. Además, en el puzle de ejemplo publicado, con 8 intentos en Ollama, Q8_0 acertó 8 de 8 y Q6_K 7 de 8. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM o memoria para inferencia: unos 1,9 GB de pesos en Q8_0 y 1,5 GB en Q6_K, más la caché KV; con `-c 8192` el uso total de memoria se sitúa aproximadamente entre 2,5 y 3 GB, aunque el dato exacto de consumo no está publicado.
- GPU recomendadas: no hay requisitos específicos indicados por el autor; el modelo está pensado para ejecución local en CPU o en GPU de consumo.
- Cabe en GPU de consumo: sí, cualquier GPU con 4 GB o más de VRAM (por ejemplo, serie RTX xx60 en adelante) y también en portátiles modernos sin GPU dedicada.
- Opciones de despliegue: Ollama (comando de arranque publicado) y llama.cpp (`llama-server -hf ...`); al ser GGUF también es compatible con otras herramientas basadas en llama.cpp, como LM Studio o KoboldCpp, aunque no aparecen en la model card.
- Latencia y throughput: no disponibles; el autor solo indica que el puzle de ejemplo se resolvió correctamente en 8 de 8 intentos con Q8_0 y 7 de 8 con Q6_K en Ollama.
- Parámetros de muestreo sugeridos en el ejemplo: `--temp 0.6 --top-p 0.95 --top-k 20 --min-p 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B Conlang r6 GGUF (este) | 1,76 B | no disponible | 22,4 % en 2.176 puzles (Q8_0) | Apache 2.0 | Hugging Face, GGUF Q8_0 y Q6_K |
| Qwen3-1.7B Conlang r6 completo | 1,76 B | no disponible | 22,8 % en 2.176 puzles; 18,6 % solo ejemplos | Apache 2.0 | Hugging Face, bfloat16 (3,5 GB) |
| Qwen3-1.7B Conlang v3 | no disponible | no disponible | 5,2 % solo ejemplos | no disponible | Hugging Face; también en el Space de demo |
| Qwen3-1.7B original | 1,76 B | no disponible en esta información | no se reportan puzles de conlang | Apache 2.0 | Hugging Face |

No se dispone de resultados de otros modelos de la misma categoría (traducción de lenguas inventadas en contexto) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo se equivoca más veces de las que acierta: alrededor de un 78 % de respuestas fallidas en el conjunto completo de puzles. No debe usarse sin verificación.
- La nueva habilidad es estrecha: funciona con ejemplos en alfabeto latino y traducción al inglés; otros puzles con solo ejemplos siguen siendo muy difíciles para el modelo.
- Es un especialista; para chat, matemáticas o idiomas reales el autor recomienda usar Qwen3 original.
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un ajuste fino sobre Qwen3 hereda los del modelo base, que tampoco se detallan.
- Riesgo de alucinación alto en esta tarea: el formato exige respuesta exacta y en muchas preguntas el modelo produce traducciones plausibles pero incorrectas.
- Longitud de contexto oficial no documentada; el ejemplo usa 8192 tokens.
- No existe variante Q4_K_M publicada y el autor avisa de que las cuantizaciones más agresivas pueden degradar la calidad en unos 8 puntos, por lo que cualquier cuantización inferior debe evaluarse antes de usarse.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos habituales, sin restricciones específicas documentadas por el autor.
- La model card menciona etiquetas think heredadas de Qwen3, que pueden aparecer en la salida si no se gestiona el formato del prompt.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EastonS/qwen3-1.7b-conlang-r6-GGUF
- Modelo completo (bfloat16): https://huggingface.co/EastonS/qwen3-1.7b-conlang-r6
- Versión anterior v3: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3
- Demo en vivo (ejecuta v3): https://huggingface.co/spaces/EastonS/read-an-invented-language
- Colección de modelos conlang pequeños: https://huggingface.co/collections/EastonS/conlang-small-models-that-read-invented-languages-6b32dbf20444e0ac9af36de8
- Código de entrenamiento: https://github.com/EastonSell/conlang-rl
- Dataset: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
