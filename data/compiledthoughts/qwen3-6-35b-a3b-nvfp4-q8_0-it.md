# CompiledThoughts/Qwen3.6-35B-A3B-NVFP4-Q8_0-it

## Resumen

Qwen3.6-35B-A3B-NVFP4-Q8_0-it es una cuantizacion GGUF mixta del modelo nvidia/Qwen3.6-35B-A3B-NVFP4, publicada por el usuario CompiledThoughts. El modelo base es una variante de la familia Qwen3.6 con arquitectura de mezcla de expertos (MoE), 34.660 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B del nombre. El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada de imagen y texto.

La particularidad de esta publicacion es la estrategia de cuantizacion: los expertos enrutados se mantienen en formato NVFP4 (punto flotante de 4 bits nativo de las GPU NVIDIA Blackwell), mientras que el resto de las capas se cuantiza a Q8_0. El autor indica que esta mezcla mejora el rendimiento en GPU NVIDIA. El repositorio ocupa 21,0 GB y acumula 399 descargas desde su creacion en septiembre de 2026.

Es relevante para quienes necesitan desplegar un MoE multimodal de ~35.000 millones de parametros en hardware NVIDIA moderno con un compromiso entre calidad y huella de memoria. La licencia Apache 2.0 facilita el uso comercial, aunque la informacion disponible sobre el modelo es muy escasa: no hay model card detallada, ni datos de entrenamiento, ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal image-text-to-text |
| Parametros totales | 34.660.672.370 (~34,66 mil millones) |
| Parametros activos | ~3 mil millones (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: NVFP4 en expertos enrutados, Q8_0 en el resto de capas (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 21,0 GB) |

## Arquitectura y entrenamiento

El modelo base es nvidia/Qwen3.6-35B-A3B-NVFP4, una variante de la familia Qwen3.6 con arquitectura MoE: un transformer con capas de expertos enrutados de los que solo se activa una fraccion por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. El sufijo A3B sugiere unos 3.000 millones de parametros activos, aunque este dato no aparece explicitamente en la model card. El pipeline image-text-to-text indica que el modelo acepta imagenes ademas de texto, presumiblemente mediante un codificador visual acoplado al transformer de lenguaje.

Sobre el entrenamiento no hay informacion en la model card: se desconoce el numero de tokens, la composicion del dataset, si hubo RLHF, DPO u otras fases de alineacion, y que innovaciones tecnicas incorpora el modelo base. La publicacion de CompiledThoughts es exclusivamente una recuantizacion: no se ha reentrenado ni afinado el modelo, sino que se han convertido los pesos del checkpoint NVFP4 original a un GGUF hibrido. La innovacion de esta ficha es, por tanto, la combinacion de precisiones: NVFP4 para los expertos (que concentran la mayor parte del peso) y Q8_0 para el resto, buscando que las GPU NVIDIA con soporte de FP4 aceleren la parte dominante del computo.

## Capacidades

- Generacion de texto conversacional en formato instruct (sufijo it), con soporte multi-turno.
- Procesamiento de entrada de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de descripcion, extraccion de informacion y respuesta sobre imagenes.
- Razonamiento y generacion de codigo, heredados de la familia Qwen3.6; no hay evaluacion publicada en esta ficha.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la model card.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional multimodal en produccion: el modelo acepta imagenes y texto, por lo que puede gestionar consultas de soporte en las que el usuario adjunta capturas de pantalla, facturas o fotografias de producto, manteniendo el contexto de la conversacion.
- Extraccion de datos de documentos escaneados: dado su pipeline image-text-to-text, puede recibir imagenes de formularios o recibos y devolver campos estructurados en JSON, integrable en pipelines de digitalizacion.
- Despliegue en GPU NVIDIA Blackwell con vLLM o llama.cpp: la cuantizacion mixta NVFP4/Q8_0 esta pensada para aprovechar el soporte nativo de FP4 de estas GPU, lo que permite servir un MoE de ~35.000 millones de parametros con menor huella de memoria que el checkpoint original.
- Prototipado rapido en una sola GPU de gama alta: con 21,0 GB de pesos, el modelo cabe en GPUs como la RTX 4090 (24 GB) o la L40S, lo que facilita entornos de desarrollo sin clústeres multi-GPU.
- Generacion de codigo asistida en IDE: al tratarse de una variante instruct de Qwen3.6, puede integrarse en asistentes de autocompletado y revision de codigo; conviene validar la calidad con pruebas propias, dado que no hay benchmarks publicados.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de mantener los expertos en NVFP4 y el resto en Q8_0, comparando calidad y throughput frente a cuantizaciones homogeneas.
- Moderacion de contenido con imagenes: puede clasificar y describir imagenes enviadas por usuarios en plataformas sociales, combinando la senal visual con instrucciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 21,0 GB, por lo que se necesitan al menos 22-24 GB de VRAM para inferencia con contexto corto; con contexto largo y cache KV, prever 26-32 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50) para aprovechar NVFP4 de forma nativa; tambien funciona en Ada Lovelace (RTX 4090, L40S, L4) y Hopper (H100), aunque el soporte de FP4 puede degradarse a emulacion o a otra precision.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con contexto moderado; en RTX 4080 (16 GB) o inferiores no cabe sin offloading a RAM.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) por el formato GGUF; vLLM si la version soporta GGUF y NVFP4; TGI no esta confirmado para este formato.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3.000 millones de parametros activos, se espera un throughput notablemente superior al de un modelo denso de 35.000 millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-NVFP4-Q8_0-it (este) | ~34,66 mil M | ~3 mil M (inferido) | no disponible | Apache 2.0 | GGUF mixto NVFP4/Q8_0 |
| nvidia/Qwen3.6-35B-A3B-NVFP4 (base) | ~34,66 mil M | ~3 mil M (inferido) | no disponible | Apache 2.0 | NVFP4 |
| Otras cuantizaciones GGUF del mismo base | ~34,66 mil M | ~3 mil M (inferido) | no disponible | Apache 2.0 | GGUF Q4/Q8 homogeneo |

No se dispone de datos de rendimiento comparado ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- La model card es extremadamente escueta: solo describe la estrategia de cuantizacion, sin informacion sobre entrenamiento, datos, evaluacion ni limitaciones.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion publicada que lo cuantifique.
- La cuantizacion mixta NVFP4/Q8_0 puede introducir degradacion de calidad frente al checkpoint original; no se han publicado comparativas de perplexity o benchmarks.
- El soporte de NVFP4 depende de la GPU y del runtime; en hardware sin FP4 nativo el rendimiento puede no ser el esperado.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin pruebas propias.
- Soporte de tool calling y agentes no confirmado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales antes de un uso comercial critico.
- Modelo con solo 399 descargas y 1 like: comunidad muy reducida, sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CompiledThoughts/Qwen3.6-35B-A3B-NVFP4-Q8_0-it
- Modelo base: https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4
