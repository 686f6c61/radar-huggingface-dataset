# experimentalmachines/Phi-4-mini-instruct-3.8B-q8kv-ExecuTorch

## Resumen

Phi-4-mini-instruct-3.8B-q8kv-ExecuTorch es una cuantizacion derivada de microsoft/Phi-4-mini-instruct (revision `cfbefacb9925`) preparada por experimentalmachines para su ejecucion en CPU mediante ExecuTorch y el backend XNNPACK. Se distribuye como ficheros `.pte` listos para Android y para escritorio x86, con pesos cuantizados a 4 bits (8da4w, GPTQ) y, como novedad respecto a la version anterior publicada por el mismo autor, la cache KV almacenada en 8 bits en lugar de 32.

El modelo resuelve un problema de despliegue en el borde: ejecutar un modelo de 3.800 millones de parametros en dispositivos con memoria muy limitada, reduciendo el espacio ocupado por la cache KV durante la generacion autorregresiva. Cada fichero fija el tamano de ventana en su interior (2k, 4k, 8k, 16k y 32k tokens) y cuesta aproximadamente 3,05-3,07 GB en disco, con un unico conjunto de pesos de 4 bits compartido entre variantes.

Es relevante ahora porque el autor documenta que, en su estudio previo sobre otros cuatro modelos, la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, con mayor ganancia en ventanas largas y menor consumo de memoria. Como contrapartida, los ficheros no superan el control de calidad de decisiones del autor, y los datos de velocidad no se han medido aun en telefono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de microsoft/Phi-4-mini-instruct); exportada a ExecuTorch con backend XNNPACK |
| Parametros totales | 3,8B (modelo base); ficheros de 3,05-3,07 GB por ventana |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens segun el fichero `.pte` |
| Tipos de cuantizacion | Pesos 4 bits 8da4w con GPTQ; cache KV en 8 bits (`int8-kv-cache`); kernel `llama::custom_quantized_sdpa` |
| Idiomas soportados | no disponible |
| Licencia | MIT (derivada de microsoft/Phi-4-mini-instruct, misma licencia; incluye `LICENSE` y `NOTICE.md` originales) |
| Formato de pesos | `.pte` (ExecuTorch); peso total del repo 15,3 GB |

Ficheros disponibles:

| Fichero | Ventana | Tamano | Primer token original conservado |
|---|---|---|---|
| `xnnpack/Phi-4-mini-instruct-3.8B-q8kv-8da4w-gptq-2k.pte` | 2.048 tokens | 3,05 GB | 7 de 8 |
| `xnnpack/Phi-4-mini-instruct-3.8B-q8kv-8da4w-gptq-4k.pte` | 4.096 tokens | 3,05 GB | 7 de 8 |
| `xnnpack/Phi-4-mini-instruct-3.8B-q8kv-8da4w-gptq-8k.pte` | 8.192 tokens | 3,05 GB | 8 de 8 |
| `xnnpack/Phi-4-mini-instruct-3.8B-q8kv-8da4w-gptq-16k.pte` | 16.384 tokens | 3,06 GB | 8 de 8 |
| `xnnpack/Phi-4-mini-instruct-3.8B-q8kv-8da4w-gptq-32k.pte` | 32.768 tokens | 3,07 GB | 8 de 8 |

## Arquitectura y entrenamiento

El artefacto es un export de ExecuTorch de un transformer de 3,8B parametros, no un entrenamiento nuevo. Los pesos proceden de microsoft/Phi-4-mini-instruct y son identicos a los de la publicacion anterior del autor con cache de 32 bits (experimentalmachines/Phi-4-mini-instruct-3.8B-ExecuTorch); lo unico que cambia en esta release es la anchura de la cache KV, fijada dentro de cada fichero. La cuantizacion aplicada es 8da4w con GPTQ, y requiere las operaciones personalizadas del LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados de ExecuTorch.

