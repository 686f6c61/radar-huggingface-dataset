# kingjones777/DeepSeek-V4.1-Flash-1214-Uncensored-Super-Roc-Strix-Halo-GGUF

## Resumen

DeepSeek V4.1 Flash 1214 Uncensored Super Roc es una cuantizacion GGUF de precision mixta del modelo base DeepSeek V4.1 Flash 1214, publicada por el usuario kingjones777. Se trata de una variante "uncensored" (sin las capas de rechazo habituales del modelo original) optimizada especificamente para ejecutarse en el AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada (arquitectura Strix Halo, gfx1151) bajo Linux y Vulkan RADV.

El modelo emplea una arquitectura Mixture-of-Experts con 40 capas y 312 expertos enrutados retenidos por capa, de los cuales se seleccionan 6 por token mas 1 compartido. El total de parametros de los pesos ronda los 646.558.342.704 (unos 646,6 mil millones), y el repositorio ocupa 224,6 GB, repartidos en dos partes: los pesos del modelo (102,13 GB) y una tabla Engram de 110,60 GB que se lee bajo demanda desde NVMe local.

Su relevancia radica en que demuestra una via practica para ejecutar un modelo MoE de gran tamano en hardware de consumo de gama alta (un solo SoC con memoria unificada) mediante tensores ROCmIQ, decodificacion especulativa (DSpark) y un runtime especifico (fork ROCmFPX de llama.cpp sobre Vulkan). El autor reporta 162,1 tok/s de procesamiento de prompt y 20,2 tok/s en prosa, subiendo a 26,2 tok/s en codigo al anadir el cabezal Q8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), 40 capas, 312 expertos enrutados retenidos por capa, 6 seleccionados por token + 1 compartido |
| Parametros totales | 646.558.342.704 (aprox. 646,6 mil millones) |
| Parametros activos | no disponible (solo se indica 6 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 8.192 tokens en el perfil probado por el autor (maximo no disponible) |
| Tipos de cuantizacion | GGUF de precision mixta (Super Roc E312-P62); cabezal DSpark en Q8_0 con expertos MXFP4 y tensores FP32; alternativa IQ2 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos partes: `model/*.gguf` y tabla Engram en disco) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek V4.1 Flash 1214, de arquitectura Mixture-of-Experts. Esta version Super Roc conserva 40 capas y 312 expertos enrutados por capa, con 6 expertos seleccionados por token mas 1 compartido, y utiliza tensores ROCmIQ junto con una tabla Engram de gran tamano almacenada en disco que el runtime lee bajo demanda. Los pesos se reparten en dos ficheros GGUF: la parte 1 (102,13 GB, pesos del modelo) y la parte 2 (110,60 GB, tabla Engram).

El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan aqui. La innovacion tecnica destacada de esta publicacion es el soporte de decodificacion especulativa mediante cabezales drafter DSpark (un cabezal Q8 de 14,23B parametros con 3 capas, 5.120 de ancho oculto, 64 cabezas de atencion y 128 expertos enrutados con 3 seleccionados + 1 compartido) y una alternativa compacta IQ2 de 3,98 GB. El runtime requerido es el fork ROCmFPX de llama.cpp compilado con Vulkan (RADV), ya que los lectores GGUF convencionales y el runner HIP estandar de Super Roc 0.26.6 no son compatibles con esta release.

## Capacidades

- Generacion de texto conversacional y en prosa (20,2 tok/s medidos por el autor).
- Generacion de codigo: con el cabezal DSpark Q8 el rendimiento sube de 19,5 a 26,2 tok/s en respuestas Python.
- Soporte de tool calls y function calling (el perfil probado incluye "text and tool calls").
- Modo thinking desactivable (el perfil de prueba usa "thinking off").
- Decodificacion especulativa con hasta 3 tokens por borrador (Q8) o hasta 5 con umbral de confianza 0,4.
- Variante "uncensored": sin las capas de rechazo del modelo original.
- Capacidades multilingues: no disponible (no se documentan idiomas).

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con el cabezal DSpark Q8 el modelo alcanza 26,2 tok/s en respuestas Python, suficiente para autocompletado y generacion de funciones en un flujo interactivo sin depender de la nube.
- Chat conversacional privado en hardware propio: el modelo corre integramente en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, lo que permite mantener conversaciones multi-turno con contexto de 8.192 tokens sin salida de datos a terceros.
- Agentes con tool calling: el perfil probado incluye llamadas a herramientas, por lo que puede integrarse en pipelines de agentes que consulten APIs o ejecuten funciones locales.
- Evaluacion de modelos MoE de gran escala en hardware de consumo: sirve como banco de pruebas para medir el impacto de la decodificacion especulativa (DSpark) y de las cuantizaciones ROCmIQ en un SoC con memoria unificada.
- Generacion de texto sin filtros editoriales: la variante uncensored es adecuada para investigacion en seguridad, red teaming y estudio de sesgos, donde se necesita un modelo sin capas de rechazo.
- Procesamiento de prompts largos en local: los 162,1 tok/s de prompt processing a ~2K tokens permiten alimentar documentos extensos y obtener respuestas en tiempos razonables.
- Despliegue compatible con OpenAI API: el servidor expone `http://127.0.0.1:8080/v1` con el identificador `sr-1214`, lo que facilita integrarlo en clientes y frameworks existentes.

