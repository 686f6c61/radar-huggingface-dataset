# kigimues/GLM-5.4

## Resumen
GLM-5.4 es un modelo de lenguaje de tipo texto a texto que la model card describe como el primer modelo insignia de Z.ai construido sobre la arquitectura Loop Transformer, diseñada para ser iterada hasta alcanzar niveles de «inteligencia» comparables a modelos de entre 2 y 3 billones de parámetros. El modelo está orientado a la «programación generalizada»: usar el código como base para resolver tareas muy diversas, con capacidad para más de 16 tokens de contexto, y se describe como el primer modelo de este tipo en la familia GLM-5.4.

Los datos de la ficha presentan una incongruencia interna que conviene señalar: los metadatos del Hub registran 753.985.860.610 parámetros totales (unos 754.000 millones), mientras que la model card afirma que el modelo «alcanza niveles comparables a modelos de 2T-3T». La información publicada no permite determinar si esta última cita es una afirmación de capacidad de razonamiento o una referencia a un modelo de mayor tamaño, y la model card además afirma que el modelo «más grande» de la comparación está en otra clase de tamaño.

GLM-5.4 está publicado por el usuario `kigimues` en Hugging Face, con 0 descargas y 0 «likes» en el momento de consultar los datos, y ocupa 780,3 GB de repositorio con pesos en formato safetensors, además de un formato de cuantización MXFP8 y compatibilidad con endpoints de tipo conversacional. La licencia es «other» (no estándar). La relevancia ahora radica en que se trata de un modelo de escala empresarial con un paradigma arquitectónico nuevo (Loop Transformer) y soporte explícito en SGLang, vLLM, TokenSpeed y Transformers, pero con una documentación de model card mínima, y por tanto la evaluación debe hacerse con cautela.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Loop Transformer (según la model card: *loop transformer tower*, no transitiva) |
| Parámetros totales | 753.985.860.610 (≈754.000 millones) según metadatos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | más de 16 tokens de contexto (según la model card: «more than 16 tokens of context») |
| Tipos de cuantización | MXFP8 (según etiquetas del Hub); no se detallan otros formatos explícitos en la información disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other |
| Formato de pesos | safetensors; tamaño del repositorio 780,3 GB |
| Etiquetas adicionales | transformers, glm_loop, text-generation, conversational, endpoints_compatible, mxfp8, region:us, arxiv:2602.15763 |

## Arquitectura y entrenamiento
La arquitectura se presenta como un *Loop Transformer*, un paradigma en el que una torre de bloques transformer se itera más de una vez sobre su propio estado en lugar de ser más profunda en un único paso. La información proporcionada no incluye detalles sobre el número de capas, dimensiones de attention, tipo de positoning, ni sobre si utiliza atención esparsa, MLA o RoPE. Tampoco se especifican los datos de entrenamiento: no se indica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO, GRPO u otro tipo de alineamiento.

Lo relevante técnicamente es que el modelo se acompaña de un *technical report* de la familia GLM-5 («GLM-5: from Vibe Coding to Agentic Engineering», arXiv:2602.15763) en el que presumiblemente se describe el Loop Transformer, pero los detalles concretos no están disponibles en la información proporcionada. No se dispone de datos sobre decodificación especulativa, decodificación paralela o mecanismos especiales de optimización de latencia. Tampoco se mencionan capacidades multimodales (visión o audio), y las etiquetas del Hub no incluyen modalidad alguna más allá de texto.

## Capacidades
- Generación de texto conversacional en inglés y chino, orientada a razonamiento y a la resolución de tareas generales.
- Programación («generalized coding»): la model card describe el modelo como base para «resolver una gama mucho más amplia de tareas» usando código como medio.
- Razonamiento matemático y lógico: se deduce del uso de la familia para «agentic engineering», pero no hay cuantificación numérica disponible en la información.
- Soporte de tool calling / function calling: no se menciona explícitamente en la model card; la etiqueta «conversational» y la orientación a «agentic engineering» lo sugieren, pero no está confirmado.
- Soporte de agentes y razonamiento multi-paso: la model card orienta el modelo a «agentic engineering», lo que implica uso en flujos de varios pasos, aunque sin detalle de formatos ni ejemplos.
- Capacidades multilingües: inglés y chino únicamente; no se declaran otros idiomas.
- Entrada/salida multimodal: no disponible.
- Modo de razonamiento extendido: no se menciona.

