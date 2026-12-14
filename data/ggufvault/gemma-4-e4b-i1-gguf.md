# ggufvault/gemma-4-E4B-i1-GGUF

## Resumen

ggufvault/gemma-4-E4B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo base google/gemma-4-E4B, publicada por el usuario ggufvault. El modelo original pertenece a la familia Gemma 4 de Google y su arquitectura declarada es Gemma4ForConditionalGeneration, con capacidad multimodal (etiquetas image-text-to-text y any-to-any) y 8.000 millones de parametros segun la model card. Los metadatos del Hub indican 7.518.069.290 parametros de pesos completos.

Este repositorio no contiene el modelo original, sino tres variantes cuantizadas con la tecnica iMatrix (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp. El objetivo es permitir el despliegue local en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI, reduciendo el peso de los pesos a entre 5,56 y 6,05 GB frente al repositorio original de 17,5 GB.

Es relevante para desarrolladores que quieran ejecutar un modelo de 8B multimodal en una GPU consumer o en modo hibrido CPU+GPU, con un equilibrio razonable entre fidelidad de cuantizacion y requisitos de memoria (a partir de unos 6,8 GB de VRAM/RAM). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, segun model card) |
| Parametros totales | 8,00B (model card); 7.518.069.290 pesos completos (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan -c 8192) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 17,5 GB (incluye las tres variantes) |
| Modelo base | google/gemma-4-E4B |
| Metodo de cuantizacion | iMatrix con proteccion de tensores de salida/embedding en Q8_0 (perfil sota_protect, corpus de referencia bartowski_v6) |
| Runtime soportado | llama.cpp, Ollama, LM Studio, Jan, KoboldCpp, Open WebUI |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Gemma4ForConditionalGeneration, lo que corresponde a un transformer de la familia Gemma 4 con cabecera condicional para generacion, y las etiquetas del repositorio (image-text-to-text, any-to-any) sugieren capacidad multimodal de entrada y salida. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea mezcla de expertos; los metadatos no permiten confirmar parametros activos.

Respecto al entrenamiento, esta ficha no dispone de informacion sobre volumen de tokens, composicion del dataset, fases de RLHF/DPO ni innovaciones de decodificacion del modelo original. El unico detalle tecnico aportado por el autor de la cuantizacion es el proceso de cuantizacion: uso de iMatrix para calibrar la importancia de los tensores, proteccion de las capas de salida y embedding en Q8_0, y un corpus de referencia denominado bartowski_v6. Las cuantizaciones IQ emplean cuantizacion no lineal con escalas de importancia, lo que segun la model card mejora la fidelidad frente a las K-quants estaticas de tamano comparable (por ejemplo, IQ4_NL frente a Q4_K_S e IQ3_M frente a Q3_K_M).

## Capacidades

- Generacion de texto conversacional con el formato de prompt Gemma (turnos user/model con etiquetas start_of_turn y end_of_turn).
- Procesamiento de imagen y texto (etiquetas image-text-to-text y any-to-any en el repositorio), aunque la model card no detalla que modalidades de salida estan soportadas.
- Soporte de tool calling nativo mediante la flag --jinja en llama-server, segun los ejemplos del autor.
- Integracion con endpoints compatibles con OpenAI a traves de llama-server (/v1).
- Ejecucion local en CPU, GPU o modo hibrido con offload de capas (-ngl).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible.
- Capacidades de agente multi-paso: no documentadas en la model card.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con el formato de prompt Gemma y un contexto configurable (los ejemplos usan 8192 tokens), adecuado para prototipos de chatbot en escritorio sin dependencia de la nube.
- Procesamiento de documentos con imagenes: gracias a su naturaleza image-text-to-text, puede emplearse para describir capturas, extraer texto de imagenes o responder preguntas sobre contenido visual en flujos de trabajo locales.
- Automatizacion con tool calling: mediante llama-server con --jinja se expone una API compatible con OpenAI que permite conectar el modelo a funciones externas (busqueda, calculo, acceso a bases de datos) en pipelines de agentes.
- Desarrollo y pruebas offline: las cuantizaciones IQ4_XS e IQ4_NL caben en GPUs consumer de 8 GB, lo que permite iterar en local sobre prompts y evaluaciones sin coste de API.
- Integracion en CI/CD para revision de codigo o generacion de documentacion: el servidor compatible con OpenAI permite sustituir llamadas a APIs externas por un endpoint local en pruebas automatizadas.
- Despliegue en estaciones de trabajo con VRAM limitada: la variante IQ3_M (5,56 GB) permite ejecutar el modelo en equipos con unos 6,8 GB de memoria disponible, en modo hibrido CPU+GPU si es necesario.
- Prototipado de aplicaciones multimodales en Open WebUI o LM Studio: la conexion a un servidor local compatible con OpenAI facilita interfaces de chat con soporte de adjuntos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma comparaciones cualitativas entre cuantizaciones (IQ4_NL mejor que Q4_K_S, IQ3_M mejor que Q3_K_M) sin aportar cifras de perplexity ni de tareas estandar.

## Requisitos de hardware

- VRAM/RAM minima estimada por variante (segun la model card):
  - IQ3_M: 5,56 GB de archivo, ~6,8 GB de memoria recomendada.
  - IQ4_XS: 5,93 GB de archivo, ~7,2 GB de memoria recomendada (opcion recomendada por el autor).
  - IQ4_NL: 6,05 GB de archivo, ~7,3 GB de memoria recomendada.
- La regla indicada por el autor es que el tamano del archivo mas 1-2 GB de margen para la cache KV quepa en la VRAM de la GPU (para maxima velocidad) o en VRAM + RAM del sistema (offload hibrido).
- GPU consumer: las tres variantes caben en GPUs de 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) con offload completo; en GPUs de 6 GB sera necesario offload parcial a CPU.
- GPU profesionales: A100, H100 y RTX 4090 ejecutan cualquier variante con holgura y permiten contextos mayores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run hf.co/ggufvault/gemma-4-E4B-i1-GGUF:IQ4_XS), LM Studio, Jan, KoboldCpp y Open WebUI mediante conexion OpenAI-compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del hardware, del numero de capas offloaded y del contexto configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato disponible |
|---|---|---|---|---|---|
| gemma-4-E4B-i1-GGUF (esta ficha) | 8,00B | no disponible | si (segun etiquetas) | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) |
| google/gemma-4-E4B (modelo base) | 8,00B | no disponible | si (segun etiquetas) | Apache 2.0 | safetensors (repositorio original) |
| ggufvault/gemma-4-E4B-GGUF (K-quants del mismo autor) | 8,00B | no disponible | si (segun etiquetas) | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se dispone de datos de rendimiento para comparar frente a otras familias de modelos de tamano similar; no disponible.

## Limitaciones y advertencias

- Las cuantizaciones de 4 y 3 bits introducen perdida de fidelidad respecto al modelo original; la variante IQ3_M es la mas agresiva y puede degradar tareas de razonamiento o generacion de codigo.
- No hay informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan metricas de fiabilidad.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta especificada; los ejemplos usan 8192 tokens, pero el maximo real del modelo base no se indica.
- El soporte multimodal requiere un runtime con capacidad de procesar imagenes; llama.cpp y Ollama pueden no soportar todas las modalidades de salida del modelo original.
- Aunque la licencia declarada es Apache 2.0, conviene verificar los terminos del modelo base google/gemma-4-E4B antes de un uso comercial, ya que las condiciones de la familia Gemma pueden incluir clausulas adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa IQ4_XS: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_XS.gguf
