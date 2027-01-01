# abacusai/gemma-4-12B-it-GGUF

## Resumen

`abacusai/gemma-4-12B-it-GGUF` es la conversion a formato GGUF del modelo instructivo `google/gemma-4-12B-it`, realizada por Abacus.AI para su uso con llama.cpp, Ollama y LM Studio. El modelo pesa 11.907.350.576 parametros y los pesos originales no se han modificado: se trata de una cuantizacion fiel del checkpoint de Google en la revision `43c9d014b231474fa7212dbb48a762566c2b255d`.

El modelo es multimodal (texto e imagen, mediante un proyector `mmproj` de 0,21 GB), soporta razonamiento con modo "thinking" activable y desactivable, y function calling. La conversion se hizo con llama.cpp b12969 aplicando una matriz de importancia (`imatrix.gguf`) para mejorar la calidad de las cuantizaciones de baja precision.

La relevancia de este repositorio es doble: por un lado ofrece builds listos para consumo local bajo licencia Apache 2.0; por otro, sirve como referencia base para la familia DIAL (*Dynamic Inference-Time Activation Levels*) de Abacus.AI, que publica modelos derivados (como `Smaug-gemma-4-12B-it-faithful`) comparables al mismo nivel de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Gemma 4; detalles arquitectonicos completos no disponibles en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 (11,9 mil millones) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de referencia usado en las estimaciones de memoria; el maximo soportado por el modelo base no se detalla) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (mas matriz de importancia y proyector multimodal F32) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (sujeta tambien a la politica de usos prohibidos de Gemma) |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` GGUF para vision |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base: unicamente indica que es una conversion sin modificaciones de `google/gemma-4-12B-it` a GGUF. La informacion disponible permite afirmar que se trata de un modelo multimodal con capacidad de procesar imagenes (requiere cargar el proyector `mmproj-gemma-4-12B-it-F32.gguf`), con modo de razonamiento ("thinking") y soporte de llamadas a herramientas (function calling), segun los tests ejecutados por el autor de la conversion en llama-server.

La conversion se realizo con llama.cpp build b12969 y emplea una matriz de importancia (`imatrix.gguf`, 0,01 GB incluida en el repo) para reducir la perdida de calidad en los niveles de cuantizacion bajos. El autor indica que cada fichero fue validado cargandolo en llama-server y respondiendo a peticiones de prueba con thinking activado, thinking desactivado, una llamada a herramienta y una imagen. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en conversaciones multi-turno (tag de pipeline: conversational).
- Razonamiento en modo "thinking", activable o desactivable en llama-server.
- Comprension de imagenes mediante el proyector multimodal `mmproj-gemma-4-12B-it-F32.gguf`.
- Soporte de tool calling / function calling (validado en las pruebas de la conversion).
- Compatibilidad con endpoints OpenAI-style (`llama-server --jinja`).
- Capacidades multilingues: no detalladas en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: ejecutable con Ollama o llama.cpp sobre GPU de consumo, con contexto de hasta 32.768 tokens, adecuado para chat tecnico de larga duracion sin coste de API.
- Analisis de documentos con imagenes: cargando el proyector `mmproj`, el modelo puede recibir capturas, diagramas o paginas escaneadas junto con instrucciones de texto, sirviendo para extraccion y resumen de informacion.
- Automatizacion de tareas con function calling: el soporte de tool calling y el flag `--jinja` permiten conectarlo a herramientas externas (consultas a bases de datos, APIs internas) mediante servidores compatibles con la API de OpenAI.
- Proxy de razonamiento en modelos mas pequenos: la familia DIAL del autor introduce modelos derivados (Smaug-gemma-4-12B-it-faithful) que usan esta misma base como punto de comparacion al mismo nivel de cuantizacion, lo que resulta util para evaluar mejoras de fiabilidad.
- Despliegue en estaciones de trabajo sin GPU de datacenter: la cuantizacion IQ4_XS (6,64 GB) o Q4_K_M (7,38 GB) cabe en GPUs de 8-12 GB, habilitando inferencia privada en equipos de investigacion.
- Entorno de pruebas de cuantizacion: el repositorio incluye cinco niveles de cuantizacion mas `imatrix.gguf`, util para medir el impacto de la precision en calidad y memoria en pipelines de evaluacion.
- Prototipado de agentes multi-paso: combinando thinking mode y tool calling con `llama-server` se pueden construir flujos de agente en local para desarrollo antes de pasar a API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona, como referencia indirecta, una tasa de alucinacion del 3,68 % en el conjunto publico de Vectara para esta base y del 0,50 % para la variante `Smaug-gemma-4-12B-it-faithful`, sin desglose de metricas adicionales.

## Requisitos de hardware

- VRAM estimada a 32.768 tokens de contexto, una ranura, todas las capas en GPU y sin proyector:
  - IQ4_XS: 6,64 GB de pesos, 7,8 GiB de VRAM.
  - Q4_K_M: 7,38 GB de pesos, 8,5 GiB de VRAM.
  - Q5_K_M: 8,55 GB de pesos, 9,6 GiB de VRAM.
  - Q6_K: 9,79 GB de pesos, 10,7 GiB de VRAM.
  - Q8_0: 12,67 GB de pesos, 13,4 GiB de VRAM.
- Proyector multimodal: 0,21 GB adicionales si se habilita vision.
- Cabe en GPU de consumo: IQ4_XS y Q4_K_M en tarjetas de 8-10 GB (RTX 3060 Ti/3070/4060 Ti 8 GB, RTX 3080 10 GB); Q5_K_M y Q6_K en 12 GB (RTX 3060 12 GB, RTX 4070); Q8_0 en 16 GB (RTX 4060 Ti 16 GB, RTX 4080).
- GPU de datacenter (A100, H100): sobran para cualquier cuantizacion; permiten mayor batch y contexto.
- Opciones de despliegue: llama.cpp (`llama-server -hf abacusai/gemma-4-12B-it-GGUF:Q4_K_M --jinja -c 32768`), Ollama (`ollama run hf.co/abacusai/gemma-4-12B-it-GGUF:Q4_K_M`), LM Studio. Tambien compatible con endpoints estilo OpenAI mediante `--jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| abacusai/gemma-4-12B-it-GGUF | 11,9 mil M | 32.768 tokens (referencia de memoria) | Si (mmproj) | Apache 2.0 | Conversion GGUF del base oficial |
| google/gemma-4-12B-it | 11,9 mil M | no disponible | Si | Apache 2.0 | Modelo original en safetensors |
| abacusai/Smaug-gemma-4-12B-it-faithful(-GGUF) | 11,9 mil M | mismo que la base | Si | Apache 2.0 | Variante DIAL con menor tasa de alucinacion (0,50 % vs 3,68 % en Vectara) |

