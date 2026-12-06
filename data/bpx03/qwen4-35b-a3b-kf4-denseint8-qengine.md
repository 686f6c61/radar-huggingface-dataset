# bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-KF4-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario bpx03 para su uso con el motor de inferencia QEngine (version 1.7.3 o superior). No se trata de un modelo entrenado desde cero, sino de una conversion de pesos pensada para ejecutar un modelo MoE de gran tamano en hardware de consumo: el checkpoint completo ocupa 46,1 GB y esta disenado para correr en una sola tarjeta de 24 GB de VRAM, o en dos tarjetas sin necesidad de P2P entre GPUs.

La propuesta tecnica del checkpoint es una cuantizacion mixta: los expertos enrutados se almacenan a 4 bits por peso con una rejilla simetrica no uniforme de 16 niveles (denominada "kf", con un bit de signo y 8 magnitudes, sin nivel cero) y escala fp16 por grupo de 128, redondeada con GPTQ. El experto compartido, las claves y valores de embedding por capa y las capas densas (atencion y proyecciones Gated DeltaNet) se mantienen en INT8. La cabeza MTP se conserva como en el modelo original.

La relevancia de esta publicacion es practica: segun el autor, este checkpoint A-KF logra una divergencia KL frente al modelo BF16 de 0,0717 (frente a 0,0880 del checkpoint A con expertos INT4), con un 90,0 % de acuerdo en top-1, manteniendo practicamente la misma velocidad de decodificacion que el checkpoint A. Es, por tanto, una opcion intermedia orientada a quien prioriza fidelidad al modelo original sin renunciar al despliegue en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas densas de atencion y proyecciones Gated DeltaNet (modelo base Qwen4-35B-A3B) |
| Parametros totales | 25.051.048.339 (dato real de safetensors) |
| Parametros activos | no disponible (el modelo base se denomina A3B, pero la cifra exacta de parametros activos no consta en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados a 4 bits con rejilla "kf" de 16 niveles y escala fp16 por grupo de 128 (GPTQ); experto compartido, claves/valores de embedding y capas densas en INT8 |
| Idiomas soportados | no disponible (la evaluacion menciona texto en ingles, japones y chino, pero no se declara una lista oficial) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint para QEngine) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen/Qwen4-35B-A3B: un modelo de mezcla de expertos (MoE) con experto compartido y capas densas que incluyen atencion y proyecciones Gated DeltaNet. Incluye ademas una cabeza MTP (multi-token prediction) tal como la entrega el modelo original, junto con los ficheros que el motor utiliza para borradores (drafts) y para el prompt lookup. Esta disponible una torre de vision, que solo se activa con el flag `--vision 1`.

No se ha realizado ningun entrenamiento adicional: la publicacion es una conversion de pesos del modelo base. El proceso de cuantizacion combina una rejilla simetrica no uniforme de 16 niveles para los expertos enrutados (un bit de signo y ocho magnitudes colocadas para pesos con distribucion normal, sin nivel cero), escala fp16 por grupo de 128 y redondeo GPTQ. El resto de componentes (experto compartido, claves y valores de embedding por capa y capas densas) se mantiene en INT8. El autor ofrece ademas un borrador opcional (RadixArk/Qwen4-35B-A3B-Dflash2) para acelerar la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un MoE de proposito general; el checkpoint conserva sus capacidades al nivel que permite la cuantizacion descrita.
- Generacion de codigo: la evaluacion del autor incluye documentos de codigo en varios lenguajes y reporta velocidades de 452 tok/s en codigo y unos 600 tok/s en dos tarjetas (RTX 3090).
- Matematicas: el conjunto de evaluacion incluye texto matematico, aunque no se aportan resultados de benchmarks especificos.
- Vision: soportada mediante la torre de vision incluida, activable con `--vision 1`.
- Decodificacion especulativa: compatible con la cabeza MTP del modelo original y con el borrador opcional Dflash2, gestionados por el motor QEngine.
- Prompt lookup: el checkpoint incluye los ficheros que el motor usa para esta funcion.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion menciona texto en ingles, japones y chino, pero no se declara una lista oficial de idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 24 GB: el checkpoint esta disenado explicitamente para ejecutarse en una tarjeta de 24 GB con QEngine 1.7.3 o superior, lo que permite servir un MoE de gran tamano en estaciones de trabajo con una RTX 3090 o similar.
- Servicio de inferencia de texto de alta velocidad: con 293 tok/s en narrativa y 452 tok/s en codigo en una RTX 3090 (valores por defecto del servidor, flujo unico), es adecuado para aplicaciones interactivas que requieran baja latencia de generacion.
- Procesamiento de prompts largos: el autor reporta 0,61 s hasta el primer token con un prompt de 10K tokens y 5,1 s con uno de 90K en configuracion de dos tarjetas, lo que lo hace util para tareas de resumen o analisis de documentos extensos.
- Evaluacion y comparacion de cuantizaciones: al publicarse junto a los checkpoints A, A-INT6 y B del mismo modelo base, sirve para medir el compromiso entre fidelidad (KL frente a BF16) y velocidad en un pipeline de investigacion sobre cuantizacion.
- Generacion de codigo en local: la velocidad en codigo (452 tok/s en una tarjeta) y la presencia de documentos de codigo en su conjunto de evaluacion lo hacen apto para asistentes de programacion autoalojados.
- Prototipado con vision: la torre de vision incluida permite experimentar con tareas multimodales activando `--vision 1`, sin necesidad de un checkpoint separado.
- Aceleracion mediante decodificacion especulativa: la integracion con el borrador Dflash2 y la cabeza MTP permite aumentar el throughput en entornos donde el motor QEngine ya este desplegado.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas de fidelidad de cuantizacion y de velocidad:

