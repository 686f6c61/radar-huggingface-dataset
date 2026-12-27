# minseo25/2dsd-nanbeige4.2-3b-dflash-drafter

## Resumen
`2dsd-nanbeige4.2-3b-dflash-drafter` es un modelo auxiliar (drafter) para decodificacion especulativa en dos dimensiones (2DSD), desarrollado por minseo25 en el marco del proyecto SqueezeAILab/2DSD y asociado al articulo arXiv:2612.35772. Su funcion es acelerar la generacion de su modelo objetivo, `Nanbeige/Nanbeige4.2-3B`, un modelo de lenguaje con arquitectura de bucles (looped language model) con memoria KV independiente por bucle.

A diferencia de un drafter convencional, este modelo predice bloques de tokens de tamano fijo (k = 16) a traves de cinco capas Transformer de anchura equivalente a la del objetivo (3072), reutilizando las representaciones internas de cinco capas del modelo base y sirviendo indistintamente a cualquier profundidad de bucle r = 1, ..., R (R = 2). El resultado reportado por los autores es una mejora de throughput de 2,47x de media (hasta 2,78x en MATH-500) con decodificacion voraz, preservando la distribucion de salida del objetivo.

Es relevante para desarrolladores e investigadores porque ejemplifica la aplicacion de decodificacion especulativa a modelos con computo recurrente por bucles, una arquitectura creciente para razonamiento, y porque el repositorio incluye codigo de integracion y medidas de throughput reproducibles sobre H100 NVL. El peso completo registrado en el Hub es de 1.273.271.552 parametros (tamano de repo de 2,5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter (5 capas) con anchura oculta del objetivo (3072), condicionado por contexto de bucle |
| Parametros totales | 1.273.271.552 (metadatos del Hub; no incluye el modelo objetivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (heredados del modelo objetivo, no declarados en la card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales relevantes del drafter: tamano de bloque especulativo k = 16; profundidades de entrenamiento r en {1, 2} muestreadas uniformemente; reutiliza los embeddings congelados y la LM head del objetivo; el embedding de mascara es aprendido.

## Arquitectura y entrenamiento
El drafter es una red de 5 capas Transformer cuya anchura coincide con la del modelo objetivo (3072 dimensiones). Recibe como entrada un contexto de bucle construido a partir de las representaciones ocultas de cinco capas del objetivo (indices 0-based 1, 6, 10, 14 y 19 de las 22 capas): al redactar en el bucle r, el contexto combina las caracteristicas del bucle R correspondientes a los tokens ya confirmados con las del bucle r correspondientes a los tokens en curso. Este diseno permite que un unico drafter de un solo conjunto de pesos sirva a todas las profundidades de bucle, en lugar de entrenar un drafter por bucle.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas, con tamano de bloque 16 y profundidades r = 1 y r = 2 muestreadas de forma uniforme. La LM head y los embeddings se congelan del objetivo, mientras que el embedding de mascara se aprende. La verificacion en tiempo de decodificacion se realiza con el ultimo bucle del modelo objetivo, de modo que la salida voraz y la distribucion de muestreo coinciden con las del modelo base. No se documenta en la informacion disponible el uso de RLHF o DPO en el entrenamiento del drafter.

## Capacidades
- Generacion de texto acelerada: actua como borrador especulativo que propone bloques de 16 tokens verificados por el objetivo, sin alterar sus predicciones.
- Preservacion exacta de la salida del objetivo: la verificacion con el ultimo bucle mantiene la salida voraz y la distribucion de muestreo del modelo base.
- Soporte multiprofundidad de bucle: un unico drafter sirve a r = 1 y r = 2 (R = 2), y el paper describe el esquema general para r = 1, ..., R.
- Razonamiento y matematicas: los incrementos de throughput se miden en tareas de razonamiento matematico (GSM8K, MATH-500, AIME24/25, OlympiadBench) y de conocimiento cientifico (GPQA-Diamond).
- Generacion de codigo: evaluado en HumanEval+ y MBPP+, donde el drafter mantiene el regimen de aceleracion.
- Decodificacion voraz y con muestreo: por defecto voraz; admite muestreo con `--temperature 0.6 --top-p 0.95`.
- No dispone de capacidades propias de vision, audio, tool calling o agentes; estas dependen del modelo objetivo y no se documentan en la informacion proporcionada.
- No dispone de modo de razonamiento explicito ni etiquetas think propias.

## Casos de uso
- Servicio de inferencia con requisitos de latencia estrictos: sustituir la decodificacion autorregresiva del Nanbeige4.2-3B por 2DSD con este drafter eleva el throughput de 153,4 a 378,2 tok/s de media (2,47x) en un H100 NVL a concurrencia 1, manteniendo la misma distribucion de salida.
- Razonamiento matematico interactivo: en escenarios de resolucion de problemas donde las respuestas son largas, MATH-500 pasa de 156,3 a 434,8 tok/s (2,78x) y AIME24/25 de 146,8 a 375,7 tok/s (2,56x), lo que reduce el tiempo percibido de respuesta.
- Generacion de codigo con autocompletado: en HumanEval+ el throughput sube de 159,5 a 439,4 tok/s (2,75x) y en MBPP+ de 159,7 a 383,6 tok/s (2,40x), util en entornos de edicion asistida donde cada token de latencia adicional penaliza la experiencia.
- Evaluacion de modelos con arquitecturas de bucle: usar el drafter con el repositorio 2DSD (`--model nanbeige4.2-3b --target original --drafter-type dflash`) para reproducir los experimentos del paper y medir la eficacia de la especulacion bidimensional.
- Despliegues con GPU de gama alta y baja concurrencia: escenarios por lotes pequenos o servicios dedicados donde el cuello de botella es la latencia por token y no la concurrencia, terreno donde la decodificacion especulativa con bloques de 16 suele ofrecer mejor rendimiento que soluciones basadas en paralelismo.
- Investigacion en decodificacion especulativa: el diseno de contexto de bucle con capas concretas del objetivo (1, 6, 10, 14, 19) sirve como base para estudiar combinaciones alternativas de capas, tamanos de bloque y profundidades de bucle.
- Verificacion de conocimiento cientifico: en GPQA-Diamond el throughput pasa de 148,6 a 292,3 tok/s (1,97x), aunque es la tarea con menor ganancia registrada.

## Benchmarks y rendimiento
La model card no incluye resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) para este drafter, ya que su proposito es acelerar al modelo objetivo sin modificar su salida. Los datos publicados son de throughput de decodificacion:

| Tarea | Autoregresivo (tok/s) | 2DSD (tok/s) | Aceleracion |
|---|---:|---:|---:|
| GSM8K | 158,1 | 394,9 | 2,50x |
| MATH-500 | 156,3 | 434,8 | 2,78x |
| HumanEval+ | 159,5 | 439,4 | 2,75x |
| MBPP+ | 159,7 | 383,6 | 2,40x |
| AIME24/25 | 146,8 | 375,7 | 2,56x |
| GPQA-Diamond | 148,6 | 292,3 | 1,97x |
| OlympiadBench | 145,4 | 348,2 | 2,39x |
| Media (media geometrica) | 153,4 | 378,2 | 2,47x |

Condiciones de medida: H100 NVL, concurrencia 1, decodificacion voraz, R = 2, r1 = 1, con filtrado de respuestas repetitivas. La linea base autorregresiva se ejecuta sobre vLLM.

## Requisitos de hardware
- GPU utilizada en las mediciones publicadas: H100 NVL, con concurrencia 1.
- VRAM no documentada de forma explicita. El repositorio ocupa 2,5 GB, lo que sugiere que el drafter en safetensors puede cargarse en GPU consumer de 8-16 GB, pero el requisito total depende del modelo objetivo Nanbeige4.2-3B (de 3B parametros) y de la memoria KV del objetivo, que no se detalla en la informacion disponible.
- GPU recomendadas: no se documentan alternativas a H100 NVL. Para uso en produccion con alta concurrencia se recomienda hardware de centro de datos de la misma clase; para pruebas en consumer GPU no hay datos verificados.
- Opciones de despliegue: el drafter se ejecuta mediante el repositorio SqueezeAILab/2DSD (`scripts/generate.py` con `--drafter-type dflash`). La linea base autorregresiva usa vLLM. No se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: 378,2 tok/s de media con decodificacion voraz en H100 NVL, frente a 153,4 tok/s del modelo objetivo autorregresivo. No se proporcionan percentiles de latencia ni datos de throughput a mayor concurrencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros (peso) | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| 2dsd-nanbeige4.2-3b-dflash-drafter | Drafter especulativo 2DSD | 1.273.271.552 | No disponible | 2,47x de media frente a autoregresivo (H100 NVL) | Apache 2.0 | Hugging Face, 132 descargas |
| Nanbeige/Nanbeige4.2-3B (objetivo) | Modelo de lenguaje con bucles | No disponible en la informacion | No disponible | 153,4 tok/s de media en la linea base | Apache 2.0 | Hugging Face |
| Drafters convencionales de una sola dimension | Drafter especulativo | No disponible | No disponible | No disponible en la informacion | Varia | No disponible |

No se dispone en la informacion proporcionada de datos comparativos con otros drafters especulativos (por ejemplo, EAGLE, Medusa o MTP) del ecosistema para el mismo modelo objetivo.

## Limitaciones y advertencias
- Requiere el codigo de SqueezeAILab/2DSD: no es un modelo autonomo y no puede usarse sin el modelo objetivo Nanbeige4.2-3B y el script de decodificacion correspondiente.
- Limitacion de profundidad de bucle: el drafter fue entrenado con r en {1, 2}; su comportamiento para profundidades mayores no esta documentado.
- Tamano de bloque fijo: k = 16 en entrenamiento; no se documenta rendimiento con otros tamanos de bloque.
- Riesgo de alucinacion: el drafter no introduce predicciones propias en la salida final porque el objetivo verifica con el ultimo bucle, pero si la implementacion de verificacion se modifica, la salida puede divergir del objetivo.
- Licencia: Apache 2.0, heredada de Nanbeige4.2-3B, y distribuye una copia de la LM head del objetivo; cualquier obligacion de atribucion de Apache 2.0 aplica a la redistribucion.
- Sesgos: no se documentan sesgos especificos; los heredados del modelo objetivo no estan caracterizados en la informacion disponible.
- Idiomas: no se declara lista de idiomas soportados; el filtrado de respuestas repetitivas en las mediciones de throughput sugiere que el drafter puede generar contenido degenerado en algunos casos, aunque la verificacion lo descarte.
- Rendimiento dependiente de la tarea: la ganancia varia entre 1,97x (GPQA-Diamond) y 2,78x (MATH-500); no se garantiza el factor medio en dominios distintos de los siete evaluados.
- Datos de entrenamiento: se emplearon 13.000 prompts con rollouts, sin detalle de composicion ni de dominios; el drafter puede degradar su tasa de aceptacion fuera de esas distribuciones.
- No se documentan versiones cuantizadas ni soporte de despliegue en vLLM, llama.cpp u Ollama.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-dflash-drafter
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
- Paper (PDF): https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Referencia arXiv: arXiv:2612.35772 (2DSD: Two-Dimensional Speculative Decoding for Looped Language Models, Kim et al., 2026)
