# akshayjoshi999/hom-extract-4b-kimi

## Resumen

hom-extract-4b-kimi es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario akshayjoshi999 y publicado como entrada de competicion para el System One Extraction Challenge (13 de diciembre de 2026). El modelo esta especializado en una unica tarea: la extraccion de JSON estructurado a partir de documentos en multiples formatos (texto, imagen y transcripciones de audio) siguiendo un esquema JSON predefinido. Se distribuye con los pesos del adaptador LoRA fusionados en precision de 16 bits, por lo que se puede servir como un modelo denso convencional.

La relevancia de esta ficha es acotada: se trata de un checkpoint de competicion con cero descargas y cero likes en el momento de la consulta, entrenado sobre un corpus muy pequeno (479 registros) y sin evaluacion publica de benchmarks. Su interes tecnico reside en el pipeline de generacion de datos sinteticos (documentos y respuestas generados por Kimi-K3.1-Pro y validados por un segundo pase y un verificador GLM-5.4) y en los cambios de configuracion por defecto (plantilla de chat en modo no-thinking y decodificacion greedy).

El modelo hereda la arquitectura y las capacidades multimodales del base Qwen3.5-4B, con 4.539.265.536 parametros totales segun los tensores safetensors, y soporta contextos de hasta 262.144 tokens a nivel de arquitectura base (verificado en el modelo base, no en este checkpoint). La licencia declarada es Apache-2.0, heredada del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; pesos base con delta LoRA fusionado en 16 bits |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens recomendados en el ejemplo de servicio; la arquitectura base soporta 262.144 tokens (verificado en el base, no en este checkpoint) |
| Tipos de cuantizacion | fp8 documentado como opcion de servicio en vLLM (no verificado en este checkpoint); el repositorio se distribuye en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a), un transformer multimodal de 4B parametros con capacidad image-text-to-text. Sobre el se aplico un LoRA con r=16 y alpha=32, learning rate 3e-5 y 30 actualizaciones del optimizador (una pasada determinista sobre un corpus ordenado de 479 registros). El delta se fusiono en pesos de 16 bits. Segun la model card, los tensores de multi-token-prediction (mtp.*) son los del modelo base, copiados sin modificar, lo que sugiere que el base incorpora decodificacion especulativa nativa mediante MTP.

El corpus de entrenamiento consta de 179 registros sinteticos de extraccion cuyos documentos y respuestas fueron generados por Kimi-K3.1-Pro (Moonshot AI) a traves de Nebius; cada registro se conservo solo si un segundo pase del mismo modelo y un verificador independiente GLM-5.4 coincidian con la respuesta y esta pasaba comprobaciones de grounding contra el documento. Los otros 300 registros provienen del conjunto de practica publico del reto (interfaze-ai/system-one-extraction, solo ids de practice-train: los 100 registros usados tres veces cada uno; el holdout de 30 ids no se utilizo) y llevan las respuestas de referencia publicadas como objetivos. No se empleo ningun registro del benchmark SOB para entrenar. No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares documento-esquema-respuesta.

## Capacidades

