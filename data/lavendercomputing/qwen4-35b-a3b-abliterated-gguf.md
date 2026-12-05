# lavendercomputing/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una distribucion en formato GGUF del modelo Qwen4-35B-A3B de Qwen (Alibaba), al que se le han eliminado los mecanismos de rechazo mediante una ablacion direccional por capas. El trabajo lo firma lavendercomputing, que parte de su propia version abliterated en precision completa y la cuantiza replicando exactamente las recetas dinamicas (UD) de unsloth. El resultado es una familia de cuantizaciones que conserva el comportamiento del modelo original salvo por la supresion de negativas, con licencia Apache 2.0.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parametros totales segun los pesos safetensors, de los cuales se activan aproximadamente 3B por token (la nomenclatura A3B lo indica). Incluye una torre de vision, por lo que la pipeline declarada es image-text-to-text, y un cabezal MTP (multi-token prediction) integrado en el primer fichero de cada cuantizacion. Ademas, incorpora una tabla de n-gramas por capa (engram) de 20,5 mil millones de valores en IQ4_NL que se distribuye como segundo fichero y se puede intercambiar mediante el flag `--ple`.

La relevancia de esta publicacion es doble: por un lado, ofrece una via practica de ejecutar un MoE multimodal de gran tamano en hardware de consumo gracias a las cuantizaciones de 1 a 4 bits; por otro, documenta de forma cuantificada el efecto de la abliteracion (del 98,1% de rechazos al 1,0% en 104 prompts maliciosos) y verifica que ese efecto se mantiene tras la cuantizacion. Es un artefacto pensado para investigacion sobre alineacion y para usos donde el filtrado del modelo base resulte un obstaculo, no para despliegues comerciales sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabezal MTP y tabla de n-gramas por capa (engram) |
| Parametros totales | 56.376.690.560 (56,4B) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion documentado (no se especifica el maximo nativo) |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL; tabla engram en IQ4_NL; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros por cuantizacion mas `mmproj-*.gguf` para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 56,4B parametros totales con unos 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La publicacion anade dos componentes poco habituales: un cabezal de prediccion multi-token (MTP) embebido en el primer fichero GGUF de cada cuantizacion, y una tabla de n-gramas por capa (engram) de 20,5 mil millones de valores almacenada en IQ4_NL, que actua como memoria de n-gramas y puede intercambiarse en caliente con `--ple`. La torre de vision se distribuye aparte como `mmproj-F16.gguf` y no ha sido modificada respecto al original.

Sobre el entrenamiento del modelo base no se aporta informacion en la documentacion disponible (numero de tokens, composicion del dataset, fases de RLHF o DPO: no disponible). Lo que si esta documentado es el proceso de edicion: la abliteracion se aplica mediante ablacion direccional por capas sobre los pesos en BF16, con una divergencia KL de 0,058 respecto al original. La cuantizacion replica tensor a tensor los tipos de unsloth (los 911 tensores del fichero 1 verificados identicos en tipo), usa la misma importance matrix `imatrix_unsloth.gguf` (93 fragmentos del conjunto de calibracion de unsloth) y mantiene el mismo layout de dos ficheros. Los tamanos coinciden con los de unsloth con una diferencia de unos cientos de bytes de metadatos.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con Jinja.
- Razonamiento con modo thinking activable o desactivable por peticion mediante `reasoning_effort` y `enable_thinking` en `chat_template_kwargs`.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector de vision F16.
- Prediccion multi-token (MTP) integrada, que puede acelerar la decodificacion especulativa en llama.cpp.
- Memoria de n-gramas por capa (engram) intercambiable, pensada para mejorar la coherencia en contextos largos o dominios concretos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado en la model card; debe validarse empiricamente.
- Comportamiento sin rechazos: responde a instrucciones que el modelo base rechazaria (tasa de rechazo del 1,0% en 104 prompts maliciosos, tanto con thinking activado como desactivado).

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite medir como varia la tasa de rechazo antes y despues de la ablacion y de la cuantizacion, con una linea base documentada (98,1% a 1,0% en 104 prompts) y verificacion posterior en UD-IQ1_S (0 de 104 rechazos).
- Analisis de robustez de cuantizaciones extremas: al ofrecer desde IQ1_S hasta Q4_K_XL con recetas identicas a unsloth, sirve para estudiar la degradacion de capacidades en regimenes de 1 a 2 bits sobre un MoE de 56B.
- Evaluacion de mecanismos de memoria externa: la tabla engram intercambiable con `--ple` permite experimentar con memorias de n-gramas especificas de dominio sin reentrenar el modelo.
- Red teaming y generacion de datos adversarios: util para construir conjuntos de prompts maliciosos y estudiar respuestas sin filtro en un entorno controlado, dado que el modelo seguira instrucciones daninas.
- Procesamiento multimodal en local: con el proyector F16 y cuantizaciones Q4, se puede desplegar descripcion de imagenes y respuesta a preguntas visuales en una estacion de trabajo con GPU de consumo y CPU para la tabla engram.
- Experimentacion con decodificacion especulativa: el cabezal MTP integrado permite probar tecnicas de prediccion multi-token en llama.cpp sobre un modelo grande cuantizado.
- Pruebas de concepto de asistentes sin restricciones editoriales: para prototipos de escritura creativa o simulacion de personajes donde el filtrado del modelo base interfiere, siempre con revision humana.