Los artefactos se construyeron con ExecuTorch 1.5.1 y necesitan esa version o posterior. El autor indica que cinco de sus ficheros con cache de 8 bits, procedentes de cinco familias de modelos distintas, tambien funcionaron en las versiones 1.6.0 y 1.7.0 sobre x86. No se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto y seguimiento de instrucciones (`pipeline_tag: text-generation`, sufijo `-instruct` heredado del modelo base).
- Ejecucion en dispositivo en CPU mediante XNNPACK, orientada a Android y tambien a x86, sin requerir GPU.
- Gestion de contexto con cinco ventanas precompiladas: 2k, 4k, 8k, 16k y 32k tokens.
- Reduccion de memoria y de tiempo de escritura de respuesta con cache KV de 8 bits, con ganancias que crecen a mayor longitud de ventana.
- Integracion con las aplicaciones `openweights` y ExecuServe para Android; en ExecuServe el nombre corto del modelo termina en `-q8kv`.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues o modalidades adicionales: no disponible en la informacion proporcionada para este artefacto.

## Casos de uso

- Asistentes de texto en Android: empaquetar el fichero de 2k (3,05 GB) en una app que mantenga la conversacion en el dispositivo; la cache de 8 bits reduce el coste de reescritura de la cache en cada turno cuando la ventana se acerca al limite.
- Resumen y reescritura de documentos en escritorio x86: usar el fichero de 16k para procesar articulos o informes de varias paginas en local, con ExecuTorch 1.5.1 o superior y el backend XNNPACK sobre CPU.
- Extraccion de campos y clasificacion de texto en pipelines offline: noticias, correos o formularios procesados en lotes sobre el fichero de 4k, evitando enviar datos a servicios externos.
- Chat de atencion al usuario con contexto largo en el movil: el fichero de 8k o 16k cubre hilos multi-turno extensos, donde la cache de 8 bits ofrece el mayor ahorro de tiempo de escritura segun el patron medido por el autor en ventanas casi llenas.
- Autocompletado y asistencia a la redaccion en editores: el fichero de 2k encaja en un flujo interactivo de baja latencia por turno, con 3,05 GB de almacenamiento y cache reducida.
- Generacion de resumenes de sesiones largas en dispositivos sin GPU: el fichero de 32k permite mantener hasta 32.768 tokens de contexto con un incremento de solo 0,02 GB respecto al de 2k.
- Pruebas de integracion en CI sobre maquinas x86 sin GPU: validar la ejecucion de `.pte` con `openweights` o ExecuServe y comprobar el comportamiento de la API de generacion antes de publicar en Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

El autor publica, en cambio, mediciones de fidelidad frente al modelo original en fp32, tomadas con el fichero de 2k en x86 con ExecuTorch 1.5.1: 141 prompts retenidos (primer token) y 1.510 tokens a lo largo de las propias respuestas del original.

| Metrica | Cache de 8 bits | Cache de 32 bits |
|---|---|---|
| Retenidos: primer token del original conservado | 70,9% | 70,2% |
| Retenidos: KL media | 0,215 | 0,220 |
| A lo largo de las respuestas: token del original conservado | 90,5% | 90,9% |
| A lo largo de las respuestas: KL media | 0,103 | 0,101 |

El autor advierte de que se trata de un conjunto pequeno de medidas de primera eleccion y de distribucion, no de precision en tareas. La velocidad de estos ficheros no se ha cronometrado en telefono; en el estudio del autor sobre otros cuatro modelos, la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena y consumio menos memoria, mientras que la lectura del prompt tardo aproximadamente lo mismo o algo menos.

## Requisitos de hardware

