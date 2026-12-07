# mhndayesh/MoSV-Gemma-4-12B-v6.0.1

## Resumen

MoSV-Gemma-4-12B-v6.0.1 es una variante experimental del modelo Gemma 4 12B instruido de Google, publicada por el desarrollador independiente mhndayesh. Su particularidad es que no reentrena el modelo base, sino que lo mantiene congelado e incorpora tres pequenos "expertos" de vectores de direccion (steering vectors) en las capas 12, 24 y 36, seleccionados token a token mediante un router. Cada experto modula el comportamiento del modelo para tres tareas concretas: docencia a nivel de primaria, depuracion de errores a partir de informes de bug y escritura de relatos. Cuando el router elige "none", el modelo responde como el Gemma base sin modificar.

La propuesta encaja en la linea de investigacion MoSV (Mixture of Steering Vectors), que busca dotar al modelo de sesgos de comportamiento sin coste de reentrenamiento ni de inferencia. Se distribuye como un unico archivo GGUF para llama.cpp, con licencia Apache 2.0, y el autor lo presenta explicitamente como una "research release". El modelo tiene 11.925.137.456 parametros (aproximadamente 12B) y esta pensado para ingles.

Es relevante porque demuestra que es posible inducir comportamientos especificos (ensenar a un nino, diagnosticar un bug, escribir ficcion) sin instrucciones en el prompt, con una mejora medida en pruebas ciegas y sin penalizacion apreciable de velocidad en una sola GPU. No obstante, los propios resultados del autor muestran que la mejora es desigual: muy fuerte en docencia, moderada en depuracion y limitada en relato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con mezcla de vectores de direccion (MoSV) en capas 12, 24 y 36 |
| Parametros totales | 11.925.137.456 (aprox. 12B) |
| Parametros activos | No aplica: los expertos son vectores de direccion, no subredes MoE con parametros activos |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (el repo pesa 7,2 GB, compatible con llama.cpp; niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, que permanece congelado. Sobre el se anaden tres conjuntos de steering vectors situados en las capas 12, 24 y 36. Un router decide, para cada token, que experto aplicar (docencia, depuracion, relato) o ninguno. La innovacion no esta en la arquitectura del transformer, sino en este mecanismo de mezcla de vectores que modifica la activacion interna sin alterar los pesos del modelo base. El autor reporta una precision del router sobre texto retenido del 83% en la capa 12 y del 97% en las capas 24 y 36.

No se detalla en la informacion disponible el volumen de datos de entrenamiento de los expertos, la composicion exacta del dataset ni si se empleo RLHF o DPO. La model card menciona que los prompts de entrenamiento eran "plain prompts" (sin instrucciones) y que la evaluacion se hizo con el muestreo recomendado de Gemma en llama.cpp. El modelo se publica como version 6.0.1, con versiones anteriores en el repositorio mhndayesh/mosv y una version mas reciente (MoSV-Gemma-4-12B) con siete topicos sobre el archivo QAT Q4_0 de Google.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del Gemma 4 12B-it base.
- Comportamiento de docencia: explica conceptos a un nino de primaria con pasos pequenos, hablando directamente al alumno y comprobando la comprension, en lugar de redactar un plan de clase para un profesor.
- Comportamiento de depuracion: vincula causas a pistas del informe de bug e indica como confirmarlas; parcialmente entrenado para separar hechos de conjeturas e inventar menos nombres.
- Comportamiento de relato: muestra emociones a traves de la accion, sin moraleja final; parcialmente entrenado para abrir con algo concreto en lugar del tiempo o el estado de animo.
- Enrutado automatico por token: las tareas cotidianas (matematicas, codigo, correo, explicaciones) se dirigen mayoritariamente al experto "none", es decir, al Gemma base.
- Respuestas mas cortas en los topicos entrenados (media de 748 a 561 tokens sobre 257 prompts juzgados).
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Docencia asistida a nivel de primaria: el experto de teaching esta disenado para dirigirse directamente al nino, con pasos pequenos y comprobacion de comprension. Resulta adecuado para tutoria automatizada de matematicas o ciencias basicas, donde el modelo evita el formato de "plan de clase" y reduce la longitud de respuesta de 986 a 325 tokens de media.
- Triaje de informes de bug en soporte tecnico: el experto de debugging relaciona sintomas con causas probables y sugiere como confirmarlas, lo que encaja en un primer nivel de atencion que clasifica y orienta incidencias antes de escalar a ingenieria.
- Generacion de ficcion corta para plataformas editoriales: el experto de story produce relatos con emociones mostradas mediante accion y sin moraleja, util para borradores de cuentos o microficcion en ingles.
- Educacion infantil multilingue (solo ingles): integrado en una app de lectura guiada o ejercicios escolares donde el modelo adapta el nivel explicativo al alumno.
- Prototipado de asistentes con sesgo de comportamiento: investigadores que quieran evaluar tecnicas de steering vectors frente a prompt engineering, comparando el comportamiento inducido sin instrucciones con el del modelo base instruido.
- Despliegue ligero en llama.cpp: al ser un unico GGUF de 7,2 GB, permite servir el modelo en una sola GPU de consumo (el autor lo prueba en una RX 9070 XT) con throughput de unos 60 tok/s en generacion, adecuado para demos y entornos de investigacion.
- Analisis de calidad de respuestas en evaluacion automatica: el conjunto de 300 prompts bloqueados y el esquema de jueces con checks de comportamiento puede reutilizarse como banco de pruebas para medir cambios de estilo o sesgo en modelos derivados.

## Benchmarks y rendimiento

Resultados del autor sobre un test bloqueado de 300 prompts (7 topicos, 43 cada uno salvo ingenieria con 42; los 43 de matematicas no se puntuan). Las respuestas se generaron con este GGUF en llama.cpp con el muestreo recomendado de Gemma y fueron juzgadas por Claude Haiku con cuatro comprobaciones de comportamiento y una de guarda.

| Topico | Prompts | Checks superados, base → MoSV | Mejor / peor / igual | Guarda, base → MoSV | Tokens de respuesta |
|---|---|---|---|---|---|
| Teaching | 43 | 0,58 → 0,97 | 41 / 0 / 2 | 0,95 → 0,91 | 986 → 325 |
| Debugging | 43 | 0,17 → 0,44 | 29 / 2 / 12 | 0,98 → 0,95 | 828 → 544 |
| Story | 43 | 0,73 → 0,81 | 17 / 7 / 19 | 1,00 → 1,00 | 860 → 711 |
| Explanation (no entrenado) | 43 | 0,34 → 0,34 | 9 / 9 / 25 | 0,70 → 0,81 | 736 → 739 |
| Email (no entrenado) | 43 | 0,69 → 0,69 | 11 / 12 / 20 | 1,00 → 0,98 | 292 → 286 |
| Engineering (no entrenado) | 42 | 0,77 → 0,71 | 7 / 16 / 19 | 0,69 → 0,79 | 785 → 765 |

El autor reporta ademas un techo medido con Gemma base instruido en system prompt sobre 60 prompts de desarrollo por topico: teaching 0,99, story 0,83, debugging 0,58. Sin instrucciones, MoSV se acerca en teaching (0,97) y story (0,81) y queda por debajo en debugging (0,44).

Prueba de velocidad controlada en llama.cpp (mismo build, mismos flags, mismos 10 prompts, semilla fija, sin cache de prompt):

| Una RX 9070 XT | Gemma 4 12B base | MoSV v6.0.1 | Cambio |
|---|---|---|---|
| Generacion, llama-bench tg128 | 58,1 tok/s | 60,0 tok/s | +3% (dispersion ±1,2 y ±2,5 tok/s) |
| Generacion, servidor, respuestas fijas de 512 tokens | 55,4 tok/s | 54,8 tok/s | -1,0% |
| Lectura de prompt, llama-bench pp512 | 1.973 tok/s | 1.975 tok/s | 0% |
| Longitud de respuesta (10 prompts) | 783 tokens | 539 tokens | -31% |
| Tiempo por respuesta | 13,8 s | 9,6 s | -31% |

En dos tarjetas (split por capas): llama-bench sin diferencia (53,1 vs 53,4 tok/s), pero el test de servidor muestra 50,17 (base) vs 47,32 tok/s (MoSV), un 5,7% mas lento con respuestas fijas de 512 tokens; con respuestas naturales, 46,87 vs 44,51 tok/s. Las respuestas llegan un 23% antes (16,4 → 12,7 s) por ser mas cortas.

## Requisitos de hardware

- VRAM estimada: el repo GGUF pesa 7,2 GB; con overhead de contexto y cache KV, cabe en GPUs de 8-12 GB segun cuantizacion y longitud de contexto. Niveles de cuantizacion concretos no disponibles.
- GPU recomendadas: el autor valida en una AMD RX 9070 XT (single card) y en configuracion de dos tarjetas con split por capas. Por tamano, tambien es viable en RTX 4090, RTX 4080, A100 y H100, aunque no se aportan medidas en estas.
- Cabe en GPU de consumo: si, segun la prueba del autor en RX 9070 XT; el tamano de 7,2 GB lo hace apto para tarjetas de 8 GB o mas con cuantizacion adecuada.
- Opciones de despliegue: llama.cpp (formato nativo GGUF y validado por el autor); Ollama, vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: en una RX 9070 XT, 60,0 tok/s de generacion (tg128) y 1.975 tok/s de lectura de prompt (pp512); tiempo por respuesta de 9,6 s frente a 13,8 s del base en la prueba de 10 prompts. En dos tarjetas, 47,32 tok/s con respuestas fijas de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Gemma-4-12B-v6.0.1 | 11,9B | No disponible | Steering vectors sobre Gemma 4 12B-it, 3 topicos | Apache 2.0 | GGUF en HF |
| google/gemma-4-12B-it (base) | Aprox. 12B | No disponible | Modelo instruido generalista | Gemma (terminos de Google) | Pesos en HF |
| MoSV-Gemma-4-12B | No disponible | No disponible | Version con siete topicos sobre QAT Q4_0 | Apache 2.0 | GGUF en HF |
| MoSV-Qwen3-4B | Aprox. 4B | No disponible | Misma tecnica MoSV sobre Qwen3 4B | No disponible | GGUF en HF |

La comparacion de rendimiento frente al base esta en la tabla de benchmarks: MoSV mejora teaching (0,58 → 0,97), debugging (0,17 → 0,44) y story (0,73 → 0,81) en checks de comportamiento, con guardas ligeramente inferiores en teaching y debugging.

## Limitaciones y advertencias

- Release de investigacion: el propio autor lo etiqueta como tal; no esta pensado como producto listo para produccion.
- Mejora desigual: debugging sube solo de 0,17 a 0,44 en checks y queda muy por debajo del techo de 0,58 medido con instrucciones; story mejora poco (0,73 → 0,81) y en 7 de 43 prompts empeora.
- Habitos no consolidados: separar hechos de conjeturas e inventar menos nombres (debugging) y abrir con algo concreto (story) "mayoritariamente no prendieron" segun el autor.
- Fugas del router: algunos tokens de codigo llegan al experto de debugging; la precision del router es 83% en la capa 12, lo que implica enrutados erroneos.
- Topicos no entrenados: en engineering el modelo empeora (0,77 → 0,71) y en explanation y email no mejora; la guarda de engineering sube (0,69 → 0,79) pero el comportamiento general no.
- Solo ingles: el campo language declara unicamente "en"; no hay soporte multilingue declarado.
- Longitud de contexto no documentada: no se especifica en la informacion disponible, lo que impide planificar cargas con contexto largo.
- Riesgo de alucinacion: no se han publicado metricas especificas de factualidad; la guarda de teaching baja de 0,95 a 0,91, lo que sugiere un pequeno deterioro en correccion de hechos ensenados.
- Coste en servidor multi-GPU: 5,7% mas lento con respuestas de longitud fija en el test de dos tarjetas.
- Licencia Apache 2.0 sobre un modelo derivado de Gemma: conviene verificar la compatibilidad con los terminos de uso de Gemma de Google antes de un despliegue comercial.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la evaluacion se limita a checks de comportamiento juzgados por un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B-v6.0.1
- Repositorio GitHub del proyecto MoSV: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Paper v6.0.1 (archivado): https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/paper/archive/paper_v6_0_1.md
- Versiones anteriores: https://huggingface.co/mhndayesh/mosv
- Version mas reciente con siete topicos: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
- MoSV-Qwen3-4B: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- MoSV-Qwen3-4B-Writing: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Writing
- MoSV-Qwen3-4B-Coder: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Coder
- MoSV-Qwen3-4B-v6.0.1: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-v6.0.1
- Coleccion MoSV: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Referencia arXiv citada en los tags: arxiv:2611.26627 (no verificada en la informacion disponible)
