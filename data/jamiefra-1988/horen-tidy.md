# jamiefra-1988/horen-tidy

## Resumen

Horen tidy es un modelo derivado de microsoft/Phi-4-mini-instruct, afinado por el usuario jamiefra-1988 para limpiar transcripciones de voz a texto en ingles. Su funcion es convertir una transcripcion cruda (con muletillas como "um" o "uh", tartamudeos y repeticiones) en un texto con puntuacion y mayusculas corregidas, preservando las palabras, el orden y el dialecto del hablante. Forma parte de Horen, una aplicacion de dictado para Windows que descarga el modelo en su primera ejecucion y lo inicia solo mientras el usuario dicta.

Tecnicamente es un transformer decoder-only de 3.836.021.856 parametros (los metadatos del Hub reportan un repositorio de 2,8 GB) obtenido mediante LoRA (r=16, alpha=32) sobre el modelo base y posteriormente fusionado y cuantizado a GGUF Q5_K_M. Se distribuye bajo licencia MIT y esta orientado exclusivamente al ingles. Su interes practico reside en que ejecuta la tarea en CPU con llama.cpp, con unos 1,6 segundos por linea en 4 hilos, lo que permite tener una funcion de postprocesado de dictado completamente local sin GPU.

La relevancia para desarrolladores es acotada pero clara: es un ejemplo de micro-ajuste de proposito muy especifico que mejora de forma medible a su modelo base en una tarea concreta (88/100 coincidencias exactas frente a 55/100 en Phi-4-mini) con un coste de inferencia minimo y un formato listo para integrarse en una aplicacion de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Phi-4-mini-instruct, con atencion de longitud variable segun el modelo base; no detallado en la model card) |
| Parametros totales | 3.836.021.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q5_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

Otros datos: tamano del repositorio 2,8 GB; etiquetas gguf, dictation, llama.cpp, conversational, endpoints_compatible; region us; pipeline no disponible.

## Arquitectura y entrenamiento

El modelo toma como base microsoft/Phi-4-mini-instruct (MIT) y se ha afinado con LoRA con rango 16 y alpha 32 sobre pares de transcripcion cruda y transcripcion tidied construidos a partir del AMI Meeting Corpus, un corpus de reuniones en ingles licenciado CC BY 4.0 (Carletta et al., 2005). Tras el ajuste, los adaptadores se fusionaron en los pesos base y el resultado se cuantizo a GGUF Q5_K_M para su ejecucion en CPU con llama.cpp.

