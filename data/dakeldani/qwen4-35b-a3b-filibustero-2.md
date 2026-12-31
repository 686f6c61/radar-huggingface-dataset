# dakeldani/qwen4-35b-a3b-filibustero

## Resumen

`dakeldani/qwen4-35b-a3b-filibustero` es una publicacion de terceros en formato GGUF de cuantizacion del modelo base Qwen/Qwen4-35B-A3B, preparada por el usuario dakeldani para su uso con llama.cpp y entornos compatibles con GGUF. Por la nomenclatura del ID ("35b-a3b"), el modelo base sigue una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, aunque ni la model card original ni esta publicacion aportan la confirmacion oficial. Se trata, por tanto, de la variante cuantizada que interesa a quien necesita ejecutar un modelo MoE de ese orden de magnitud en hardware con memoria limitada.

El modelo resuelve el problema de poner en produccion un LLM grande reduciendo el coste de memoria mediante cuantizacion y aprovechando la sparsity natural de un MoE: solo se activa una fraccion pequena de los parametros por paso de generacion. Es relevante ahora porque, a fecha de diciembre de 2026, este tipo de variantes GGUF es la via habitual para integrar modelos de frontal abierto en llama.cpp, Ollama o servidores compatibles con la API de endpoints, sin depender de infraestructura de centro de datos.

Pese a su origen en Qwen, esta publicacion concreta es de un tercero, no del laboratorio Qwen, y tiene acceso restringido (gated): es imprescindible aceptar las condiciones en Hugging Face antes de descargar los archivos. La ficha recoge unicamente los datos disponibles en el repositorio y en los metadatos del Hub; cualquier especificacion no documentada se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun la nomenclatura del ID y las etiquetas del repo; confirmacion oficial no disponible |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (valor no cuadra con el "35B" del nombre; sin explicacion oficial) |
| Parametros activos | no disponible (el ID sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, con tag "quantized"; los niveles concretos (Q4_K_M, Q5_K_M, etc.) no estan listados en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base Qwen/Qwen4-35B-A3B mas alla de lo que se deduce del nombre y las etiquetas: un modelo de mezcla de expertos (MoE), de la familia Qwen4, con 35.000 millones de parametros nominales y, presumiblemente, 3.000 millones activos. No hay datos publicados en el repo sobre numero de expertos, dimension de capa, mecanismo de enrutamiento ni atencion utilizada.

En cuanto al entrenamiento, no se proporciona informacion sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas destacables. Esta publicacion es exclusivamente una cuantizacion del modelo base realizada por un tercero (dakeldani) para llevarla a formato GGUF y formato C++ de llama.cpp; no incluye proceso de entrenamiento propio, ni finetuning, ni fusion de modelos, ni cambios documentados en los pesos mas alla de la cuantizacion. Los parametros extraidos de los metadatos del Hub (56.376.690.560) no se corresponden de forma directa con la nomenclatura del modelo, y no se explica la discrepancia.

## Capacidades

- Generacion de texto en base al modelo base Qwen4-35B-A3B.
- Razonamiento, codigo y matematicas: presumible en un Qwen4, pero no documentado en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Modo pensamiento (etiquetas think): no documentado.
- Vision y audio: no documentado (el pipeline es text-generation).
- Ejecucion local con llama.cpp y servicios compatibles con endpoints API.

## Casos de uso

- Generacion de codigo asistida en local: el modelo, en GGUF, permite completar y explicar codigo ejecutandolo en una sola maquina o en un nodo con GPU consumer, sin dependencias de un proveedor cloud y con la licencia permisiva Apache 2.0 que simplifica su integracion en herramientas internas.
- Chatbot de atencion al cliente self-hosted: un MoE de ~35B con pocos parametros activos reduce el coste por token frente a un denso de tamano similar, lo que lo hace candidato razonable para conversaciones multi-turno alojadas en servidores propios con llama.cpp.
- Procesamiento documental por lotes: cara a clasificacion, resumen o extraccion de entidades en volumen, el formato GGUF permite desplegar el modelo con vLLM o llama-server en streaming y procesar colas de documentos sin coste por API.
- Prototipado e investigacion local: investigadores que necesitan evaluar el modelo base Qwen4 sin enviar datos a terceros pueden usar esta cuantizacion en una RTX 4090 o en una Apple Silicon con memoria unificada, con carga directa mediante llama.cpp u Ollama.
- Educacion y pruebas de arquitecturas MoE: el reducido numero de parametros activos hace al modelo un caso de estudio util para medir throughput y comportamiento de la sparsity en entornos academicos con presupuesto limitado.
- Despliegue en entornos con redes restringidas: al ser un artefacto autocontenido y con acceso gated controlado por el autor, encaja en organizaciones que requieren descarga auditada de pesos y ejecucion on-premise sin trafico saliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un modelo MoE de ~35B en cuantizacion de 4 bits suele situarse en torno a 20-25 GB de pesos, pero esta cifra no esta confirmada para esta publicacion.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: no disponible (depende de la cuantizacion concreta y de la longitud de contexto efectiva).
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama y servidores compatibles con endpoints API por las etiquetas del repo; TGI no documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dakeldani/qwen4-35b-a3b-filibustero | 56,4B (metadatos del Hub), MoE | no disponible | Apache 2.0 | acceso restringido (gated) | Cuantizacion GGUF de terceros |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B nominales, MoE | no disponible | no disponible | no boot que ver; presumiblemente publico | Fuente original de los pesos |
| Otras publicaciones GGUF de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de ninguna otra ficha o fuente para comparar de forma cuantitativa con modelos de la misma categoría; la comparativa se limita al modelo base y al hecho de que esta publicación es una variante cuantizada de terceros.

## Limitaciones y advertencias

- Es una cuantizacion realizada por un tercero (dakeldani) a partir de Qwen/Qwen4-35B-A3B: el rendimiento puede degradarse respecto al modelo base en tareas sensibles a precision (razonamiento largo, matematicas), y no hay evaluaciones publicadas en el repo.
- La discrepancia entre el nombre del repositorio (35B) y el numero de parametros de los metadatos (56.376.690.560) no esta explicada; conviene verificar las dimensiones reales de los tensores antes de planificar el despliegue.
- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face para descargar; automatizar pipelines de CI/CD exige gestionar el token y la aceptacion previa.
- El repositorio ocupa 911,5 GB segun el Hub, lo que sugiere multiplos conjuntos de cuantizacion y ficheros paralelos; hay que revisar el tamaño efectivo de cada artefacto antes de descargar.
- La licencia es Apache 2.0, pero se hereda la incertidumbre sobre las condiciones del modelo base y sobre posibles restricciones adicionales aplicables a Qwen; conviene comprobar la policy del repositorio original.
- Idiomas, contexto y comportamiento frente al rechazo de peticiones no estan documentados en la informacion proporcionada.
- No hay informacion sobre sesgos, alucinacion ni evaluaciones de seguridad; en produccion deben aplicarse las mismas salvaguardas que en cualquier LLM de la misma clase.
- Se trata de una publicacion con escasa popularidad (1 like) y sin model card detallada; su uso en produccion requiere pruebas propias de calidad y estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero
- Modelo base: Qwen/Qwen4-35B-A3B (enlace directo no disponible en la informacion proporcionada)
