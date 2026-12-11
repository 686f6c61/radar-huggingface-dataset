# MeTask-Rain/MetaDecision-31B-Rain

## Resumen

MetaDecision-31B-Rain es un adaptador LoRA de tipo PEFT publicado por MeTask-Rain sobre el modelo base `google/gemma-4-31B-it`, en su variante oficial de entrenamiento con cuantización (QAT) W4A16 de Google. El modelo está diseñado como servicio de decisión para JevBench, un entorno de evaluación de agentes, y se distribuye como dos piezas separadas que se cargan conjuntamente y no se fusionan: el checkpoint base cuantizado de Google y el adaptador LoRA entrenado por el autor. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la licencia de la familia Gemma 4 de Google.

La relevancia del modelo es doble. Por un lado, demuestra un patrón de despliegue poco habitual: adaptadores LoRA sobre checkpoints QAT W4A16 servidos con vLLM 0.31.0 y aplicados por petición, lo que permite mantener el peso base comprimido en 4 bits y el adaptador en mayor precisión. Por otro lado, su propósito es acotado y especializado (toma de decisiones dentro de un benchmark concreto), no un modelo de propósito general.

No hay información pública sobre el número de parámetros activos, la longitud de contexto efectiva tras el adaptador, los idiomas soportados ni los resultados de evaluación en JevBench. La model card es deliberadamente escueta y remite a los archivos de servicio y a un repositorio de GitHub para los detalles de datos y atribución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4) con adaptador LoRA sobre checkpoint QAT W4A16; no disponible el detalle de capas ni atención |
| Parametros totales | 31B (según denominación del modelo base `google/gemma-4-31B-it`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en W4A16 (QAT de Google, formato compressed-tensors); adaptador LoRA en PEFT (rango máximo 16 según `max_lora_rank=16` en vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors / compressed-tensors para el base; adaptador en formato PEFT (LoRA) |

## Arquitectura y entrenamiento

El modelo se compone de dos artefactos que se cargan juntos y nunca se fusionan. El primero es el checkpoint oficial `google/gemma-4-31B-it-qat-w4a16-ct` en la revisión `52f3f65bc7a02d555763bc923bd1d9094898219d`, copiado byte a byte. El segundo es un adaptador LoRA en formato PEFT entrenado por MeTask-Rain sobre `google/gemma-4-31B-it-qat-q4_0-unquantized` en la revisión `1e4d8beecacb8b7590c1d8bedd7335f687bf311f`. Ambos conjuntos de archivos corresponden al repositorio `MeTask-Rain/metask-jev-rain-31B-trained` y están fijados por SHA-256 en el `MODEL_MANIFEST.json` del código de servicio.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La única innovación técnica documentada es el esquema de despliegue: servir el base cuantizado en 4 bits con vLLM 0.31.0 y aplicar el adaptador LoRA en cada petición mediante `LoRARequest`, con `enable_lora=True` y `max_lora_rank=16`. Este patrón permite reutilizar un único checkpoint base pesado y cambiar el comportamiento por adaptador sin recargar el modelo.

## Capacidades

- Generación de texto orientada a toma de decisiones dentro del entorno JevBench.
- Aplicación de un adaptador LoRA específico por petición, lo que permite alternar comportamientos sin recargar el modelo base.
- Servicio mediante vLLM con soporte de LoRA dinámico.
- Capacidades heredadas del modelo base Gemma 4 31B (generación, razonamiento y código), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Servicio de decisión para JevBench: el modelo se emplea como componente de decisión dentro del benchmark, aplicando el adaptador LoRA en cada petición mediante vLLM. Es su propósito declarado y el escenario para el que fue entrenado.
- Evaluación de agentes en entornos controlados: al estar fijado por SHA-256 en el manifiesto del servicio, permite reproducir exactamente las decisiones de un agente en una evaluación, lo que resulta adecuado para benchmarks reproducibles.
- Despliegue multi-adaptador sobre un único base: al mantener el base W4A16 y cargar adaptadores por petición, se puede servir este comportamiento junto con otros adaptadores sobre el mismo Gemma 4 31B sin duplicar el peso base en memoria.
- Investigación en QAT y LoRA: el modelo sirve como caso de estudio de adaptadores LoRA entrenados sobre checkpoints QAT cuantizados, útil para estudiar la interacción entre cuantización de 4 bits y adaptación de bajo rango.
- Integración en pipelines de evaluación automatizada: el código de servicio y el manifiesto permiten integrar el modelo en un runner de evaluación que verifique la integridad de los pesos antes de ejecutar.
- Reproducción de experimentos: la fijación por revisión y hash de ambos artefactos facilita la replicación de resultados en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base está en W4A16 (4 bits por peso), por lo que un modelo de 31B requiere aproximadamente 16-18 GB solo para los pesos, más overhead de activaciones y KV cache. No se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un base de 31B en 4 bits encaja en GPUs de 24 GB o más, pero no se confirma.
- ¿Cabe en GPU de consumo? No confirmado. Un base de 31B en W4A16 podría caber en una RTX 4090 de 24 GB, pero el adaptador, el contexto y la KV cache pueden exceder esa cifra.
- Opciones de despliegue: vLLM 0.31.0 es el único soportado explícitamente según la model card, con `enable_lora=True` y `max_lora_rank=16`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MetaDecision-31B-Rain | 31B | no disponible | Apache 2.0 | safetensors + LoRA PEFT | Adaptador de decisión para JevBench sobre Gemma 4 31B QAT W4A16 |
| google/gemma-4-31B-it | 31B | no disponible | Licencia Gemma 4 | safetensors | Modelo base de propósito general |
| google/gemma-4-31B-it-qat-w4a16-ct | 31B | no disponible | Licencia Gemma 4 | compressed-tensors | Checkpoint QAT W4A16 oficial usado como base |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en JevBench; su comportamiento fuera de ese entorno no está documentado y no debería asumirse como un modelo de propósito general.
- No se documentan sesgos conocidos ni evaluación de alucinación; al ser un adaptador de decisión, los errores pueden manifestarse como decisiones incorrectas en el benchmark.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar la compatibilidad de ambas para uso comercial, especialmente por las condiciones de uso de la familia Gemma.
- El modelo requiere cargar dos artefactos (base y adaptador) y no debe fusionarse; un merge alteraría el comportamiento y rompería la verificación por SHA-256 del manifiesto.
- Dependencia estricta de vLLM 0.31.0 y del esquema de LoRA dinámico; otros runtimes no están soportados explícitamente.
- No hay información sobre idiomas soportados, longitud de contexto efectiva ni robustez multilingüe.
- Ausencia de benchmarks publicados impide validar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MeTask-Rain/MetaDecision-31B-Rain
- Repositorio del adaptador base: https://huggingface.co/MeTask-Rain/metask-jev-rain-31B-trained/tree/2feff076f07711fe2fefe7a6fdcedfe4132b773e
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Checkpoint QAT W4A16: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
- Checkpoint QAT Q4_0 sin cuantizar: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Repositorio GitHub del servicio: https://github.com/chenyuwang166-oss/MetaDecision-31B-Rain
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
