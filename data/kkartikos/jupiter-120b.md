# KKartikos/JUPITER-120B

## Resumen

JUPITER-120B es una redistribución verificada del checkpoint `openai/gpt-oss-120b` de OpenAI, publicada por KKartikos (Kartik Kamboj) bajo licencia Apache-2.0. No se trata de un modelo entrenado ni ajustado por el autor: la model card afirma explícitamente que los 15 shards son copias bit a bit del modelo original de OpenAI, verificadas mediante SHA-256 y tamaños LFS contra la revisión `b5c939de8f754692c1647ca79fbf85e8c1e70f8a`. El propósito del repositorio es ofrecer una página dedicada al tier de 120B que muestre el recuento real de parámetros (116.829.156.672), algo que la colección original de nueve tiers no puede hacer.

Arquitectónicamente es un transformer de mezcla de expertos (MoE) con 36 capas, 128 expertos y 4 activos por token, lo que resulta en aproximadamente 5.100 millones de parámetros activos por paso. El contexto alcanza los 131.072 tokens mediante escalado YaRN desde una ventana base de 4.096. La mayor parte de los pesos (114.661.785.600 parámetros) se almacenan en precisión reducida U8 (mxfp4 de 8 bits), mientras que 2.167.371.072 parámetros permanecen en BF16, dando un tamaño de repositorio de 65,28 GB.

