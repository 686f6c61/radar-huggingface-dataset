# alphaedge-ai/gemma-3-1b-it-ben-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-ben-16384` es una version recortada (trimmed) del modelo instructivo `google/gemma-3-1b-it`, especializada en bengali mediante reduccion del vocabulario. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Loick Bourdois en el blog de Hugging Face, que consiste en eliminar del tokenizador los tokens poco relevantes para un idioma concreto y recortar las matrices de embeddings y de salida en consecuencia.

El resultado reduce el vocabulario de 262.144 a 16.384 tokens (un 93,75% menos) y el total de parametros de 999.885.952 a 716.770.432 (un 28,31% menos), lo que se traduce en un repo de 1,4 GB y una huella de memoria notablemente inferior. El modelo conserva la arquitectura y el entrenamiento del Gemma 3 1B original, por lo que su comportamiento esperado es equivalente al original en bengali, pero puede degradarse en otros idiomas cuyos tokens fueron eliminados.

Es relevante para desarrolladores que despliegan modelos pequenos en entornos con memoria limitada (edge, movil, CPU) y que trabajan principalmente con bengali, ya que permite servir un modelo conversacional de ~717M de parametros con un tokenizador mucho mas compacto y sin necesidad de reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, `gemma3_text`) |
| Parametros totales | 716.770.432 (original: 999.885.952) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del repo sugiere 16.384 tokens, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | bengali (bn); otros idiomas pueden degradarse por la eliminacion de tokens |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 262.144) |
| Tamano del repo | 1,4 GB |
| Libreria | transformers |
| Modelo base | google/gemma-3-1b-it |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 1B: un transformer decoder-only con atencion por ventanas deslizantes y atencion global intercalada, disenado para inferencia en dispositivos con recursos limitados. No se ha reentrenado: la adaptacion consiste en el recorte del vocabulario y de las matrices asociadas (embeddings de entrada y proyeccion de salida), manteniendo intactos el resto de pesos del modelo base.

El proceso de seleccion de tokens se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, filtrando el vocabulario original hasta quedarse con los 16.384 tokens mas relevantes para bengali. Las innovaciones tecnicas del Gemma 3 original (atencion local/global, normalizacion RMSNorm, activaciones GeGLU) se conservan sin cambios. No se dispone de informacion sobre fases adicionales de RLHF o DPO especificas para esta version recortada; se asume que hereda el ajuste instructivo del modelo base.

## Capacidades

- Generacion de texto conversacional en bengali con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del ajuste instructivo de Gemma 3 1B.
- Generacion de codigo y matematicas basicas (capacidad heredada, aunque el vocabulario recortado puede afectar a tokens de codigo poco frecuentes en bengali).
- Soporte de conversaciones multi-turno mediante el chat template del modelo base.
- Capacidad multilingue limitada: solo bengali esta garantizado; otros idiomas pueden fallar o degradarse.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en bengali: el modelo puede gestionar conversaciones multi-turno en bengali con una huella de memoria reducida, adecuado para despliegues en servidores modestos o entornos edge donde no cabe el Gemma 3 1B completo.
- Clasificacion y etiquetado de textos en bengali: con 717M de parametros y un vocabulario compacto, permite procesar lotes de documentos en bengali en CPU con latencia aceptable para tareas de moderacion o enrutado.
- Asistentes embebidos en aplicaciones moviles: el recorte del 28,31% en parametros y del 93,75% en vocabulario facilita la integracion en apps Android o iOS con inferencia local en bengali.
- Generacion de resumenes y respuestas FAQ en bengali: util para bases de conocimiento o chatbots de soporte en mercados de habla bengali (Bangladesh, India occidental).
- Prototipado rapido de pipelines NLP en bengali: al cargar en transformers con `device_map="auto"`, permite iterar sobre prompts y plantillas de chat sin requerir GPU de gran memoria.
- Educacion y tutoria basica en bengali: generacion de explicaciones y respuestas a preguntas frecuentes en un modelo ligero desplegable en aulas o entornos con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y no incluye evaluaciones de MMLU, HumanEval, GSM8K ni similares para la version recortada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5-2 GB (716M parametros mas overhead de activaciones y KV cache).
- VRAM estimada en cuantizacion 8-bit: aproximadamente 0,8-1 GB; en 4-bit: aproximadamente 0,5-0,7 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estandar).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien funciona en A100/H100 para despliegues en servidor, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con 4-8 GB de RAM.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM (compatible con arquitectura Gemma 3), llama.cpp/Ollama (requiere conversion a GGUF, no publicada por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-ben-16384 | 716.770.432 | 16.384 | no disponible | bn | Gemma Terms of Use |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | no disponible | multilingue | Gemma Terms of Use |
| Modelos 1B especializados en bengali (p. ej. variantes de Qwen o Llama recortadas) | no disponible | no disponible | no disponible | bn | segun modelo base |

La ventaja principal frente al Gemma 3 1B original es el menor tamano (28,31% menos de parametros) y un tokenizador mucho mas eficiente para bengali, con menor coste de embedding y mayor densidad de tokens utiles por secuencia. La contrapartida es la perdida de capacidades multilingues fuera del bengali. No se dispone de datos de benchmarks comparativos publicados.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens no frecuentes en bengali, por lo que el rendimiento en otros idiomas (incluido el castellano) puede ser deficiente o directamente roto.
- Riesgo de alucinacion inherente a los modelos de 1B de parametros, especialmente en tareas de razonamiento complejo o generacion factual.
- Sesgos heredados del modelo base y del dataset de seleccion de tokens (`lbourdois/fineweb-2-trimming`), que puede sobrerrepresentar ciertos dominios de texto en bengali.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y requiere aceptar los terminos; el modelo no esta afiliado ni respaldado por Google.
- El modelo no ha sido reentrenado tras el recorte, por lo que puede haber degradacion sutil en tareas que dependian de tokens eliminados incluso dentro del bengali.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ); cualquier despliegue en llama.cpp/Ollama requiere conversion propia.
- La longitud de contexto no esta confirmada en la model card; el sufijo `16384` del nombre sugiere 16.384 tokens, pero debe verificarse en la configuracion del modelo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ben-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de seleccion de tokens: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