- Extraccion de JSON estructurado a partir de documentos de texto, imagenes y transcripciones de audio, condicionada a un esquema JSON proporcionado en la peticion.
- Salida conforme a `json_schema` estricto mediante la API de chat-completions de vLLM (`response_format` con `strict: true`).
- Procesamiento multimodal de entrada (image-text-to-text) heredado del base Qwen3.5-4B.
- Modo no-thinking por defecto: la plantilla de chat solo abre un bloque de razonamiento con `enable_thinking: true`; las etiquetas think no se emiten salvo activacion explicita.
- Decodificacion greedy por defecto (`do_sample: false`, `temperature: 0.0`, `eos_token_id: 248044`), orientada a salidas deterministas.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Extraccion de campos de facturas y albaranes: se envia la imagen del documento junto con un esquema JSON de campos (numero, fecha, importe, proveedor) y el modelo devuelve el JSON validado por el servidor mediante `json_schema` estricto, lo que elimina el parseo defensivo en el backend.
- Procesamiento de formularios escaneados en pipelines documentales: con contexto de 32.768 tokens se pueden incluir varias paginas o el texto OCR completo de un expediente y extraer una estructura unica agregada.
- Transcripcion estructurada de llamadas de atencion al cliente: a partir de la transcripcion de audio se extraen entidades (motivo, producto, resolucion) con un esquema fijo, aprovechando la entrada multimodal de transcripciones que menciona la model card.
- Normalizacion de datos de contratos: extraccion de clausulas y metadatos a un esquema comun para alimentar un almacen de datos, con salida determinista gracias a la decodificacion greedy por defecto.
- Enriquecimiento de registros en bases de datos internas: dado un documento y un esquema de destino, generar los campos faltantes en un formato listo para insertar, reduciendo la logica de mapeo manual.
- Prototipado de pipelines de extraccion en entornos de investigacion: al ser un checkpoint pequeno (4B) con licencia Apache-2.0, sirve para validar esquemas y prompts antes de escalar a modelos mayores, aunque su calidad fuera del dominio de entrenamiento no esta evaluada.
- Evaluacion comparativa de estrategias de sintesis de datos: el modelo documenta con detalle su pipeline de generacion y verificacion, por lo que es util como referencia metodologica en experimentos de destilacion de datos sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de exactitud de extraccion sobre el conjunto de evaluacion del reto.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 9 GB solo para pesos (4.539 millones de parametros), mas cache KV; con contexto de 32.768 tokens el consumo adicional de cache puede ser significativo y depende de la configuracion de vLLM.
- En fp8, los pesos ocuparian alrededor de 4,5 GB, aunque la model card advierte que la configuracion fp8 se midio en el modelo base y no se ha verificado en este checkpoint.
- GPU recomendadas: A100 o H100 para servicio con contexto largo y concurrencia; RTX 4090 (24 GB) es suficiente para los pesos en 16 bits con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en 16 bits (por ejemplo RTX 4080/4090); en 8 GB no cabe sin cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM es el recomendado por el autor (`vllm serve <repo> --max-model-len 32768`), con soporte opcional de decodificacion especulativa MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`). El uso con llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hom-extract-4b-kimi | 4,54B | 32.768 recomendado (262.144 en el base) | Extraccion JSON multimodal via LoRA | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | 262.144 | Modelo general multimodal image-text-to-text | Apache-2.0 | Hugging Face |
| interfaze-ai/system-one-extraction (conjunto de practica) | no disponible | no disponible | Datos de referencia del reto, no un modelo | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos especializados en extraccion estructurada) no esta disponible en la informacion proporcionada. Frente a su base, la unica diferencia son los pesos del delta LoRA y los valores por defecto de plantilla y generacion; no hay evidencia publicada de que mejore al base en la tarea.

## Limitaciones y advertencias

- Entrenado sobre solo 479 registros, de los cuales 300 son repeticiones de 100 ejemplos del conjunto de practica; el riesgo de sobreajuste y de generalizacion deficiente fuera del dominio del reto es alto.
- Los datos sinteticos dependen de un unico generador (Kimi-K3.1-Pro) y de un verificador (GLM-5.4); los sesgos y errores sistematicos de esos modelos pueden haberse transferido al checkpoint.
- No hay evaluacion publicada ni benchmarks: no se puede afirmar su calidad en extraccion real, y la model card no reporta metricas del reto.
- Riesgo de alucinacion en campos no presentes en el documento; las comprobaciones de grounding se aplicaron al generar los datos, no en inferencia, por lo que se recomienda validacion posterior de la salida.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- El contexto de 262.144 tokens corresponde al modelo base y no se ha verificado en este checkpoint; el autor recomienda servir con 32.768.
- La configuracion fp8 y la decodificacion especulativa MTP se midieron en el base, no en este checkpoint; su funcionamiento aqui no esta verificado.
- Licencia Apache-2.0 heredada del base, que permite uso comercial; aun asi, el autor no ofrece garantias y el modelo se publica como entrada de competicion sin soporte.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni comunidad que lo respalde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshayjoshi999/hom-extract-4b-kimi
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del base citada: 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Conjunto de practica del reto: https://huggingface.co/interfaze-ai/system-one-extraction
- Documentacion de vLLM (servicio y response_format): https://docs.vllm.ai
