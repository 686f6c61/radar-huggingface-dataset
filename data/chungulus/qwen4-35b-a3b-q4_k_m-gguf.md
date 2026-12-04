# Chungulus/Qwen4-35B-A3B-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Q4_K_M-GGUF es una cuantizacion GGUF del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). Esta version concreta la publica el usuario Chungulus en Hugging Face y aplica cuantizacion de solo pesos en formato Q4_K_M sobre el checkpoint BF16 original, manteniendo el proyector de vision en F16. El resultado es un paquete de aproximadamente 36,4 GB pensado para inferencia local con llama.cpp.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B de parametros nominales y 3B activos por token, segun indica su denominacion. La ficha de pesos reales en safetensors del repositorio declara 55.518.065.792 parametros totales, cifra que conviene contrastar con la nomenclatura comercial del modelo. El pipeline declarado es image-text-to-text, de modo que el modelo acepta entradas de imagen y texto y genera texto.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de gran tamano en hardware de consumo o en servidores modestos gracias a la cuantizacion Q4_K_M, con licencia Apache 2.0 y compatibilidad con el ecosistema GGUF de llama.cpp. No obstante, la informacion publicada es muy limitada: no hay benchmarks, no se detallan idiomas y el repositorio no registra descargas ni validaciones extensas mas alla de comprobaciones cortas de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun denominacion A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (dato de safetensors del repo); 35B nominales segun nombre del modelo |
| Parametros activos | 3B aproximados (segun denominacion A3B); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (solo pesos) para el lenguaje; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal Q4_K_M y mmproj F16 para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, por su nombre, un transformer de mezcla de expertos con 35B de parametros totales y unos 3B activos por token. El repositorio cuantizado menciona explicitamente un "per-layer n-gram embedding" entre los pesos de lenguaje, lo que sugiere la inclusion de embeddings n-grama por capa como componente arquitectonico adicional. Tambien incorpora un proyector de vision que se conserva en F16 para no degradar la calidad multimodal.

El proceso de esta publicacion es puramente de cuantizacion: los pesos de lenguaje se convierten directamente desde el checkpoint BF16 de origen usando los mapeos de tensores de Qwen4 y las reglas Q4_K_M de llama.cpp en una revision concreta del repositorio. El autor indica que los archivos pasaron validacion de tensores y checksums, y que se hicieron comprobaciones cortas de generacion de texto y de vision (imagenes roja y azul). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Comprension de imagenes y respuesta en texto (pipeline image-text-to-text), con proyector de vision en F16.
- Razonamiento de un solo paso y multistep presumiblemente heredado del modelo base; no documentado en esta ficha.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no documentadas.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento configurable mediante el flag --reasoning de llama-cli, segun el ejemplo del autor.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Inferencia local multimodal: ejecutar el modelo con llama.cpp y el proyector mmproj para describir imagenes, responder preguntas sobre capturas o analizar documentos escaneados en una maquina con suficiente RAM o VRAM.
- Asistente conversacional de escritorio: usar llama-cli o un frontend compatible con GGUF para mantener conversaciones multi-turno con contexto local y sin dependencia de la nube.
- Prototipado de aplicaciones vision-lenguaje: integrar el par de archivos GGUF en un pipeline de investigacion para tareas de image captioning o VQA antes de pasar a un despliegue mayor.
- Evaluacion comparativa de cuantizaciones: servir como referencia Q4_K_M para medir la perdida de calidad frente al modelo BF16 en tareas de texto y vision.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente y con licencia Apache 2.0, permite procesar imagenes y texto sensibles sin salir del perimetro de la organizacion.
- Educacion e investigacion: estudiar el comportamiento de un MoE multimodal cuantizado y su proyector de vision en experimentos docentes o academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones cualitativas cortas de generacion de texto y de vision (imagen roja e imagen azul), sin metricas cuantitativas.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 36,4 GB; para cargar el modelo completo en RAM o VRAM se necesitan al menos unos 40 GB, mas el proyector de vision F16 y el contexto.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no basta para cargar todo el modelo en VRAM; seria necesario offloading a RAM del sistema o usar cuantizaciones menores (no incluidas en este repo).
- Cabida en consumer GPU: no de forma completa en GPUs de 24 GB o menos; posible con offloading parcial a RAM y penalizacion de latencia.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y frontends compatibles con GGUF como Ollama o LM Studio si aceptan el par de archivos y el mmproj.
- Latencia y throughput: no disponibles; dependen del hardware, del offloading y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4_K_M-GGUF (este) | 55.518.065.792 reales / 35B nominales, 3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Cuantizacion comunitaria, multimodal |
| Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | Apache 2.0 | BF16 safetensors | Modelo original de Qwen, multimodal |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion suficiente para una comparativa fiable |

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision frente al BF16 original; el impacto cualitativo no esta medido en la informacion disponible.
- No hay benchmarks publicados, por lo que no se puede garantizar el rendimiento en tareas reales.
- La validacion del autor se limita a comprobaciones cortas de texto y dos imagenes de color; no cubre casos complejos de vision.
- No se documentan sesgos conocidos, pero al ser un modelo derivado de un base de gran escala, es probable que herede sesgos del entrenamiento original.
- Riesgo de alucinacion inherente a los modelos generativos; no cuantificado.
- Idiomas soportados no disponibles; no se puede confirmar cobertura del castellano.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base para atribuciones adicionales.
- El repositorio registra 0 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad.
- La discrepancia entre los 35B nominales y los 55.518.065.792 parametros reales de safetensors debe tenerse en cuenta al planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp citada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
