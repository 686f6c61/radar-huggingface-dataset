# ehzawad/ThinkingCap-gemma-4-26B-A4B-it-INT4-W4A16-experts

## Resumen

ThinkingCap-gemma-4-26B-A4B-it-INT4-W4A16-experts es una cuantizacion INT4 del modelo bottlecapai/ThinkingCap-gemma-4-26B-A4B-it, un modelo multimodal de tipo image-text-to-text construido sobre la familia Gemma 4 y con arquitectura Mixture of Experts (MoE). El autor de esta version cuantizada es el usuario de Hugging Face ehzawad, que publica los pesos en formato safetensors compatibles con vLLM y generados con compressed-tensors y llm-compressor. El modelo resuelve el problema de desplegar un MoE multimodal de aproximadamente 25.800 millones de parametros totales con un footprint de almacenamiento de 18,8 GB, manteniendo solo los pesos de los expertos en INT4 con activaciones en W4A16.

La relevancia de esta ficha es doble: por un lado, ilustra el estado del arte en cuantizacion selectiva de MoE multimodales para inferencia en vLLM; por otro, su licencia es estrictamente de investigacion y no comercial (ehzawad-research-noncommercial-1.0), lo que condiciona cualquier evaluacion en produccion. El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

La informacion publica disponible es limitada: no se han publicado idiomas soportados, resultados de benchmarks ni detalles del dataset de entrenamiento en la model card accesible. Esta ficha refleja exclusivamente los datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, base Gemma 4 |
| Parametros totales | 25.805.936.206 (25,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16 (pesos INT4, activaciones de 16 bits) en expertos; resto de pesos en precision original |
| Idiomas soportados | no disponible |
| Licencia | ehzawad-research-noncommercial-1.0 (solo investigacion, no comercial) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |
| Tamano del repositorio | 18,8 GB |
| Modalidades | image-text-to-text (vision + lenguaje) |
| Modelo base | bottlecapai/ThinkingCap-gemma-4-26B-A4B-it |
| Libreria de inferencia | vLLM |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 multimodal con arquitectura MoE, segun indican los tags del repositorio (gemma4, moe). La nomenclatura "A4B" del identificador sugiere aproximadamente 4.000 millones de parametros activos por token, aunque este dato no se confirma en la informacion proporcionada y debe tratarse como no verificado. La variante aqui descrita es una cuantizacion post-entrenamiento: los pesos de los expertos se han comprimido a INT4 con activaciones W4A16 mediante llm-compressor y el formato compressed-tensors, mientras que el resto de componentes (atencion, embeddings, capas densas) conservan su precision original. Esta estrategia de cuantizacion selectiva es habitual en MoE porque reduce el coste de memoria sin degradar tanto la calidad como una cuantizacion uniforme agresiva.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF o DPO. El tag "thinkingcap" y "agentic" sugiere que el modelo base esta orientado a razonamiento y uso agentico, pero no se detalla el mecanismo. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Todo lo anterior debe considerarse no disponible a efectos de esta ficha.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que permite tareas de comprension visual y respuesta multimodal.
- Capacidades orientadas a agentes y razonamiento multi-paso, segun los tags agentic y thinkingcap del repositorio.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking mode): el tag thinkingcap lo sugiere, pero no se documenta el formato ni las etiquetas think en la informacion accesible.
- Inferencia optimizada en vLLM gracias al formato compressed-tensors.

## Casos de uso

- Evaluacion de investigacion en cuantizacion de MoE: el modelo sirve como banco de pruebas para medir la perdida de calidad al cuantizar solo los expertos a INT4 W4A16 frente al modelo base en precision completa.
- Despliegue de un modelo multimodal de 25,8 B en una unica GPU de 24 GB: con 18,8 GB de pesos, cabe en tarjetas consumer de gama alta como la RTX 4090, lo que permite experimentar con vision-lenguaje sin infraestructura de centro de datos.
- Prototipado de asistentes visuales en entornos de investigacion: analisis de documentos escaneados, descripcion de imagenes y respuesta a preguntas sobre contenido visual, siempre dentro del marco no comercial de la licencia.
- Comparativas de rendimiento entre precisiones: util para articulos tecnicos que comparen INT4 W4A16 en expertos frente a FP8, AWQ o GPTQ sobre la misma arquitectura MoE.
- Desarrollo de pipelines agenticos experimentales: el tag agentic sugiere uso en cadenas de razonamiento multi-paso, adecuado para laboratorios que investiguen orquestacion de agentes con modelos abiertos.
- Validacion de compatibilidad con vLLM y compressed-tensors: sirve para verificar flujos de carga, servidores OpenAI-compatibles y tecnicas de offloading en produccion de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,8 GB en disco; en VRAM se requiere al menos esa cantidad mas overhead de KV cache y activaciones, por lo que se recomienda un minimo de 24 GB para contextos cortos.
- GPU recomendadas: RTX 4090 (24 GB) para pruebas; A100 40/80 GB, H100 o L40S para produccion de investigacion con contextos largos y mayor throughput.
- Cabe en GPU consumer: si, en RTX 4090 y en tarjetas con 24 GB o mas; en GPUs de 16 GB no cabe sin offloading a CPU.
- Opciones de despliegue: vLLM es la opcion soportada oficialmente (libreria declarada); llama.cpp, Ollama y TGI no estan confirmados para este formato compressed-tensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-gemma-4-26B-A4B-it-INT4-W4A16-experts | 25,8 B totales | no disponible | research-only, no comercial | safetensors INT4 W4A16 | Cuantizacion selectiva de expertos, gated |
| bottlecapai/ThinkingCap-gemma-4-26B-A4B-it (base) | 25,8 B totales | no disponible | no disponible | safetensors | Precision original, referencia de calidad |
| Otros MoE multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia ehzawad-research-noncommercial-1.0: prohibido el uso comercial; solo investigacion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La cuantizacion INT4 en expertos puede degradar la calidad en tareas de razonamiento fino y vision respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de mitigacion para esta variante.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera del ingles sin evaluacion previa.
- Longitud de contexto no disponible: planificar el KV cache y el batching en vLLM sin este dato es arriesgado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Dependencia de vLLM y compressed-tensors: otros runtimes pueden no cargar los pesos correctamente.
- El repositorio tiene muy poca traccion (36 descargas, 0 likes) y fue creado en noviembre de 2026; no hay validacion comunitaria de su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ehzawad/ThinkingCap-gemma-4-26B-A4B-it-INT4-W4A16-experts
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
- vLLM: https://github.com/vllm-project/vllm
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
