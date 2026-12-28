# experimentalmachines/Qwen2.5-3B-Instruct-q8kv-ExecuTorch

## Resumen

Qwen2.5-3B-Instruct-q8kv-ExecuTorch es una distribucion cuantizada del modelo Qwen2.5-3B-Instruct de Alibaba Qwen, preparada por experimentalmachines para ejecucion en CPU mediante XNNPACK dentro del runtime ExecuTorch. El artefacto esta pensado para inferencia en dispositivo (Android, x86) y se caracteriza por almacenar la cache KV en 8 bits en lugar de 32, lo que reduce el consumo de memoria y acelera la generacion con ventanas de contexto casi llenas.

El paquete incluye cinco ficheros `.pte` (formato de modelo ejecutable de ExecuTorch) con pesos cuantizados a 4 bits (esquema `8da4w-GPTQ`) y ventanas de contexto fijas de 2k, 4k, 8k, 16k y 32k tokens. El tamano de cada fichero oscila entre 2,05 GB y 2,12 GB, frente a los 10,4 GB totales del repositorio. La anchura de la cache queda fijada dentro de cada fichero.

Su relevancia radica en demostrar una via de despliegue de un modelo de 3.000 millones de parametros en telefonos y equipos sin GPU, combinando cuantizacion de pesos, cache KV de 8 bits y kernels cuantizados de ExecuTorch. No obstante, el propio autor advierte de que estos ficheros concretos no se han cronometrado en telefono y de que la validacion de calidad es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-3B-Instruct), compilada a ExecuTorch (.pte) para CPU con XNNPACK |
| Parametros totales | Aproximadamente 3.000 millones (modelo base Qwen2.5-3B-Instruct; cifra no detallada en la model card) |
| Parametros activos | No disponible (arquitectura densa, no MoE) |
| Longitud de contexto | Hasta 32.768 tokens; ventanas fijas por fichero: 2.048, 4.096, 8.192, 16.384 y 32.768 |
| Tipos de cuantizacion | Pesos en 4 bits (8da4w-GPTQ, grupo 32) y cache KV en 8 bits (q8kv) |
| Idiomas soportados | No disponibles en la informacion proporcionada (heredados de Qwen2.5, sin listado en la model card) |
| Licencia | qwen-research (campo `other` en el repositorio, con `license_name: qwen-research`) |
| Formato de pesos | ExecuTorch `.pte` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer denso de Qwen con instruccion afinada, del que esta publicacion es un derivado cuantizado (revision `aa8e72537993` del modelo base). El trabajo de experimentalmachines no reentrena el modelo: reutiliza exactamente los pesos de 4 bits de su publicacion previa `Qwen2.5-3B-Instruct-ExecuTorch` y anade una cache KV de 8 bits integrada en los ficheros `.pte`.

La compilacion se ha realizado con ExecuTorch 1.5.1, requiere esa version o posterior junto con los operadores personalizados de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados. Segun el autor, cinco de sus ficheros con cache de 8 bits, procedentes de cinco familias de modelos, tambien se ejecutaron en las versiones 1.6.0 y 1.7.0 sobre x86. La anchura de la cache KV esta fijada internamente en cada fichero, de modo que no es configurable en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional en modo instruccion, heredada de Qwen2.5-3B-Instruct.
- Soporte de tool calling / function calling, verificado de forma parcial por el autor (la comprobacion de calidad se hizo sobre unas pocas instrucciones de tool calling).
- Generacion de codigo y respuestas a matematicas, capacidades propias del modelo base, no evaluadas especificamente en esta publicacion.
- Razonamiento en varios pasos y uso como agente de bajo coste, limitado por el tamano de 3.000 millones de parametros.
- Funcionamiento sin GPU en CPU mediante XNNPACK, orientado a Android y a equipos x86.
- Ventana de contexto configurable a priori entre 2k y 32k tokens eligiendo el fichero correspondiente.
- No se documentan capacidades de vision, audio ni modo de pensamiento en esta publicacion.

## Casos de uso

- Asistentes conversacionales en Android sin conexion: el fichero de 4k o 8k permite mantener conversaciones multi-turno en un telefono sin GPU, con aproximadamente 2,06 GB de pesos y una cache KV reducida a 8 bits.
- Autocompletado y redaccion en aplicaciones ofimaticas de escritorio: el fichero de 2k, de 2,05 GB, es adecuado para tareas cortas de redaccion y revision ejecutadas en CPU x86 dentro de la aplicacion.
- Atencion al cliente integrada en el dispositivo: con el fichero de 16k o 32k se pueden gestionar hilos largos de conversacion sin enviar datos a la nube, lo que encaja en escenarios con requisitos de privacidad.
- Agentes locales con tool calling en aplicaciones moviles: la publicacion cita instrucciones de tool calling como criterio de validacion, por lo que el modelo puede invocar funciones de la aplicacion anfitriona en flujos sencillos.
- Clasificacion y extraccion de informacion en lotes de documentos: el fichero de 8k permite procesar documentos medianos localmente en estaciones x86 sin requisitos de GPU.
- Prototipado y evaluacion de ExecuTorch: sirve como referencia reproducible para desarrolladores que quieran medir el impacto de la cache KV de 8 bits en sus propias aplicaciones.
- Asistencia dentro de entornos sin acceso a red: al ser un paquete ejecutable autonomo con runtime ExecuTorch, encaja en despliegues aislados donde no se permite acceso a servicios en linea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara una comprobacion cualitativa frente al modelo original sobre unas pocas instrucciones de tool calling, en la que los cinco ficheros conservan el "primer token original" en 12 de 12 casos. Tampoco se ha ejecutado aun una comparacion amplia frente a la variante de cache de 32 bits.