| Metrica | A-KF (este checkpoint) | A (INT4) | A-INT6 | B (INT4 denso) |
|---|---:|---:|---:|---:|
| KL del siguiente token vs BF16 | 0,0717 | 0,0880 | 0,041 | 0,131 |
| Acuerdo top-1 | 90,0 % | 88,9 % | no disponible | no disponible |
| NLL en texto reservado (menor es mejor) | 0,020 por debajo de A | referencia | no disponible | no disponible |
| Velocidad vs A | similar (paso de decodificacion +1-2 %) | referencia | -8 a -10 % (una conversacion, 2 tarjetas); -25 % con 4 | mas rapido que A |
| Tarjetas necesarias | 1 o 2 | 1 o 2 | 2 | 1 o 2 |

Velocidad medida en RTX 3090 (valores por defecto del servidor, 6 de diciembre de 2026, flujo unico):

| Escenario | 1 tarjeta | 2 tarjetas |
|---|---:|---:|
| Narrativa / codigo (tok/s) | 293 / 452 | 391 / ~600 |
| Prefill 10K / 90K tokens (tiempo al primer token) | no disponible | 0,61 s / 5,1 s |

La evaluacion de calidad se realizo sobre 35 documentos y 71,6K tokens (Wikipedia en ingles, japones y chino, codigo en varios lenguajes y matematicas).

## Requisitos de hardware

- VRAM: el checkpoint esta pensado para una sola tarjeta de 24 GB; el repo ocupa 46,1 GB, por lo que en una GPU de 24 GB el motor debe gestionar el intercambio o la compresion interna segun su diseno (no se detalla en la informacion disponible).
- Configuracion de dos tarjetas: soportada sin necesidad de P2P entre GPUs.
- GPU recomendadas: RTX 3090 es la referencia medida por el autor; cualquier GPU con 24 GB de VRAM deberia ser candidata segun la afirmacion del autor.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 3090.
- Despliegue: exclusivamente mediante QEngine 1.7.3 o superior (versiones anteriores rechazan el checkpoint al cargar). El comando de arranque es `server/run.sh 8080 --model models/Qwen4-35B-A3B-QE-KF`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 293 tok/s (narrativa) y 452 tok/s (codigo) en una RTX 3090; 391 tok/s y ~600 tok/s en dos tarjetas; primer token en 0,61 s (prompt de 10K) y 5,1 s (prompt de 90K) con dos tarjetas.
- Borrador opcional: `RadixArk/Qwen4-35B-A3B-Dflash2`, descargable en la subcarpeta `dflash2` del modelo.

## Comparativa con modelos similares

Comparativa con los otros checkpoints QEngine del mismo modelo base publicados por el mismo autor:

| Checkpoint | Cuantizacion de expertos | KL vs BF16 | Velocidad relativa | Tarjetas |
|---|---|---:|---|---|
| A-KF (este) | 4 bits, rejilla kf | 0,072 | similar a A (+1-2 % en paso de decodificacion) | 1 o 2 |
| A-INT6 | 6 bits | 0,041 | -8 a -10 % (una conversacion); -25 % con 4 | 2 |
| A | INT4 | 0,088 | referencia | 1 o 2 |
| B | INT4, denso INT4 | 0,131 | mas rapido que A | 1 o 2 |

No se dispone de datos para comparar con alternativas de otros autores o con el modelo base sin cuantizar en terminos de benchmarks estandar.

## Limitaciones y advertencias

- Dependencia estricta del motor: solo funciona con QEngine 1.7.3 o superior; versiones anteriores lo rechazan al cargar. No se declara compatibilidad con otros runners.
- Fidelidad limitada por cuantizacion: la divergencia KL de 0,0717 frente al BF16 y el 90,0 % de acuerdo top-1 implican que la salida no es identica al modelo original; en tareas sensibles a la precision puede ser preferible el checkpoint A-INT6, a costa de requerir dos tarjetas y perder velocidad.
- Licencia no disponible: no consta la licencia del checkpoint ni la del modelo base en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Idiomas no declarados: aunque la evaluacion cubre ingles, japones y chino, no hay una lista oficial de idiomas soportados.
- Riesgo de alucinacion: no se aportan datos especificos; es un riesgo inherente al modelo base y no se documenta mitigacion.
- Sesgos: no disponible.
- Contexto maximo: no se especifica la longitud de contexto soportada.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 6 de diciembre de 2026; se trata de una publicacion muy reciente y sin validacion independiente.
- Parametros: el dato real de safetensors (25.051.048.339) no coincide con la denominacion comercial "35B" del modelo base; conviene verificar el conteo antes de dimensionar el despliegue.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Documentacion del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint A: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Checkpoint B: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Borrador Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
