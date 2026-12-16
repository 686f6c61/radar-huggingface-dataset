# mradermacher/Llama-3-8B-Lexi-Uncensored-GGUF

## Resumen

Llama-3-8B-Lexi-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir del modelo Orenguteng/Llama-3-8B-Lexi-Uncensored, un fine-tuning de Llama 3 8B de Meta orientado a eliminar los filtros de rechazo del modelo original. El modelo base emplea la arquitectura transformer de Llama 3 con 8.030.261.248 parametros y esta especializado en conversacion en ingles.

Este repositorio no contiene pesos originales, sino versiones cuantizadas estaticas (Q2_K a f16) pensadas para ejecucion local con llama.cpp y derivados. Su relevancia practica radica en que permite desplegar un modelo de 8B en GPUs de consumo con requisitos de VRAM muy reducidos (desde unos 3,3 GB en Q2_K hasta 16,2 GB en f16), manteniendo el comportamiento "uncensored" del modelo base.

El modelo esta publicado bajo licencia Llama 3 y solo soporta ingles. El repositorio acumula 461 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Llama 3 8B, un transformer decoder-only de Meta con 8.030.261.248 parametros. Sobre ese checkpoint, Orenguteng aplico un fine-tuning orientado a reducir los rechazos y la censura del modelo original, dando lugar a Llama-3-8B-Lexi-Uncensored. La model card del repositorio de cuantizacion no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en ese fine-tuning.

El repositorio de mradermacher es exclusivamente de cuantizacion: aplica cuantizacion estatica (quantize_version 2) sobre los pesos en formato Hugging Face y los convierte a GGUF. No introduce cambios en la arquitectura ni en el entrenamiento. Existe ademas una variante con cuantizaciones ponderadas/imatrix publicada en un repositorio separado (Llama-3-8B-Lexi-Uncensored-i1-GGUF), que suele ofrecer mejor calidad a igual tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con estilos de respuesta instructivos.
- Razonamiento y respuesta a preguntas generales, heredados de Llama 3 8B.
- Generacion de codigo y matematicas basicas, con el nivel propio de un modelo de 8B.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones que el Llama 3 original.
- Soporte de conversaciones multi-turno mediante plantillas de chat de Llama 3.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Ejecucion local en portatil o PC de sobremesa: con cuantizaciones Q4_K_M (5,0 GB) o Q4_K_S (4,8 GB) el modelo cabe en GPUs de consumo de 8 GB de VRAM y se puede usar con llama.cpp u Ollama para prototipado offline.
- Investigacion sobre alineacion y censura: el modelo permite estudiar como el fine-tuning "uncensored" altera las tasas de rechazo y la calidad de respuesta frente al Llama 3 8B original.
- Generacion creativa sin filtros: escritura de ficcion, guiones o dialogos donde los filtros de seguridad del modelo original resultan restrictivos, siempre que el usuario asuma la responsabilidad del contenido.
- Asistentes conversacionales en ingles con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que resulta adecuado para entornos con restricciones de confidencialidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion (de Q2_K a f16) que permiten medir el compromiso entre tamano, velocidad y perplejidad en un mismo modelo.
- Fine-tuning posterior o destilacion: los pesos GGUF no son ideales para reentrenar, pero el modelo base en Hugging Face (Orenguteng/Llama-3-8B-Lexi-Uncensored) sirve como punto de partida para ajustes adicionales.
- Despliegue en entornos con VRAM muy limitada: la variante Q2_K (3,3 GB) permite inferencia en GPUs de 4 GB o incluso en CPU, a costa de una calidad notablemente inferior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 3,3 GB (Q2_K), 4,8-5,0 GB (Q4_K_S/Q4_K_M), 5,7-5,8 GB (Q5_K_S/Q5_K_M), 6,7 GB (Q6_K), 8,6 GB (Q8_0) y 16,2 GB (f16), sin contar el overhead de contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para las variantes de mayor precision; las cuantizaciones Q4 caben en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 6 GB o mas con cuantizaciones Q4 o inferiores; las variantes Q8_0 y f16 requieren 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y cualquier runtime compatible con GGUF. El repositorio incluye la etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3-8B-Lexi-Uncensored-GGUF (este) | 8,03B | no disponible | llama3 | GGUF | Cuantizaciones estaticas de un fine-tuning uncensored de Llama 3 8B |
| Llama-3-8B-Lexi-Uncensored-i1-GGUF | 8,03B | no disponible | llama3 | GGUF | Variante con cuantizaciones imatrix/ponderadas del mismo modelo base |
| Orenguteng/Llama-3-8B-Lexi-Uncensored | 8,03B | no disponible | llama3 | safetensors | Modelo base sin cuantizar |
| Llama 3 8B Instruct (Meta) | 8,03B | 8.192 tokens (segun documentacion de Llama 3) | llama3 | safetensors, GGUF | Modelo original con filtros de seguridad activos |

La comparativa con el Llama 3 8B Instruct original se basa en datos publicos del modelo de Meta; el resto de datos de la tabla procede de la informacion disponible en el repositorio.

## Limitaciones y advertencias

- El modelo esta entrenado para reducir rechazos, por lo que puede generar contenido sensible, ofensivo o potencialmente danino; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 8B; no debe usarse como fuente de verdad en dominios especializados sin verificacion.
- Solo soporta ingles; el rendimiento en castellano sera deficiente.
- La licencia llama3 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la Llama 3 Community License antes de desplegarlo en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- La model card no documenta el proceso de fine-tuning ni evaluaciones de seguridad, por lo que no hay garantias sobre el comportamiento del modelo en dominios sensibles.
- El repositorio tiene un uso muy bajo (461 descargas, 4 likes), lo que reduce la validacion comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3-8B-Lexi-Uncensored-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3-8B-Lexi-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama-3-8B-Lexi-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3-8B-Lexi-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
