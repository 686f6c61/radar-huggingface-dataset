# alphaedge-ai/gemma-3-4b-it-nob-32768

## Resumen

`gemma-3-4b-it-nob-32768` es una version recortada (trimmed) del modelo multimodal `google/gemma-3-4b-it` de Google, publicada por el usuario `alphaedge-ai`. El recorte se ha realizado mediante reduccion del vocabulario del tokenizador de 262.144 a 32.768 tokens, optimizandolo para noruego bokmal (`nb`). El resultado es un modelo un 13,66% mas pequeno en parametros (3.712.713.072 frente a 4.300.079.472) y con una huella de memoria notablemente inferior, manteniendo la arquitectura y los pesos del modelo original en el resto de componentes.

La relevancia de este modelo radica en que permite desplegar un modelo de la familia Gemma 3 en entornos con recursos limitados y en un idioma concreto, reduciendo el coste de inferencia y el tamano del repositorio (7,4 GB). Es un ejemplo practico de la tecnica de trimming aplicada a un modelo de produccion, documentada en el blog de Hugging Face y en el dataset `lbourdois/fineweb-2-trimming`. El modelo conserva la licencia Gemma y esta pensado exclusivamente para uso en noruego bokmal; su rendimiento en otros idiomas puede degradarse severamente al haberse eliminado tokens poco frecuentes en el idioma objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), derivado de google/gemma-3-4b-it |
| Parametros totales | 3.712.713.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | noruego bokmal (nb) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct de Google, un transformer multimodal (image-text-to-text) con capacidad de procesamiento de texto e imagenes. La innovacion principal de esta version concreta no esta en el entrenamiento sino en el post-procesado: se ha aplicado la tecnica de trimming descrita en el blog de Hugging Face, que consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida (lm_head). Para ello se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` en noruego bokmal, seleccionando los 32.768 tokens mas relevantes para ese idioma.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si hubo fases de RLHF o DPO en el modelo base. El modelo base Gemma 3 fue entrenado por Google y su informe tecnico esta disponible en arXiv (2503.19786). El recorte de vocabulario reduce el tamano del modelo un 13,66% y el vocabulario un 87,50%, lo que disminuye el coste de la capa de embeddings y de la proyeccion de salida, pero implica que los tokens eliminados no pueden generarse ni interpretarse correctamente.

## Capacidades

- Generacion de texto conversacional en noruego bokmal.
- Procesamiento de imagenes y texto (image-text-to-text) heredado del modelo base Gemma 3 4B IT.
- Razonamiento y generacion de codigo (capacidades del modelo base, potencialmente degradadas en idiomas distintos del noruego).
- Soporte de chat multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingues limitadas al noruego bokmal; el resto de idiomas puede verse afectado por la reduccion de vocabulario.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se documenta soporte explicito de tool calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente en noruego bokmal: el modelo puede gestionar conversaciones multi-turno en noruego con una huella de memoria reducida, adecuado para despliegues en infraestructura modesta o en regiones con requisitos de residencia de datos (tag `region:eu`).
- Generacion de contenido editorial en noruego: redaccion de articulos, resumenes y respuestas en bokmal con un coste de inferencia inferior al del modelo original gracias al vocabulario reducido.
- Clasificacion y extraccion de informacion en noruego: procesamiento de documentos y textos en bokmal con menor consumo de VRAM, lo que permite ejecutar el modelo en GPUs consumer.
- Asistentes conversacionales locales: despliegue en entornos on-premise con llama.cpp u Ollama para aplicaciones de chat en noruego sin dependencia de la nube.
- Prototipado rapido de aplicaciones NLP en noruego: el modelo cabe en GPUs de gama media y permite iterar con menor latencia de carga gracias al menor tamano del repositorio (7,4 GB).
- Investigacion sobre trimming de vocabularios: el modelo sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en el rendimiento por idioma, usando el dataset `lbourdois/fineweb-2-trimming`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.712.713.072 parametros en precision completa (fp32) serian aproximadamente 14,8 GB, en bf16/fp16 unos 7,4 GB, y en cuantizacion de 4 bits del orden de 2-3 GB (estimacion basada en el numero de parametros, no en datos publicados).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas en bf16 y en GPUs con 4-6 GB en cuantizacion de 4 bits (estimacion, no confirmada por el autor).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag), endpoints compatibles; llama.cpp, Ollama o vLLM no se mencionan explicitamente pero el formato safetensors y la arquitectura Gemma 3 son compatibles con conversiones habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-nob-32768 | 3,71 B | no disponible | nb | Gemma Terms of Use | Hugging Face |
| google/gemma-3-4b-it | 4,30 B | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Modelos Gemma 3 de otros tamanos (1B, 12B, 27B) | variable | no disponible | multilingue | Gemma Terms of Use | Hugging Face |

La comparativa se limita a la familia Gemma 3 porque no se dispone de datos de rendimiento ni de especificaciones de contexto en la informacion proporcionada para establecer comparaciones cuantitativas con otros modelos. La diferencia principal frente al modelo base es el tamano (13,66% menor) y el vocabulario (87,50% menor), a cambio de una especializacion exclusiva en noruego bokmal.

## Limitaciones y advertencias

- El modelo esta especializado en noruego bokmal; su rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos de lenguaje de este tamano.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los sesgos del modelo base Gemma 3.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- El modelo es una version recortada no oficial del modelo base; no se garantiza paridad de rendimiento con el original.
- No se dispone de datos sobre longitud de contexto efectiva tras el recorte, ni sobre benchmarks que validen el rendimiento en noruego.
- El repositorio tiene pocas descargas (155) y 0 likes, lo que indica una validacion comunitaria limitada.
- Para produccion se recomienda validar el rendimiento en noruego bokmal antes de desplegar, dado que no hay evaluaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-nob-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
