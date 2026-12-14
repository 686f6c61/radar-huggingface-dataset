# mradermacher/IteraCoder-0.8B-Adaptive-GGUF

## Resumen

IteraCoder-0.8B-Adaptive es un modelo de lenguaje especializado en programacion y agentes de software, desarrollado por IteraCompute y distribuido en formato GGUF por mradermacher. Se presenta como un derivado afinado de la familia Qwen 3.5, orientado a tareas de codigo, uso de herramientas (tool calling y function calling) y razonamiento adaptativo, con un tamano declarado de 0,8 mil millones de parametros en su denominacion.

El modelo incorpora tecnicas de entrenamiento supervisado y optimizacion de preferencias (SFT y ORPO) sobre un adaptador LoRA, segun los metadatos de la model card. Ademas, declara capacidades multimodales (soporte de vision a traves de ficheros mmproj) y una modalidad de razonamiento adaptativo que permite alternar entre respuestas directas y cadenas de razonamiento segun la complejidad de la tarea. Los idiomas declarados son ingles y chino.

Esta publicacion concreta es una conversion a GGUF del modelo base IteraCompute/IteraCoder-0.8B-Adaptive, pensada para su ejecucion local con llama.cpp y herramientas compatibles. Su interes radica en ofrecer un modelo compacto, con licencia Apache 2.0, orientado a agentes de codigo y despliegue en hardware modesto, lo que lo hace accesible para prototipado y automatizacion ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (segun etiquetas de la model card; detalles no disponibles) |
| Parametros totales | 0,8 mil millones (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica el modelo como derivado de Qwen 3.5, con etiquetas que apuntan a una arquitectura transformer con soporte para prediccion multi-token (MTP) y capacidades multimodales. No se detalla el numero de capas, dimensiones ocultas ni el mecanismo de atencion concreto. El proceso de ajuste se realizo mediante un adaptador LoRA sobre el modelo base, seguido de entrenamiento supervisado (SFT) y optimizacion de preferencias con ORPO, utilizando el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO.

El modelo incorpora un modo de razonamiento adaptativo, que segun las etiquetas permite ajustar el esfuerzo de razonamiento a la tarea. Tambien se declara soporte multimodal, materializado en los ficheros mmproj incluidos en esta publicacion GGUF. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del pipeline de RLHF o DPO mas alla de la mencion a ORPO.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en tareas de ingenieria de software.
- Razonamiento adaptativo: alternancia entre respuestas directas y cadenas de razonamiento extendidas segun la complejidad.
- Soporte de tool calling y function calling para integracion en agentes.
- Capacidades de agente de software (swe-agent), incluyendo razonamiento multi-paso.
- Soporte multimodal (vision) mediante los ficheros mmproj incluidos.
- Capacidades multilingues limitadas a ingles y chino.
- Prediccion multi-token (MTP) segun las etiquetas de la model card.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede autocompletar y explicar fragmentos de codigo en local, con cuantizaciones Q4_K_M que ocupan alrededor de 0,6 GB y caben en cualquier GPU de consumo.
- Agente de resolucion de incidencias: su soporte de tool calling y razonamiento multi-paso permite integrarlo en pipelines que consultan APIs, leen logs y proponen parches.
- Automatizacion de revision de codigo: puede analizar diffs y generar comentarios tecnicos en ingles o chino dentro de flujos de integracion continua.
- Prototipado de agentes SWE: adecuado para experimentar con arquitecturas de agentes que requieren un modelo ligero y desplegable en local.
- Extraccion de informacion de capturas de pantalla: gracias al soporte multimodal, puede procesar imagenes junto con texto para tareas de documentacion tecnica.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en CPU con llama.cpp o en GPUs integradas, util para demos y pruebas offline.
- Generacion de documentacion tecnica bilingue (ingles/chino) a partir de codigo fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q2_K, 0,6 GB en Q4_K_M, 0,9 GB en Q8_0 y 1,7 GB en f16, segun los tamanos de fichero publicados.
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM para cuantizaciones altas; RTX 3060, RTX 4060 o superiores para mayor comodidad. Para f16, se recomienda al menos 4 GB.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluso en graficas integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-0.8B-Adaptive | 0,8B (sin verificar) | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en codigo y agentes, multimodal |
| Qwen2.5-Coder-0.5B | 0,5B | 32K | Apache 2.0 | safetensors, GGUF | Modelo de codigo compacto de referencia |
| Qwen2.5-Coder-1.5B | 1,5B | 32K | Apache 2.0 | safetensors, GGUF | Mayor capacidad, mas recursos |
| SmolLM2-1.7B | 1,7B | 8K | Apache 2.0 | safetensors, GGUF | Modelo generalista compacto |

La comparacion con Qwen2.5-Coder se basa en la categoria y el tamano, no en resultados medidos, ya que no se han publicado benchmarks del modelo analizado.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas de codigo y agentes no esta verificado de forma independiente.
- El recuento de parametros (0,8B) procede de la denominacion del modelo y no ha sido verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de el sin comprobacion.
- El soporte de idiomas se limita a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en tareas de razonamiento complejo o contextos largos.
- La longitud de contexto no esta especificada, lo que dificulta planificar su uso en tareas que requieran ventanas amplias.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del dataset de entrenamiento antes de un uso comercial.
- La etiqueta multimodal y la presencia de ficheros mmproj sugieren soporte de vision, pero no se detalla su alcance ni calidad.
- Al ser una cuantizacion estatica de terceros, pueden existir diferencias de comportamiento respecto al modelo base en safetensors.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/IteraCoder-0.8B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/IteraCoder-0.8B-Adaptive-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#IteraCoder-0.8B-Adaptive-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
