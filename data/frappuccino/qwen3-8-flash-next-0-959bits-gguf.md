# frappuccino/Qwen3.8-Flash-Next-0.959bits-GGUF

## Resumen

Qwen3.8-Flash-Next-0.959bits-GGUF es una cuantización extrema de tipo GGUF del modelo Qwen3.8-Flash-Next, publicada por el usuario frappuccino. Se trata de un build orientado a inferencia local con llama.cpp que comprime un modelo MoE de núcleo de 125B parámetros y 6B parámetros activos hasta una media efectiva de 0,959 bits por peso, con un tamaño de descarga de 21,2 GB. El objetivo declarado es ejecutar un modelo de gran escala en una única RTX 4090 con un pico de VRAM de 14,29 GiB.

La relevancia de esta ficha no está en el modelo base, sino en la técnica de compresión: combina un tronco podado (REAP25) cuantizado a IQ2_XXS, una tabla de búsqueda IQ2_XS mapeada desde disco y un adaptador LoRA de reparación de expertos. Es, por tanto, un artefacto de investigación sobre cuantización sub-bit más que un modelo listo para producción.

Las cifras de rendimiento publicadas muestran una degradación severa frente a la referencia IQ2_XS sin podar, especialmente en matemáticas y razonamiento científico, por lo que debe evaluarse con cautela antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según el modelo base Qwen3.8-Flash-Next |
| Parametros totales | 479.232.000 (dato de safetensors del repo); el modelo base se describe como núcleo de 125B |
| Parametros activos | 6B (según la model card del build) |
| Longitud de contexto | 16.384 tokens en la configuración probada (cuatro ranuras de 4.096) |
| Tipos de cuantizacion | GGUF sub-bit: 0,959 bits efectivos por peso (IQ2_XXS en tronco, IQ2_XS en tabla de búsqueda) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp), con adaptador LoRA separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con un núcleo de 125B parámetros y 6B activos por token, según la descripción de la model card. El artefacto publicado no reentrena el modelo: aplica una cadena de compresión sobre el checkpoint original de Qwen. Esa cadena incluye una poda de expertos denominada REAP25, cuantización IQ2_XXS del tronco resultante, una tabla de búsqueda IQ2_XS para la recuperación de pesos y un adaptador LoRA de reparación de expertos que se carga junto con los pesos principales mediante los flags `-m`, `--ple` y `--lora-scaled`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF o DPO. La model card tampoco detalla innovaciones de arquitectura propias del modelo base más allá de su naturaleza MoE. La innovación relevante de este artefacto es puramente de compresión: la consecución de una media inferior a 1 bit por peso con recuperación parcial de calidad mediante la tabla de búsqueda y el adaptador.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation y la model card indica explícitamente que es un build solo de texto.
- Generación de código: evaluado en HumanEval y HumanEval+, con funciones cortas en Python.
- Razonamiento matemático: evaluado en GSM8K sobre un subconjunto fijo de test.
- Razonamiento científico de opción múltiple: evaluado en GPQA Diamond con protocolo de elección forzada.
- Modo thinking: la model card menciona las etiquetas think y permite desactivarlas mediante `chat_template_kwargs` (`enable_thinking: false`); las evaluaciones se realizaron con thinking desactivado.
- Servidor compatible con la API de OpenAI: el script `run.sh` levanta `llama-server` con endpoints `/v1/chat/completions`.
- Capacidades no evaluadas y por tanto no acreditadas: agentes de terminal, edición a nivel de repositorio, tool calling, visión y calidad en contexto largo.

## Casos de uso

- Investigación en cuantización sub-bit: reproducir el pipeline REAP25 + IQ2_XXS + tabla de búsqueda + LoRA para estudiar la curva de degradación calidad/tamaño en modelos MoE. El repositorio incluye scripts de reproducción y resultados en bruto.
- Prototipado local en una sola GPU de consumo: desplegar un modelo de núcleo grande en una RTX 4090 para experimentar con prompts y flujos conversacionales sin infraestructura de datacenter, aceptando la pérdida de calidad documentada.
- Generación de código asistida en entornos con VRAM limitada: útil para autocompletado y funciones cortas en Python, donde la caída medida en HumanEval+ es de 9,1 puntos porcentuales frente a la referencia.
- Docencia y demostraciones de MoE: ilustrar el comportamiento de un modelo con 6B parámetros activos y el efecto de la poda de expertos en tareas de razonamiento.
- Evaluación comparativa de harnesses: el artefacto sirve como caso de prueba para medir cómo afectan las cuantizaciones extremas a benchmarks estandarizados como EvalPlus.
- Inferencia por lotes de bajo coste: con cuatro ranuras de 4.096 tokens y decodificación de 9 tok/s por secuencia bajo carga de benchmark, encaja en tareas offline donde la latencia no es crítica.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con la referencia IQ2_XS sin podar de 68,47 GB, con los mismos prompts, una decodificación greedy por tarea y thinking desactivado:

| Benchmark | Este build (21,2 GB) | Referencia IQ2_XS (68,47 GB) | Diferencia |
|---|---:|---:|---:|
| HumanEval | 144/164 (87,8%) | 157/164 (95,7%) | −7,9 pp |
| HumanEval+ | 137/164 (83,5%) | 152/164 (92,7%) | −9,1 pp |
| GSM8K (subconjunto fijo) | 156/256 (60,9%) | 241/256 (94,1%) | −33,2 pp |
| GPQA Diamond (elección forzada) | 47/198 (23,7%) | 100/198 (50,5%) | −26,8 pp |

La model card cita además una evaluación independiente de un build Q8_0 sin abliterar que reportó un 95,1% en HumanEval+ con otro harness y runtime. La precisión en GPQA Diamond de este build queda en el entorno del 25% esperado por azar en un protocolo de cuatro opciones.

## Requisitos de hardware

- VRAM estimada: 14,29 GiB de pico en el worker con una RTX 4090, según la medición del autor.
- GPU recomendadas: RTX 4090 (configuración probada). No se han publicado mediciones para A100, H100 u otras GPU.
- GPU de consumo: sí, cabe en una RTX 4090 con CUDA; no se documenta su comportamiento en GPU con menos VRAM.
- Despliegue: llama.cpp con backend CUDA, versión fijada b12359 (commit `b1b770d90d94cad9e9ea5b993bdbc383a522fb28`). El servidor expone una API compatible con OpenAI. No se documenta soporte para vLLM, TGI u Ollama.
- Almacenamiento: descarga de 21,2 GB (19,75 GiB); la tabla de búsqueda se mapea desde disco.
- Memoria de host: RSS del proceso en el arranque de 12,45 GiB y 1,26 GiB durante una petición corta.
- Latencia y throughput: 23,0 tok/s de decodificación en una petición interactiva corta con una ranura activa; 9,0 tok/s de mediana por secuencia bajo carga de benchmark con 164 peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Tamano | Licencia |
|---|---|---:|---:|---:|---|
| Este build (0,959 bits) | Núcleo 125B, 6B activos | 16.384 | 83,5% | 21,2 GB | qwen-community-1.0 |
| SC117 IQ2_XS sin podar | Núcleo 125B, 6B activos | no disponible | 92,7% | 68,47 GB | qwen-community-1.0 |
| Build Q8_0 sin abliterar | Núcleo 125B, 6B activos | no disponible | 95,1% (otro harness) | no disponible | qwen-community-1.0 |

No se dispone de datos para comparar con modelos de otras familias o tamaños en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad documentada y severa en GSM8K (−33,2 pp) y GPQA Diamond (−26,8 pp) frente a la referencia IQ2_XS; el rendimiento en GPQA queda cerca del azar.
- El build es solo de texto; no hay soporte de visión.
- No se han evaluado agentes de terminal, edición a nivel de repositorio, tool calling ni calidad en contexto largo, por lo que su uso en esos escenarios no está acreditado.
- La ventana de contexto probada es de 16.384 tokens repartidos en cuatro ranuras de 4.096; no se documenta comportamiento más allá de esa longitud.
- El modelo base se describe como abliterated en la referencia de comparación, lo que puede afectar a los rechazos y al comportamiento de seguridad; la model card no aclara si este build conserva esa modificación.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que la model card no detalla las restricciones.
- Repositorio con muy baja tracción (2 descargas, 2 likes) y sin revisión independiente de las mediciones más allá de las citadas por el autor.
- Requiere una versión concreta de llama.cpp (b12359) y una combinación específica de flags; otras versiones pueden no reproducir los resultados.
- Riesgo de alucinación no cuantificado en la información disponible; la decodificación greedy y el modo thinking desactivado son la configuración evaluada, no necesariamente la óptima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frappuccino/Qwen3.8-Flash-Next-0.959bits-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Arquitectura del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next#model-overview
- Código y reportes en GitHub: https://github.com/shigabeev/Qwen3.8-Flash-Next-0.959bits-GGUF
- Referencia IQ2_XS sin podar (SC117): https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/tree/90a3350cd800ec1fe0d1660a38414ad9e985782f/IQ2_XS
- Evaluación independiente del build Q8_0: https://github.com/daimonionnn/rtxpro6000-llm-toolkit/blob/main/qwen3.8-flash-next/docs/results.md#code-humaneval-and-mbpp
- Release de llama.cpp b12359: https://github.com/ggml-org/llama.cpp/releases/tag/b12359
- Instrucciones de compilación CUDA de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/b12359/docs/build.md#cuda