- Almacenamiento: 3,05 GB por fichero (2k, 4k y 8k), 3,06 GB (16k) y 3,07 GB (32k); el repo completo ocupa 15,3 GB.
- Ejecucion prevista sobre CPU mediante XNNPACK, no sobre GPU: no requiere VRAM dedicada.
- Plataformas objetivo: Android y x86; cinco ficheros de cache de 8 bits del autor, de cinco familias de modelos, funcionaron en ExecuTorch 1.5.1 y tambien en 1.6.0 y 1.7.0 sobre x86.
- Compatibilidad con GPU de consumo (RTX 4090 y similares): no aplica, el artefacto esta pensado para CPU.
- Opciones de despliegue: ExecuTorch 1.5.1 o superior con las operaciones personalizadas del LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados; aplicaciones `openweights` y ExecuServe para Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.pte`.
- Latencia y throughput: no medidos en telefono por el autor; unica referencia cualitativa, las ganancias de 1,2x a 3,4x en escritura de respuesta obtenidas en su estudio sobre otros modelos con la ventana casi llena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y backend | Licencia | Estado de calidad declarado |
|---|---|---|---|---|---|
| experimentalmachines/Phi-4-mini-instruct-3.8B-q8kv-ExecuTorch (este) | 3,8B | 2k a 32k por fichero | `.pte`, cache KV 8 bits, XNNPACK | MIT | 7 de 8 y 8 de 8 en el control de primer token; KL 0,215 / 0,103 |
| experimentalmachines/Phi-4-mini-instruct-3.8B-ExecuTorch | 3,8B | no disponible | `.pte`, cache KV 32 bits | MIT | 7 de 8; KL 0,220 / 0,101 |
| microsoft/Phi-4-mini-instruct | 3,8B | no disponible | safetensors (fp32 de referencia) | MIT | Modelo original de referencia |

La ventaja frente a la version de 32 bits es la velocidad de escritura de la cache y el menor uso de memoria, a cambio de una fidelidad practicamente identica. No se han publicado comparativas frente a otros modelos cuantizados para ExecuTorch en la informacion disponible.

## Limitaciones y advertencias

- No supera el control de decision del autor: exige conservar el primer token del original en el 90% de los prompts en los que el modelo esta seguro y mantener la probabilidad dentro de unos limites. Los ficheros de 2k y 4k conservan 7 de 8 casos; la version de 32 bits tambien falla, con 7 de 8.
- La fidelidad medida sobre prompts retenidos es del 70,9% de primer token conservado, con KL media de 0,215: es una medida de distribucion, no de precision en tareas, y procede de un conjunto pequeno.
- La cache KV de 8 bits introduce deriva acumulada a lo largo de la generacion (90,5% de tokens conservados frente al 90,9% de la version de 32 bits), por lo que en respuestas largas puede divergir del modelo original.
- Las ventanas de 4k, 8k, 16k y 32k solo se sometieron al control de primer token, no a la medicion de KL.
- La latencia no esta cronometrada en telefono; las cifras de 1,2x a 3,4x provienen de un estudio con otros cuatro modelos y son indicativas, no medidas de este artefacto.
- Requiere ExecuTorch 1.5.1 o superior con las operaciones personalizadas cuantizadas; versiones anteriores no sirven.
- La anchura de la cache esta fijada dentro de cada fichero: no se puede cambiar la ventana en tiempo de ejecucion sin cargar otro `.pte`.
- No se declaran idiomas soportados en la ficha del artefacto, por lo que la cobertura multilingue debe validarse antes de usarlo en produccion.
- Uso comercial: la licencia MIT del modelo base se mantiene, con los ficheros `LICENSE` y `NOTICE.md` originales incluidos sin cambios; conviene revisar dichos ficheros y la licencia de Phi-4-mini-instruct antes de distribuir el derivado.
- El repositorio presenta 1 descarga y 0 likes: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Phi-4-mini-instruct-3.8B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct/resolve/main/LICENSE
- Release del mismo autor con cache de 32 bits: https://huggingface.co/experimentalmachines/Phi-4-mini-instruct-3.8B-ExecuTorch
- Estudio del autor sobre cache KV en aplicaciones: https://experimentalmachines.org/experiments/kv-cache-apps/
- Aplicacion openweights: https://github.com/alpharomercoma/openweights
