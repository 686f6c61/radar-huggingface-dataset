# benANONYMOUS/huihui-ai-Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario benANONYMOUS a partir del trabajo original de huihui-ai. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad de entrada de imagen y texto (pipeline image-text-to-text), y esta version aplica la tecnica de abliteration para eliminar los comportamientos de rechazo del modelo original.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal MoE de gran tamano con licencia Apache 2.0; por otro, advierte de que se trata de una modificacion que reduce deliberadamente los filtros de seguridad, lo que la hace inadecuada para produccion sin controles adicionales. La informacion publicada por el autor es muy escasa: no hay model card detallada, no se declaran idiomas y no se aportan benchmarks.

El repositorio contiene unicamente pesos en formato GGUF (cuantizaciones derivadas de unsloth/Qwen4-35B-A3B-GGUF), con un tamano total de 640,2 GB. El dato de parametros reportado en safetensors (56.376.690.560) no coincide con la denominacion "35B-A3B" del modelo base, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), segun tags del modelo base (qwen4_moe) |
| Parametros totales | 56.376.690.560 reportados en safetensors; la denominacion del modelo base indica 35B totales (dato no verificado) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (deducido del ejemplo de llama.cpp con -c 262144) |
| Tipos de cuantizacion | GGUF, incluyendo UD-IQ1_S (unsloth dynamic) entre otras variantes del directorio unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio solo con cuantizaciones; no se incluyen safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que procesa entradas de imagen y texto, segun el pipeline declarado (image-text-to-text) y el tag qwen4_moe. La variante abliterated se genera aplicando abliteration, una tecnica que identifica la direccion de activacion asociada a los rechazos y la resta de los pesos, segun el autor "sin usar TransformerLens". En esta version concreta solo se ablacionaron las capas 3 a 31 (indexadas desde 0).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Las cuantizaciones GGUF incluidas provienen del repositorio unsloth/Qwen4-35B-A3B-GGUF, por lo que el proceso de cuantizacion no es propio de este autor. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (tag conversational).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4, aunque no se documentan explicitamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.
- Comportamiento sin rechazos (uncensored): el modelo responde a peticiones que el modelo original rechazaria, con las advertencias de seguridad correspondientes.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta a la distribucion de respuestas y a los comportamientos de rechazo, comparandolo con el modelo base en entornos controlados.
- Analisis de sesgos y robustez: util para evaluar hasta que punto la eliminacion de capas de rechazo altera la calidad general y la coherencia del modelo en tareas estandar.
- Procesamiento multimodal en laboratorio: tareas de descripcion de imagenes, respuesta a preguntas visuales (VQA) y extraccion de informacion de documentos, aprovechando el pipeline image-text-to-text.
- Despliegue local con llama.cpp u Ollama: el autor proporciona instrucciones y una variante en Ollama (huihui_ai/Qwen4-abliterated), lo que facilita pruebas en maquinas propias sin infraestructura en la nube.
- Experimentacion con contexto largo: la ventana de 262.144 tokens permite probar tareas de resumen de documentos extensos o conversaciones muy largas en entornos de investigacion.
- Generacion creativa sin restricciones de contenido: escritura de ficcion o guiones en los que el autor necesite evitar los filtros del modelo original, asumiendo la responsabilidad legal y etica del contenido generado.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio incluye varias cuantizaciones (por ejemplo UD-IQ1_S), lo que permite medir el impacto de la compresion en la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 640,2 GB, pero una cuantizacion concreta como UD-IQ1_S ocupa una fraccion de ese total (el autor la divide en dos ficheros GGUF). No se dispone de cifras exactas de VRAM por cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base (35B totales, 3B activos), se requiere al menos una GPU profesional con memoria suficiente para la cuantizacion elegida.
- Cabe en GPU de consumo: no confirmado; las cuantizaciones mas agresivas (IQ1_S) podrian caber en GPUs de 24 GB, pero no hay datos verificados.
- Opciones de despliegue: llama.cpp (comando documentado por el autor), Ollama (variante huihui_ai/Qwen4-abliterated) y transformers (tag de libreria).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated (este) | 35B totales / 3B activos (segun nombre) | 262.144 | Apache 2.0 | GGUF | Sin rechazos, solo capas 3-31 ablacionadas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con filtros de seguridad |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones oficiales de unsloth, sin modificar |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Filtros de seguridad reducidos: la abliteration elimina los rechazos, por lo que el modelo puede generar contenido sensible, controvertido o inapropiado.
- No apto para todos los publicos: los outputs pueden ser inadecuados para entornos publicos, menores o aplicaciones con requisitos de seguridad altos.
- Responsabilidad legal y etica del usuario: el autor declina cualquier responsabilidad sobre las consecuencias del uso.
- Uso recomendado solo en investigacion y entornos controlados, no en produccion ni en aplicaciones comerciales de cara al publico.
- Inconsistencia en el dato de parametros: el valor de safetensors (56,4B) no coincide con la denominacion 35B-A3B, lo que genera incertidumbre sobre el tamano real.
- Informacion incompleta: no se declaran idiomas, benchmarks, ni detalles de entrenamiento; la model card es minima.
- Solo se distribuyen pesos GGUF; no hay safetensors en el repositorio, lo que limita el uso con transformers sin conversion previa.
- Riesgo de alucinacion no evaluado: no hay datos sobre la tasa de alucinacion ni sobre el impacto de la abliteration en la fidelidad factual.
- Solo se ablacionaron las capas 3 a 31: el efecto sobre el comportamiento completo del modelo no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/huihui-ai-Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion de unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://github.com/ollama/ollama/releases
- Variante en Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor original: https://ko-fi.com/huihuiai
