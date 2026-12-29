# EastonS/qwen3-4b-conlang-GGUF

## Resumen
EastonS/qwen3-4b-conlang-GGUF es la version cuantizada en GGUF del modelo Qwen3-4B-Conlang, un ajuste fino de Qwen3-4B orientado a la traduccion de lenguas construidas (conlangs) que el modelo no ha visto previamente. El usuario proporciona una gramatica, un glosario y ejemplos, y el modelo descompone el problema paso a paso hasta producir la traduccion en ingles. Lo desarrolla EastonS y se distribuye bajo licencia Apache 2.0.

La relevancia del modelo radica en que aborda una tarea de razonamiento linguistico estructurado con un modelo de solo 4.022 millones de parametros. Segun los datos del autor, en 480 puzzles nuevos el modelo de tamano completo acierta el 24,0 % frente al 3,0 % de Qwen3-4B original. Esta version GGUF permite ejecutar el modelo en equipos de consumo mediante llama.cpp u Ollama.

El repositorio contiene cuantizaciones Q8_0 (4,3 GB), Q6_K (3,3 GB) y Q4_K_M (2,5 GB), con un tamano total de 10,1 GB. El modelo esta entrenado sobre el dataset EastonS/conlang-translation-puzzles y se publica con etiqueta de idioma solo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B, tipo denso) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192` en llama.cpp) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Modelo base | EastonS/qwen3-4b-conlang |
| Tamano del repo | 10,1 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parametros, y se ajusta para resolver puzzles de traduccion de conlangs. El prompt de entrenamiento sigue un formato concreto: reglas gramaticales, glosario, oraciones de ejemplo, la oracion a traducir y una ultima instruccion que pide el razonamiento paso a paso y la respuesta final dentro de la etiqueta answer. El autor advierte de que el modelo fue entrenado con esa disposicion y que otras pueden funcionar peor.

El dataset asociado es EastonS/conlang-translation-puzzles y el proceso de ajuste se describe como RL (el repositorio de codigo se llama `conlang-rl`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon etapas adicionales de RLHF o DPO. El autor menciona que los puzzles con ejemplos y sin gramatica reciben un tratamiento distinto, pero el texto de la model card disponible aparece cortado en ese punto.

## Capacidades
- Traduccion de lenguas construidas no vistas a partir de una gramatica, un glosario y ejemplos.
- Razonamiento paso a paso (estilo cadena de pensamiento) antes de emitir la respuesta final.
- Emision de la respuesta dentro de la etiqueta answer, tal como se le solicita en el formato de entrenamiento.
- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Resolucion de puzzles linguisticos con morfologia, orden de palabras, marcado de caso, posesion, tiempos verbales, negacion, interrogativas y clausulas relativas, segun el ejemplo incluido.
- Capacidad multilingue: solo ingles declarado; no se declaran otras lenguas.
- Soporte de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso
- Traduccion de conlangs para creadores de mundos: el modelo recibe la gramatica y el lexico de una lengua inventada y devuelve la traduccion al ingles de frases nuevas, util para novelas, juegos o proyectos de worldbuilding.
- Investigacion linguistica exploratoria: permite probar gramaticas artificiales y comprobar si un modelo pequeno puede inferir reglas morfosintacticas a partir de ejemplos, con el detalle paso a paso como traza de razonamiento.
- Docencia de linguistica: se puede usar como demostracion practica de analisis gramatical, pidiendo al alumno que compare su descomposicion con la que produce el modelo.
- Generacion de puzzles de razonamiento: el mismo formato permite construir datasets de evaluacion para medir la capacidad de modelos pequenos en tareas de induccion de reglas.
- Despliegue local en escritorio: con Q6_K (3,3 GB) se puede ejecutar en un portatil o PC de gama media mediante Ollama o llama.cpp, sin depender de servicios en la nube, para tareas de traduccion puntual de conlangs.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tres variantes con resultados medidos sobre 2.176 puzzles, lo que permite validar el impacto de la cuantizacion en un caso concreto (Q8_0 y Q6_K sin perdida medible; Q4_K_M con unos 2,1 puntos menos).
- Integracion en pipelines de datos linguisticos: al aceptar un formato de prompt fijo (reglas, glosario, ejemplos, frase y peticion de answer), es posible automatizar tandas de traduccion por lotes en un script local con llama.cpp.

## Benchmarks y rendimiento
Los datos disponibles comparan cuantizaciones sobre 2.176 puzzles nuevos, con respuestas que deben coincidir exactamente con la referencia.

| Modelo / archivo | Tamano | Aciertos exactos | Con gramatica proporcionada | Diferencia frente a tamano completo |
|---|---|---|---|---|
| Qwen3-4B-Conlang-Q8_0.gguf | 4,3 GB | 25,8 % ± 1,8 | 46,9 % | −0,3 (−1,4 a +0,7) |
| Qwen3-4B-Conlang-Q6_K.gguf | 3,3 GB | 26,4 % ± 1,9 | 47,1 % | +0,3 (−0,8 a +1,3) |
| Qwen3-4B-Conlang-Q4_K_M.gguf | 2,5 GB | 24,1 % ± 1,8 | 43,5 % | −2,1 (−3,3 a −0,9) |
| Tamano completo (bfloat16) | 8,1 GB | 26,2 % ± 1,7 | 46,7 % | referencia |

En 480 puzzles nuevos, el modelo de tamano completo obtiene un 24,0 % de aciertos frente al 3,0 % de Qwen3-4B original. En la prueba de ejemplo de 8 intentos por archivo, Q8_0 acierta 8, Q6_K acierta 7 y Q4_K_M acierta 8. Los intervalos indicados son de confianza al 95 % sobre puzzles. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: Q8_0 alrededor de 4,3 GB de pesos mas overhead; Q6_K alrededor de 3,3 GB; Q4_K_M alrededor de 2,5 GB. Con contexto de 8192 tokens hay que anadir la cache KV, no cuantificada en las estimaciones anteriores.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) permite cargar la version Q6_K o Q8_0 completa en VRAM. En A100 u H100 sobra capacidad, aunque no es el objetivo del modelo.
- Cabe en consumer GPU: si. Q4_K_M (2,5 GB) puede ejecutarse en GPU con 4 GB o incluso en CPU; Q6_K (3,3 GB) requiere unos 4-6 GB de VRAM para contexto largo.
- Opciones de despliegue: Ollama (`ollama run hf.co/EastonS/qwen3-4b-conlang-GGUF:Q6_K`) y llama.cpp (`llama-server -hf EastonS/qwen3-4b-conlang-GGUF:Q6_K -c 8192 --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0`). vLLM y TGI no aparecen en la informacion proporcionada para este formato; el repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en conlang (dataset del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-4B-Conlang GGUF (este) | 4,02 B | no disponible | 24,0 % en 480 puzzles nuevos; 26,2 % en 2.176 (tamano completo) | Apache 2.0 | GGUF |
| Qwen3-4B original | 4,02 B | no disponible | 3,0 % en 480 puzzles nuevos | Apache 2.0 | safetensors y GGUF en el Hub |
| Qwen3-4B-Conlang (tamano completo) | 4,02 B | no disponible | 26,2 % ± 1,7 en 2.176 puzzles | Apache 2.0 | bfloat16 |
| Modelo Qwen3-1.7B v3 (demo) | 1,7 B | no disponible | no disponible (solo se menciona en la demo) | no disponible | no disponible |

No se dispone de comparativas frente a modelos de la misma categoria (traduccion de conlangs) mas alla de las variantes del propio autor, indicadas en la coleccion de modelos conlang.

## Limitaciones y advertencias
- Es un especialista y suele equivocarse: el autor recomienda verificar las respuestas y usar el Qwen3 original para chat general, matematicas o lenguas reales.
- Riesgo de alucinacion: en tareas de construccion gramatical el modelo puede producir traducciones plausibles pero incorrectas; el formato exige coincidencia exacta para considerar un acierto.
- Limitacion de idioma: solo se declara ingles; no hay soporte declarado de castellano ni de otras lenguas naturales.
- Dependencia del formato de prompt: el entrenamiento usa una disposicion concreta (reglas, glosario, ejemplos, frase, peticion de answer). Otros formatos pueden degradar el rendimiento.
- Restricciones de licencia: Apache 2.0 permiten uso comercial y redistribucion con las obligaciones habituales de aviso de licencia y modificaciones.
- Cuantizacion: Q4_K_M pierde unos 2,1 puntos frente al tamano completo; el autor recomienda Q6_K salvo que se necesite el archivo mas pequeno.
- Metodologia de evaluacion: los archivos pequenos se evaluaron con 1 intento por puzzle y el tamano completo con 4, por lo que las comparaciones deben interpretarse con los intervalos de confianza indicados.
- No se dispone de datos de sesgos, longitud de contexto soportada ni latencias en la informacion proporcionada.

## Enlaces
- Repositorio GGUF: https://huggingface.co/EastonS/qwen3-4b-conlang-GGUF
- Modelo de tamano completo: https://huggingface.co/EastonS/qwen3-4b-conlang
- Dataset: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Demo en Spaces: https://huggingface.co/spaces/EastonS/read-an-invented-language
- Coleccion de modelos conlang: https://huggingface.co/collections/EastonS/conlang-small-models-that-read-invented-languages-6b32dbf20444e0ac9af36de8
- Codigo: https://github.com/EastonSell/conlang-rl
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
