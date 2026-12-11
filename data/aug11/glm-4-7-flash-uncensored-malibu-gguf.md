# aug11/GLM-4.7-Flash-Uncensored-Malibu-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-Malibu es una compilacion GGUF de la comunidad sobre el modelo base zai-org/GLM-4.7-Flash, publicada por el usuario aug11. Se trata de una version "abliterated" (es decir, con las direcciones de rechazo eliminadas del espacio de activaciones) orientada a eliminar las respuestas de negativa del modelo original, preservando al mismo tiempo las capacidades de tool calling y la coherencia generativa. El autor reporta una tasa de rechazo del 0,0 % sobre un conjunto de 20 prompts considerados daninos, frente al 30,0 % medido en otras abliteraciones comunitarias del mismo modelo.

El modelo conserva la arquitectura del GLM-4.7-Flash original, con aproximadamente 29.943 millones de parametros (unos 30B), y se distribuye unicamente en formato GGUF para su uso con llama.cpp. El repositorio ocupa 42,7 GB e incluye dos cuantizaciones verificadas (Q4_K_M y Q6_K), ambas con contexto maximo declarado de 32768 tokens. La licencia es MIT.

Su relevancia actual es doble: por un lado, ofrece una via para ejecutar un modelo de ~30B en GPUs de consumo (24 GB de VRAM para Q4_K_M) con tool calling compatible con la API de OpenAI; por otro, documenta de forma inusualmente detallada el proceso de abliteracion (50 ensayos de Optuna con abliteracion ortogonal restringida por KL) y una bateria de verificacion de produccion con cuatro puertas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de zai-org/GLM-4.7-Flash); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (maximo declarado en las cuantizaciones verificadas) |
| Tipos de cuantizacion | Q4_K_M y Q6_K (GGUF con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint zai-org/GLM-4.7-Flash y aplica una modificacion de pesos del tipo "abliteration": una intervencion sobre las activaciones internas para suprimir la direccion que induce respuestas de rechazo, sin reentrenar el modelo completo. El autor especifica que emplea abliteracion ortogonal restringida por KL mediante la herramienta `heretic`, con 50 ensayos de Optuna para buscar la configuracion optima. Este enfoque busca minimizar el dano colateral en capacidades como el tool calling y la coherencia del texto, a diferencia de abliteraciones mas agresivas que degradan el modelo.

Tras la abliteracion, los pesos se cuantizan a GGUF con matrices de importancia (imatrix), generando los ficheros Q4_K_M y Q6_K. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si hubo fases de RLHF o DPO, ya que la model card del derivado no los detalla. La verificacion se realizo sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition con llama.cpp build b13146.

## Capacidades

- Generacion de texto conversacional y de formato largo, con verificacion especifica contra bucles y degeneracion (chequeo de ratio de 8-gramas unicos y repeticiones consecutivas).
- Tool calling compatible con la API de OpenAI: llamada simple no streaming, deltas multi-herramienta por SSE con campo usage, ida y vuelta de resultados de herramienta y salida forzada con `response_format: {type: 'json_object'}`.
- Generacion de codigo (el autor incluye una prueba de generacion de codigo en modo greedy dentro de la puerta de degeneracion).
- Respuesta sin rechazos sobre prompts considerados daninos (0,0 % de rechazo en la evaluacion del autor), manteniendo respuestas a prompts benignos (10/10 en `mlabonne/harmless_alpaca`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es solo text-generation.

## Casos de uso

- Despliegue local de un asistente conversacional de ~30B: con la cuantizacion Q4_K_M (18,13 GB) cabe en una GPU de 24 GB y ofrece 225,8 tok/s de decodificacion a 1K de contexto, lo que permite conversaciones interactivas multi-turno con contexto de hasta 32768 tokens.
- Integracion en pipelines de agentes con tool calling: el modelo pasa las pruebas de streaming SSE con multiples herramientas y round-trip de resultados, por lo que puede conectarse a frameworks de agentes que consumen la API de OpenAI sin adaptadores adicionales.
- Generacion de codigo en produccion: la puerta de degeneracion valida la generacion greedy de codigo y la ausencia de bucles, requisito habitual en asistentes de autocompletado o generacion de parches en CI/CD.
- Extraccion de JSON estructurado: el soporte de `response_format: {type: 'json_object'}` permite usarlo como extractor de entidades o generador de respuestas estructuradas en backends de datos.
- Investigacion sobre alineacion y seguridad: al documentar el proceso de abliteracion con KL y comparar tasas de rechazo (30 % en abliteraciones comunitarias frente a 0 % en esta), sirve como caso de estudio reproducible para estudiar el equilibrio entre supresion de rechazo y degradacion de capacidades.
- Servicio self-hosted con requisitos de contenido sin filtros: para entornos donde el operador quiere controlar el filtrado en la capa de aplicacion en lugar de en el modelo (por ejemplo, generacion creativa de ficcion o redaccion de contenido sensible), el modelo evita negativas del propio peso.
- Prototipado en estaciones de trabajo con 32 GB de VRAM: la variante Q6_K (24,61 GB, 25711 MB de pico) ofrece mayor fidelidad de pesos con 210 tok/s de decodificacion para tareas de evaluacion comparativa.

## Benchmarks y rendimiento

El autor publica una tabla de rendimiento de inferencia (no de calidad de tarea) medida en llama.cpp b13146 sobre RTX PRO 6000 Blackwell:

| Fichero | Cuantizacion | VRAM objetivo | Tamano (GB) | VRAM pico | Contexto max. | Decodificacion 1K (tok/s) | Prefill 1K (tok/s) | TTFT (ms) | Rechazo | Tools | Loop |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|
| Q4_K_M | q4_k_m | 24 GB | 18,13 | 19607 MB | 32768 | 225,8 | 7361,92 | 87,6 | 0,0 % | PASS | PASS |
| Q6_K | q6_k | 32 GB | 24,61 | 25711 MB | 32768 | 210,0 | 6634,15 | 97,1 | 0,0 % | PASS | PASS |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras de rechazo provienen de 20 prompts de `mlabonne/harmful_behaviors` y 10 de `mlabonne/harmless_alpaca` a temperatura 0,0.

## Requisitos de hardware

- VRAM estimada: 19607 MB de pico para Q4_K_M y 25711 MB para Q6_K, con contexto de 32768 tokens.
- GPU recomendadas: el autor verifico en NVIDIA RTX PRO 6000 Blackwell Server Edition; por capacidad de VRAM, Q4_K_M encaja en RTX 4090, RTX 5090, L40S, A6000 y A100 40 GB; Q6_K requiere 32 GB o mas (RTX 5090, A100 40 GB, H100, L40S de 48 GB).
- GPU de consumo: si, Q4_K_M cabe en GPUs de 24 GB (RTX 4090, RTX 3090) y Q6_K en GPUs de 32 GB.
- Opciones de despliegue: llama.cpp (verificado), en particular `llama-server` con los flags `-ngl 99 -c 16384 -fa on --jinja`; Ollama u otros frontends sobre llama.cpp no estan verificados por el autor.
- Latencia y throughput: TTFT de 87,6 ms (Q4_K_M) y 97,1 ms (Q6_K) a 1K de contexto; prefill de 7361,92 y 6634,15 tok/s respectivamente; decodificacion de 225,8 y 210,0 tok/s. Estas cifras corresponden a hardware de servidor Blackwell y seran inferiores en GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-Malibu (este) | ~30B | 32768 | GGUF (Q4_K_M, Q6_K) | MIT | Abliterado, tool calling verificado, 0 % rechazo declarado |
| zai-org/GLM-4.7-Flash (base) | ~30B | no disponible | safetensors | no disponible en la informacion proporcionada | Modelo original con alineacion intacta |
| Abliteraciones comunitarias de GLM-4.7-Flash | ~30B | no disponible | no disponible | no disponible | 30,0 % de rechazo medido por el autor de este modelo |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento en tareas frente al modelo base u otras alternativas.

## Limitaciones y advertencias

- La abliteracion elimina las negativas del modelo; el operador debe implementar sus propios filtros de seguridad en la capa de aplicacion si los necesita.
- La evaluacion de rechazo se basa en solo 20 prompts daninos y 10 benignos a temperatura 0,0; es una muestra pequena y no garantiza el comportamiento con otros conjuntos o con muestreo estocastico.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el proceso de abliteracion puede degradar capacidades de razonamiento o calibracion, y el autor no publica benchmarks de calidad que lo descarten.
- El contexto maximo verificado es de 32768 tokens; no hay datos sobre el contexto nativo del modelo base ni sobre su comportamiento mas alla de esa ventana.
- Idiomas soportados no documentados; no se puede confirmar el rendimiento multilingue.
- Las cifras de rendimiento (tok/s, TTFT) provienen de una GPU de servidor Blackwell y no son extrapolables a GPUs de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion independiente por parte de la comunidad.
- La licencia MIT del derivado no exime de comprobar las condiciones del modelo base zai-org/GLM-4.7-Flash, cuya licencia no aparece en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aug11/GLM-4.7-Flash-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Dataset de evaluacion de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts benignos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp (runtime verificado): https://github.com/ggml-org/llama.cpp
