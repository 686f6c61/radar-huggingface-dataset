# elrashid/Llama-3.2-3B-Instruct-HQQ-3bit

## Resumen

Llama-3.2-3B-Instruct-HQQ-3bit es una cuantizacion del modelo Llama-3.2-3B-Instruct, publicado originalmente por Meta y redistribuido aqui por el usuario elrashid a partir de la variante alpindale/Llama-3.2-3B-Instruct. El modelo base es un transformer decoder-only de 3.210 millones de parametros con una ventana de contexto de 128.000 tokens, disenado para generacion de texto, razonamiento ligero y conversacion multilingue. Esta version aplica la tecnica de cuantizacion HQQ (Half-Quadratic Quantization) a 3 bits con tamano de grupo 64, lo que reduce el peso en disco a aproximadamente 2,1 GB.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion generado con la herramienta hqq 0.2.8.post1 sobre torch 2.13.0 y transformers 5.20.2, con aritmetica en bfloat16. No aporta mejoras de capacidad respecto al modelo original, sino una representacion comprimida de los pesos que permite ejecutar el modelo en hardware con poca memoria. El repositorio no incluye pipeline declarado, idiomas declarados ni resultados de evaluacion propios.

Conviene subrayar que el autor indica que el metodo cuantiza el modelo origen en memoria en cada carga y que los ficheros publicados son una copia guardada de esos pesos cuantizados, reproducibles con la misma herramienta y ajustes. Esto implica que la fidelidad numerica depende de la version exacta de hqq y de las dependencias empleadas, y que no existe una model card con instrucciones de uso, limitaciones o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), segun el modelo base |
| Parametros totales | 3.210 millones (modelo base); pesos cuantizados a 3 bits |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | HQQ a 3 bits, group size 64, aritmetica bfloat16 |
| Idiomas soportados | no disponible (el modelo base declara 8 idiomas oficiales) |
| Licencia | llama3.2 (heredada del modelo base) |
| Formato de pesos | safetensors cuantizados (repo de 2,1 GB); no se indica GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only con atencion causal, propio de la familia Llama 3.2 de Meta. El modelo base alpindale/Llama-3.2-3B-Instruct es un ajuste fino supervisado y alineado por preferencias de Llama-3.2-3B, orientado a seguir instrucciones en formato conversacional con roles de sistema, usuario y asistente. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de RLHF o DPO empleadas, mas alla de lo que declara publicamente Meta para la familia Llama 3.2.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion HQQ. HQQ aproxima los pesos mediante un problema de minimizacion half-quadratic que no requiere datos de calibracion, a diferencia de GPTQ o AWQ, y permite cuantizar en memoria en el momento de la carga. El autor fija group size 64 y aritmetica bfloat16, y guarda el resultado como copia de los pesos. No hay decodificacion especulativa, atencion lineal ni otras modificaciones arquitectonicas anadidas por el autor. El proceso es reproducible solo si se replica la combinacion exacta de hqq 0.2.8.post1, torch 2.13.0 y transformers 5.20.2.

## Capacidades

