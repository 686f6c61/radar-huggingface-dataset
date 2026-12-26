# MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF

## Resumen

Wicked NemoChonk 95B-A7B Mistral 5 Nano GGUF es una cuantizacion en formato GGUF del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, un transformer de tipo MoE (mixture of experts) con 95.192.439.439 parametros totales y 7.000 millones de parametros activos (A7B). Publicado por el usuario MouseWurX bajo la metodologia propia "WickTrim", el objetivo es servir una version reducida (entre 27,3 GB y 45,9 GB) que pueda ejecutarse en equipos domesticos mediante llama.cpp, manteniendo la fidelidad respecto al modelo original de Mistral.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de 95B de parametros totales con 7B activos en GPUs de consumo o configuraciones de CPU+GPU mixtas (con `--cpu-moe`), a coste de una degradacion medible pero documentada por el autor. El autor compara sus errores de prediccion de siguiente token frente a cuantizaciones de Xylolabs y Unsloth en tres corpus (Wikipedia, c codigo y otro codigo), lo que aporta transparencia cuantitativa poco habitual en publicaciones de cuantizaciones comunitarias.

El modelo esta licenciado bajo `mistral-5-ecosystem-open-weight-license` y esta pensado exclusivamente para generacion de texto conversacional; no se ha validado en tareas de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (variante NemoChonk de Mistral) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | aproximadamente 7.000 millones (A7B) |
| Longitud de contexto | hasta 32.768 tokens en ejemplo de ejecucion; no se indica maximo oficial en la informacion disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, IQ3_XXS, IQ3_M (cuantizacion mixta con imatrix, metodologia WickTrim) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (llama.cpp) |

Otras caracteristicas tecnicas: cuantizacion mixta (`mixed-precision`), uso de matriz de importancia (`imatrix`), compatible con endpoints, tamano del repositorio 268,2 GB, creado el 23 de diciembre de 2026 y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo subyacente es la variante MoE NemoChonk-Nano-95B-A7B-Preview de Mistral, que activa aproximadamente 7.000 millones de parametros por token sobre un total de 95.192.439.439. La publicacion de MouseWurX no contiene detalles sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones arquitectonicas mas alla de su naturaleza MoE. El autor indica que este repositorio no es un lanzamiento oficial de Mistral y que Mistral no lo respalda.

La innovacion tecnica destacable de este fork es la metodologia WickTrim, combinada con `imatrix` y precision mixta, que segun el autor reduce el error de prediccion del siguiente token frente a recetas estandar como las de llama.cpp. El autor reporta errores cuantitativos frente al modelo original (por ejemplo, 0,128 en Wikipedia y 0,215 en codigo C para el archivo de 27,3 GB; 0,019 en Wikipedia y 0,048 en codigo C para el de 45,9 GB). Los archivos menores (27 y 34 GB) muestran un problema de repeticion en una de cada cuatro respuestas largas segun las pruebas del autor.

## Capacidades

- Generacion de texto conversacional y multi-turno.
- Inferencia eficiente en hardware modesto gracias a su estructura MoE con 7B activos.
- Compresion cuantitativa controlada mediante cuantizacion mixta e imatrix, con metricas de fidelidad publicadas.
- Compatible con llama.cpp, ollama y otros runtimes que soporten GGUF y arquitectura NemoChonk.
- Restriccion explicita: el autor indica que solo se ha probado en texto, no en imagenes; no se confirman capacidades de vision.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion.
- Multilingue: no disponible.

## Casos de uso

