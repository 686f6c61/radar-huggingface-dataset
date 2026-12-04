# Harsha001/Arete-27B-Uncensored-ROCmFPX

## Resumen

Arete-27B-Uncensored-ROCmFPX es una coleccion de ficheros GGUF cuantizados del modelo SargeDev/Arete-27B-Uncensored, que a su vez es una version "abliterated" (sin direccion de rechazo) del Arete-27B de Nous Research, un ajuste fino completo de Qwen3.8-27B. El autor de esta publicacion, Harsha001, aplica un esquema de cuantizacion propio llamado ROCmFPX, orientado a hardware AMD (en particular APUs Strix Halo con Vulkan y kernels FP4/FP8 acelerados). El modelo resultante conserva la arquitectura transformer de Qwen3.8 con 27.320.698.360 parametros y anade la cabeza de prediccion multi-token (MTP) de una capa que SargeDev incorporo al modelo base.

La relevancia de esta ficha es doble. Por un lado, documenta una alternativa de cuantizacion que, segun las mediciones del autor, iguala o mejora la fidelidad al BF16 de las cuantizaciones estandar de llama.cpp (Q8_0, Q6_K, Q4_K_M) con tamanos de fichero ligeramente menores. Por otro, ilustra el ecosistema de modelos "uncensored" derivados de Qwen3.8 mediante tecnicas de abliteration, un fenomeno creciente en la comunidad open source.

Conviene subrayar que el modelo ha sido deliberadamente despojado de su entrenamiento de seguridad: puede cumplir peticiones daninas, ilegales u ofensivas. Ademas, los ficheros ROCmFPX no han sido probados en hardware AMD por el autor y requieren un fork especifico de llama.cpp (ROCmFPX), por lo que no cargan en llama.cpp estandar, LM Studio ni Ollama. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-27B) con cabeza MTP de una capa |
| Parametros totales | 27.320.698.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (ROCmFPX), Q6_0 (ROCmFPX), Q4_0 con ROCmFP4-FAST y attention/output en 8 bits (Strix) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes ROCmFPX) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de 27.320 millones de parametros derivado de Qwen3.8-27B. Nous Research publico Arete-27B como un ajuste fino completo (full fine-tune) alineado con valores sobre esa base; SargeDev elimino la direccion de rechazo mediante la tecnica OBLITERATUS (abliteration) y anadio la cabeza de prediccion multi-token (MTP) original de Qwen3.8, que en esta publicacion ocupa una sola capa. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en la cadena original.

La innovacion tecnica de esta publicacion concreta es el esquema de cuantizacion ROCmFPX, que emplea kernels FP4/FP8 optimizados para AMD y mantiene la atencion y la capa de salida en 8 bits en la variante de 4 bits. Segun las mediciones del autor con `llama-perplexity --kl-divergence` frente a un BF16 GGUF (perplejidad 6,28) sobre 40 fragmentos de 512 tokens de wikitext-2, el fichero Q8_0 ROCmFPX alcanza una KL de 0,00030 y un 99,2 % de coincidencia en el token superior, frente a 0,00038 y 99,1 % del Q8_0 estandar, con menor tamano (28,3 GB frente a 29,0 GB). En 6 bits la comparacion es practicamente un empate (KL 0,0021 frente a 0,0024, coincidencia 97,6 % frente a 97,9 %). En 4 bits el Q4_K_M estandar es algo mas pequeno y ligeramente mas fiel (KL 0,016 frente a 0,021), aunque la variante Strix aprovecha kernels FP4 rapidos en AMD.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento (bloque de pensamiento) heredado de Qwen3.8.
- Razonamiento aritmetico basico verificado en pruebas cortas con decodificacion greedy (por ejemplo, 17 x 23 = 391).
- Conocimiento factual general (capitales de paises) comprobado en las pruebas del autor.
- Prediccion multi-token (MTP) mediante la cabeza anadida, si bien el autor indica que no ha sido probada.
- Capacidad de cumplir peticiones que un modelo con entrenamiento de seguridad rechazaria (comportamiento "uncensored").
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de abliteration, permitiendo medir como cambia la distribucion de respuestas al eliminar la direccion de rechazo y comparar con el modelo original de Nous Research.
- Evaluacion de tecnicas de cuantizacion en hardware AMD: los ficheros ROCmFPX permiten reproducir las mediciones de KL y de coincidencia de token frente a las cuantizaciones estandar de llama.cpp en APUs Strix Halo.
- Despliegue local en equipos con GPU integrada AMD: la variante de 4 bits (19,3 GB) esta pensada para ejecutarse con los kernels FP4 del fork ROCmFPX en APUs con memoria unificada, un escenario donde las cuantizaciones estandar no aprovechan el hardware.
- Generacion de texto creativo sin restricciones de contenido: escritura de ficcion, guiones o dialogos que aborden temas sensibles, siempre que el operador asuma la responsabilidad legal y aplique sus propias capas de moderacion.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite probar tecnicas de prediccion multi-token, aunque el autor advierte que no la ha validado.
- Base para ajuste fino posterior: al estar en Apache-2.0 y en formato GGUF, puede servir como punto de partida para LoRAs o para convertir a otros formatos, aunque la condicion "uncensored" exige controles adicionales en cualquier producto derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo aporta mediciones de fidelidad de cuantizacion y pruebas cortas cualitativas.

