# J-Fraudster/Qwen3.5-2B-W4A16-AutoRound-LLM-Compressor

## Resumen

Qwen3.5-2B-W4A16-AutoRound-LLM-Compressor es una version cuantizada a 4 bits del modelo base Qwen/Qwen3.5-2B, publicada por el usuario J-Fraudster. La cuantizacion se ha realizado con AutoRound, el metodo de descenso de gradiente por signo desarrollado por Intel, en configuracion W4A16: pesos en enteros de 4 bits y activaciones en FP16. El resultado es un checkpoint de 2.213.241.664 parametros (2,21 mil millones) con un repositorio de 2,7 GB, aproximadamente la mitad del espacio que ocuparia el modelo base en FP16.

El interes de esta publicacion es practico: permite ejecutar un modelo de la familia Qwen3.5 en GPUs de gama media y consumer manteniendo, segun el autor, una calidad cercana a la del modelo original gracias a una configuracion de calibracion agresiva (1000 iteraciones, 512 muestras, longitud de secuencia 4096). Ademas, el checkpoint conserva la capacidad de Multi-Token Prediction (MTP) del modelo base, lo que habilita decodificacion especulativa en backends compatibles como vLLM.

Se trata de un artefacto de cuantizacion, no de un modelo entrenado desde cero: hereda arquitectura, datos de entrenamiento y capacidades de Qwen3.5-2B. La model card no documenta idiomas soportados ni resultados de benchmarks, y el pipeline declarado es image-text-to-text, lo que sugiere que el modelo base es multimodal. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B); cuantizacion AutoRound W4A16 con formato compressed-tensors |
| Parametros totales | 2.213.241.664 (2,21 mil millones) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la calibracion uso secuencias de 4096 tokens) |
| Tipos de cuantizacion | W4A16: pesos INT4, activaciones FP16; group size 32, simetrica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, compatible con GPTQ/AutoRound) |

Parametros adicionales de la cuantizacion:

| Parametro | Valor |
|---|---|
| Metodo | AutoRound (descenso de gradiente por signo, Intel) |
| Iteraciones | 1000 |
| Muestras de calibracion | 512 |
| Longitud de secuencia de calibracion | 4096 |
| Simetria | Si |
| Group size | 32 |
| Torch compile | Habilitado |
| MTP (Multi-Token Prediction) | Habilitado |
| Tamano del repositorio | 2,7 GB |
| Descargas | 31 |
| Likes | 0 |

## Arquitectura y entrenamiento

El checkpoint no introduce entrenamiento propio: es una conversion post-entrenamiento del modelo Qwen/Qwen3.5-2B. La arquitectura subyacente es la del modelo base (transformer de la familia Qwen3.5, con pipeline image-text-to-text segun los metadatos de Hugging Face), sobre la que se aplica cuantizacion de solo pesos. AutoRound optimiza los valores cuantizados mediante descenso de gradiente por signo sobre los pesos redondeados, minimizando el error de reconstruccion de la salida de cada capa en lugar de aplicar redondeo por minimo error local, lo que suele traducirse en menor degradacion que GPTQ clasico en configuraciones de 4 bits.

