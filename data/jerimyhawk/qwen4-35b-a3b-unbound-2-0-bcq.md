# Jerimyhawk/Qwen4-35B-A3B-Unbound-2.0-BCQ

## Resumen

Qwen4-35B-A3B-Unbound-2.0-BCQ es una cuantizacion del modelo nokeepai/Qwen4-35B-A3B-Unbound realizada con la herramienta bcq-quant (desarrollada por Trecto, Adan de Oliveira) y empaquetada para su uso en PreonStar, un motor de inferencia basado en Vulkan. El modelo subyacente es un Mixture-of-Experts de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura "35B-A3B".

El repositorio ocupa 25,1 GB y aplica el preset de cuantizacion `bcq-s` con 2,670 bits por peso (BPW) en los expertos, escalas de experto en `u8`, tabla PLE N-gram en `q4`, cabeza de borrador MTP en `pv2` y clustering de salida FlashHead activado. El contexto operativo indicado en el ejemplo de ejecucion es de 65.536 tokens, con decodificacion especulativa mediante MTP (Multi-Token Prediction) con 5 tokens de borrador y margen 1,0.

Es relevante porque representa un ejemplo de cuantizacion agresiva (por debajo de 3 bits por peso) orientada a motores de inferencia alternativos a los habituales (vLLM, llama.cpp), en este caso Vulkan, lo que permite ejecutar modelos MoE de gran tamano en hardware grafico heterogeneo. La ficha se publica sin datos de benchmarks ni de licencia, por lo que la evaluacion practica queda limitada a las especificaciones de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, familia Qwen4 |
| Parametros totales | 35.000 millones (segun nomenclatura "35B") |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura "A3B") |
| Longitud de contexto | 65.536 tokens (valor de `--ctx` en el ejemplo de ejecucion; no se confirma como maximo nativo) |
| Tipos de cuantizacion | BCQ preset `bcq-s`, 2,670 BPW en expertos, escalas `u8`, PLE N-gram `q4`, MTP draft head `pv2`, FlashHead output clustering activado |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (archivo `mtp.safetensors` citado) y tabla binaria `ple/ple_ngram.bin`; formato propio BCQ para PreonStar |
| Tamano del repositorio | 25,1 GB |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound |
| Cuantizador | bcq-quant, commit `fd181f109188` |
| Motor de ejecucion | PreonStar (`p36-server`, backend Vulkan) |
| Decodificacion especulativa | MTP con `--mtp-draft 5` y `--mtp-margin 1.0` |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La nomenclatura "35B-A3B" indica una relacion de activacion de en torno al 8,6 %, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone de informacion sobre el numero de expertos, la dimension del modelo, el numero de capas ni la estrategia de enrutamiento.