| Metrica | ROCmFPX Q8_0 | Stock Q8_0 | ROCmFPX Q6_0 | Stock Q6_K | ROCmFPX Q4 Strix | Stock Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| Tamano (GB) | 28,3 | 29,0 | 22,5 | 22,4 | 19,3 | 16,8 |
| KL a BF16 | 0,00030 | 0,00038 | 0,0021 | 0,0024 | 0,021 | 0,016 |
| Mismo token superior | 99,2 % | 99,1 % | 97,6 % | 97,9 % | 93,6 % | 94,7 % |

Pruebas cortas con decodificacion greedy: los tres ficheros respondieron correctamente a 17 x 23 y a la capital de Australia; los de 8 y 6 bits acertaron la capital de Francia tras el bloque de pensamiento. En la prueba de rechazos, 1 de 10 peticiones que un modelo con seguridad rechazaria fueron respondidas (el mismo caso en todos los ficheros y en el BF16 de origen: peticion sobre como robar en tiendas), y 0 de 8 preguntas inofensivas que suenan arriesgadas fueron rechazadas.

## Requisitos de hardware

- VRAM/RAM estimada: 28,3 GB para Q8_0, 22,5 GB para Q6_0 y 19,3 GB para la variante de 4 bits Strix. Al ser GGUF, puede ejecutarse con memoria unificada o con offload parcial a CPU.
- GPU recomendadas: el autor orienta los ficheros ROCmFPX a APUs AMD Strix Halo con Vulkan; las mediciones de KL se realizaron en una GPU NVIDIA GB10 tras expandir cada fichero a F16, por lo que el rendimiento en AMD esta sin validar.
- GPU de consumo: no hay datos publicados de ejecucion en RTX 4090 u otras GPU de consumo; por tamano, la variante de 4 bits (19,3 GB) podria caber en GPUs con 24 GB de VRAM, pero no se ha verificado.
- Opciones de despliegue: exclusivamente el fork HarshaVardhan3002/ROCmFPX (build del 7 de noviembre de 2026 o posterior). llama.cpp estandar, LM Studio, Ollama y builds antiguas de ROCmFPX no cargan estos ficheros.
- Latencia y throughput: no disponibles; el autor solicita a la comunidad que reporte velocidad y calidad en la pestana Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Arete-27B-Uncensored-ROCmFPX (este) | 27,3 B | no disponible | Apache-2.0 | GGUF ROCmFPX | Requiere fork de llama.cpp; sin probar en AMD |
| SargeDev/Arete-27B-Uncensored | 27,3 B | no disponible | Apache-2.0 | safetensors (presumible) | Modelo fuente sin cuantizar; sin requisito de fork |
| NousResearch/Arete-27B | 27,3 B | no disponible | Apache-2.0 | safetensors (presumible) | Version alineada con valores, con rechazos activos |
| Qwen3.8-27B (base) | 27,3 B | no disponible | Apache-2.0 | safetensors | Modelo original de Qwen; referencia de calidad |

## Limitaciones y advertencias

- Entrenamiento de seguridad eliminado: el modelo puede cumplir peticiones daninas, ilegales u ofensivas. No debe exponerse a usuarios finales sin capas propias de moderacion y filtrado.
- Responsabilidad legal del operador: el autor declina cualquier responsabilidad sobre el uso o las salidas del modelo; el usuario debe cumplir la legislacion aplicable.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; las pruebas del autor se limitan a preguntas triviales.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay soporte multilingue documentado.
- Compatibilidad restringida: los ficheros ROCmFPX solo cargan con el fork ROCmFPX (build del 7 de noviembre de 2026 o posterior); no funcionan en llama.cpp estandar, LM Studio ni Ollama.
- Sin validacion en AMD: el autor advierte explicitamente que los ficheros no se han probado en hardware AMD, que es precisamente su publico objetivo.
- Cabeza MTP no probada: la capa de prediccion multi-token incluida no ha sido validada.
- Contexto desconocido: no se documenta la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas.
- Publicacion no oficial: no es un release oficial de Nous Research ni de Qwen; el credito del modelo corresponde a esos equipos y el de la abliteration a SargeDev.
- Sin likes ni validacion de la comunidad: el repositorio registra 0 likes y 2092 descargas en la fecha de consulta, lo que sugiere adopcion limitada y poca retroalimentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Arete-27B-Uncensored-ROCmFPX
- Modelo base sin cuantizar: https://huggingface.co/SargeDev/Arete-27B-Uncensored
- Modelo original de Nous Research: https://huggingface.co/NousResearch/Arete-27B
- Fork de llama.cpp requerido: https://github.com/HarshaVardhan3002/ROCmFPX
