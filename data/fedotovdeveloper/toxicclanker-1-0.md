# FedotovDeveloper/ToxicClanker-1.0

## Resumen

ToxicClanker-1.0 es una variante "abliterated" (sin rechazos) del modelo Qwen3.8-27B, publicada por el usuario FedotovDeveloper en Hugging Face. El modelo base es Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parametros (aproximadamente 27,3 mil millones). La modificacion principal consiste en la abliteracion de las capas de rechazo, una tecnica que elimina direccionalmente la tendencia del modelo a negarse a responder ciertas peticiones, sin reentrenamiento adicional. El repositorio incluye tanto pesos en formato transformers como variantes GGUF para llama.cpp.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado como multimodal (pipeline image-text-to-text), lo que sugiere capacidades de vision heredadas del modelo base. El repositorio tiene un tamano de 865,3 GB, lo que refleja la presencia de multiples variantes de cuantizacion, incluidos formatos ternarios y de 2 bits para despliegue en dispositivo. La model card referencia tecnicas como atencion hibrida, kernels ternarios en un fork de llama.cpp (PrismML-Eng) y parches para cuantizaciones de unsloth.

Es relevante ahora porque combina un modelo base de gran contexto (hasta 1M tokens segun la configuracion de llama-server documentada) con tecnicas de cuantizacion agresiva (ternaria, 2 bits) que buscan reducir los requisitos de hardware, ademas de ofrecer una version sin censura para casos de uso que requieran respuestas sin filtros. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y su model card es en gran parte una copia de la de huihui-ai, lo que plantea dudas sobre su validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (hibrida segun tags; incluye componentes tipo SSM segun nombres de tensores como ssm_out); multimodal image-text-to-text |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun configuracion de llama-server con rope-scaling yarn; contexto original 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K, Q4_K, Q3_K, Q2_K, UD-IQ1_S, ternaria (PTQ1), 2-bit; variantes K_L y Q8_0_L con pesos de ablacion en Q8_0/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27,3 mil millones de parametros. Los tags y nombres de tensores de la model card (ssm_out, atencion hibrida) indican la presencia de componentes de espacio de estados (SSM) combinados con atencion tradicional, lo que constituye una arquitectura hibrida. El modelo es multimodal (image-text-to-text), con un proyector visual (mmproj) separado en los GGUF. La model card menciona que el componente MTP (multi-token prediction) y el visual no han sido modificados por la abliteracion.

El entrenamiento original del modelo base no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO: no disponible). La modificacion de ToxicClanker-1.0 consiste en ablacion de direcciones de rechazo mediante la tecnica remove-refusals-with-transformers, que identifica y resta direcciones en el espacio de activaciones para eliminar la tendencia a negarse. Segun la model card, en la variante UD solo se ablacionan las capas 17 a 52 (indexacion 0-based), reteniendo las primeras 15 capas sin ablacionar; en otras variantes (Swift, Ternary, Underdog-Saluki) solo se ablacionan las capas 22 a 52. Para mejorar la calidad, los pesos objetivo de ablacion (token_embd, output, ffn_down, ssm_out, attn_output) se convierten a Q8_0 o BF16 en las cuantizaciones bajas, lo que genera ficheros K_L mas grandes de lo habitual. Las variantes ternarias requieren kernels especificos del fork PrismML-Eng/llama.cpp y no funcionan en llama.cpp estandar.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text), con proyector visual mmproj en GGUF.
- Razonamiento y matematicas (heredados del modelo base Qwen3.8-27B; sin datos de benchmarks especificos).
- Generacion de codigo (presumible por el modelo base; no verificado en la informacion).
- Soporte de contexto largo: hasta 1M tokens con rope-scaling yarn (4x sobre 262.144).
- Respuestas sin rechazos (abliterated/uncensored): el modelo no aplica las negativas del modelo base.
- Multi-token prediction (MTP) presente en el modelo base y no modificado.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling: no disponible en la informacion.
- Modo thinking (etiquetas think): no confirmado en la informacion.

## Casos de uso

