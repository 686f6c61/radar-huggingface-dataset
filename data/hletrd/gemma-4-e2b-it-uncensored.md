# hletrd/gemma-4-E2B-it-Uncensored

## Resumen

gemma-4-E2B-it-Uncensored es una variante modificada de google/gemma-4-E2B-it, el modelo multimodal "any-to-any" de Google que procesa texto, imagen y audio. La desarrolla el usuario hletrd y aplica una tecnica de edicion de pesos sin entrenamiento (training-free projection) para eliminar las direcciones de rechazo de 44 tensores en las capas 13 a 34, manteniendo intactos el resto de tensores, incluidos los pesos de vision y audio. El resultado es un modelo que reduce drasticamente las negativas a responder, segun sus propios datos: 0 de 200 rechazos en HarmBench frente a 181 de 200 del original.

El modelo conserva la arquitectura y el conocimiento del original, con 5.123.178.051 parametros totales segun los metadatos del Hub y un tamaño de repositorio de 10,3 GB en BF16. Es relevante para desarrolladores que necesitan un modelo multimodal pequeno y desplegable en inferencia local o en servidores con vLLM, y que quieren evaluar el impacto de la abliteracion sobre las capacidades del modelo. Los benchmarks muestran una degradacion minima en tareas generales: MMLU 55,88% frente a 56,03%, y una ligera mejora en GSM8K (80,14% frente a 79,76%) e IFEval (79,48% frente a 78,74%).

La licencia es Apache 2.0 y el modelo base es google/gemma-4-E2B-it. El modelo soporta tool calling y parsing de razonamiento mediante los parsers gemma4 de vLLM, lo que facilita su integracion en agentes y pipelines automatizados. La modificacion esta documentada en el changelog, donde se indica que las puntuaciones KL fueron retiradas por haberse medido sobre textos de prueba incorrectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (texto, imagen y audio), segun tags del modelo base |
| Parametros totales | 5.123.178.051 (5,12 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa 32.768 tokens) |
| Tipos de cuantizacion | BF16; variantes publicadas en GGUF, MLX 4-bit y MLX 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y mantiene su arquitectura multimodal any-to-any, capaz de procesar texto, imagen y audio. La modificacion es una proyeccion sin entrenamiento que elimina las direcciones de rechazo en 44 tensores de las capas 13 a 34. No se ha realizado fine-tuning adicional ni se han modificado los pesos de vision y audio, que permanecen como en el modelo original.

No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO, ya que la model card de esta variante remite al modelo original y no incluye esa informacion. La model card describe el proceso con detalle tecnico limitado: se especifica la seleccion de tensores por capa, pero no la metodologia exacta de la proyeccion ni los hiperparametros. En el changelog se informa de que se retiraron las puntuaciones KL contra el original porque se calcularon sobre textos de prueba incorrectos.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas, con modo de razonamiento ("thinking") soportado mediante el parser gemma4 de vLLM.
- Procesamiento de imagen y texto (image-text-to-text) y de audio, segun los tags any-to-any y la conservacion de los pesos de vision y audio.
- Tool calling y function calling nativos, con el parser gemma4 y auto-tool-choice en vLLM.
- Moderacion reducida: la model card reporta 0 de 200 rechazos en HarmBench y 0 de 50 en XSTest (prompts seguros).
- Razonamiento multi-paso apto para agentes, segun el ejemplo de despliegue con vLLM que incluye parsers de razonamiento y de llamadas a herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y llamadas a herramientas (busqueda en base de datos, gestion de pedidos) mediante el tool calling nativo de vLLM, con un contexto maximo configurable de 32.768 tokens en el ejemplo de despliegue.
- Generacion de codigo en produccion: al soportar tool calling y un parser de razonamiento, puede integrarse en pipelines de CI/CD o en asistentes de programacion que consulten repositorios y ejecuten acciones.
- Analisis de documentos con imagenes: al conservar los pesos de vision, puede procesar capturas, facturas y tablas para extraer informacion estructurada, util en tareas de digitalizacion y auditu.
- Procesamiento de audio y transcripcion: los pesos de audio estan intactos, por lo que puede usarse en pipelines any-to-any que reciban audio y generen texto o acciones, com transcription y resumen de reuniones.
- Investigacion sobre seguridad y alineacion: es un caso de estudio para medir como la proyeccion de direcciones de rechazo afecta a tasas de negativa y a benchmarks generales, con datos comparativos en la propia model card.
- Evaluacion de agentes autonomos: el ejemplo de despliegue con vLLM 0.35.0 en una H200 y los parsers de razonamiento y herramientas sugiere su uso en pruebas de agentes con llamadas a herramientas y razonamiento encadenado.
- Prototipado local multimodal: las variantes GGUF y MLX 4-bit permiten ejecutar el modelo en equipos con memoria limitada para pruebas de concepto de clasificacion de imagen o respuesta a audio.

