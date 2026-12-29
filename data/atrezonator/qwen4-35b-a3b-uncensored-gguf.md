# atrezonator/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario atrezonator y preparada por AtomicChat. El modelo se presenta con pipeline `image-text-to-text`, lo que indica que trabaja con entradas de texto e imagen, y se distribuye bajo licencia Apache 2.0.

La denominacion 35B-A3B situa al modelo base en la familia de arquitecturas Mixture-of-Experts con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, aunque esa cifra no viene confirmada en la informacion proporcionada. El repositorio incorpora etiquetas de abliteration e imatrix: la variante "uncensored" surge de modificar los pesos para reducir las negativas de rechazo del modelo alineado original, y la cuantizacion se ha guiado con matrices de importancia (imatrix) para mejorar la fidelidad respecto a una cuantizacion uniforme.

Es relevante porque permite ejecutar un modelo multimodal de gran escala en hardware local con llama.cpp u otros motores compatibles con GGUF, incluyendo una version abliterated para casos donde las restricciones del modelo alineado interfieren con el uso previsto. El tamaño del repositorio es de 517,5 GB, consistente con la publicacion de multiples niveles de cuantizacion en un mismo espacio de archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B; activaciones e innovaciones concretas no disponibles |
| Parametros totales | no disponible (la nomenclatura indica 35B, recuento sin verificar) |
| Parametros activos | no disponible (la nomenclatura indica A3B, recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio agrega 24 tamaños GGUF adicionales segun la model card; valores concretos como Q4_K_M o Q8_0 no se detallan) |
| Idiomas soportados | no disponibles (la etiqueta del repositorio no los especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con variantes safetensors referenciadas en la model card) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE). Las etiquetas de la model card indican que el pipeline es `image-text-to-text`, por lo que el modelo es multimodal y acepta tanto texto como imagenes como entrada. La variante uncensored se obtiene mediante abliteration, una tecnica que elimina selectivamente direcciones representacionales asociadas al rechazo, y la cuantizacion se ha realizado empleando imatrix, matrices de importancia calculadas sobre datos de calibracion para asignar mas bits a los pesos mas relevantes. Los detalles concretos del dataset de preentrenamiento, el numero de tokens, la composicion de los datos, el proceso de post-entrenamiento (RLHF, DPO u otros) y las innovaciones tecnicas del modelo base no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto en modo conversacional, con soporte de turnos multiples.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4, si bien no se documentan resultados que lo confirmen en esta ficha.
- Cuantizacion GGUF lista para inferencia con llama.cpp y frameworks compatibles (llamafile, Ollama, entre otros).
- Versiones alternativas publicadas por AtomicChat para MLX (Apple Silicon), Basalt (RTX 50), GSQ-RCO, Unlooped y Strata.
- No se documentan capacidades de tool calling, agentes, thinking mode ni idiomas concretos en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo de razonamiento de gran tamaño en estaciones de trabajo con GPU de gama alta: la cuantizacion GGUF permite cargar un modelo de la familia 35B-A3B en VRAM o RAM del sistema sin necesidad de servicios cloud.
- Analisis y generacion sobre documentos con imagenes: integracion en flujos donde se extrae informacion de capturas de pantalla, diagramas o PDF escaneados combinados con preguntas textuales.
- Investigacion sobre alineacion y comportamiento de modelos abliterated: comparar respuestas del modelo original Qwen4-35B-A3B frente a la variante uncensored en dominios sensibles.
- Evaluacion de cuantizaciones guiadas con imatrix: probar el efecto de distintas matrices de importancia en la perdida de calidad para tareas de codigo o matematicas antes de adoptar una cuantizacion en produccion.
- Prototipado en pipelines de agentes con llama.cpp en entornos sin API externa: el modelo actua como backbone multimodal de un flujo con acceso a herramientas locales.
- Generacion asistida para redaccion tecnica o creativa sin filtros de rechazo: util cuando las politicas por defecto del modelo base resultan demasiado restrictivas en dominios como seguridad ofensiva o analisis de contenido sensible.
- Benchmarking interno de hardware: medir throughput y latencia de un MoE de 35B en GPUs consumer y de centro de datos para decidir equipamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible por cuantizacion concreta. El repositorio suma 517,5 GB, coherente con multiples niveles GGUF; el tamaño exacto de cada archivo no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card. Por referencia, las alternativas publicadas apuntan a NVIDIA RTX 50 (formato Basalt) y Apple Silicon (formato MLX), sin GPUs concretas documentadas para la GGUF.
- Opciones de despliegue: llama.cpp como runtime principal (etiqueta `llama.cpp`), ademas de formatos alternativos de AtomicChat (MLX, Basalt, GSQ-RCO, Unlooped, Strata) y la aplicacion Atomic Chat.
- Latencia y throughput: no disponibles.
- Cabe en GPU consumer: no disponible; depende del nivel de cuantizacion elegido y de la estimacion real de parametros activos, que no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / ~3B activos (segun nombre, sin verificar) | no disponible | Apache 2.0 | Hugging Face (atrezonator) | Variante abliterated en GGUF |
| Qwen/Qwen4-35B-A3B | 35B / ~3B (segun nombre) | no disponible | no disponible | Hugging Face | Modelo base alineado |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B / ~3B | no disponible | no disponible | Hugging Face | Version equivalente publicada por AtomicChat, referencia directa de esta copia |
| Modelos MoE 30-40B de otras familias (p. ej. Mixtral 8x7B, Qwen3-30B-A3B) | ~30-47B | 32K-128K segun familia | Apache 2.0 en varios casos | Hugging Face | Comparativa de referencia; datos concretos no verificados en la informacion disponible |

## Limitaciones y advertencias

- La abliteration puede degradar la calidad general, la adherencia a instrucciones y la seguridad del modelo; conviene validar en tareas propias antes de usar en produccion.
- Riesgo de alucinacion presente como en cualquier LLM; no se documentan mitigaciones especificas.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide planificar despliegues multilingues o con contexto largo sin pruebas previas.
- El repositorio tiene 0 descargas y 12 likes; el estado de verificacion de los archivos y de la cuantizacion no se documenta.
- Se indica en la informacion de la busqueda que el recuento de parametros no esta verificado: no se debe inferir el tamaño real de los pesos ni la VRAM necesaria a partir del nombre.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (Qwen4-35B-A3B) podria tener condiciones adicionales de distribucion no reflejadas en la model card; revisar antes de integrar en productos.
- La model card es aparentemente generada por AtomicChat y contiene enlaces promocionales y numerosos formatos derivados; la procedencia del archivo GGUF concreto publicado por atrezonator no esta verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/atrezonator/Qwen4-35B-A3B-Uncensored-GGUF
- Guia de ejecucion (AtomicChat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Codigo de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- API de AIML: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Discord: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt (RTX 50): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
