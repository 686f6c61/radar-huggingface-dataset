# experimentalmachines/Qwen3-1.7B-q8kv-ExecuTorch

## Resumen

Qwen3-1.7B-q8kv-ExecuTorch es una version cuantizada y empaquetada para ExecuTorch del modelo Qwen/Qwen3-1.7B, publicada por experimentalmachines. El objetivo es ejecutar el modelo en el dispositivo (on-device), concretamente en Android sobre CPU mediante XNNPACK, con pesos de 4 bits (esquema 8da4w con GPTQ) y una cache KV de 8 bits (int8) que reduce el consumo de memoria frente a la variante con cache fp32.

El repositorio incluye cinco ficheros .pte con ventanas de contexto de 2k, 4k, 8k, 16k y 32k tokens, todos con los mismos pesos y entre 1,28 GB y 1,35 GB de tamano. La relevancia principal es practica: demuestra que un modelo de 1,7B parametros puede mantener ventanas de hasta 32k tokens en un telefono de gama alta con 12 GB de RAM, a costa de una perdida de calidad medible (KL medio de 1,08 frente al modelo original, por encima del limite de calidad de 0,10 fijado por los autores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-1.7B); empaquetado con ExecuTorch |
| Parametros totales | 1,7B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens (un fichero por ventana) |
| Tipos de cuantizacion | Pesos 4 bits (8da4w, GPTQ); cache KV en int8 (q8kv) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch .pte (XNNPACK) |

## Arquitectura y entrenamiento

El modelo es una derivada cuantizada de Qwen/Qwen3-1.7B (revision 70d244cc86cc), un transformer de 1,7B parametros. La cuantizacion aplicada es 8da4w con GPTQ: activaciones de 8 bits y pesos de 4 bits, orientada a los kernels cuantizados de ExecuTorch y al backend XNNPACK para CPU. La innovacion especifica de esta publicacion es la cache KV en int8, que reduce de forma notable la memoria ocupada por la cache durante la generacion.

No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni innovaciones adicionales como decodificacion especulativa. El empaquetado se realizo con ExecuTorch 1.5.1 y requiere los custom ops de LLM y los kernels cuantizados de ExecuTorch para su ejecucion.

## Capacidades

- Generacion de texto autoregresiva en el dispositivo, con ventanas configurables de 2k a 32k tokens.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-1.7B (no se detallan capacidades especificas en la informacion disponible).
- Ejecucion en CPU de Android mediante XNNPACK, sin GPU ni aceleradores dedicados.
- Cache KV de 8 bits para reducir el uso de memoria en contextos largos.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en Android con privacidad por diseno: el modelo corre integramente en el telefono con pesos de 4 bits y cache int8, de modo que las conversaciones no salen del dispositivo; la ventana de hasta 8k tokens es suficiente para sesiones multi-turno con historial.
- Resumen y analisis de documentos largos en movilidad: los ficheros de 16k y 32k permiten procesar articulos, correos o informes extensos sin conexion, aunque con la perdida de calidad documentada.
- Autocompletado y redaccion asistida en aplicaciones de notas: con la ventana de 2k, el modelo genera a 16,7 tok/s en un POCO X8 Pro Max (Dimensity 9500s), lo que resulta viable para sugerencias interactivas.
- Clasificacion y extraccion de informacion en pipelines offline: procesar lotes de texto en el propio dispositivo para tareas de etiquetado o extraccion de campos, evitando costes de API y dependencias de red.
- Prototipado de aplicaciones LLM on-device con ExecuTorch: sirve como referencia reproducible (hashes SHA-256 verificados en telefono) para desarrolladores que integren ExecuServe u OpenWeights en apps Android.
- Evaluacion de compromisos memoria-calidad en investigacion: los cinco ficheros con la misma cuantizacion de pesos y distintas ventanas permiten medir el impacto de la cache int8 frente a fp32 en escenarios reales de movil.

## Benchmarks y rendimiento

Mediciones en un POCO X8 Pro Max (Dimensity 9500s, 12 GB), ExecuServe 0.1.2, solo CPU, con la ventana casi llena. Velocidad de escritura en tok/s (mediana de cuatro prompts) y memoria en MB:

| Ventana | Escritura, 32-bit / 8-bit | Ganancia | Lectura, ganancia | Recall de 6, 32-bit / 8-bit | Memoria MB, 32-bit / 8-bit |
|---|---|---|---|---|---|
| 2k | 10,0 / 16,7 | 1,69x | 1,10x | 6 / 6 | no registrado |
| 4k | 6,1 / 12,6 | 2,05x | 1,06x | 5 / 6 | 2176 / 1525 |
| 8k | 3,4 / 8,0 | 2,34x | 1,14x | 5 / 6 | 3072 / 1756 |
| 16k | 1,5 / 4,9 | 3,36x | 1,23x | 6 / 5 | 4857 / 2217 |
| 32k | ninguno / 2,6 | no disponible | no disponible | ninguno / 0 | ninguno / 3192 |