## Benchmarks y rendimiento

Datos medidos por el autor en un AMD Ryzen AI Max+ 395 (gfx1151, 128 GB, Linux, Vulkan RADV), perfil de 1 sesion, contexto 8.192, microbatch 2.048, temperatura 0, thinking off:

| Configuracion | Prompt tok/s | Prosa tok/s | Codigo tok/s | Memoria minima disponible |
|---|---:|---:|---:|---:|
| Modelo solo | 162,1 | 20,2 | 19,5 | 23,1 GiB |
| Modelo + DSpark Q8 | 160,8 | 20,5 | 26,2 | 15,1 GiB |
| DSpark Q8 con confianza | 160,9 | 19,2 | 25,8 | 15,1 GiB |

El autor reporta que la ejecucion con Q8 completo dos turnos de codigo en 42,3 s frente a 58,7 s sin drafting, generando 1.060 tokens frente a 1.105 (ganancia del 34,6% en tokens de codigo por segundo). Con el cabezal IQ2 compacto (3,98 GB) midio 160,1 tok/s en un prompt de 1.634 tokens, 15,2 tok/s en prosa y 23,5 tok/s en una respuesta de codigo que alcanzo el limite de 512 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo requiere aproximadamente 100 GiB de memoria unificada accesible por la GPU; el lanzador comprueba 113 GiB de memoria de sistema disponible antes de arrancar.
- Almacenamiento: 212,74 GB para las dos partes del modelo, 220,64 GB con el cabezal Q8; se necesita NVMe local con soporte de I/O directo y espacio extra para build, cache y ficheros temporales.
- GPU recomendada: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs consumer convencionales (RTX 4090, etc.) por el volumen de pesos; esta disenado para un SoC con memoria unificada de 128 GB.
- Despliegue: fork ROCmFPX de llama.cpp compilado con Vulkan (`-DGGML_VULKAN=ON -DGGML_HIP=OFF`), servidor `llama-server` y scripts `run.sh` con perfiles `plain`, `q8`, `q8-confidence` y `compact`. No compatible con lectores GGUF convencionales ni con el runner HIP estandar de Super Roc 0.26.6.
- Latencia y throughput: 162,1 tok/s de prompt processing a ~2K tokens, 20,2 tok/s en prosa y 26,2 tok/s en codigo con DSpark Q8 (datos del autor en su equipo de prueba).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 Uncensored Super Roc (este) | 646,6B totales, MoE 6+1 expertos activos | 8.192 (perfil probado) | 20,2 tok/s prosa, 26,2 tok/s codigo (Ryzen AI Max+ 395) | MIT | GGUF en Hugging Face |
| DeepSeek V4.1 Flash 1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DSpark Q8 (cabezal drafter) | 14,23B | no disponible | Mejora de 19,5 a 26,2 tok/s en codigo | MIT (heredada) | Incluido en el repo |
| DStrix IQ2 (cabezal compacto, Harsha001) | no disponible | no disponible | 15,2 tok/s prosa, 23,5 tok/s codigo | no disponible | Incluido en el repo |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina las capas de rechazo del modelo original, lo que aumenta el riesgo de generar contenido inapropiado o danino; no es adecuada para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni benchmarks de verdad factual.
- El contexto probado es de 8.192 tokens; no se documenta la longitud maxima real del modelo base.
- Idiomas soportados no disponibles: no se garantiza un rendimiento multilingue fuera del ingles.
- Dependencia critica de un runtime especifico (fork ROCmFPX de llama.cpp sobre Vulkan): no funciona con lectores GGUF convencionales ni con el runner HIP estandar, lo que limita la portabilidad.
- Requiere NVMe local con I/O directo y no debe forzarse la carga completa del modelo en memoria ni usarse mmap ordinario en lugar de los ajustes de carga suministrados.
- El lanzador exige 113 GiB de memoria de sistema disponible y ~100 GiB de memoria unificada accesible por la GPU; no cabe en GPUs consumer convencionales.
- La licencia MIT se hereda del modelo base, pero el autor no detalla restricciones adicionales de uso comercial; conviene verificar la licencia del modelo base antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/DeepSeek-V4.1-Flash-1214-Uncensored-Super-Roc-Strix-Halo-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork ROCmFPX (revision usada): https://github.com/HV3002/ROCmFPX/tree/9bd077873963e573347feda2c10d50b9e8aee3db
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
