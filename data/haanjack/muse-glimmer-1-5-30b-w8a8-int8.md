# haanjack/Muse-Glimmer-1.5-30B-W8A8-INT8

## Resumen

Muse Glimmer 1.5 30B W8A8 INT8 es una conversión no oficial a 8 bits (pesos y activaciones) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` de Meta, publicada por el usuario haanjack. El checkpoint está pensado para servir con vLLM (0.36.0 o superior, o la imagen `vllm/vllm-openai:muse-glimmer-15`) y usa el formato `compressed-tensors` `int-quantized` con cuantización simétrica por canal de pesos y activaciones dinámicas, lo que permite ejecutar inferencia INT8 sobre tensor cores en GPUs Ampere sin soporte nativo de FP4.

El modelo subyacente es un modelo de 30B parámetros (29.776.626.688 parámetros reportados en los metadatos del Hub) con torre de visión, soporta entrada de imagen y texto (`image-text-to-text`) y trabaja con contexto muy largo, hasta 262.144 tokens según la configuración de despliegue documentada. Su rasgo diferencial es que el modo de razonamiento está siempre activado y se controla mediante el parámetro `reasoning_effort` (low, medium, high, xhigh).

La relevancia de esta ficha es práctica: el autor publica mediciones reales en dos RTX 3090 que muestran que el checkpoint W8A8 ofrece una calidad equivalente (dentro del ruido) al NVFP4 oficial de Meta, con un prefilling entre 1,3 y 1,8 veces más rápido gracias a los tensor cores INT8, pero con decodificación más lenta y aproximadamente 3,6 veces menos capacidad de KV cache, porque los pesos ocupan el doble de memoria por tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje de 52 capas con atención y MLP, más torre de visión). No se detalla si es MoE; los ficheros cuantizados abarcan 416 capas lineales del lenguaje |
| Parametros totales | 29.776.626.688 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (según ejemplo de despliegue con `--max-model-len 262144`) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones a 8 bits) en formato `compressed-tensors` `int-quantized`; referencia también a NVFP4 (W4A16) como comparativa |
| Idiomas soportados | no disponible (el modelo card está redactado en coreano e inglés; las capacidades multilingües no se detallan) |
| Licencia | Apache 2.0, con `USAGE_POLICY.md` del modelo original |
| Formato de pesos | safetensors (1.852 tensores, ~32,0 GiB; repo de 34,4 GB) |

## Arquitectura y entrenamiento

El checkpoint es una conversión, no un entrenamiento. Se ha aplicado cuantización round-to-nearest (RTN) sin datos de calibración sobre 416 capas lineales del modelo de lenguaje de 52 capas (`self_attn.{q,k,v,o,gate}_proj` y `mlp.{gate,up,down}_proj`), en INT8 simétrico por canal con escalas BF16 de forma `[N, 1]`. Se mantienen en BF16 la torre de visión, el adaptador y proyector de visión, `lm_head` y `embed_tokens`. El error relativo de pesos (norma de Frobenius) tiene una media del 1,12 % y un máximo del 2,76 %. El paquete `QUANTIZATION.json` incluido registra el commit original, el hash de la herramienta y los errores.

Los nombres, dtypes y formas de los tensores coinciden con la conversión de referencia publicada como `amd/Muse-Glimmer-30B-w8a8-llmcompressor`. No hay información detallada sobre los datos de entrenamiento originales de Muse Glimmer 1.5 (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación disponible. Lo que sí se documenta es que el modelo viene con razonamiento activado de forma permanente y que el esfuerzo de razonamiento se ajusta por petición o por configuración del servidor, con una recomendación de muestreo de temperature 1.0, top_p 0.95 y top_k 64.

## Capacidades

- Generación de texto conversacional multi-turno con entrada multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento en modo siempre activado, controlable con `reasoning_effort` en cuatro niveles: `low`, `medium`, `high` y `xhigh` (por defecto).
- Tool calling y function calling: el ejemplo de despliegue activa `--enable-auto-tool-choice` con los parsers `muse_glimmer` para tool-call y reasoning. En las mediciones, el modelo completes 3 de 3 idas y vueltas de llamada a herramientas.
- Contexto largo de hasta 256K tokens, con tareas de contexto largo evaluadas (2 de 2 en la suite del autor).
- Tareas de código: corrección de código (10 de 10 en la suite) y revisión de código (9 de 10).
- Recuperación de información en contexto largo (100 de 120 en la prueba de recall con presupuesto de 720 tokens).
- Modo de razonamiento desactivable por petición con `chat_template_kwargs: {"no_think": true}`, recomendado para esquemas JSON estrictos con presupuestos muy pequeños (20-120 tokens).
- Capacidades multilingües: no disponible (no se detallan en la documentación).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262K tokens de ventana, lo que permite mantener historial extenso y documentos adjuntos en la misma sesión; el parser de tool calling de vLLM permite conectarlo a sistemas de tickets o CRM.
- Agentes de código en CI/CD: con 10 de 10 en la suite de reparación de código y llamada a herramientas funcionando, se puede integrar en pipelines que diagnostiquen fallos de tests y propongan parches programáticos mediante function calling.
- Procesamiento de documentos con imágenes: al ser `image-text-to-text` y mantener la torre de visión en BF16, sirve para extraer datos de capturas, diagramas o formularios escaneados combinados con preguntas textuales largas.
- Análisis de bases de código grandes: el contexto de 256K tokens permite cargar módulos completos y hacer preguntas cruzadas; las mediciones muestran 2 de 2 en la prueba de contexto largo del autor.
- Razonamiento con presupuesto ajustable en entornos con SLA: para peticiones de baja latencia se puede fijar `reasoning_strength: 1` a nivel de servidor o usar `reasoning_effort: low` por petición, manteniendo el modo de razonamiento pero acotando la latencia.
- Despliegue en infraestructura Ampere sin FP4: en RTX 3090 (SM86) el modelo NVFP4 oficial cae a kernels Marlin W4A16; esta conversión W8A8 ejecuta INT8 real en tensor cores y acelera el prefilling entre 1,3 y 1,8 veces en prompts largos, lo que la hace útil para escenarios de prompts masivos donde el coste dominante es el prefill.
- Extracción estructurada con JSON: usando `no_think: true` para peticiones de esquema estricto con presupuesto corto, el modelo evita respuestas vacías y devuelve estructuras válidas.

## Benchmarks y rendimiento

Mediciones del autor en dos RTX 3090 (tensor paralelo 2), vLLM 0.36.0rc1 con `--max-model-len 262144 --max-num-seqs 4 --gpu-memory-utilization 0.90`, sin drafter (sin decodificación especulativa). La tabla compara con Gemma 4 26B A4B INT8 (configuración de producción) y con el checkpoint NVFP4 de Meta ejecutado como W4A16 por falta de FP4 en SM86.

| Métrica | Gemma 4 26B A4B INT8 | Muse 1.5 NVFP4 (W4A16) | Muse 1.5 W8A8 |
|---|---|---|---|
| Peso por tarjeta | - | 8,5 GiB | 16,6 GiB |
| Capacidad de KV cache | - | 1.365.705 tokens | 378.611 tokens |
| Peticiones concurrentes de 256K | - | 5,2 | 1,4 |
| Primer token, prompt de 16K | 2,0 s | 8,1 s | 4,5 s |
| Primer token, prompt de 64K | 16,6 s | 36,5 s | 21,6 s |
| Primer token, prompt de 256K | 203 s | 201 s | 142 s |
| Reenvío del mismo prompt de 64K | 16,7 s | 0,2 s | 0,2 s |
| Decodificación con 1 concurrente | 199 tok/s | 68 tok/s | 42 tok/s |
| Decodificación con 4 concurrentes (total) | 597 tok/s | 261 tok/s | 166 tok/s |
| p95 de llamada corta (límite 300 tokens) | 0,38 s | 1,91 s | 3,26 s |
| Recall de 120 preguntas (rescore semántico) | 93 | 97 | 100 |
| Corrección de código 10, revisión 10, contexto largo 2 | 10, 9, 0 | 10, 9, 2 | 10, 9, 2 |
| Ida y vuelta de tool calling (3 casos) | 1 | 3 | 3 |

Conclusiones del autor: la calidad del W8A8 es equivalente a la del NVFP4 de Meta dentro del ruido de estas suites pequeñas; el prefilling es de 1,3 a 1,8 veces más rápido por los tensor cores INT8; la decodificación es aproximadamente 1,6 veces más lenta por flujo y la KV cache disponible es unas 3,6 veces menor, porque los pesos consumen el doble de memoria por tarjeta. Las tres filas de exactitud tienen pocos casos, por lo que las diferencias no deben leerse como un ranking. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos del checkpoint: aproximadamente 32,0 GiB en total (1.852 tensores), unos 16,6 GiB por tarjeta con tensor paralelo 2, como se midió en las pruebas.
- Configuración validada: dos RTX 3090 (24 GiB cada una) en tensor paralelo 2. La torre de visión y el resto de componentes BF16 deben caber adicionalmente en memoria.
- En dos tarjetas de 24 GiB el margen para KV cache es reducido: 378.611 tokens en la medición, con 1,4 peticiones concurrentes de 256K. Para mayor concurrencia y contexto largo simultáneos, el autor recomienda el checkpoint NVFP4 de Meta, que deja más KV cache.
- GPUs Ampere (SM86) usan la ruta de tensor cores INT8; el mismo checkpoint funciona en Hopper y Blackwell. En hardware con FP8 nativo esta opción no ofrece la misma ventaja frente a FP8/NVFP4.
- Opciones de despliegue: vLLM 0.36.0 o superior o la imagen `vllm/vllm-openai:muse-glimmer-15`, con `--served-model-name`, `--tensor-parallel-size 2`, `--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer`, `--reasoning-parser muse_glimmer` y `--generation-config auto`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput medidos: decodificación de 42 tok/s con un flujo y 166 tok/s con cuatro flujos en las dos RTX 3090; p95 de llamadas cortas de 3,26 s; primer token de 4,5 s para prompt de 16K y 142 s para 256K. No hay mediciones en A100, H100 ni otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad | Notas de rendimiento (mediciones del autor) |
|---|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B W8A8 INT8 (este) | 29,78B | hasta 262.144 | compressed-tensors INT8 W8A8, safetensors | Apache 2.0 | Hugging Face, conversión no oficial de haanjack | 16,6 GiB/tarjeta, 42 tok/s decodificación 1 flujo, prefill 16K en 4,5 s |
| Muse Glimmer 1.5 30B NVFP4 (Meta) | 29,78B | hasta 262.144 (según medición) | NVFP4; en SM86 se ejecuta como W4A16 con Marlin | Apache 2.0 | Checkpoint oficial de Meta | 8,5 GiB/tarjeta, 68 tok/s decodificación 1 flujo, prefill 16K en 8,1 s, KV cache 1.365.705 tokens |
| Muse-Glimmer-30B-w8a8 (AMD, LLM Compressor) | 29,78B | no disponible | W8A8, misma estructura de tensores que esta conversión | no disponible en la información | Hugging Face (amd/Muse-Glimmer-30B-w8a8-llmcompressor) | Sin mediciones publicadas en esta información |
| Gemma 4 26B A4B INT8 | 26B (denominación A4B) | no disponible | INT8 | no disponible en la información | Usado como referencia en producción por el autor | 199 tok/s decodificación 1 flujo, 597 tok/s con 4 flujos, prefill 16K en 2,0 s, recall 93/120 |

## Limitaciones y advertencias

- Es una conversión no oficial: no procede de Meta y la ficha del repositorio lo indica explícitamente. Para producción conviene justificar la procedencia y el hash del commit original registrado en `QUANTIZATION.json`.
- La cuantización se ha hecho sin calibración (RTN), con error relativo máximo de pesos del 2,76 %. En tareas muy sensibles a la precisión numérica (matemáticas exactas, código de bajo nivel) conviene validar contra el checkpoint BF16 o NVFP4 antes de adoptarla.
- El razonamiento está siempre activado por defecto y con nivel `xhigh`: las respuestas consumen tokens de razonamiento, que deben contarse dentro de `max_tokens`. Con presupuestos pequeños puede devolver respuestas vacías si no se usa `no_think: true` para esquemas JSON estrictos.
- No debe usarse `no_think: true` en generación abierta ni en llamadas a herramientas: la documentación advierte de que en esos casos empeora el comportamiento.
- Memoria: 16,6 GiB por tarjeta deja muy poco margen para KV cache en dos GPUs de 24 GiB (378.611 tokens frente a 1,3 millones con NVFP4). Con cargas de contexto largo y alta concurrencia simultáneos, el checkpoint W4A16/NVFP4 es preferible.
- La decodificación es alrededor de 1,6 veces más lenta por flujo que la del checkpoint NVFP4 en las mediciones; el beneficio está en el prefill, no en el streaming interactivo.
- Las pruebas de exactitud son suites pequeñas (120 preguntas de recall, 10 de corrección de código, 10 de revisión, 2 de contexto largo) y el propio autor pide no leerlas como un ranking.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada; ha de evaluarse en el dominio de uso.
- Idiomas soportados: no disponible. La documentación está en coreano e inglés y no se detallan coberturas lingüísticas.
- Licencia Apache 2.0 con `USAGE_POLICY.md` del modelo original: las restricciones de uso de Meta se mantienen y deben revisarse antes de un despliegue comercial.
- El repo no registra descargas ni likes y la librería declarada es vLLM; no hay constancia de compatibilidad con otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/haanjack/Muse-Glimmer-1.5-30B-W8A8-INT8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Conversión de referencia AMD: https://huggingface.co/amd/Muse-Glimmer-30B-w8a8-llmcompressor
- Imagen de vLLM mencionada en la documentación: `vllm/vllm-openai:muse-glimmer-15`
- Política de uso del modelo original: `USAGE_POLICY.md` en el repositorio del modelo base
- Commit del modelo base citado en la ficha: `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`
