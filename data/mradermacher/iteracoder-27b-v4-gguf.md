# mradermacher/IteraCoder-27B-v4-GGUF

## Resumen

IteraCoder-27B-v4-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-27B-v4, desarrollado por IteraCompute y distribuido por mradermacher. Se trata de un modelo orientado a programacion y agentes de software (SWE-agent), con soporte declarado de tool calling, function calling y razonamiento adaptativo, afinado mediante SFT y ORPO sobre un modelo base de la familia Qwen 3.5.

El modelo original esta etiquetado como multimodal (incluye archivos mmproj en la cuantizacion) y presenta etiquetas de MTP (multi-token prediction) y LoRA en sus metadatos. Su licencia es Apache 2.0 y los idiomas declarados son ingles y chino, lo que lo hace relevante para equipos que necesitan un modelo de codigo de ~27B parametros ejecutable en hardware local mediante llama.cpp u Ollama.

La relevancia de esta ficha se centra en la disponibilidad de cuantizaciones estaticas en un rango amplio de tamanos (desde 11,4 GB en Q2_K hasta 29,2 GB en Q8_0), lo que permite desplegar el modelo en GPU de consumo o en servidores con VRAM limitada manteniendo las capacidades de agente y uso de herramientas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (segun etiquetas); detalles no disponibles |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes ponderadas/imatrix en mradermacher/IteraCoder-27B-v4-i1-GGUF; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas de mradermacher); pesos originales en transformers/safetensors |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo original. Las etiquetas del repositorio indican que pertenece a la familia Qwen 3.5 (tags qwen3.5 y qwen3_5), que es multimodal (multimodal, con archivos mmproj) y que incluye alguna forma de multi-token prediction (tag mtp). El modelo base es IteraCompute/IteraCoder-27B-v4, sobre el que mradermacher ha generado las cuantizaciones estaticas en GGUF.

El entrenamiento del modelo original se realizo sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, lo que sugiere una fase de SFT (supervised fine-tuning) seguida de optimizacion por ORPO (odds ratio preference optimization). Las etiquetas tambien mencionan LoRA, por lo que es probable que el ajuste se aplicara mediante adaptadores LoRA sobre el modelo base. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni innovaciones tecnicas adicionales (por ejemplo, decodificacion especulativa o atencion lineal).

## Capacidades

- Generacion de codigo y asistencia en programacion (tags coding, swe-agent).
- Uso de herramientas y llamada a funciones (tool-use, function-calling).
- Razonamiento adaptativo (adaptive-reasoning), presumiblemente con modo de pensamiento configurable; la model card no detalla el mecanismo.
- Capacidades multimodales: el repositorio incluye archivos mmproj (multi-modal supplement), lo que indica soporte de entrada visual en el modelo original.
- Multi-token prediction (tag mtp), que puede acelerar la generacion.
- Conversacion multi-turno (tag conversational).
- Idiomas: ingles y chino.
- No se declara soporte especifico de audio ni de agentes multi-paso mas alla de las etiquetas swe-agent y tool-use.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o asistentes de IDE para autocompletar y generar funciones, aprovechando su orientacion a programacion y su soporte de tool calling.
- Agentes de software (SWE-agent): la etiqueta swe-agent indica que el modelo esta afinado para resolver tareas de reparacion y modificacion de repositorios, por lo que encaja en flujos de agentes que editan codigo y ejecutan pruebas.
- Automatizacion con function calling: puede actuar como orquestador de herramientas en aplicaciones de backend, invocando APIs y funciones externas mediante llamadas estructuradas.
- Asistencia a la revision de codigo: con entrada multimodal (mmproj) puede analizar capturas de errores o diagramas junto con fragmentos de codigo para sugerir correcciones.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (16,0 y 17,1 GB) permiten ejecutar el modelo en GPU de consumo de 24 GB, adecuado para desarrolladores que necesitan privacidad de codigo.
- Prototipado de agentes de razonamiento adaptativo: el modo de razonamiento adaptativo permite alternar entre respuestas directas y cadenas de razonamiento segun la complejidad de la tarea, util en entornos de evaluacion.
- Servicio de chat tecnico bilingue (ingles y chino) para equipos distribuidos, aunque sin soporte declarado de castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion (solo pesos; el contexto y los buffers de KV anaden memoria adicional no cuantificada en la informacion disponible):
  - Q2_K: aproximadamente 11,4 GB.
  - Q3_K_S: aproximadamente 12,4 GB.
  - Q3_K_M: aproximadamente 13,8 GB.
  - Q3_K_L: aproximadamente 15,1 GB.
  - IQ4_XS: aproximadamente 15,8 GB.
  - Q4_K_S: aproximadamente 16,0 GB.
  - Q4_K_M: aproximadamente 17,1 GB.
  - Q5_K_S: aproximadamente 19,1 GB.
  - Q5_K_M: aproximadamente 19,8 GB.
  - Q6_K: aproximadamente 22,6 GB.
  - Q8_0: aproximadamente 29,2 GB.
  - mmproj (entrada multimodal): 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: no se especifican en la informacion disponible. De forma orientativa, las cuantizaciones Q4_K_S/Q4_K_M caben en GPU de consumo con 24 GB de VRAM (por ejemplo, RTX 4090); las cuantizaciones Q6_K y Q8_0 requieren GPU de mayor VRAM o servidores con A100/H100. Esta orientacion es una inferencia a partir del tamano de los archivos y no un dato publicado.
- Opciones de despliegue: llama.cpp y Ollama son los backends naturales para GGUF; tambien es compatible con endpoints que acepten este formato (tag endpoints_compatible). No se menciona soporte explicito de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables en la informacion proporcionada. La unica comparacion documentada es con el propio modelo original (IteraCompute/IteraCoder-27B-v4), del que esta cuantizacion es una conversion a GGUF en varios tamanos. No es posible construir una tabla comparativa fiable con parametros, contexto y benchmarks de alternativas sin inventar datos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente en ingles y chino, es esperable un rendimiento inferior en castellano.
- Riesgo de alucinacion: no se cuantifica; como modelo de codigo y agentes, debe validarse la salida antes de ejecutar cambios en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; los idiomas declarados son solo ingles y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y del dataset de entrenamiento (IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO), cuyos terminos no se detallan aqui.
- Caveats de produccion: las cuantizaciones Q2_K y Q3_K tienen perdida de calidad notable (el propio autor marca Q3_K_M como "lower quality"); para produccion se recomiendan Q4_K_M o superiores. Los archivos mmproj son necesarios para las capacidades multimodales y deben descargarse por separado. El recuento de parametros no esta verificado en el repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-27B-v4-GGUF
- Modelo original: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO (referenciado en los metadatos)
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/IteraCoder-27B-v4-i1-GGUF
- Pagina de vision general del autor: https://hf.tst.eu/model#IteraCoder-27B-v4-GGUF
- Guia de uso de GGUF (referencia del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