La cuantizacion BCQ (bcq-quant, commit `fd181f109188`) aplica el preset `bcq-s` con 2,670 bits por peso en los expertos y escalas de experto en `u8`. Ademas, incluye una tabla PLE N-gram cuantizada a `q4` en `ple/ple_ngram.bin`, una cabeza de borrador MTP en `pv2` dentro de `mtp.safetensors` y clustering de salida FlashHead activado. El "P5 Polish" aparece desactivado en la configuracion. No se han publicado datos sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla si el modelo base incorpora innovaciones como atencion lineal o decodificacion especulativa nativa; la decodificacion especulativa observada en el ejemplo de ejecucion corresponde a la cabeza MTP anadida en el proceso de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en el modelo base Qwen4-35B-A3B-Unbound; no se documentan capacidades especificas adicionales en la model card.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque es esperable en la familia Qwen4.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Decodificacion especulativa mediante MTP con 5 tokens de borrador y margen 1,0, segun el comando de ejemplo.
- Contexto de 65.536 tokens en la configuracion de ejemplo de PreonStar.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Inferencia local en GPU con Vulkan: el modelo esta empaquetado para PreonStar (`p36-server --vulkan`), lo que permite ejecutarlo en equipos con controladores Vulkan sin depender de CUDA. Es adecuado para entornos donde no se dispone de stack NVIDIA o se quiere portabilidad entre fabricantes.
- Despliegue de un MoE de 35.000 millones en VRAM consumer: con 2,670 BPW en expertos y 25,1 GB de repositorio, el modelo cabe en GPUs de 24-32 GB aplicando descarga parcial o cuantizacion adicional, algo inviable con pesos en fp16 (que requeririan en torno a 70 GB).
- Servicio de generacion de texto con contexto largo: el ejemplo de ejecucion fija `--ctx 65536`, por lo que es adecuado para tareas de resumen de documentos extensos, analisis de repositorios de codigo o conversaciones multi-turno largas.
- Aceleracion de inferencia mediante decodificacion especulativa: la cabeza MTP con 5 tokens de borrador y margen 1,0 reduce la latencia por token en generacion autoregresiva, util en aplicaciones interactivas de chat o asistencia en IDE.
- Evaluacion e investigacion de tecnicas de cuantizacion: al ser una cuantizacion BCQ documentada con parametros concretos (preset, BPW, escalas, PLE, MTP, FlashHead), sirve como referencia reproducible para estudiar el impacto de la cuantizacion sub-3-bit en modelos MoE.
- Integracion en pipelines de servidor HTTP: `p36-server` expone un puerto (`--port 8000`), lo que permite conectar el modelo a clientes compatibles con APIs de inferencia locales para prototipado de aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 25,1 GB, por lo que se requiere al menos ese espacio en memoria grafica o en memoria accesible para cargar los pesos completos. Con 2,670 BPW en expertos, el margen sobre 24 GB es ajustado y puede requerir descarga parcial de capas o reduccion de contexto.
- GPU recomendadas: no se especifican en la model card. Por tamano, encajan GPUs de 24 GB o mas (RTX 3090, RTX 4090, RTX 5090, A6000, L40S) y, con holgura, A100 40/80 GB y H100 80 GB.
- Cabe en GPU consumer: si, en GPUs de 24 GB o superiores con margen limitado; en 16 GB no cabe sin cuantizacion adicional o descarga parcial.
- Opciones de despliegue: PreonStar (`p36-server --vulkan`) es el motor previsto por el autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato BCQ es propio.
- Latencia y throughput estimados: no disponible. La decodificacion especulativa MTP con 5 tokens de borrador y margen 1,0 esta pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor / formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-2.0-BCQ | 35B totales / ~3B activos | 65.536 (ejemplo) | no disponible | PreonStar (Vulkan), BCQ | Hugging Face, 0 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen3-30B-A3B | 30B totales / ~3B activos | no disponible en esta ficha | no disponible | vLLM, llama.cpp, GGUF | Hugging Face |
| Otros MoE de ~35B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con Qwen3-30B-A3B se incluye por similitud de escala (MoE de ~30B con ~3B activos), pero no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo bloqueante para produccion.
- Idiomas no disponibles: no se puede verificar el soporte multilingue real del modelo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MMLU, HumanEval, GSM8K u otros) ni de la degradacion introducida por la cuantizacion a 2,670 BPW.
- Cuantizacion agresiva sub-3-bit: es esperable una perdida de precision frente al modelo base en tareas de razonamiento y codigo, aunque no se cuantifica en la informacion disponible.
- Formato propietario BCQ: solo es ejecutable con PreonStar; no hay conversion documentada a GGUF ni compatibilidad con vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por la comunidad.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 35B con cuantizacion agresiva, se recomienda validacion humana en aplicaciones criticas.
- Contexto de 65.536 tokens: aparece como valor de ejemplo en el comando de ejecucion, no como maximo nativo confirmado; el rendimiento en contextos largos no esta verificado.
- El modelo base es un finetune de Qwen4-35B-A3B ("Unbound"), por lo que hereda los sesgos y limitaciones del modelo original, no documentados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jerimyhawk/Qwen4-35B-A3B-Unbound-2.0-BCQ
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Motor PreonStar: https://github.com/Trecto34/PreonStar
- Cuantizador bcq-quant: https://github.com/Trecto34/bcq-quant
- Commit del cuantizador: https://github.com/Trecto34/bcq-quant/commit/fd181f109188708a3873f1e9240dbb9abc7fe308