La configuracion de calibracion es deliberadamente conservadora: 1000 iteraciones con 512 muestras de calibracion y secuencias de 4096 tokens, con group size 32 y simetria. El autor declara que esta combinacion busca calidad de produccion con degradacion minima respecto al modelo base. La cuantizacion preserva la cabeza MTP del modelo base, lo que permite decodificacion especulativa: el modelo predice varios tokens por paso y un verificador acepta o rechaza las propuestas. En vLLM se activa con `--speculative_config '{"method":"mtp","num_speculative_tokens":3}'`; el autor recomienda `num_speculative_tokens=1` como valor estable por defecto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base en la informacion proporcionada; esos datos deben consultarse en la model card de Qwen/Qwen3.5-2B.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.5-2B, incluyendo respuesta a instrucciones y razonamiento multi-paso.
- Procesamiento multimodal de entrada: el pipeline declarado es image-text-to-text, por lo que el modelo acepta imagenes junto con texto (confirmar en la model card del modelo base).
- Generacion de codigo y matematicas: capacidad esperable en la familia Qwen3.5, aunque no hay evaluaciones publicadas en esta ficha para el checkpoint cuantizado.
- Tool calling / function calling: no documentado explicitamente en la informacion disponible; depende del modelo base.
- Soporte de agentes: no documentado explicitamente; la ventana de contexto efectiva del modelo base condiciona su uso en flujos agénticos.
- Decodificacion especulativa mediante MTP: capacidad diferencial de este checkpoint, con ganancia de throughput en backends compatibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU consumer: con ~2,7 GB de pesos en INT4, el modelo cabe en GPUs de 8 GB de VRAM o incluso menos, lo que permite ejecutar un modelo de la familia Qwen3.5 en equipos de sobremesa y portatiles con GPU discreta para prototipado y demos locales.
- Servicio de inferencia de alto throughput: combinado con vLLM y MTP con `num_speculative_tokens` entre 1 y 3, el checkpoint puede aumentar tokens por segundo por GPU en comparacion con el modelo base en FP16, util para endpoints con muchos usuarios concurrentes y presupuesto de VRAM limitado.
- Procesamiento de documentos con imagen: al heredar el pipeline image-text-to-text, puede usarse para extraer informacion de capturas, formularios escaneados o diagramas acompanados de instrucciones textuales, en entornos donde no se quiere enviar datos a una API externa.
- Asistente de codigo en IDE o CLI: el tamano reducido permite ejecutarlo en la misma maquina del desarrollador, con latencia baja y sin coste por token, para autocompletado, explicacion de fragmentos y generacion de tests.
- Clasificacion y extraccion de informacion a escala: al ocupar la mitad de memoria que el modelo base, se pueden levantar varias instancias en una sola GPU o repartir el modelo por worker para procesar lotes grandes de texto con coste energetico menor.
- Evaluacion comparativa de cuantizaciones: sirve como referencia W4A16 de AutoRound frente a otras recetas (GPTQ, AWQ, GGUF Q4) sobre el mismo modelo base, para medir la perdida real de calidad en tareas propias antes de fijar una configuracion de produccion.
- Fine-tuning ligero o adaptadores: el checkpoint cuantizado no es adecuado para entrenamiento completo, pero puede servir como base de inferencia para validar adaptadores LoRA entrenados sobre el modelo original antes de cuantizar de nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad para el checkpoint cuantizado, ni comparaciones con el modelo base en FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB solo para pesos en INT4; con overhead de runtime, cache KV y activaciones FP16, un presupuesto realista de 4 a 6 GB de VRAM para contextos moderados.
- GPU consumer compatibles: RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4080, RTX 4090; tambien GPUs de 8 GB como RTX 3070 o RTX 4060, siempre que el contexto y el backend lo permitan.
- GPU de datacenter: A100, H100, L40S y similares; en estos casos el cuello de botella pasa a ser el throughput y no la capacidad, por lo que conviene usar batching y MTP.
- Opciones de despliegue: vLLM (con soporte de AutoRound/GPTQ y `speculative_config` para MTP), SGLang, AutoGPTQ y `transformers` con kernels compatibles con compressed-tensors. No se confirma soporte de llama.cpp u Ollama en la informacion disponible, ya que el formato es safetensors cuantizado, no GGUF.
- Latencia y throughput: no disponibles de forma medida. Cabe esperar una mejora de throughput con MTP activo, pero el autor no publica cifras de tokens por segundo ni de tasa de aceptacion de tokens especulativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-W4A16-AutoRound (este) | 2,21 mil millones | no disponible | W4A16, group size 32, AutoRound | Apache 2.0 | Hugging Face, 31 descargas |
| Qwen/Qwen3.5-2B (base) | 2,21 mil millones | no disponible | FP16/BF16 | Apache 2.0 | Hugging Face, modelo oficial |
| Qwen2.5-1.5B-Instruct | 1,54 mil millones | 32.768 tokens (segun model card publica de Qwen2.5) | FP16, GPTQ, AWQ, GGUF | Apache 2.0 | Hugging Face, amplia adopcion |
| Llama 3.2 1B Instruct | 1,24 mil millones | 131.072 tokens (segun model card publica de Meta) | FP16, GGUF, cuantizaciones de la comunidad | Llama 3.2 Community License | Hugging Face |

La comparacion de rendimiento frente a estas alternativas no esta disponible: no hay benchmarks publicados para este checkpoint ni para el modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: aunque AutoRound con 1000 iteraciones y 512 muestras busca minimizar la degradacion, un esquema W4A16 con group size 32 no es equivalente al modelo en FP16; conviene validar en el dominio propio antes de produccion.
- Ausencia de evaluaciones: no hay benchmarks ni metricas de perplejidad publicadas para este checkpoint, por lo que la afirmacion de "calidad de produccion" del autor no esta respaldada con numeros en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; el checkpoint no incluye mecanismos adicionales de verificacion.
- Sesgos: no documentados para este checkpoint; se heredan los del modelo base y sus datos de entrenamiento.
- Idiomas: no se especifican los idiomas soportados; el rendimiento fuera del ingles y el chino puede ser inferior y no esta medido.
- Contexto: la longitud de contexto no se indica en la informacion proporcionada; la calibracion a 4096 tokens no implica que ese sea el limite del modelo.
- Publicacion de terceros: el autor es un usuario independiente (J-Fraudster), no el equipo de Qwen; la trazabilidad del proceso de cuantizacion depende de la model card, que ademas muestra un titulo interno diferente ("JW-Hubs/Qwen3.5-2B-W4A16-AutoRoundster"), lo que conviene tener en cuenta al fijar la revision del repositorio.
- Compatibilidad de backend: el formato compressed-tensors requiere versiones recientes de vLLM, SGLang o AutoGPTQ; no hay soporte GGUF confirmado, lo que limita su uso en llama.cpp u Ollama.
- Uso comercial: la licencia Apache 2.0 lo permite, pero deben revisarse los terminos del modelo base Qwen3.5-2B por si imponen condiciones adicionales.
- MTP: la ganancia de decodificacion especulativa depende del hardware y de la tasa de aceptacion; el autor solo garantiza estabilidad con `num_speculative_tokens=1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/J-Fraudster/Qwen3.5-2B-W4A16-AutoRound-LLM-Compressor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- AutoRound (Intel): https://github.com/intel/auto-round
- Documentacion de compressed-tensors: no disponible en la informacion proporcionada
- Paper de AutoRound: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
