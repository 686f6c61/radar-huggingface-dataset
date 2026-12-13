# Animateus/gemma-4-E4B-pt-GGUF

## Resumen

`Animateus/gemma-4-E4B-pt-GGUF` es una cuantizacion GGUF en Q6_K del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion optimizada para llama.cpp en la que se ha recortado el vocabulario original de 262.144 tokens hasta 47.806 entradas, conservando unicamente los tokens relevantes para el portugues. El resultado es un fichero de 3,86 GB frente a los 6,22 GB de la version GGUF sin recortar del mismo autor.

El modelo resuelve un problema muy concreto: el despliegue en dispositivo (on-device) de sugerencias de texto para la aplicacion TypeSeer, donde el espacio en disco y el consumo de CPU son criticos. Con 4.664.801.834 parametros totales, el checkpoint conserva la arquitectura transformer original de Gemma 4, pero elimina las filas de las tablas de embeddings correspondientes a tokens poco frecuentes, asi como los codificadores de audio y vision, que no se incluyen en el fichero.

Es relevante ahora porque demuestra una tecnica de compresion poco habitual (recorte de vocabulario guiado por frecuencia en corpus web) aplicada a un modelo base de Google, con mediciones publicadas del impacto en calidad por idioma. La licencia es Apache 2.0, aunque con las restricciones de uso adicionales que Google impone a la familia Gemma y que el autor reconoce explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base |
| Parametros totales | 4.664.801.834 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia-ponderada, con importance matrix) |
| Idiomas soportados | Portugues (optimizado); otros idiomas funcionan con degradacion |
| Licencia | Apache 2.0, con Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement adicionales |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 47.806 tokens (recortado desde 262.144) |
| Tamano del fichero | 3,86 GB |
| Codificadores incluidos | solo texto (sin audio ni vision) |
| Modelo base | google/gemma-4-E4B |

## Arquitectura y entrenamiento

El checkpoint subyacente es `google/gemma-4-E4B`, un modelo base de la familia Gemma 4 de Google con 4.664.801.834 parametros. La model card no detalla la composicion del dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint base (no instruction-tuned), lo esperable es que no haya ajuste por preferencias, pero este dato no se confirma en la informacion disponible.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el post-procesado. El autor convirtio el modelo a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorto el vocabulario y cuantizo a Q6_K usando la misma importance matrix que la version GGUF completa. El criterio de recorte fue: conservar todo token que aparezca al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimibles. Se eliminan las filas correspondientes de `token_embd` y `per_layer_token_embd`, se renumeran los ids y se remapean los ids de tokens especiales. Las capas y los pesos restantes no se modifican.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto sin formato de chat (es un checkpoint base).
- Sugerencia de texto en tiempo real: el caso de uso declarado es TypeSeer, con continuacion de texto a nivel de caracter y palabra.
- Procesamiento de portugues con vocabulario completo tras el recorte.
- Procesamiento de otros idiomas (por ejemplo, ingles) con vocabulario parcial: las palabras ausentes se descomponen en tokens mas cortos o bytes, con perdida de calidad medible.
- No incluye tool calling ni function calling especifico (no se menciona).
- No incluye capacidades de agente ni razonamiento multi-paso (checkpoint base).
- No incluye vision ni audio: los codificadores correspondientes fueron eliminados del fichero.
- No se documenta un modo de pensamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Sugerencias de texto on-device en portugues: integrado en un teclado o editor, el modelo continua el texto del usuario con 1,76 caracteres ahorrados por posicion en la prueba de TypeSeer, con un consumo de 392 MB de pico y 0,6 s de CPU por 120 pulsaciones.
- Autocompletado en aplicaciones de escritorio con recursos limitados: el fichero de 3,86 GB y su naturaleza GGUF permiten ejecutarlo en llama.cpp sin GPU dedicada, lo que encaja en portatiles y equipos de gama media.
- Prototipado rapido de continuacion de texto en portugues: al ser un checkpoint base, sirve para experimentar con decodificacion y temperatura sin la capa de instrucciones.
- Filtrado o generacion de texto en pipelines de bajo coste: la cuantizacion Q6_K mantiene una calidad cercana al bf16 con un tamano reducido, adecuado para tareas de completado en lote.
- Investigacion sobre compresion de vocabularios: el repositorio documenta el impacto medible del recorte (100,0% de coincidencia de tokens en portugues frente a 27,7% en ingles), lo que lo convierte en un caso de estudio reproducible.
- Evaluacion comparativa de cuantizaciones: al compartir importance matrix con la version completa, permite aislar el efecto del recorte de vocabulario del efecto de la cuantizacion.
- Despliegue en entornos sin conectividad: el modelo se ejecuta localmente con llama.cpp, util para aplicaciones que no pueden enviar texto a la nube.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye mediciones propias de la prueba de continuacion de texto de TypeSeer (longitud media, temperatura 0) comparando la version completa con la recortada:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pt | si | 100,0% | 89,3% | 1,70 → 1,76 | 43,6% → 43,9% |
| en | no | 27,7% | 48,4% | 2,36 → 2,26 | 56,6% → 53,9% |

Metricas de ejecucion (120 pulsaciones): version completa 3,6 s, 1,0 s de CPU, 535 MB de pico; version recortada 4,2 s, 0,6 s de CPU, 392 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero ocupa 3,86 GB, por lo que en GPU se necesita al menos esa cantidad mas overhead de contexto.
- GPU recomendadas: no se especifican. Por tamano, cabe en GPU de consumo con 6-8 GB o mas (por ejemplo, RTX 3060 en adelante), aunque no se confirma.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamano del fichero; el autor no lo valida.
- Despliegue: llama.cpp (probado con `llama-cli -hf`), compatible con endpoints. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: el autor reporta 4,2 s y 0,6 s de CPU por 120 pulsaciones en su prueba de continuacion, con 392 MB de pico de memoria; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Tamano GGUF | Licencia |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-pt-GGUF (este) | 4.664.801.834 | no disponible | 47.806 (recortado) | 3,86 GB (Q6_K) | Apache 2.0 + restricciones Gemma |
| Animateus/gemma-4-E4B-GGUF | 4.664.801.834 | no disponible | 262.144 | 6,22 GB | Apache 2.0 + restricciones Gemma |
| google/gemma-4-E4B (original) | 4.664.801.834 | no disponible | 262.144 | no disponible (safetensors) | Apache 2.0 + restricciones Gemma |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del portugues: en ingles, solo el 27,7% de las lineas se tokenizan igual y la primera palabra correcta baja del 56,6% al 53,9%.
- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni con instrucciones; hay que alimentarlo con texto crudo para continuar.
- No incluye codificadores de vision ni audio, por lo que no puede procesar imagenes ni sonido.
- Riesgo de alucinacion inherente a un modelo de lenguaje base sin ajuste por preferencias; no se documentan mitigaciones.
- Sesgos conocidos: no se documentan en la model card; al derivar de un modelo entrenado con texto web, es esperable que herede sesgos de ese corpus, pero no se cuantifica.
- Restricciones de licencia: aunque la etiqueta es Apache 2.0, Google aplica las Gemma Terms of Use, la Prohibited Use Policy y la Intended Use Statement, que el autor declara vigentes sobre estos pesos.
- No es una publicacion oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni patrocinado por la compania.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento.
- No se documenta la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- El recorte se realizo con scripts propios del autor (TypeSeer), no con herramientas estandar, lo que anade un riesgo de reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