- Ejecucion local de un modelo de 95B en escritorios con GPU de 40-48 GB (por ejemplo, RTX 4090 o A6000) usando el archivo de 40 GB IQ3_XXS con `-ngl 99` y contexto de 32.768 tokens.
- Servidores con GPU pequena y RAM amplia: despliegue con `--cpu-moe` manteniendo los expertos en RAM del sistema y atendiendo usuarios concurrentes via llama-server.
- Estudio academico de tecnicas de cuantizacion: comparacion directa de fidelidad entre WickTrim, GSQ-RCO y recetas de Unsloth usando los errores publicados.
- Asistentes conversacionales internos con politicas de privacidad estrictas que no permitan salida a la nube, aprovechando la ejecucion local en GGUF.
- Prototipado de pipelines de generacion de texto en workflows de CI/CD que requieran modelos violentos a nivel de VRAM, eligiendo el archivo en funcion del presupuesto de memoria disponible.
- Analisis estatico o generacion asistida de codigo en entornos aislados, teniendo en cuenta los errores medidos en codigo C y otros lenguajes (0,048 a 0,215 dependiendo del archivo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos provistos por el autor son metricas de error de prediccion del siguiente token frente al modelo original de Mistral:

| Archivo | Tamano | Error Wikipedia | Error C | Error otro codigo |
|---|---|---|---|---|
| 27.3GB-IQ2_XXS | 27,3 GB | 0,128 | 0,215 | 0,171 |
| 29.8GB-IQ2_XXS | 29,8 GB | 0,114 | 0,200 | 0,160 |
| 34.0GB-IQ2_M | 34,0 GB | 0,071 | 0,144 | 0,108 |
| 40.0GB-IQ3_XXS | 40,0 GB | 0,032 | 0,076 | 0,057 |
| 45.9GB-IQ3_M | 45,9 GB | 0,019 | 0,048 | 0,035 |

El autor compara ademas con cuantizaciones alternativas en las mismas metricas, senalando que hasta 46 GB sus archivos son competitivos frente a Xylolabs GSQ-RCO y Unsloth, pero que a partir de 50 GB (donde WickTrim no ofrece archivos) los de competidores tienen menor error.

## Requisitos de hardware

- VRAM estimada: 27,3 GB (IQ2_XXS minimo), 34 GB (IQ2_M), 40 GB (IQ3_XXS), 46 GB (IQ3_M); sumar overhead para contexto (32.768 tokens provoca un consumo adicional significativo de KV cache).
- GPUs recomendadas: RTX 6000 Ada / RTX 4090 48 GB para los archivos medios; A6000, L40S o H100 para los mayores. En tarjetas de 24 GB conviene `--cpu-moe` para los expertos.
- Cabe en consumer GPU en el rango 40-48 GB; en configuraciones de 24 GB solo mediante offload de expertos a RAM.
- Despliegue: llama.cpp (`llama-server`), Ollama (si soporta la arquitectura NemoChonk), y cualquier runtime compatible con GGUF. Ejemplo del autor: `llama-server -m Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-40.0GB-IQ3_XXS.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles. El autor indica que no ha cronometrado la ejecucion con `--cpu-moe`.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Error aprox. (Wikipedia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked NemoChonk 40 GB IQ3_XXS | 95B (7B activos) | 40 GB | 0,032 | Mistral 5 Ecosystem | Hugging Face |
| Xylolabs GSQ-RCO 50 GB | 95B (7B activos) | 50 GB | 0,008 | Mistral 5 Ecosystem | Hugging Face |
| Unsloth UD-Q3_K_XL 50 GB | 95B (7B activos) | 50 GB | 0,009 | Mistral 5 Ecosystem | Hugging Face |
| Mistral original (BF16) | 95B (7B activos) | 53 GB | 0 (referencia) | Mistral 5 Ecosystem | Hugging Face |

En rangos de 27-46 GB, WickTrim ofrece error competitivo mientras los otros proveedores no cubren todos los tamanos; a partir de 50 GB, Xylolabs y Unsloth tienen archivos con menor error pero mayor tamano.

## Limitaciones y advertencias

- El modelo es una cuantizacion, no un lanzamiento oficial de Mistral; no esta respaldado por Mistral.
- Los archivos de 27 y 34 GB muestran repeticiones en aproximadamente 1 de cada 4 respuestas largas segun pruebas del autor.
- No se ha validado en tareas de vision pese a que el modelo GGPUF proviene de un modelo base que podria tener otras capacidades.
- Idiomas soportados no documentados; no se garantiza rendimiento en castellano.
- Riesgo de alucinacion consustancial a los modelos cuantizados a baja precision (especialmente IQ2).
- Licencia `mistral-5-ecosystem-open-weight-license`: restricciones de uso comercial no especificadas en la informacion disponible; consultar el archivo LICENSE.md del repositorio.
- No se proporcionan benchmarks convencionales (MMLU, HumanEval, GSM8K), solo errores de prediccion del siguiente token.
- Latencia y throughput en modo `--cpu-moe` no documentados.
- No se dispone de informacion sobre soporte de tool calling, agentes o funcionamiento multilingue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Paper tecnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo WickTrim en GitHub: https://github.com/MouseWurX/WickTrim
- Perfil MouseWurX en Hugging Face: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Cuantizacion de referencia Xylolabs: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Cuantizacion de referencia Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- arXiv referenciados en tags: arxiv:2505.22988 y arxiv:2611.26157