No se dispone de datos sobre modelos comparables fuera de la familia Gemma 4 en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion documentado por el propio autor: 3,68 % en el conjunto publico de Vectara para esta base (frente al 0,50 % de la variante DIAL).
- Los datos de idiomas soportados no estan disponibles en el repositorio; conviene verificar el soporte multilingue en la model card del modelo base.
- La licencia es Apache 2.0, pero el uso queda tambien sujeto a la politica de usos prohibidos de Gemma referenciada por el modelo base; hay que revisarla antes de uso comercial.
- No es un modelo respaldado por Google: es una conversion de terceros (Abacus.AI) sobre el checkpoint oficial.
- La cuantizacion introduce perdida de calidad respecto al modelo original, especialmente en IQ4_XS y Q4_K_M; para tareas sensibles a precision conviene Q6_K o Q8_0.
- No hay benchmarks publicados en la informacion disponible para avalar su rendimiento frente al base en tareas concretas.
- La informacion sobre arquitectura interna y datos de entrenamiento no esta en el repositorio; debe consultarse la model card de `google/gemma-4-12B-it`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abacusai/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Blog de lanzamiento DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Variante DIAL derivada: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful-GGUF
- Variante sin cuantizar: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful
- Web de Abacus.AI: https://abacus.ai