Su relevancia es doble: por un lado, permite cargar el modelo directamente con `transformers` desde un único repositorio con todos los ficheros en la raíz; por otro, sirve como caso de estudio sobre redistribuciones de pesos que deben evaluarse con cautela, ya que el valor añadido respecto al original es exclusivamente de empaquetado y verificación, no de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gpt_oss` / `GptOssForCausalLM` (transformer MoE, 36 capas) |
| Parametros totales | 116.829.156.672 (116,83 B) |
| Parametros activos | Aproximadamente 5,1 B (4 de 128 expertos por token) |
| Longitud de contexto | 131.072 tokens (escalado YaRN desde 4.096) |
| Tipos de cuantizacion | Pesos nativos en mxfp4 (8 bits, U8) para 114.661.785.600 parametros y BF16 para 2.167.371.072; no se documentan otras cuantizaciones en el repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de `openai/gpt-oss-120b`) |
| Formato de pesos | safetensors (15 shards, `model-00000-of-00014` a `model-00014-of-00014`) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 36 capas y 128 expertos por capa, de los cuales se activan 4 por token, lo que sitúa el cómputo efectivo en torno a 5,1 mil millones de parámetros activos. La ventana de contexto de 131.072 tokens se obtiene mediante interpolación YaRN sobre una longitud base de 4.096. El almacenamiento combina dos precisiones: la mayoría de los pesos están en mxfp4 (formato de 8 bits con escalas compartidas por bloques), mientras que una fracción minoritaria permanece en BF16.

No se dispone de información sobre el proceso de entrenamiento en la información proporcionada: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o alguna fase de ajuste por preferencias. Tampoco se documentan innovaciones técnicas propias, ya que el repositorio no introduce modificaciones: todos los detalles arquitectónicos y de entrenamiento corresponden a OpenAI y deben consultarse en la model card original de `gpt-oss-120b`. El tokenizador, la plantilla de chat (OpenAI Harmony) y la configuración de generación se copian sin cambios del upstream.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla OpenAI Harmony.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredado del modelo base.
- Generación de código y soporte de tool calling / function calling, según las capacidades declaradas del modelo original.
- Procesamiento de contextos largos de hasta 131.072 tokens, adecuado para documentos extensos o historiales de conversación amplios.
- Capacidades multilingües: no se especifican los idiomas cubiertos en la información disponible.
- Al ser una copia bit a bit, las capacidades funcionales son idénticas a las de `openai/gpt-oss-120b`; este repositorio no añade ni retira ninguna.

## Casos de uso

- Despliegue de referencia de gpt-oss-120b: cargar el modelo con `AutoModelForCausalLM.from_pretrained` desde un único repositorio con todos los ficheros en la raíz, útil cuando se quiere evitar resolver rutas anidadas de colecciones.
- Auditoría de redistribuciones: comparar los SHA-256 LFS de los 15 shards contra el upstream para verificar que los pesos no han sido alterados, fusionados ni recuantizados.
- Reproducibilidad en investigación: servir como pin de revisión inmutable (la revisión `b5c939de...` está citada en la model card) para experimentos que necesiten el checkpoint exacto.
- Evaluación de modelos MoE de gran tamaño: probar el comportamiento de 116,83 B parámetros con 5,1 B activos en tareas de razonamiento y código antes de comprometerse con infraestructura propia.
- Atención al cliente con contexto largo: gestionar conversaciones multi-turno o hilos de soporte extensos gracias a la ventana de 131.072 tokens.
- Procesamiento de documentación técnica: resumir, extraer y responder preguntas sobre manuales o bases de conocimiento que superen los 100.000 tokens en una sola pasada.
- Generación de código asistida: integrar el modelo en pipelines de revisión o generación de parches, apoyándose en el soporte de tool calling del modelo base.
- Experimentación con cuantización: partir de los pesos mxfp4/BF16 originales para derivar versiones GGUF o AWQ y medir la degradación en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos; al ser una copia bit a bit, los resultados aplicables serían los publicados por OpenAI para `gpt-oss-120b`, que no se recogen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 65,28 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos tal cual, más overhead de activaciones y caché KV.
- GPU recomendadas: H100 (80 GB) o A100 80 GB para carga completa en BF16/mxfp4 sin cuantización adicional; múltiples A100 40 GB o RTX 6000 Ada también son viables con paralelismo.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 sin cuantización agresiva a 4 bits o descarga de capas a CPU/VRAM.
- Opciones de despliegue: `transformers` de forma nativa (es el formato del repositorio); vLLM, TGI o llama.cpp requerirían conversión previa a sus formatos respectivos, no incluida en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JUPITER-120B (este) | 116,83 B | ~5,1 B | 131.072 | Apache-2.0 | Hugging Face, safetensors |
| openai/gpt-oss-120b | 116,83 B | ~5,1 B | 131.072 | Apache-2.0 | Hugging Face, safetensors (upstream) |
| JUPITER-UNCENSORED-7B-TO-110B-PLUS (tier 120B) | 116,83 B | ~5,1 B | 131.072 | Apache-2.0 | Hugging Face, safetensors en subcarpeta |
| NEXORA Next 80B (mismo autor) | 80 B | no disponible | 262.144 | no disponible | Hugging Face |

La comparación relevante es con el propio upstream: JUPITER-120B no difiere en pesos, contexto ni licencia de `openai/gpt-oss-120b`; la única diferencia es el empaquetado plano y la verificación documentada. Frente al tier 120B de la colección del mismo autor, los pesos son idénticos y solo cambia la disposición de los ficheros.

## Limitaciones y advertencias

- No es un modelo nuevo: todas las capacidades y limitaciones son las de `openai/gpt-oss-120b`; el autor no ha entrenado, ajustado ni modificado ningún tensor.
- Riesgo de alucinación: inherente al modelo base, sin mitigaciones adicionales documentadas en este repositorio.
- Sesgos: no se documentan sesgos específicos en la información disponible; deben consultarse los del modelo original de OpenAI.
- Idiomas: no se especifica la cobertura lingüística, lo que impide garantizar calidad en castellano u otros idiomas distintos del inglés sin evaluación previa.
- Licencia: Apache-2.0 permite uso comercial, pero la model card remite al fichero `USAGE_POLICY` upstream, que debe leerse antes de desplegar en producción.
- Confusión potencial de nombres: el repositorio se presenta como "JUPITER-120B" y se asocia visualmente a la colección "JUPITER-UNCENSORED", pero no incorpora ningún ajuste de desinhibición; es gpt-oss-120b sin cambios.
- Requisitos de memoria elevados: 65,28 GB de pesos hacen inviable el despliegue en hardware de consumo sin cuantización adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- La atribución a Mistral AI en la model card es un reconocimiento de linaje de otro tier de la colección y no implica que este repositorio contenga pesos de Mistral.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KKartikos/JUPITER-120B
- Modelo original: https://huggingface.co/openai/gpt-oss-120b
- Colección JUPITER: https://huggingface.co/KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS
- KARTIK OS 32B: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b
- Orion 32B: https://huggingface.co/KKartikos/OpenAI-ChatGPT-Orion-32B
- NEXORA Next 80B: https://huggingface.co/KKartikos/NEXORA-Next-80B
- Mistral-7B-Instruct-v0.3 (referencia citada en la model card): https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Mistral-7B-Instruct-v0.2 (referencia citada en la model card): https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Paper citado en los tags: https://arxiv.org/abs/2310.06825
