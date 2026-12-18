# ehzawad/ThinkingCap-gemma-4-26B-A4B-it-NVFP4-experts

## Resumen

ThinkingCap-gemma-4-26B-A4B-it-NVFP4-experts es una cuantizacion en NVFP4 (formato de 4 bits con escalado por bloques) de los expertos de un modelo MoE derivado de la familia Gemma 4, publicada por el usuario ehzawad sobre el modelo base bottlecapai/ThinkingCap-gemma-4-26B-A4B-it. El nombre indica una arquitectura de mezcla de expertos con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, orientada a tareas de razonamiento, agentes y entrada imagen-texto.

La relevancia de esta publicacion es fundamentalmente tecnica: demuestra un flujo de cuantizacion con compressed-tensors y llm-compressor para ejecutar un MoE de gran tamano en vLLM con precision de 4 bits en los expertos, reduciendo el peso del repositorio a 20,3 GB. No obstante, la licencia es estrictamente de investigacion y no comercial (ehzawad-research-noncommercial-1.0), el acceso esta restringido y el recuento de parametros no esta verificado por Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4, con cuantizacion NVFP4 en los expertos |
| Parametros totales | 26B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | Aproximadamente 4B (segun el sufijo A4B del nombre; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos, mediante compressed-tensors y llm-compressor; etiqueta global de 8 bits |
| Idiomas soportados | No disponibles |
| Licencia | ehzawad-research-noncommercial-1.0 (solo investigacion, no comercial) |
| Formato de pesos | safetensors |
| Libreria de inferencia | vLLM |
| Modalidad | image-text-to-text (entrada de imagen y texto) |
| Tamano del repositorio | 20,3 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Modelo base | bottlecapai/ThinkingCap-gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de la familia Gemma 4, con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que permite un coste computacional por token propio de un modelo de 4B manteniendo la capacidad representacional de uno de 26B. Esta version concreta no es un entrenamiento nuevo, sino una cuantizacion post-entrenamiento de los pesos de los expertos del modelo base bottlecapai/ThinkingCap-gemma-4-26B-A4B-it al formato NVFP4, realizada con las herramientas compressed-tensors y llm-compressor y empaquetada para su ejecucion en vLLM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detallan innovaciones tecnicas especificas mas alla de la propia cuantizacion NVFP4 de los expertos y de la orientacion del modelo base a cargas de trabajo agenticas y de razonamiento, segun las etiquetas de la model card.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de entradas multimodales imagen-texto (pipeline image-text-to-text).
- Razonamiento y modo de pensamiento, segun las etiquetas "thinkingcap" y "agentic" del modelo base.
- Soporte previsto para cargas de trabajo agenticas y razonamiento multi-paso, por las etiquetas del modelo base.
- Inferencia optimizada mediante vLLM con pesos cuantizados NVFP4 en los expertos.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion academica sobre cuantizacion de MoE: el modelo sirve como referencia reproducible para estudiar el impacto de NVFP4 en los expertos de un MoE de 26B con 4B activos, comparando calidad frente al modelo base en tareas de razonamiento.
- Evaluacion de despliegues en vLLM: permite medir throughput y latencia de un MoE cuantizado a 4 bits en GPUs con soporte NVFP4, con un repositorio de solo 20,3 GB que cabe en una unica GPU de 24 GB en configuraciones adecuadas.
- Prototipado de asistentes multimodales en laboratorio: al aceptar imagen y texto, puede usarse para experimentos de descripcion de imagenes o preguntas visuales en entornos de investigacion no comerciales.
- Experimentos de agentes y razonamiento multi-paso: las etiquetas agentic y thinkingcap sugieren su uso en pipelines de investigacion que requieran planificacion y uso de herramientas, siempre en ambito no comercial.
- Benchmarking de tecnicas de compresion: comparar la degradacion de calidad de NVFP4 frente a otras cuantizaciones (por ejemplo, 8 bits o FP8) sobre el mismo modelo base.
- Validacion de infraestructura de inferencia: probar integraciones de compressed-tensors y llm-compressor en pipelines de despliegue antes de aplicar la misma receta a modelos con licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 20,3 GB, por lo que se necesita al menos ese espacio en memoria de GPU para cargar los pesos, mas la memoria para la cache KV y activaciones; la cifra exacta no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; la cuantizacion NVFP4 requiere GPUs con soporte para ese formato (generaciones recientes de NVIDIA), aunque no se especifica un modelo concreto.
- Cabe en GPU de consumo: no confirmado; con 20,3 GB de pesos, solo cabria en GPUs de consumo con 24 GB o mas si la cache KV y el overhead lo permiten, dato no disponible.
- Opciones de despliegue: vLLM (libreria declarada en la model card); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThinkingCap-gemma-4-26B-A4B-it-NVFP4-experts | 26B totales / ~4B activos (no verificado) | No disponible | Research non-commercial 1.0 | Gated en Hugging Face |
| bottlecapai/ThinkingCap-gemma-4-26B-A4B-it (modelo base) | 26B totales / ~4B activos (no verificado) | No disponible | No disponible | No disponible |
| Otros MoE de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia estrictamente no comercial y solo para investigacion (ehzawad-research-noncommercial-1.0): no apta para uso en produccion ni en productos comerciales.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de 26B totales y 4B activos proviene del nombre del modelo y debe tratarse como no confirmado.
- La cuantizacion NVFP4 en los expertos puede introducir degradacion de calidad frente al modelo base; no se han publicado evaluaciones que lo cuantifiquen.
- No se especifican idiomas soportados, longitud de contexto ni datos de sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, requiere validacion en aplicaciones criticas.
- El modelo es una cuantizacion de terceros (usuario ehzawad) sobre un modelo base de bottlecapai; la trazabilidad y el soporte dependen de esos publicadores.
- No hay informacion sobre tool calling, agentes en produccion ni requisitos exactos de hardware, por lo que cualquier despliegue debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/ehzawad/ThinkingCap-gemma-4-26B-A4B-it-NVFP4-experts
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