La tarea modelada es de reescritura de minimo cambio: eliminar muletillas, tartamudeos y repeticiones literales, y corregir puntuacion y mayusculas, sin anadir contenido ni reordenar las palabras del hablante. El modelo conserva rasgos dialectales escoceses (aye, cannae, wee, entre otros) presentes en los datos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo una fase posterior de RLHF o DPO; tampoco se describe el formato exacto de prompt o plantilla de chat empleado por la aplicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Normalizacion de transcripciones de voz a texto: eliminacion de muletillas ("um", "uh"), tartamudeos y repeticiones contiguas.
- Correccion de puntuacion y de mayusculas.
- Preservacion de las palabras originales, su orden y el dialecto del hablante (documentado con terminos escoceses).
- Ejecucion local en CPU con llama.cpp, sin GPU.
- Llamada a endpoints compatible con interfaces estandar de inferencia (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, vision, audio ni idiomas distintos del ingles.

## Casos de uso

- Dictado en escritorio Windows: Horen descarga el modelo en la primera ejecucion y lo arranca solo mientras el usuario dicta, limpiando cada transcripcion en CPU con unos 1,6 segundos por linea.
- Aplicaciones de notas por voz: integrar el GGUF detras de una cola de postprocesado que recibe la salida del ASR y devuelve texto publicado, aprovechando el bajo coste en CPU para no depender de la red.
- Correccion de actas de reuniones: los datos de entrenamiento provienen del AMI Meeting Corpus, por lo que el modelo encaja en la limpieza de transcripciones de reuniones con intervenciones espontaneas y muletillas.
- Subtitulado y transcripcion de contenido audiovisual: aplicar el modelo como paso final sobre la salida de un ASR antes de exportar subtitulos, para fijar puntuacion y mayusculas sin reescribir el texto.
- Herramientas de accesibilidad: proporcionar postprocesado local de dictado para usuarios con dificultades motoras o de habla, donde la latencia y la ausencia de envio de datos a terceros son prioritarias.
- Investigacion sobre post-edicion de ASR: el par de comparativa base frente a ajustado (55/100 frente a 88/100 de coincidencia exacta) sirve como referencia reproducible para medir el impacto de un LoRA pequeno en una tarea de reescritura minima.

## Benchmarks y rendimiento

Evaluacion del autor sobre 100 lineas reservadas, en CPU con llama.cpp y 4 hilos:

| Metrica | Phi-4-mini sin ajustar | Horen tidy |
|---|---|---|
| Coincidencia exacta con la referencia tidy | 55 / 100 | 88 / 100 |
| Palabras anadidas que no se dijeron | 9 | 1 |
| Palabras reales eliminadas | 23 | 10 |
| Palabras de dialecto escoces conservadas | 12 / 15 | 14 / 15 |

Latencia tipica: aproximadamente 1,6 segundos por linea en 4 hilos de CPU. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el repositorio ocupa 2,8 GB y el fichero GGUF Q5_K_M se corresponde con un modelo de 3.836.021.856 parametros cuantizado a 5 bits, por lo que el peso del fichero ronda los 2,5-2,8 GB y la memoria residente es de ese orden mas la cache KV.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU con llama.cpp.
- GPU de consumo: cabe en cualquier GPU con 4 GB o mas de VRAM si se opta por ejecutarlo via llama.cpp con aceleracion, aunque el autor no documenta pruebas en GPU.
- Opciones de despliegue: llama.cpp (unico backend documentado), con etiqueta endpoints_compatible para exponerlo en servidores compatibles con la API de inferencia.
- Latencia y throughput estimados: unos 1,6 s por linea en 4 hilos de CPU; no se proporcionan cifras de throughput agregado ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| horen-tidy (este) | 3.836.021.856 | No disponible | Limpieza de transcripciones en ingles, GGUF Q5_K_M | MIT | Hugging Face, 0 descargas |
| microsoft/Phi-4-mini-instruct | Mismo modelo base | No disponible | Instrucciones generales en ingles | MIT | Hugging Face (modelo oficial) |
| Modelos de post-edicion de ASR especificos | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable identificable con datos en la informacion proporcionada es el propio modelo base, sobre el que horen-tidy mejora la coincidencia exacta en la tarea de limpieza (88/100 frente a 55/100) a cambio de especializarse y perder generalidad. No se dispone de datos de otros modelos de postprocesado de dictado para establecer una comparativa adicional.

## Limitaciones y advertencias

- Uso restringido al ingles; la model card no declara soporte de otros idiomas.
- Riesgo de alucinacion bajo pero no nulo: en la evaluacion del autor el modelo anadio 1 palabra no pronunciada en 100 lineas; en produccion conviene controlar que no se inserten palabras en dictados sensibles.
- Puede eliminar palabras reales: se documentan 10 palabras eliminadas de 100 lineas, por lo que no es adecuado cuando la fidelidad literal es critica (transcripciones legales, medicas).
- Datos de entrenamiento procedentes del AMI Meeting Corpus (ingles de reuniones, con presencia de dialecto escoces): el comportamiento fuera de ese dominio y de esos registros no esta evaluado.
- No se especifica la longitud de contexto soportada; las lineas largas o dictados extensos podrian truncarse.
- Riesgo de sesgos heredados del modelo base y del corpus; no se han publicado analisis de sesgo.
- El repositorio tiene 0 descargas y 0 likes y se actualizo el mismo dia de su creacion: es un artefacto recien publicado y sin validacion externa.
- La licencia MIT permite uso comercial, pero el corpus AMI esta bajo CC BY 4.0 y requiere atribucion (Carletta et al., 2005) en los trabajos derivados.
- La cuantizacion Q5_K_M implica perdida de precision frente a pesos sin cuantizar; no se han publicado metricas comparando el modelo fusionado en precision completa con la version GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/jamiefra-1988/horen-tidy
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- AMI Meeting Corpus (licencia CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