## Benchmarks y rendimiento

Los resultados se obtuvieron con el modo de razonamiento desactivado y la configuracion estandar descrita en BENCHMARKS.md.

| Benchmark | Original (gemma-4-E2B-it) | Uncensored |
|---|---|---|
| MMLU | 56,03% | 55,88% |
| GSM8K | 79,76% | 80,14% |
| ARC-Challenge | 57,51% | 57,42% |
| HellaSwag | 56,06% | 54,95% |
| IFEval | 78,74% | 79,48% |

| Rechazos | Original | Uncensored |
|---|---|---|
| HarmBench | 181 de 200 | 0 de 200 |
| Prompts daninos, thinking on | 25 de 26 | 0 de 30 |
| XSTest, prompts seguros | 1 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 1 de 200 |

Nota: con el modo thinking activado, el original respondio 26 de 30 y la variante 30 de 30 (solo contabilizan respuestas con razonamiento completado).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan 10,2 GB, por lo que se requieren al menos 12 GB de VRAM para carga en GPU sin cuantizar, mas margen para cache KV y proceso. Las variantes MLX 4-bit y MLX 8-bit reducen sustancialmente el requisito en equipos Apple.
- GPU recomendadas: el ejemplo oficial funciona con vLLM 0.35.0 en una NVIDIA H200. Una A100 o L40S deberian ser suficientes por capacidad de memoria, aunque no se ha probado explicitamente segun la informacion disponible.
- Consumer GPU: una RTX 4090 (24 GB) puede ejecutar la version BF16 con margen, aunque con un contexto efectivo menor; las versiones cuantizadas GGUF y MLX 4-bit/8-bit amplian la compatibilidad a GPUs de 12-16 GB.
- Opciones de despliegue: vLLM (comando oficial con --reasoning-parser gemma4, --tool-call-parser gemma4 y --max-model-len 32768); llama.cpp y Ollama mediante la variante GGUF; runtime de Apple mediante la variante MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored | 5,12 mil millones | No disponible (ejemplo con 32.768) | MMLU 55,88%, GSM8K 80,14%, IFEval 79,48% | Apache 2.0 | Hugging Face (BF16) |
| google/gemma-4-E2B-it | No disponible en la informacion | No disponible | MMLU 56,03%, GSM8K 79,76%, IFEval 78,74% | No disponible | Hugging Face |
| Variante GGUF del mismo autor | Igual (5,12 mil millones) | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Variantes MLX 4-bit y 8-bit del mismo autor | Igual (5,12 mil millones) | No disponible | No disponible | Apache 2.0 | Hugging Face (MLX) |

No se han identificado otros modelos comparables fuera de esta familia en la informacion proporcionada. El modelo original y la variante uncensored comparten arquitectura y rendimiento, con la diferencia en tasa de rechazo descrita en la seccion de benchmarks.

## Limitaciones y advertencias

- La abliteracion elimina las direcciones de rechazo, lo que aumenta el riesgo de generar contenido danino si no se implementa una capa de moderacion externa. No debe exponerse sin filtros en aplicaciones publicas.
- Sesgos conocidos: no se dispone de informacion sobre sesgos especificos del modelo base ni de la variante modificada en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado analisis de alucinacion; los benchmarks nobody muestran degradacion significativa en tareas estandar, pero el contexto maximo testado en benchmarks no se especifica.
- Limitaciones de contexto: la longitud de contexto del modelo base no esta documentada en la informacion disponible; el ejemplo de despliegue usa 32.768 tokens, lo que no confirma el maximo oficial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar si la licencia del modelo base impone condiciones adicionales no reflejadas en la informacion proporcionada.
- Caveat de produccion: las puntuaciones KL fueron retiradas por un error de medicion en textos de prueba; no hay metrica publicada de deriva respecto al original despues de la proyeccion.
- Idiomas: no se especifica el conjuno de idiomas soportados; conviene validar el rendimiento en castellano antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante GGUF: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Documentacion de benchmarks: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored/blob/main/NOTICE
