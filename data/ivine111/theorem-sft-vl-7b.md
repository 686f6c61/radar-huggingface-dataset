# Ivine111/Theorem-SFT-VL-7B

## Resumen

Theorem-SFT-VL-7B es un ajuste fino supervisado (SFT) del modelo multimodal Qwen2.5-VL-7B-Instruct, publicado por el usuario Ivine111 en Hugging Face. Se trata de un modelo de imagen-texto a texto que conserva la arquitectura original de Qwen2.5-VL (transformer con vision encoder) y los pesos fusionados (merged) tras el entrenamiento supervisado, empaquetados en safetensors con un total de 8.292.166.656 parametros. El repositorio ocupa 16,6 GB y se distribuye bajo licencia Apache 2.0.

El modelo resuelve tareas de comprension conjunta de imagen y texto: descripcion de imagenes, respuesta a preguntas visuales, extraccion de informacion de documentos y conversacion multimodal multi-turno. Al derivar de Qwen2.5-VL-7B-Instruct, hereda la ventana de contexto nativa de esa familia (hasta 128.000 tokens segun la documentacion de Qwen, aunque la model card de este ajuste no la declara explicitamente) y su soporte para generacion de texto, razonamiento y codigo en formato conversacional.

Su relevancia actual es limitada pero concreta: es un ejemplo de especializacion mediante SFT sobre una base multimodal solida, con licencia permisiva y compatible con transformers y text-generation-inference. No obstante, la model card es minima (solo incluye un snippet de uso), no declara idiomas, no publica benchmarks ni detalla el dataset de entrenamiento, por lo que su evaluacion practica requiere pruebas propias antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL: vision encoder + LLM decoder) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la familia Qwen2.5-VL soporta hasta 128.000 tokens) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; compatible con cuantizacion via GPTQ/AWQ/GGUF de terceros) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un encoder de vision con un decoder de lenguaje de la familia Qwen2.5. Los pesos publicados son el resultado de fusionar (merge) los adaptadores o pesos entrenados con la base, de modo que el checkpoint es directamente cargable con `Qwen2_5_VLForConditionalGeneration` de transformers. No se especifica en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales; solo se indica la etiqueta "sft" y "merged".

La innovacion tecnica heredada de la base incluye el procesamiento nativo de imagenes y video de Qwen2.5-VL, el manejo de resoluciones variables y el soporte de contexto largo. El ajuste SFT en si no documenta cambios arquitectonicos: se limita a especializar el comportamiento conversacional y de razonamiento sobre la base Instruct. Al no publicarse la receta de entrenamiento, no es posible verificar que capacidades se han reforzado ni cuales pueden haberse degradado respecto al modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Comprension de imagenes: image-text-to-text, respuesta a preguntas visuales y descripcion.
- Razonamiento y matematicas heredados de la base Qwen2.5-VL-7B-Instruct.
- Generacion de codigo (capacidad de la base, no verificada en este ajuste).
- Soporte de tool calling y function calling heredado de la base Instruct (no documentado en la model card).
- Capacidades multilingues de la base (idiomas no declarados en esta ficha).
- Capacidad especial de "thinking" o razonamiento extendido: no documentada.

## Casos de uso

- Extraccion de datos de documentos escaneados: el modelo puede recibir una imagen de factura o formulario y devolver los campos estructurados en texto, aprovechando el encoder de vision de Qwen2.5-VL.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, con la ventana de contexto amplia heredada de la base.
- Descripcion automatica de imagenes para accesibilidad: generacion de texto alternativo para catalogos o plataformas web, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Analisis de graficos y tablas en imagen: interpretacion de diagramas o capturas de dashboards para resumir tendencias en texto, tarea nativa de la familia Qwen2.5-VL.
- Asistente de soporte tecnico con capturas de error: el usuario envia una imagen de un mensaje de error y el modelo propone diagnosticos y pasos de resolucion.
- Prototipado rapido de pipelines RAG multimodales: integracion en transformers o text-generation-inference para indexar y consultar documentos con contenido visual.
- Moderacion de contenido visual asistida: clasificacion y descripcion de imagenes subidas por usuarios antes de su publicacion, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,6 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 24 GB.
- En cuantizacion de 8 bits: alrededor de 9-10 GB de VRAM; en 4 bits: alrededor de 5-6 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para bfloat16 ajustado; RTX 3090/4080 (16-24 GB) con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 a bfloat16 con cuidado de activaciones, y en RTX 3090/4070 Ti Super con cuantizacion 8 o 4 bits.
- Opciones de despliegue: transformers (snippet oficial), text-generation-inference (tag endpoints_compatible), vLLM para serving multimodal, llama.cpp/Ollama si se generan GGUF del vision encoder.
- Latencia y throughput: no disponibles; dependen del hardware y de la resolucion de imagen de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Theorem-SFT-VL-7B | 8,29 B | no disponible (base: hasta 128k) | Apache 2.0 | SFT sobre Qwen2.5-VL-7B-Instruct, model card minima |
| Qwen2.5-VL-7B-Instruct | 8,29 B | hasta 128k | Apache 2.0 | Base oficial, documentacion completa y benchmarks publicos |
| InternVL2.5-8B | ~8 B | hasta 128k (segun variante) | MIT/Apache segun version | Alternativa multimodal con vision encoder propio |
| Llava-OneVision-7B | ~7 B | 32k (segun configuracion) | Apache 2.0 | Modelo multimodal de referencia para VQA |

La comparativa se basa en caracteristicas publicas de cada familia; no hay benchmarks de Theorem-SFT-VL-7B que permitan comparar rendimiento real.

## Limitaciones y advertencias

- La model card no documenta el dataset de SFT ni el proceso de entrenamiento, por lo que no se puede evaluar el riesgo de sobreajuste o de degradacion respecto a la base.
- Riesgo de alucinacion inherente a los modelos de lenguaje y agravado en tareas de lectura de imagenes con texto pequeno o borroso.
- Idiomas soportados no declarados: no se garantiza un comportamiento correcto fuera de los idiomas de la base Qwen2.5-VL.
- Longitud de contexto no declarada en la ficha del ajuste; asumir la de la base sin verificacion puede provocar errores en produccion.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni soporte.
- Solo 30 descargas y 0 likes en el momento de la consulta: madurez y validacion por la comunidad muy limitadas.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez adversarial.
- Para produccion se recomienda comparar contra Qwen2.5-VL-7B-Instruct original y validar con un conjunto propio antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Ivine111/Theorem-SFT-VL-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Documentacion de Qwen2.5-VL: https://qwenlm.github.io/blog/qwen2.5-vl/
- Repositorio Qwen2.5-VL en GitHub: https://github.com/QwenLM/Qwen2.5-VL