| Metrica | Resultado publicado |
|---|---|
| Calidad frente al modelo original (tool calling) | 12 de 12 primeros tokens coincidentes en los cinco ficheros |
| Velocidad de generacion en telefono | No medida para estos ficheros |
| Mejora de velocidad de cache de 8 bits frente a 32 bits | 1,2 a 3,4 veces mas rapida en un estudio previo con otros cuatro modelos, con la ventana casi llena |
| Latencia de lectura del prompt | Igual o ligeramente inferior en ese mismo estudio |

## Requisitos de hardware

- Memoria de pesos: entre 2,05 GB (ventana de 2k) y 2,12 GB (ventana de 32k) por fichero `.pte`, mas la cache KV de 8 bits y las activaciones.
- CPU de destino: x86 o ARM con soporte para XNNPACK; el caso de uso declarado es Android y equipos x86.
- GPU: no es necesaria; el paquete se ejecuta en CPU. No se documenta soporte de GPU en la model card.
- Encaje en hardware de consumo: al rondar los 2 GB en disco y ejecutarse en CPU, cabe en telefonos y portatiles sin GPU dedicada, aunque el autor no aporta mediciones de memoria en telefono.
- Opciones de despliegue: aplicaciones basadas en ExecuTorch 1.5.1 o posterior, concretamente las apps `openweights` y ExecuServe (en esta ultima el nombre corto del modelo termina en `-q8kv`).
- Throughput y latencia: no disponibles para estos ficheros; solo se dispone del rango general de mejora de 1,2 a 3,4 veces frente a la cache KV de 32 bits obtenido en un estudio con otros cuatro modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct-q8kv-ExecuTorch | Aprox. 3.000 M | Hasta 32.768 tokens (fichero por ventana) | Pesos 4 bits, cache KV 8 bits, `.pte` | qwen-research | Inferencia en CPU con ExecuTorch/XNNPACK |
| experimentalmachines/Qwen2.5-3B-Instruct-ExecuTorch | Aprox. 3.000 M | No disponible | Pesos 4 bits, cache KV 32 bits, `.pte` | qwen-research | Misma familia de pesos; menor velocidad con ventana llena segun el estudio del autor |
| Qwen/Qwen2.5-3B-Instruct | Aprox. 3.000 M | No disponible en la informacion proporcionada | Pesos originales | qwen-research | Modelo base; requiere conversiones adicionales para CPU movil |
| Otros modelos de 3B para ejecucion en dispositivo | No disponible | No disponible | No disponible | No disponible | No se dispone de datos suficientes en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia `qwen-research`: la publicacion hereda exactamente los terminos del modelo base, y el propio tag de licencia es `other`. Conviene revisar las condiciones antes de cualquier uso comercial.
- Sin mediciones en telefono: el autor indica expresamente que estos ficheros no se han cronometrado en un dispositivo movil; las ganancias de velocidad proceden de un estudio distinto con otros cuatro modelos.
- Ventana fija por fichero: no es posible cambiar la longitud de contexto sin descargar otro archivo. El paquete de 32k anade solo 70 MB sobre el de 2k, pero el consumo real de la cache no se detalla.
- Validacion de calidad muy limitada: solo se comprueba el primer token en 12 casos de tool calling; no hay evaluacion comparativa frente a la cache de 32 bits.
- Riesgo de alucinacion propio de un modelo de 3.000 millones de parametros en tareas de razonamiento complejo; no se ha medido en esta publicacion.
- Idiomas soportados no documentados en la model card; no se garantiza un rendimiento multilingue uniforme.
- Requiere versiones concretas del runtime: ExecuTorch 1.5.1 o superior, operador `llama::custom_quantized_sdpa` y kernels cuantizados; una integracion no actualizada fallara.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que implica una base de usuarios praticamente inexistente y soporte comunitario muy limitado.
- Al tratarse de un derivado cuantizado, no se pueden reutilizar de forma directa las herramientas de cuantizacion adicionales de la comunidad para safetensors o GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/experimentalmachines/Qwen2.5-3B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Publicacion previa con cache de 32 bits: https://huggingface.co/experimentalmachines/Qwen2.5-3B-Instruct-ExecuTorch
- Estudio de cache KV del autor: https://experimentalmachines.org/experiments/kv-cache-apps/
- Aplicacion openweights: https://github.com/alpharomercoma/openweights
