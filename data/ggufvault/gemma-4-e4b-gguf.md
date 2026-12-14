# ggufvault/gemma-4-E4B-GGUF

## Resumen

gemma-4-E4B es un modelo de la familia Gemma 4 desarrollado por Google, distribuido en este repositorio como una cuantizacion GGUF realizada por el usuario ggufvault. Se trata de un modelo multimodal de tipo "any-to-any" (image-text-to-text) construido sobre la arquitectura `Gemma4ForConditionalGeneration`, con aproximadamente 7.518 millones de parametros segun los metadatos del Hub (la model card indica 8.00B). El repositorio original pesa 15,1 GB y esta publicado bajo licencia Apache 2.0.

El interes de esta ficha concreta reside en que ofrece los pesos en formato GGUF con cuantizacion estatica K-Quant (Q8_0), lo que permite desplegar el modelo en local mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI sin necesidad de infraestructura de GPU de datacenter. El archivo Q8_0 ocupa 8,00 GB y requiere aproximadamente 9,8 GB de RAM/VRAM, lo que lo situa en el rango de estaciones de trabajo con GPU de consumo alta o configuraciones hibridas CPU+GPU.

La relevancia actual del modelo radica en su combinacion de tamano moderado (rango 7-8B), naturaleza multimodal y licencia permisiva, lo que lo hace apto para prototipado rapido y despliegue en entornos con recursos limitados. No obstante, la informacion publicada en este repositorio es escasa: no se detallan composicion del dataset, longitud de contexto oficial ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, any-to-any) |
| Parametros totales | 7.518.069.290 (metadatos Hub) / 8.00B (model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de despliegue usan `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado); la model card menciona Q6_K, Q5_K_M y Q4_K_M como metodos soportados por la herramienta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, la clase de modelo de la familia Gemma 4 de Google para generacion condicional multimodal. Los tags del repositorio incluyen `image-text-to-text` y `any-to-any`, lo que indica que el modelo acepta y produce multiples modalidades, aunque la model card no detalla la composicion exacta de los modulos (encoder de vision, proyector multimodal, decoder de lenguaje). No se especifica si emplea atencion lineal, mezcla de expertos u otras innovaciones propias de la familia Gemma 4.

En cuanto al entrenamiento, la informacion proporcionada no incluye numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Esta ficha se limita al artefacto cuantizado: el proceso de conversion se realizo con llama.cpp mediante cuantizacion estatica K-Quant, que preserva la precision de los pesos originales en formato de 8 bits por peso (Q8_0). No se dispone de informacion sobre la innovacion tecnica del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato de prompt Gemma (`<start_of_turn>user ... <end_of_turn>`).
- Procesamiento de entrada de imagen y texto (image-text-to-text) segun los tags del repositorio.
- Capacidad "any-to-any" declarada en los tags, aunque sin detalle de las modalidades de salida soportadas.
- Soporte de tool calling nativo cuando se ejecuta con `--jinja` en llama-server (indicado en la model card para integracion con Open WebUI).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags).
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Prototipado local de asistentes multimodales: el archivo Q8_0 de 8 GB cabe en una GPU de consumo con 12-16 GB de VRAM, permitiendo iterar sobre prompts y flujos de imagen-texto sin coste de API.
- Despliegue en estaciones de trabajo sin GPU dedicada: mediante llama.cpp con offload hibrido CPU+GPU y cuantizacion Q8_0, el modelo puede ejecutarse en equipos con ~10 GB de RAM, adecuado para pruebas internas.
- Integracion en pipelines de CI/CD para generacion de codigo: el soporte de tool calling con `--jinja` permite conectar el modelo a herramientas externas a traves de un servidor compatible con OpenAI.
- Atencion al cliente automatizada en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen de la infraestructura, y la ventana de contexto configurable (ejemplo de 8192 tokens) cubre conversaciones multi-turno moderadas.
- Generacion de descripciones de imagenes y respuestas sobre contenido visual: el pipeline image-text-to-text habilita tareas de captioning y VQA en local para catalogos o moderacion de contenido.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia para medir la perdida de calidad de Q8_0 frente al modelo base BF16 en tareas concretas del equipo.
- Educacion e investigacion: al ser Apache 2.0 y desplegable con Ollama/LM Studio, es util para cursos y experimentos de multimodalidad sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~9,8 GB para el archivo Q8_0 (8,00 GB de pesos mas margen de ~1-2 GB para KV-cache).
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM para offload completo (`-ngl 99`), por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100. En GPUs de 8 GB es necesario offload parcial a RAM del sistema.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; en 8 GB solo con offload hibrido.
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI-compatible), Ollama (`ollama run hf.co/ggufvault/gemma-4-E4B-GGUF:Q8_0`), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles; dependen del hardware y del grado de offload. La model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B (este repo, Q8_0) | ~7,5-8B | no disponible | Apache 2.0 | GGUF Q8_0 | Multimodal any-to-any; cuantizacion de terceros |
| google/gemma-4-E4B (base) | ~7,5-8B | no disponible | Apache 2.0 | Safetensors (presumiblemente) | Modelo original de Google; referencia de calidad BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas (Qwen, Llama, Mistral u otras familias multimodales) sin inventar datos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad; no es posible valorar riesgos de sesgo sin consultar el modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas en este repositorio que lo cuantifiquen.
- Longitud de contexto oficial no declarada; los ejemplos de despliegue usan 8192 tokens, pero no se confirma que sea el maximo soportado.
- Idiomas soportados no especificados; el rendimiento en castellano no esta verificado.
- La cuantizacion Q8_0 introduce una perdida minima pero no nula respecto a BF16; para tareas de alta precision conviene validar contra el modelo base.
- Aunque la licencia es Apache 2.0, la model card recomienda revisar la ficha del modelo base antes de un despliegue comercial o downstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El proceso de cuantizacion lo realiza un tercero (ggufvault), no Google; la integridad de los pesos debe verificarse antes de usos criticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de funcionalidades de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizaciones GGUF (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
