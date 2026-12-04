# nace-ai/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por Nace.AI y optimizada para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen a texto, disenado para tareas conversacionales y de razonamiento sobre entradas que combinan imagenes y texto. La cuantizacion reduce el peso del repositorio hasta 34,2 GB, lo que permite desplegarlo en equipos con memoria unificada de gama alta.

El interes de esta publicacion radica en que traslada un modelo MoE de gran tamano al ecosistema MLX, de modo que desarrolladores con Macs con chip M-series pueden ejecutar inferencia local sin depender de GPUs dedicadas. La nomenclatura "A3B" del modelo base sugiere aproximadamente 3 mil millones de parametros activos por token, aunque este dato corresponde al modelo original y no se detalla en la informacion disponible. El checkpoint safetensors declara 56.823.261.843 parametros totales, cifra que incluye pesos cuantizados.

La ficha se basa unicamente en los metadatos de Hugging Face y en la model card del autor. No se han publicado resultados de benchmarks, velocidades ni evaluaciones de calidad en la informacion disponible, y el comando de ejecucion depende de una version de la herramienta Kapitsa (0.2.42) que aun no ha sido publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), segun etiqueta qwen4_moe y pipeline image-text-to-text |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B del modelo base sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (expertos, grupo 64; tabla n-gram PLE, grupo 32) y 8-bit (router, indexer, proyecciones PLE y embeddings de tokens, grupo 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 34,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con capacidades multimodales de imagen a texto, segun las etiquetas del repositorio (qwen4_moe, image-text-to-text). La model card menciona componentes especificos: router, indexer, proyecciones PLE y una tabla n-gram PLE, lo que indica un esquema de enrutamiento de expertos con proyecciones adicionales para el procesamiento de caracteristicas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion realizada por Nace.AI aplica 4 bits con grupo de 64 a los pesos de los expertos, 8 bits con grupo de 64 al router, indexer, proyecciones PLE y embeddings de tokens, y 4 bits con grupo de 32 a la tabla n-gram PLE. La conversion se realizo desde el checkpoint c06f0c19 del modelo original y el repositorio incluye un archivo conversion.json con el tamano y el sha256 de cada fichero. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational.
- Procesamiento de entradas multimodales imagen-texto (pipeline image-text-to-text).
- Razonamiento sobre imagenes y texto combinados, heredado del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento explicito (thinking mode): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo puede gestionar dialogos multi-turno directamente en Apple Silicon gracias a la cuantizacion MLX de 34,2 GB, sin necesidad de GPU dedicada ni conexion a la nube.
- Analisis de documentos con imagenes: al aceptar entradas imagen-texto, puede describir capturas, diagramas o fotografias combinadas con preguntas en texto, util para prototipos de accesibilidad o extraccion de informacion visual.
- Prototipado de agentes multimodales en estaciones de trabajo Apple: investigadores pueden validar flujos de razonamiento sobre imagenes antes de migrar a infraestructura de servidor con el modelo completo.
- Desarrollo de asistentes de escritorio privados: al ejecutarse en local con MLX, los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye conversion.json con tamanos y hashes, lo que facilita reproducir y auditar la conversion frente a otras variantes del modelo base.
- Educacion e investigacion en modelos MoE: permite estudiar el comportamiento de un MoE multimodal de gran tamano en hardware de consumo de gama alta, con licencia Apache 2.0 para uso academico y comercial.
- Integracion en aplicaciones macOS mediante la libreria MLX: desarrolladores pueden incorporar el modelo en apps nativas usando el runtime MLX, aunque la ejecucion practica depende de la version 0.2.42 de Kapitsa, aun no publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de velocidad y calidad se anadiran "una vez medidas".

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 34,2 GB, por lo que se necesita memoria unificada disponible superior a esa cifra; en la practica, equipos con 48 GB o 64 GB de memoria unificada son los candidatos realistas.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra o M4 Max con 48 GB o mas); no esta pensado para GPUs NVIDIA ni AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada suficiente; no en GPUs de consumo convencionales con 8-24 GB de VRAM.
- Opciones de despliegue: libreria MLX y la herramienta Kapitsa 0.2.42 (aun no publicada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con pesos MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (este) | 56.823.261.843 totales (cuantizado 4-bit) | no disponible | safetensors MLX | Apache 2.0 | Hugging Face, requiere Kapitsa 0.2.42 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | Apache 2.0 (segun model card) | Hugging Face |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas. La comparacion se limita a parametros declarados, formato y licencia.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad tras la cuantizacion; la degradacion respecto al modelo base es desconocida.
- La cuantizacion mixta (4-bit en expertos, 8-bit en router e indexer) puede afectar al enrutamiento de expertos y, por tanto, a la coherencia en tareas complejas.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos para este checkpoint.
- Sesgos conocidos: no disponible.
- La ejecucion depende de Kapitsa 0.2.42, una version no publicada en el momento de crear el repositorio, lo que limita su uso inmediato.
- El formato MLX restringe el despliegue a Apple Silicon; no es portable a CUDA ni a CPU generica sin reconversion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nace-ai/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Kapitsa: https://github.com/nace-ai/kapitsa
- Nace.AI: https://www.nace.ai/
