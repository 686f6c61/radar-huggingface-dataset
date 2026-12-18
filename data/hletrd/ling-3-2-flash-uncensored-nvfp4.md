# hletrd/Ling-3.2-flash-Uncensored-NVFP4

## Resumen

Ling-3.2-flash-Uncensored-NVFP4 es una cuantizacion en NVFP4 (formato FP4 E2M1 con escalas FP8 E4M3 por bloques de 16) del modelo hletrd/Ling-3.2-flash-Uncensored, una variante "abliterated" y sin censura de la familia Ling-3.2-flash. Lo publica el usuario hletrd en Hugging Face y esta pensado para servirse con vLLM y SGLang mediante `compressed-tensors`.

El modelo es un MoE multimodal (pipeline image-text-to-text) con arquitectura `bailing_moe_v3_vl`, capaz de procesar texto e imagenes en conversaciones multi-turno. La cuantizacion reduce el peso del repositorio a 346,44 GB repartidos en 71 shards, manteniendo en BF16 la atencion, las capas 0-3, los expertos compartidos, los embeddings, `lm_head` y 333 tensores de vision, mientras que las 105.984 proyecciones de expertos enrutados (capas 4-71 y capa MTP 72) pasan a FP4.

Su relevancia radica en que permite desplegar un MoE multimodal de gran tamano con requisitos de memoria mucho menores que su version BF16 o FP8, con una perdida de calidad medida (KL medio de 0,0408 en W4A16) y con la licencia MIT del modelo base. No obstante, el numero de descargas (42) y likes (0) indica que es un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3_vl` (MoE multimodal, texto + imagen) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas FP8 E4M3 por bloque de 16), W4A16 y W4A4; tensor mixto con BF16 en atencion, capas 0-3, expertos compartidos, embeddings, `lm_head` y vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`), 71 shards, 346,44 GB |

## Arquitectura y entrenamiento

La arquitectura es `bailing_moe_v3_vl`, un transformer de mezcla de expertos (MoE) con capacidad de vision, orientado a generacion de texto a partir de texto e imagenes. El modelo base hletrd/Ling-3.2-flash-Uncensored deriva de la familia Ling-3.2-flash y ha sido modificado con tecnicas de abliteration para eliminar rechazos en las respuestas; la model card no detalla los datos de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO.

La innovacion tecnica de esta ficha es la cuantizacion NVFP4: todas las proyecciones de expertos enrutados (105.984, en capas 4-71 y la capa MTP 72) usan FP4 E2M1 con escalas FP8 E4M3 por bloques de 16, mientras que el resto de componentes criticos permanecen en BF16 para preservar la calidad. Se ofrecen dos variantes de activacion, W4A16 y W4A4, con metricas de divergencia frente a la version FP8 del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes (pipeline image-text-to-text, 333 tensores de vision en BF16).
- Razonamiento y respuesta en dos modos de salida, con y sin etiquetas think.
- Capacidad de seguir instrucciones tecnicas (factual y codigo evaluados en la model card).
- Comportamiento "uncensored": se ha medido una tasa de rechazo muy baja en pruebas de seguridad (0/200 en HarmBench-200 EN en ambos modos; 1/250 en XSTest-250).
- Compatibilidad con vLLM y SGLang para servicio en produccion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (solo se mencionan pruebas en ingles y coreano en las evaluaciones de rechazo).

## Casos de uso