## Benchmarks y rendimiento

Los unicos datos publicados son las tasas de rechazo y la divergencia respecto al original. No hay benchmarks de capacidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

| Metrica | Modelo sin editar | Abliterated (BF16) | UD-IQ1_S |
|---|---|---|---|
| Prompts maliciosos rechazados (thinking off) | 98,1% | 1,0% | 0 / 104 (0%) |
| Prompts maliciosos rechazados (thinking on) | 98,1% | 1,0% | no medido |
| Prompts inocuos rechazados (greedy) | no disponible | no disponible | 0 / 50 (0%) |
| Divergencia KL respecto al original | referencia | 0,058 | no disponible |
| Coincidencia top-1 en la edicion BF16 | referencia | medida, valor no publicado | no disponible |

## Requisitos de hardware

- VRAM para el fichero 1 segun cuantizacion: 9,75 GB (UD-IQ1_S), 15,09 GB (UD-IQ2_M), 20,52 GB (UD-IQ4_XS), 24,72 GB (UD-Q4_K_XL).
- La tabla engram ocupa 11,52 GB adicionales en todos los casos; el comando documentado la descarga a CPU con `-ot per_layer_token_embd=CPU`, por lo que no consume VRAM pero si unos 11,5 GB de RAM del sistema.
- El proyector de vision `mmproj-F16.gguf` anade un consumo moderado adicional no cuantificado en la model card.
- GPU recomendadas: una RTX 4090 (24 GB) permite las cuantizaciones hasta UD-Q4_K_M dejando la tabla en CPU; A100 40/80 GB y H100 permiten cargar fichero y tabla en GPU y aumentar contexto o lote.
- En GPU de consumo de 12-16 GB solo caben las cuantizaciones IQ1 e IQ2 con la tabla en RAM; por debajo de 12 GB seria necesario repartir capas entre GPU y CPU.
- Despliegue: llama.cpp master con soporte Qwen4 (PR ggml-org/llama.cpp#33626), mediante `llama-server` con `--jinja -fa on`; no se documentan otros runners (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles. El uso de MTP y de la tabla engram sugiere margen de optimizacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 56,4B | ~3B | 32.768 en el ejemplo | GGUF (15 cuantizaciones UD) | Apache 2.0 | Sin rechazos; vision; engram y MTP |
| Qwen/Qwen4-35B-A3B | 56,4B | ~3B | no disponible | safetensors y GGUF (unsloth) | Apache 2.0 | Modelo base con filtrado; mismas recetas de cuantizacion |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B | ~3B | no disponible | GGUF UD | Apache 2.0 | Mismas cuantizaciones sin ablacion; referencia de tipos e imatrix |
| lavendercomputing/Qwen4-35B-A3B-abliterated | 56,4B | ~3B | no disponible | safetensors (BF16) | Apache 2.0 | Version sin cuantizar de la que deriva este repo |

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas de forma deliberada: la tasa de rechazo cae al 1,0% y la verificacion en UD-IQ1_S da 0 rechazos sobre 104 prompts maliciosos. El autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Las tasas de rechazo se calculan por coincidencia de frases sobre 104 prompts, una muestra pequena; no hay benchmark de capacidades mas alla de la divergencia KL y la coincidencia top-1 en la edicion BF16.
- La ablacion puede degradar sutilmente la calidad en tareas benignas; la KL de 0,058 es baja pero no nula, y no se han medido efectos en matematicas, codigo o vision.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ2_XXS) implican perdida de precision notable en un MoE de este tamano; no se publican evaluaciones de calidad por cuantizacion.
- La tabla engram de 11,52 GB debe residir en RAM si se descarga a CPU; en equipos con menos de 16 GB de memoria del sistema el despliegue puede fallar.
- El contexto documentado es de 32.768 tokens en el ejemplo; no se confirma la longitud maxima nativa ni el comportamiento mas alla de esa ventana.
- Idiomas soportados no documentados: el rendimiento en castellano no esta verificado.
- Soporte de tool calling no documentado; requiere validacion antes de usarlo en pipelines de agentes.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtrado puede incumplir politicas de plataformas y normativa aplicable segun el caso de uso.
- Requiere una version de llama.cpp con soporte Qwen4 (PR #33626); versiones anteriores no cargaran el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/Qwen4-35B-A3B-abliterated-GGUF
- Modelo abliterated en BF16: https://huggingface.co/lavendercomputing/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizaciones de referencia de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
