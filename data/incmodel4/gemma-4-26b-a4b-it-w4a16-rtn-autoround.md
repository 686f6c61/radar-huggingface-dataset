# INCModel4/gemma-4-26B-A4B-it-W4A16-RTN-AutoRound

## Resumen

Gemma-4-26B-A4B-it-W4A16-RTN-AutoRound es una version cuantizada a 4 bits del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario INCModel4. Se trata de una cuantizacion de solo pesos (W4A16: pesos en int4, activaciones en BF16) generada con la herramienta intel/auto-round mediante 200 iteraciones de ajuste y un tamano de grupo de 32 con esquema simetrico. El objetivo es reducir la huella de memoria del modelo original para facilitar su despliegue en infraestructura con VRAM limitada sin degradar de forma apreciable la calidad.

El modelo base es un transformer multimodal de tipo image-text-to-text con arquitectura MoE (26B de parametros totales, 4B activos por token, segun la nomenclatura A4B del nombre). Esta version cuantizada conserva en BF16 los componentes mas sensibles a la precision: el router, los embeddings, el vision tower y las capas de normalizacion; solo se cuantizan los expertos enrutados, el MLP compartido y la atencion.

Es relevante para desarrolladores que quieran ejecutar un modelo Gemma 4 multimodal de gran tamano en GPUs de consumo o en nodos con memoria ajustada, manteniendo compatibilidad con vLLM 0.32.0 y el ecosistema transformers. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los terminos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MoE; cuantizacion W4A16 |
| Parametros totales | 5.243.680.206 (dato real de safetensors; el nombre indica 26B-A4B del modelo base) |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base; no confirmado en la informacion) |
| Longitud de contexto | 131.072 tokens (max_model_len usado en la evaluacion) |
| Tipos de cuantizacion | W4A16 int4, group_size 32, simetrico; router, embeddings, vision tower y norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a los terminos de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base gemma-4-26B-A4B-it es un transformer multimodal con mezcla de expertos (MoE) que procesa texto e imagenes (pipeline image-text-to-text). La version cuantizada aplica AutoRound, un metodo de redondeo de pesos mediante descenso de gradiente con signo (paper arXiv:2309.05516), con 200 iteraciones de ajuste y 128 muestras de calibracion. El esquema es W4A16 con group_size 32 y simetria, y se excluyen de la cuantizacion el vision tower y el router (`--ignore_layers vision_tower,router`), que permanecen en BF16 junto con embeddings y normas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta publicacion es la propia cuantizacion: preservar en alta precision los componentes criticos (router y vision tower) mientras se comprimen los expertos y la atencion, lo que permite reducir el tamano del repositorio a 16,8 GB.

## Capacidades

- Generacion de texto conversacional (pipeline conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text), con vision tower preservado en BF16.
- Razonamiento multi-paso y modo thinking (la configuracion de evaluacion incluye `enable_thinking=False`, lo que sugiere que el modelo base soporta un modo thinking).
- Generacion de codigo y resolucion de problemas matematicos (evaluado en GSM8K).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un asistente multimodal en GPUs de consumo: la cuantizacion W4A16 reduce la huella a un repositorio de 16,8 GB, lo que permite servir el modelo en una sola GPU de 24 GB con vLLM y atencion FlashInfer.
- Analisis de documentos con imagenes: el vision tower en BF16 permite procesar capturas, diagramas o formularios junto con texto en un mismo prompt, adecuado para extraccion de informacion estructurada.
- Razonamiento matematico asistido: los resultados en GSM8K (94,69 en W4A16) lo hacen util para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en flujos de autocompletado o revision, aunque el soporte de tool calling no esta confirmado.
- Prototipado e investigacion: al ser una version cuantizada de un modelo grande, sirve para experimentar con arquitecturas MoE multimodales en hardware asequible.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir la degradacion de AutoRound frente a otros esquemas (GPTQ, AWQ) en modelos MoE multimodales.
- Servicio de chat con contexto largo: los 131.072 tokens de ventana permiten conversaciones multi-turno extensas o analisis de documentos largos.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16 frente a W4A16, con porcentaje de recuperacion):

| Benchmark | BF16 | W4A16 | Recuperacion |
|---|---:|---:|---:|
| PIQA | 72,58 | 73,67 | 101,50% |
| HellaSwag | 47,34 | 48,77 | 103,01% |
| MMLU | 46,44 | 48,08 | 103,53% |
| GSM8K | 95,30 | 94,69 | 99,36% |
| Media | 65,41 | 66,30 | 101,35% |

La cuantizacion mantiene o mejora ligeramente la mayoria de metricas, con una ligera caida en GSM8K (99,36% de recuperacion). No se han publicado resultados de benchmarks adicionales (HumanEval, MMMU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 16,8 GB en safetensors; con overhead de KV cache y activaciones se recomienda al menos 24 GB para inferencia con contexto moderado.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para uso en una sola GPU con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) con contexto reducido; en GPUs de 16 GB probablemente no por el vision tower y el KV cache.
- Opciones de despliegue: vLLM 0.32.0 (recomendado por el autor, con `--attention-backend FLASHINFER`, `--language-model-only` y `--dtype bfloat16`); transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion usa tensor_parallel_size=2, max_num_seqs=64 y max_num_batched_tokens=32768, lo que sugiere despliegue multi-GPU en el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-W4A16-RTN-AutoRound (este) | 26B totales / 4B activos | 131.072 | W4A16 int4 | Apache 2.0 (link a Gemma 4) | Hugging Face, 83 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | BF16 | Gemma 4 license | Hugging Face |
| Otras cuantizaciones de Gemma 4 MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas; no debe usarse como fuente de verdad sin verificacion.
- Riesgo de sesgos y contenido ofensivo heredado del modelo base y de sus datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- La cuantizacion W4A16 introduce una ligera perdida de calidad (99,36% de recuperacion en GSM8K), que puede acentuarse en tareas no evaluadas.
- La licencia declarada es Apache 2.0, pero el enlace apunta a los terminos de Gemma 4 de Google; es imprescindible revisar las condiciones reales antes de un uso comercial.
- El autor declara explicitamente que la licencia no constituye asesoramiento legal y no se responsabiliza del uso por terceros.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion propia.
- El soporte de tool calling y de agentes no esta confirmado.
- El despliegue requiere vLLM 0.32.0 y atencion FlashInfer; otras combinaciones pueden no funcionar.
- El modelo tiene solo 83 descargas y 0 likes, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/INCModel4/gemma-4-26B-A4B-it-W4A16-RTN-AutoRound
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