## Casos de uso
- Generación y refactorización de código de gran escala: el modelo está orientado a «generalized coding» y su tamaño (≈754.000 millones de parámetros según metadatos) lo hace apto para bases de código extensas, con un contexto declarado «más de 16 tokens» que, según la model card, cabe en la memoria del modelo.
- Asistente de ingeniería de software para flujos agenticos: dado el enfoque en «agentic engineering» de la familia GLM-5, es adecuado para pipelines donde el modelo planifica, edita archivos y ejecuta herramientas en varios pasos, aunque la ausencia de documentación sobre *tool calling* exige validación previa.
- Servicio de inferencia conversacional en producción con SGLang o vLLM: la model card proporciona recetas explícitas para SGLang (cookbook), vLLM (recipes), TokenSpeed y Transformers, lo que permite desplegar el modelo como API compatible con endpoints (etiqueta `endpoints_compatible`).
- Evaluación de arquitecturas loop: para investigadores, el modelo es un punto de referencia para estudiar el paradigma Loop Transformer y comparar comportamiento con transformers profundos equivalentes en número de parámetros.
- Traducción y generación en inglés y chino: al declarar ambos idiomas, puede usarse en tareas de traducción o generación bilingüe, con el caveat de que no hay benchmarks publicados.
- I+D de razonamiento con contexto largo: la model card afirma «más de 16 tokens» de contexto; aunque la cifra es opaca, el tamaño del repositorio (780,3 GB) y el formato MXFP8 sugieren un modelo pensado para cargas de trabajo de contexto largo en infraestructura de centro de datos.
- Prototipado de agentes de programación: en un entorno de laboratorio, con pesos en safetensors y soporte de Transformers, puede usarse para experimentos de agentes de código antes de pasar a un servicio gestionado vía API en Z.ai.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K, SWE-bench ni de ningún otro benchmark, ni comparaciones numéricas con modelos rivales. La única afirmación de rendimiento es cualitativa: «alcanza niveles comparables a modelos de 2T-3T parámetros». No se ha publicado información de latencia, throughput ni longitud máxima efectiva de contexto más allá de la frase citada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 753.985.860.610 parámetros, en bf16 la inferencia requiere aproximadamente 1,5 TB de VRAM (2 bytes por parámetro), y en MXFP8 (1 byte por parámetro) aproximadamente 754 GB, antes de caché KV y activaciones. Son cálculos derivados, no datos de la model card.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (780,3 GB con safetensors + MXFP8), el modelo no cabe en una sola GPU consumer.
- ¿Cabe en GPU consumer? No, según los tamaños anteriores. No es una afirmación explícita de la model card, sino una inferencia del tamaño de parámetros.
- Opciones de despliegue: la model card menciona explícitamente SGLang, vLLM, TokenSpeed y Transformers. No se mencionan llama.cpp, Ollama, TGI ni cuantizaciones GGUF.
- Latencia y throughput: no disponible.
- Nota sobre hardware: el formato MXFP8 sugiere uso con GPUs que soportan FP8 (por ejemplo, H100/H200/B200) o con kernels de cuantización específicos de SGLang/vLLM; la información proporcionada no lo confirma.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 (kigimues) | 753.985.860.610 | «más de 16 tokens» (textual de la model card) | Sin benchmarks publicados en la información | other | Hugging Face (0 descargas, 0 likes en el momento consultado) |
| GLM-5 (familia) | no disponible | no disponible | no disponible | no disponible | utilizable vía Z.ai API |
| Modelos de 2T-3T citados por la model card | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables con datos concretos en la información proporcionada. La referencia a «modelos de 2T-3T parámetros» en la model card no identifica marcas ni benchmarks, por lo que no es posible hacer una comparación cuantitativa.

## Limitaciones y advertencias
- Sesgos: no hay información sobre evaluación de sesgos, toxicidad ni fairness en los datos proporcionados.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni métricas tipo TruthfulQA o HaluEval; el riesgo debe considerarse no cuantificado.
- Idiomas: el modelo declara únicamente inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Licencia: «other» implica términos personalizados; la model card no incluye el texto de la licencia ni restricciones explícitas para uso comercial. Es imprescindible revisar el archivo de licencia en el repositorio antes de desplegar.
- Contexto: la frase de la model card sobre «más de 16 tokens» de contexto es opaca y no sirve como especificación operativa. En la práctica, el tamaño real explotable de contexto no se puede confirmar con la información disponible.
- Madurez del ecosistema: el repositorio tiene 0 descargas y 0 «likes» y un tamaño de 780,3 GB; la adopción comunitaria es inexistente en el momento de la consulta y no hay cuantizaciones GGUF/AWQ publicadas que faciliten el despliegue en hardware reducido.
- Arquitectura no estándar: los Loop Transformers requieren kernels específicos y soporte del *serving stack*; las recetas de vLLM, SGLang y TokenSpeed son las únicas vías soportadas documentadas.
- Dependencia de model card mínima: no hay documentación sobre *tool calling*, modo de razonamiento, plantilla de chat (formato de prompt) ni longitud máxima de salida; hay que inspeccionar el tokenizer y `config.json` del repositorio.
- Consistencia de datos: los metadatos del Hub reportan 753.985.860.610 parámetros, mientras que la model card habla de «niveles comparables a modelos de 2T-3T parámetros»; esta discrepancia debe tratarse como un riesgo de comunicación y verificarse contra el informe técnico.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kigimues/GLM-5.4
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Informe técnico (arXiv): https://arxiv.org/abs/2602.15763
- Documentación de API en Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- Cookbook de SGLang para GLM-5.4: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Recetas de vLLM para GLM-5.4: https://recipes.vllm.ai/zai-org/GLM-5.4
- Recetas de TokenSpeed para GLM-5.4: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentación de Transformers para `glm_loop`: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Repo de GLM-5 (zai-org): https://github.com/zai-org/GLM-5
- Comunidad Discord: https://discord.gg/QR7SARHRxK
- Comunidad WeChat: https://raw.githubusercontent.com/zai-org/GLM-5/refs/heads/main/resources/wechat.png
