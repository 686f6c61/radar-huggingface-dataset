# BlackwellBoy/Qwen4-35B-A3B-BE-Spark

## Resumen

Qwen4-35B-A3B-BE-Spark es una cuantizacion empaquetada del modelo Qwen4-35B-A3B-BE, una version "uncensored" (sin censura) del Qwen4-35B-A3B de Qwen, publicada por el usuario BlackwellBoy bajo el nombre "Blackwell Edition". Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, empaquetado en un unico fichero de 47,9 GB en formato Basalt (propietario del motor del mismo nombre) con cuantizacion mixta NVFP4/GPTQ y un drafter DFlash2 integrado para decodificacion especulativa.

El modelo esta especificamente optimizado para ejecutarse en un unico DGX Spark (GPU GB10 de NVIDIA con 128 GB de memoria unificada), con un contexto de 262.144 tokens y un enfoque en velocidad de un solo usuario. La relevancia actual radica en que demuestra un flujo completo de cuantizacion agresiva (NVFP4 para expertos, GPTQ Q4_K/Q5_K para capas densas y de atencion) manteniendo una calidad cercana a la del modelo completo, con benchmarks reportados de GSM8K (195/200) y MMLU-Pro (159/200).

Es importante senalar que "Blackwell Edition" es el nombre de build propio de BlackwellBoy, no un lanzamiento oficial de NVIDIA ni de Qwen, y que el modelo ha sido modificado con la herramienta Heretic para eliminar restricciones de seguridad, lo que tiene implicaciones relevantes para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4-35B-A3B; capas densas y de atencion con cuantizacion GPTQ, expertos enrutados en NVFP4 |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), GPTQ Q4_K (DeltaNet), GPTQ Q5_K (atencion), Q6_K (expertos compartidos), int8 (copias de capas densas para lectura de prompt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`), con drafter DFlash2 empaquetado |
| Tamano del fichero | 47,9 GB (fichero `Qwen4-35B-A3B-BE-Spark-H2.basalt`) |
| Motor de inferencia | Basalt `1a2f6c94` + 3 parches, API compatible con OpenAI |
| Modelo base | BlackwellBoy/Qwen4-35B-A3B-BE |
| Fecha de publicacion | 6 de diciembre de 2026 (actualizado el 8 de diciembre de 2026) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35B parametros totales y 3B activos por token, presumiblemente con arquitectura similar a la familia Qwen4 (que combina atencion completa con capas DeltaNet, segun se desprende de la descripcion de cuantizacion). La model card menciona explicitamente "10 full-attention layers" y capas DeltaNet, lo que sugiere una arquitectura hibrida de atencion lineal y completa. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

El proceso de creacion documentado por el autor consta de cinco pasos: (1) eliminacion de censura mediante Heretic 2.1.0 (variante ARA, trial s6t149); (2) cuantizacion de los expertos a NVFP4 con NVIDIA Model Optimizer, calibrado con datos propios; (3) cuantizacion GPTQ de las capas densas sobre las rejillas Q4_K/Q5_K, usando estadisticas de las propias respuestas del modelo; (4) empaquetado del drafter DFlash2 de RadixArk dentro del fichero para decodificacion especulativa; y (5) generacion de copias int8 de las capas densas y la cabeza para acelerar la lectura de prompts. La eleccion de GPTQ con calibracion propia busca obtener la precision de un build Q6_K (KL 0,067 / 89,9%) a la velocidad de un Q4_K plano (KL 0,102 / 87,4%).

## Capacidades

- Generacion de texto en modo texto plano y en modo "thinking" (razonamiento paso a paso), con la opcion de desactivar el pensamiento para respuestas directas.
- Razonamiento matematico: GSM8K con 195/200 aciertos en modo thinking.
- Razonamiento de conocimiento general: MMLU-Pro con 159/200 en una muestra de 200 preguntas con semilla fija.
- Generacion de codigo: el drafter DFlash2 predice mejor el codigo que la prosa, lo que se traduce en mayor velocidad de decodificacion en tareas de programacion (170-177 tok/s).
- Contexto largo: recuperacion de hechos ocultos ("hidden facts") verificada en rangos de 133-141K y 223-257K tokens.
- Conversacion multi-turno: velocidad medida de 118-120 tok/s en chat.
- Decodificacion especulativa integrada mediante el drafter DFlash2, empaquetado en el propio fichero.
- API compatible con OpenAI a traves del motor Basalt.
- Soporte multi-usuario limitado: el autor recomienda un build alternativo (NVFP4 con Hibana) para varios usuarios simultaneos.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente de codigo en un unico DGX Spark: el modelo alcanza 170-177 tok/s en generacion de codigo gracias a que el drafter DFlash2 predice mejor los tokens de programacion, lo que lo hace adecuado para autocompletado y generacion de funciones en un entorno de desarrollo local sin depender de la nube.
- Analisis de repositorios y documentos extensos: con 262.144 tokens de contexto y recuperacion verificada de hechos hasta 257K tokens, puede procesar bases de codigo, informes o expedientes completos en una sola pasada sin fragmentacion.
- Razonamiento matematico y resolution de problemas: los 195/200 en GSM8K en modo thinking lo hacen util para tutoria automatica, verificacion de calculos y generacion de problemas resueltos paso a paso.
- Laboratorio de investigacion sobre cuantizacion: el modelo sirve como caso de estudio reproducible (receta publicada en GitHub) para estudiar el impacto de NVFP4 + GPTQ en calidad (KL 0,074 vs. precision completa) y velocidad en hardware Blackwell.
- Prototipado de aplicaciones con API OpenAI: al exponer una API compatible en el puerto 8080, se puede integrar en frameworks existentes (LangChain, LlamaIndex) sin cambios de codigo, sustituyendo el endpoint por el servidor local.
- Experimentacion con modelos sin censura: para investigadores que estudian comportamiento de modelos sin alineamiento de seguridad, el build Heretic permite analizar respuestas sin rechazos en entornos controlados y aislados.
- Evaluacion de decodificacion especulativa: la integracion del drafter DFlash2 permite medir el impacto de la decodificacion especulativa en throughput real sobre hardware GB10.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K (200 preguntas, thinking on) | 195/200 |
| MMLU-Pro (muestra de 200 con semilla) | 159/200 |
| KL vs. modelo a precision completa (wikitext-2) | 0,074 |
| Mismo token top que a precision completa | 89,7% |
| Velocidad en codigo | 170-177 tok/s |
| Velocidad en prosa | 100-104 tok/s |
| Velocidad en chat | 118-120 tok/s |
| Lectura de prompt (30K / 120K tokens) | 6.477 / 6.165 tok/s |
| Varios usuarios (8 simultaneos) | 238 tok/s totales |
| Estabilidad (1,5 h, 1.319 peticiones hasta 239K tokens) | 0 errores |

No se han publicado resultados comparativos con otros modelos en la informacion disponible; los datos anteriores son mediciones propias del autor sobre un unico DGX Spark.

## Requisitos de hardware

- VRAM/memoria: el fichero pesa 47,9 GB; el autor indica que la configuracion dimensiona la cache KV para caber en los 128 GB de memoria unificada del DGX Spark con contexto completo de 262K tokens.
- GPU recomendada: un unico NVIDIA DGX Spark (GB10, sm_121). El modelo esta ajustado para TP1 (tensor parallel 1).
- Cabe en GPU de consumo: no hay informacion sobre ejecucion en RTX 4090 u otras GPU consumer; el formato Basalt y los kernels GB10 son especificos de esta plataforma.
- Opciones de despliegue: motor Basalt (compilado con 3 parches para sm_121) con API compatible con OpenAI; se descarta vLLM, llama.cpp u Ollama para este fichero concreto.
- Latencia y throughput: 170-177 tok/s en codigo, 100-104 tok/s en prosa, 118-120 tok/s en chat con un usuario; 238 tok/s totales con 8 usuarios (recomendado usar el build NVFP4 con Hibana para multi-usuario).
- Ajuste opcional del host: `sudo sysctl -w vm.compaction_proactiveness=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BE-Spark (este) | 35B totales / 3B activos | 262.144 | Basalt (NVFP4 + GPTQ) | Apache 2.0 | 1x DGX Spark |
| Qwen4-35B-A3B-BE-NVFP4 (con Hibana) | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | 1x DGX Spark, multi-usuario |
| Qwen4-35B-A3B-BE (base sin cuantizar) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- Modelo sin censura: el proceso Heretic elimina los rechazos de seguridad, por lo que puede generar contenido inapropiado, peligroso o ilegal. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos; los propios benchmarks (159/200 en MMLU-Pro) indican un margen de error del 20% en conocimiento general.
- Perdida de calidad por cuantizacion: el KL de 0,074 frente al modelo completo y el 89,7% de coincidencia en el token top implican divergencias medibles respecto a la version sin cuantizar.
- Dependencia de hardware y motor: el fichero Basalt solo funciona con el motor Basalt compilado para sm_121; no es portable a otras GPU ni a llama.cpp/vLLM.
- Un solo usuario: el motor Basalt esta disenado para velocidad de un unico usuario; el uso concurrente requiere el build alternativo.
- Idiomas no documentados: la model card no especifica la cobertura linguistica, lo que impide garantizar calidad multilingue.
- Licencia Apache 2.0 sobre el build, pero el modelo base y los componentes de terceros (Heretic, DFlash2, kernels GB10) pueden tener condiciones propias que conviene revisar antes de uso comercial.
- Fecha de publicacion futura (diciembre de 2026): los datos deben tratarse con cautela y verificarse contra el repositorio oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-Spark
- Modelo base: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE
- Build NVFP4 multi-usuario: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4
- Receta (build, serve, benchmarks): https://github.com/Blackwellboy/qwen4-be-spark
- Receta multi-usuario: https://github.com/Blackwellboy/qwen4-be-spark-multi
- Resultados de benchmarks: https://github.com/Blackwellboy/qwen4-be-spark/tree/main/results/2026-12-08
- Motor Basalt: https://github.com/jesdga95/basalt
- Heretic: https://github.com/p-e-w/heretic
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Organizacion Qwen: https://huggingface.co/Qwen