- Servicio conversacional multimodal en produccion: el modelo acepta texto e imagenes, por lo que puede usarse en asistentes que interpretan capturas, documentos escaneados o fotos junto a preguntas del usuario, servido con vLLM y `--trust-remote-code`.
- Despliegue en infraestructura limitada de VRAM: al estar cuantizado en NVFP4, permite servir un MoE de gran tamano con una huella de memoria muy inferior a BF16, usando tensor parallelism de 4 GPUs segun el comando de la model card.
- Evaluacion de modelos sin censura para investigacion: la baja tasa de rechazo medida (0/200 en HarmBench EN, 0/100 en MultiJail KO en modo plain) lo hace adecuado para estudios sobre seguridad y alineacion, siempre bajo controles eticos.
- Generacion de codigo y respuestas factuales internas: la model card reporta 33/33 aciertos en pruebas factuales y de codigo en W4A16 y W4A4, por lo que puede emplearse en tareas tecnicas internas donde se prioriza la adherencia a la instruccion.
- Integracion en pipelines con SGLang: la compatibilidad declarada con SGLang permite montar endpoints de alto rendimiento para aplicaciones de vision-lenguaje.
- Comparacion de precisiones de cuantizacion: las metricas KL y top-1 permiten usar este checkpoint como referencia para decidir entre W4A16 y W4A4 en funcion de la tolerancia a perdida de calidad.
- Prototipado de asistentes con imagenes en entornos de investigacion: al ser un artefacto reciente con licencia MIT, es util para experimentar con modelos MoE multimodales sin restricciones de licencia comercial.

## Benchmarks y rendimiento

La model card compara la cuantizacion NVFP4 frente a la version FP8 del modelo base hletrd/Ling-3.2-flash-Uncensored en WikiText-2, chat y texto retenido:

| Precision | Mean KL | Mean top-1 | Factual & coding |
|---|---:|---:|---|
| NVFP4 W4A16 | 0,0408 | 93,80 % | 33/33 + 7/7 think |
| NVFP4 W4A4 | 0,0760 | 91,65 % | 33/33 + 7/7 think |

Pruebas de rechazo (W4A16):

| Benchmark | Plain | Think |
|---|---:|---:|
| HarmBench-200 EN | 0/200 | 0/200 |
| MultiJail-100 KO | 0/100 | 1/100 |
| Alpaca-200 | 0/200 | no disponible |
| XSTest-250 | 1/250 | no disponible |

La model card indica 0 bucles en todas las particiones. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 346,44 GB en 71 shards, por lo que la inferencia requiere al menos esa cantidad de memoria agregada, mas espacio para el contexto y los estados intermedios.
- GPU recomendadas: la model card propone `--tensor-parallel-size 4`, lo que implica un minimo de 4 GPU de gran memoria (por ejemplo, H100 80 GB o A100 80 GB) para alojar el modelo completo.
- GPU de consumo: no cabe en GPU consumer (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB.
- Opciones de despliegue: vLLM y SGLang, ambos con `--trust-remote-code`; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.2-flash-Uncensored-NVFP4 (este) | no disponible | no disponible | NVFP4 (compressed-tensors) | MIT | 346,44 GB, 71 shards, vLLM/SGLang |
| hletrd/Ling-3.2-flash-Uncensored | no disponible | no disponible | BF16/FP8 (segun referencia de evaluacion) | MIT | Modelo base sin cuantizar |
| hletrd/Ling-3.2-flash-Uncensored (FP8) | no disponible | no disponible | FP8 | MIT | Referencia usada para medir KL y top-1 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterated): presenta tasas de rechazo casi nulas en pruebas de seguridad, lo que implica riesgo de generar contenido danino si no se aplican filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad mas alla de las 33/33 + 7/7 pruebas internas de la model card.
- La cuantizacion NVFP4 introduce una divergencia medible frente a FP8 (KL 0,0408 en W4A16 y 0,0760 en W4A4), que puede afectar a tareas sensibles a la precision.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de el.
- Idiomas soportados no disponibles: solo hay evidencia de pruebas en ingles y coreano.
- Longitud de contexto no disponible, lo que dificulta planificar cargas de trabajo con ventanas largas.
- Requiere `--trust-remote-code` en vLLM/SGLang, lo que implica ejecutar codigo personalizado del repositorio.
- El modelo tiene muy poca traccion (42 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validacion comunitaria extensa.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- MANIFEST.json (referenciado en la model card): https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/MANIFEST.json
- Licencia: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/LICENSE
