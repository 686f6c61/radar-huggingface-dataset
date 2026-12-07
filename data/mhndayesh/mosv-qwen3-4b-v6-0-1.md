# mhndayesh/MoSV-Qwen3-4B-v6.0.1

## Resumen

MoSV-Qwen3-4B-v6.0.1 es una variante experimental del modelo Qwen3-4B-Instruct-2507 desarrollada por mhndayesh dentro del proyecto MoSV (Mixture of Steering Vectors). La propuesta no consiste en reentrenar el modelo base, sino en congelarlo y añadirle pequeños "expertos" de vectores de direccion (steering vectors) en tres capas concretas (9, 18 y 27), que un router selecciona token a token. Cuando el router decide que ningun experto aplica, el modelo responde exactamente como el Qwen3-4B original.

Esta version v6.0.1 incorpora dos expertos orientados a dominios especificos: depuracion de errores (debugging) a partir de informes de fallos sin codigo, y diseno de sistemas (system design) en preguntas de arquitectura. El objetivo es ensenar al modelo a adoptar patrones de respuesta estructurados (causa probable primero, comparacion de opciones, recomendacion condicional) sin necesidad de instrucciones explicitas en el prompt.

El modelo se distribuye en formato GGUF para llama.cpp y esta pensado como publicacion de investigacion. Con 4.031 millones de parametros y licencia Apache 2.0, es relevante para quienes exploran tecnicas de control de comportamiento en inferencia (activation steering) sin reentrenamiento, y para desarrolladores que quieran un asistente de depuracion y diseno de sistemas ligero y desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con capa de steering vectors (MoSV) sobre modelo base congelado |
| Parametros totales | 4.031.338.496 |
| Parametros activos | no disponible (los expertos son vectores de direccion, no subredes MoE densas) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | GGUF (se menciona explicitamente Q8_0; otras variantes no confirmadas) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); repo de 4.3 GB |

## Arquitectura y entrenamiento

MoSV mantiene el modelo base Qwen3-4B-Instruct-2507 completamente congelado. Sobre el se anaden expertos de steering vectors en las capas 9, 18 y 27, y un router decide por cada token si aplicar uno de los expertos o "none" (en cuyo caso el comportamiento es el del Qwen original). Los dos expertos entrenados en esta version corresponden a debugging y system design. El router muestra una alta especificidad: sobre texto no entrenado dejo intacto el 96,6 %, 98,8 % y 97,7 % de las veces en las capas 9, 18 y 27 respectivamente.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La evaluacion se realizo con prompts reservados antes del entrenamiento, sin instrucciones, respondidos con el GGUF en llama.cpp y muestreo recomendado de Qwen (temperatura 0,7, top_k 20, top_p 0,8), con juicio automatico mediante Claude Haiku y cuatro comprobaciones de comportamiento si/no mas una comprobacion de guarda. La innovacion tecnica central es el control de comportamiento en inferencia mediante mezcla de vectores de direccion enrutados por token, sin modificar los pesos del modelo base.

## Capacidades

- Generacion de texto conversacional sobre la base Qwen3-4B-Instruct-2507.
- Depuracion de errores: ante informes de fallos sin codigo, prioriza la causa probable, la vincula a una pista concreta, indica como confirmarla y mantiene la solucion en forma condicional.
- Diseno de sistemas: compara 2-3 opciones realistas, ata cada compromiso a los hechos dados, recomienda la mas simple que encaje y nombra el riesgo principal junto con la senal para cambiar de rumbo.
- Enrutado selectivo: el texto ajeno a los temas entrenados se responde como Qwen plano (router a "none").
- Separacion parcial entre hechos declarados y suposiciones en respuestas de debugging (segun la model card, funciono en aproximadamente la mitad de las respuestas).
- Respuestas mas concisas en los temas entrenados (alrededor de un 40 % menos de tokens por respuesta en la evaluacion).
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia a soporte tecnico de nivel 1: el modelo puede recibir informes de fallos en texto libre y devolver una causa probable con la pista que la sustenta y un procedimiento de confirmacion, reduciendo el tiempo de triaje en mesas de ayuda.
- Revision de arquitectura en equipos de backend: dado un problema de diseno con restricciones concretas, produce una comparacion de 2-3 alternativas con compromisos explicitos y una recomendacion condicionada a los hechos aportados.
- Analisis de incidencias en produccion: a partir de un post-mortem o ticket sin trazas de codigo, el experto de debugging genera hipotesis ordenadas por probabilidad y pasos de verificacion, util para runbooks automatizados.
- Documentacion de decisiones de arquitectura (ADR): el experto de system design puede redactar borradores de ADR que incluyan opciones evaluadas, recomendacion y senal de cambio, partiendo de una descripcion del sistema.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF y pesar 4,3 GB, puede ejecutarse en llama.cpp o LM Studio en equipos con GPU de consumo, sin dependencia de la nube, para tareas de depuracion y diseno internas.
- Chatbot interno para desarrolladores: integrado como endpoint compatible con la API de OpenAI (etiqueta endpoints_compatible), sirve como asistente de consulta sobre errores y decisiones tecnicas manteniendo el comportamiento de Qwen en el resto de conversaciones.
- Evaluacion de tecnicas de steering: investigadores pueden usar este modelo como referencia reproducible para estudiar el enrutado de vectores de direccion y su efecto sobre el comportamiento sin reentrenar el modelo base.