- Generacion de texto conversacional multi-turno con rol de sistema, heredada del ajuste instruct del modelo base.
- Razonamiento de complejidad baja a media y respuesta a instrucciones en lenguaje natural.
- Generacion de codigo basico y explicaciones tecnicas, limitada por el tamano de 3B parametros.
- Aritmetica y matematicas elementales, sin garantias en problemas de varios pasos.
- Capacidad multilingue: el modelo base declara soporte oficial para ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes; esta cuantizacion no declara idiomas propios.
- Soporte de tool calling y function calling segun el formato de plantilla de Llama 3.2, no verificado en esta cuantizacion.
- Uso en agentes de un solo paso o cadenas cortas; el razonamiento multi-step prolongado degrada en modelos de 3B.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado en portatil con GPU de 4-6 GB: la cuantizacion a 3 bits reduce el peso a unos 1,2-1,5 GB en memoria, lo que permite cargar el modelo en GPUs consumer modestas para pruebas de prompts y plantillas conversacionales.
- Clasificacion y extraccion de informacion en local: tareas de etiquetado de textos, resumen extractivo o extraccion de entidades en entornos sin conectividad, donde la ventana de 128.000 tokens del modelo base permite procesar documentos largos en una sola pasada.
- Asistente de documentacion tecnica offline: generacion de borradores de respuestas y aclaraciones sobre APIs o ficheros de configuracion, ejecutado en estaciones de trabajo sin GPU dedicada de gama alta.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir la perdida de calidad de HQQ 3 bits frente a 4 bits, GGUF Q4_K_M o el modelo en bfloat16 en tareas de instrucciones.
- Generacion de codigo en pipelines de CI ligeros: sugiere parches y mensajes de commit en herramientas internas donde no se justifica el coste de un modelo mayor, siempre con revision humana.
- Educacion e investigacion: material para estudiar el efecto de la cuantizacion agresiva en modelos pequenos, comparando perplejidad y adherencia a instrucciones con el original.
- Chatbot de bajo consumo en dispositivos de borde: con backend compatible con safetensors cuantizados, puede servir respuestas en aplicaciones de demostracion donde la latencia no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB solo para pesos a 3 bits; con cache KV para contexto de 8.000-32.000 tokens y overhead de runtime, se recomienda reservar 3-5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090 24 GB para contextos largos; A100 o H100 solo si se necesita concurrencia alta o contexto proximo a 128.000 tokens.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas, y potencialmente en iGPU con memoria unificada suficiente.
- Opciones de despliegue: el formato safetensors cuantizado con HQQ requiere backends que soporten HQQ (por ejemplo, transformers con la libreria hqq, o vLLM con soporte HQQ). No hay ficheros GGUF en el repo, por lo que llama.cpp y Ollama no pueden cargarlo directamente sin conversion adicional.
- Latencia y throughput: no disponibles; dependen del backend y del hardware, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-HQQ-3bit (este) | 3,21 B | 128.000 | HQQ 3 bits, group 64 | llama3.2 | Hugging Face, 2,1 GB |
| Llama-3.2-3B-Instruct (original) | 3,21 B | 128.000 | bfloat16 | llama3.2 | Hugging Face, ~6,4 GB |
| Llama-3.2-3B-Instruct en GGUF Q4_K_M | 3,21 B | 128.000 | GGUF 4 bits | llama3.2 | Hugging Face, ~2 GB |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | bfloat16 y GGUF | Apache 2.0 | Hugging Face |

El modelo original ofrece mayor fidelidad numerica a costa de mas memoria. Las variantes GGUF de 4 bits son mas faciles de desplegar en llama.cpp y Ollama con perdida de calidad similar o menor. Qwen2.5-3B-Instruct es una alternativa con licencia permisiva y contexto mas corto, pero no se dispone de comparacion de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion de calidad respecto al modelo en bfloat16, especialmente en tareas de razonamiento, matematicas y adherencia estricta a formatos; no se han publicado mediciones de esa perdida.
- Riesgo de alucinacion inherente a un modelo de 3B parametros, agravado por la compresion de pesos.
- La model card no declara idiomas, pipeline ni instrucciones de uso; el soporte multilingue se infiere del modelo base y no esta verificado en esta cuantizacion.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia comunitaria de Llama 3.2 antes de desplegar en produccion.
- Reproducibilidad dependiente de versiones concretas de hqq, torch y transformers; cambios de version pueden alterar los pesos generados.
- Ausencia de ficheros GGUF y de configuracion de chat template en la informacion disponible; el usuario debe aportar la plantilla de Llama 3.2 manualmente.
- El repositorio tiene cero descargas y cero likes, sin senales de validacion por parte de la comunidad.
- No apto para tareas que exijan alta precision factual o cumplimiento normativo sin supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/Llama-3.2-3B-Instruct-HQQ-3bit
- Modelo base en Hugging Face: https://huggingface.co/alpindale/Llama-3.2-3B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de HQQ: https://github.com/mobiusml/hqq
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