A 32k, Android cerro la app por memoria en todas las ejecuciones del fichero de 32 bits; el fichero de 8 bits solo corrio en una build de prueba de ExecuServe con limite de memoria ampliado (la app publicada requiere la version 0.1.4 o superior). En PC, el modelo original encontro 1 de los 6 hechos a 32k.

Calidad frente al modelo fp32 de Hugging Face, medida en x86 con ExecuTorch 1.5.1 sobre los ficheros de 2k (141 prompts retenidos, primer token; 1416 tokens a lo largo de las respuestas del modelo fp32):

| Metrica | Cache int8 | Cache fp32 |
|---|---|---|
| Retenidos: primer token de fp32 conservado | 86,5% | 87,9% |
| Retenidos: KL medio | 1,079 | 0,573 |
| A lo largo de respuestas: token de fp32 conservado | 88,3% | 90,2% |
| A lo largo de respuestas: KL medio | 0,292 | 0,273 |

El modelo incumple uno de los limites de calidad de los autores: KL medio de 1,08 frente al original, con un limite de 0,10 (la variante con cache de 32 bits obtiene 0,57). Son medidas de primer token y de distribucion sobre un conjunto pequeno, no de precision en tareas.

## Requisitos de hardware

- Inferencia en CPU de Android con XNNPACK; no requiere GPU.
- Tamano de los ficheros: entre 1,28 GB (2k) y 1,35 GB (32k).
- Memoria en telefono (medida en POCO X8 Pro Max con 12 GB): 1.525 MB a 4k, 1.756 MB a 8k, 2.217 MB a 16k y 3.192 MB a 32k con cache int8; con cache fp32 sube a 2.176 MB a 4k, 3.072 MB a 8k y 4.857 MB a 16k.
- A 32k con cache fp32 la app se cierra por memoria en Android; se necesita el fichero int8 y ExecuServe 0.1.4 o superior.
- Rendimiento medido: de 16,7 tok/s (2k) a 2,6 tok/s (32k) en escritura con cache int8.
- Despliegue: runtime de ExecuTorch con custom ops de LLM y kernels cuantizados; aplicaciones ExecuServe y OpenWeights. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / ejecucion | Licencia |
|---|---|---|---|---|
| Qwen3-1.7B-q8kv-ExecuTorch | 1,7B | hasta 32.768 tokens | .pte, ExecuTorch/XNNPACK en CPU Android | Apache 2.0 |
| Qwen/Qwen3-1.7B (original fp32) | 1,7B | no disponible | safetensors, Hugging Face | Apache 2.0 |
| Qwen3-1.7B-f32kv-ExecuTorch | 1,7B | hasta 16.384 tokens (32k falla por memoria) | .pte, ExecuTorch/XNNPACK | Apache 2.0 |

Frente al modelo original, esta variante sacrifica calidad (KL medio 1,08 frente a 0,57 de la cache fp32) a cambio de ejecucion on-device con menor memoria y mayor velocidad en contextos largos. Frente a la variante f32kv del mismo autor, la q8kv gana en velocidad (hasta 3,36x a 16k) y memoria (2.217 MB frente a 4.857 MB a 16k), y es la unica que permite cargar 32k en el telefono probado.

## Limitaciones y advertencias

- Calidad degradada: KL medio de 1,08 frente al modelo original, por encima del limite de 0,10 de los autores; una minoria de prompts concentra la diferencia.
- A 32k tokens el recall medido es 0 de 6 en el telefono, y el modelo original en PC solo encontro 1 de 6 hechos.
- A 32k con cache fp32 la aplicacion se cierra por memoria en Android; el fichero int8 requiere ExecuServe 0.1.4 o superior.
- Las metricas de calidad se midieron sobre un conjunto pequeno (141 prompts, 1416 tokens) y no representan precision en tareas.
- Los ficheros de 4k a 32k comparten pesos con los de 2k y no se evaluaron por separado en calidad.
- Requiere un runtime especifico (ExecuTorch con custom ops de LLM y kernels cuantizados); no es un formato portable a otros motores.
- Sesgos, riesgo de alucinacion e idiomas soportados: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 heredada del modelo base, con los ficheros de licencia originales incluidos sin cambios; uso comercial permitido segun esos terminos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-1.7B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante con cache fp32: https://huggingface.co/experimentalmachines/Qwen3-1.7B-f32kv-ExecuTorch
- Articulo del estudio: https://experimentalmachines.org/experiments/kv-cache-apps/
- OpenWeights: https://github.com/ExperimentalMachines/openweights
- Licencia: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