## Benchmarks y rendimiento

Los resultados publicados en la model card son evaluaciones de comportamiento (no benchmarks estandar como MMLU o HumanEval), con 43-60 prompts por tema juzgados por Claude Haiku mediante comprobaciones si/no y una guarda.

| Tema | Prompts | Comportamiento, base → MoSV | Mejor / peor / igual | Guarda, base → MoSV | Tokens de respuesta | Truncadas, base → MoSV |
|---|---|---|---|---|---|---|
| Debugging | 43 | 0,11 → 0,63 | 41 / 0 / 2 | 1,00 → 1,00 | 1.438 → 839 | 3 → 0 |
| System design | 60 | 0,41 → 0,68 | 43 / 8 / 9 | 0,70 → 0,78 | 1.772 → 1.042 | 21 → 0 |
| Explanation (no entrenado) | 43 | 0,26 → 0,23 | 5 / 12 / 26 | 0,58 → 0,77 | 734 → 713 | 0 → 0 |
| Teaching (no entrenado) | 43 | 0,80 → 0,81 | 10 / 10 / 23 | 0,47 → 0,40 | 942 → 923 | 0 → 0 |
| Story (no entrenado) | 43 | 0,35 → 0,40 | 14 / 10 / 19 | 0,93 → 0,93 | 1.045 → 1.002 | 1 → 0 (1 respuesta MoSV entro en bucle) |
| Email (no entrenado) | 43 | 0,50 → 0,44 | 9 / 16 / 18 | 0,98 → 0,98 | 456 → 441 | 0 → 0 |

Nota: las respuestas se cortan a 2.048 tokens; 21 de 60 respuestas base de system design y 2 de 43 de debugging alcanzaron el limite, por lo que las medias de tokens base estan truncadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 4.031 millones de parametros en GGUF, la inferencia Q8_0 requiere aproximadamente 4,5-5 GB de VRAM; cuantizaciones menores (Q4_K_M, Q5_K_M) reducirian el requisito, aunque no se confirman en la informacion disponible.
- GPU recomendadas: el autor probo con tarjetas AMD RX 9070 XT mediante un build Vulkan de un fork de llama.cpp. Por tamano, cualquier GPU con 6-8 GB o mas de VRAM es suficiente; A100 y H100 no son necesarias.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090, RX 9070 XT).
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -fa on --jinja`), LM Studio, y cualquier runtime compatible con GGUF. La etiqueta endpoints_compatible sugiere compatibilidad con la API de OpenAI.
- Parametros de muestreo recomendados: temperatura 0,7, top_k 20, top_p 0,8, min_p 0, repeat_penalty 1,0, resto de samplers desactivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Qwen3-4B-v6.0.1 | 4.031 M | no disponible | Steering vectors con router sobre Qwen3-4B congelado (debugging y system design) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.031 M | no disponible | Transformer instructivo generalista | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| MoSV-Qwen3-4B | no disponible | no disponible | Misma tecnica MoSV con siete temas | Apache 2.0 | Hugging Face (coleccion MoSV) |
| MoSV-Gemma-4-12B v6.0.1 | no disponible | no disponible | MoSV con siete temas sobre Gemma 4 12B; en los mismos 43 prompts de debugging: 0,17 → 0,44, mejor en 29 de 43 y peor en 2 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Publicacion de investigacion: el autor la describe como research release, sin garantias de robustez en produccion.
- Evaluacion limitada: los resultados provienen de 43-60 prompts por tema juzgados por un unico modelo (Claude Haiku) en una sola pasada; no se midio la variacion entre rondas de juicio, y un solo prompt mueve una puntuacion de 43 en 0,023.
- Rendimiento mixto en temas no entrenados: el correo empeoro (0,50 → 0,44) y la guarda de teaching bajo (0,47 → 0,40), lo que indica posibles efectos colaterales del steering fuera de dominio.
- Comportamientos no consolidados: la separacion entre hechos y suposiciones en debugging solo se aprecio en aproximadamente la mitad de las respuestas; la instruccion de declarar primero la necesidad y los hechos en system design no funciono.
- Riesgo de alucinacion: el modelo no deja de inventar nombres de clases y ficheros en debugging (la correccion entrenada "mayormente no funciono", segun la model card).
- Riesgo de bucles: una respuesta MoSV en el tema story (no entrenado) entro en repeticion y fue detenida por la regla de bucle del test.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado.
- Respuestas truncadas en la base: las comparaciones de tokens estan sesgadas porque muchas respuestas base se cortaron a 2.048 tokens.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B-Instruct-2507 conviene verificar las condiciones del modelo base y citar adecuadamente el proyecto MoSV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-v6.0.1
- Repositorio GitHub del proyecto MoSV: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Coleccion MoSV en Hugging Face: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- MoSV-Qwen3-4B (siete temas): https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- MoSV-Qwen3-4B-Writing (siete temas de escritura creativa): https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Writing
- MoSV-Gemma-4-12B (siete temas sobre Gemma 4 12B): https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
- Respuestas de test completas (PDF): https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-v6.0.1/blob/main/qwen4b_test_answers.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