- Investigacion sobre alineacion y rechazos: el modelo permite estudiar como la ablacion direccional afecta a la distribucion de respuestas y a la utilidad del modelo en tareas sensibles, comparando con el modelo base sin ablacionar.
- Despliegue en dispositivo con cuantizacion ternaria o 2 bits: las variantes PTQ1 y 2-bit, junto con los kernels de PrismML-Eng/llama.cpp, permiten ejecutar un modelo de 27B en hardware con memoria limitada, util para prototipos locales.
- Procesamiento de documentos con imagenes y texto largo: con contexto de hasta 1M tokens y capacidad multimodal, se puede usar para analizar informes escaneados o capturas junto con texto extenso en una sola pasada.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o material editorial donde los rechazos del modelo base interrumpen el flujo, usando la variante BF16 o Q8_0 para maxima calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece la misma ablacion en multiples formatos (Q2_K a BF16, ternario, UD, Swift), lo que permite medir el impacto de la cuantizacion en la calidad de respuesta con un conjunto controlado.
- Servidor local multimodal con llama-server: la configuracion documentada (2x RTX 6000 Pro, -ngl 99, -fa on, contexto 1M) sirve como receta para montar un endpoint compatible con la API de OpenAI en hardware de gama alta.
- Pruebas de robustez y red teaming: al carecer de rechazos, es util para generar casos adversarios y evaluar sistemas de moderacion aguas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54,6 GB solo para pesos (27,3B x 2 bytes), mas cache KV; la configuracion documentada usa 2x RTX 6000 Pro (96 GB en total) para contexto de 1M tokens.
- VRAM estimada en Q8_0: aproximadamente 27-29 GB para pesos, viable en una GPU de 32 GB o en dos de 24 GB.
- VRAM estimada en Q4_K: aproximadamente 14-16 GB para pesos, cabe en RTX 4090 (24 GB) y en RTX 3090.
- VRAM estimada en Q2_K o ternaria: aproximadamente 7-10 GB, potencialmente ejecutable en GPUs consumer de 12 GB o en Apple Silicon con memoria unificada.
- GPUs recomendadas: A100 80 GB o H100 para BF16 con contexto largo; RTX 6000 Pro (2 unidades) segun la receta del autor; RTX 4090/3090 para cuantizaciones Q4-Q8.
- Despliegue: llama.cpp (llama-server) para GGUF; las variantes ternarias requieren el fork PrismML-Eng/llama.cpp; transformers para safetensors. vLLM, TGI y Ollama no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ToxicClanker-1.0 | 27,3B | 262.144 (hasta 1M con yarn) | Apache 2.0 | Abliterated, multimodal, multiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3B | 262.144 | Apache 2.0 (segun modelo base) | Modelo original con rechazos; referencia de calidad |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3B | 262.144 (hasta 1M con yarn) | Apache 2.0 | Fuente de la mayor parte de la model card; misma tecnica de ablacion |
| unsloth/Qwen3.8-27B-GGUF | 27,3B | 262.144 | Apache 2.0 | Cuantizaciones UD-IQ1_S a BF16 usadas como base de los parches |

## Limitaciones y advertencias

- La ablacion elimina los rechazos, pero puede degradar la coherencia y la calidad en tareas generales; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- Riesgo elevado de generar contenido danino, ofensivo o ilegal sin filtros; no es adecuado para aplicaciones de cara al publico sin moderacion externa.
- La model card es en gran parte una copia de la de huihui-ai, con secciones de actualizaciones que describen variantes de terceros; la validacion independiente de este repositorio concreto es inexistente (0 descargas, 0 likes).
- El repositorio de 865,3 GB contiene muchas variantes; descargar el modelo completo es inviable en la mayoria de entornos, hay que seleccionar ficheros concretos.
- Las variantes ternarias no funcionan en llama.cpp estandar y requieren un fork especifico, lo que limita su portabilidad.
- El contexto de 1M tokens depende de configuracion manual (rope-scaling yarn, override-kv) y de hardware con memoria suficiente; no es el comportamiento por defecto.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y chino es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazos puede incumplir politicas de plataformas y normativas locales; la responsabilidad recae en el desplegador.
- La modificacion de pesos en cuantizaciones bajas (K_L, Q8_0_L) no es una cuantizacion estandar, lo que puede afectar a la compatibilidad con herramientas de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/FedotovDeveloper/ToxicClanker-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo fuente de la model card: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Tecnica de ablacion: https://github.com/Sumandora/remove-refusals-with-transformers
- Fork de llama.cpp con kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Variante ternaria de origen: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Variante GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Variante Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Variante Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
