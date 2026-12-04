# jackhan-amd/Hy-MT2-7B-MXFP4

## Resumen

Hy-MT2-7B-MXFP4 es una cuantización experimental del modelo de traducción tencent/Hy-MT2-7B, publicada por el usuario jackhan-amd. El checkpoint aplica cuantización OCP MXFP4 (W4A4) sobre los pesos lineales del modelo original mediante AMD Quark 0.12.post1, reduciendo el tamaño de los safetensors de aproximadamente 16,06 GB a 5,81 GB. El modelo base es un transformer denso de la familia Hunyuan (arquitectura `hunyuan_v1_dense`) orientado a traducción automática, con licencia Apache 2.0.

La relevancia de esta ficha radica en que demuestra un flujo de cuantización de 4 bits nativo para hardware AMD Instinct (ROCm) con vLLM, incluyendo un parche de compatibilidad para el kernel AITER MXFP4. No obstante, se trata de un artefacto experimental: el propio autor advierte que la suite de validación es pequeña (18 casos construidos) y no constituye una evaluación de calidad de traducción ni una garantía de contexto largo.

El checkpoint conserva en precisión original embeddings, cabeza de salida, módulos de visión, normas, convoluciones y estado recurrente, por lo que es un checkpoint de precisión mixta y no todos los tensores son de 4 bits. El número de parámetros reportado en safetensors es de 4.539.879.424, muy inferior al que sugiere el nombre "7B", lo que probablemente refleja que el conteo corresponde a los tensores efectivamente almacenados tras la cuantización y no al total del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 4.539.879.424 (conteo de safetensors del checkpoint cuantizado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el autor solo validó 4096 tokens en pruebas) |
| Tipos de cuantizacion | MXFP4 (W4A4), grupos de 32, round-to-nearest; precisión mixta |
| Idiomas soportados | no disponible (el modelo base es de traducción multilingüe; el autor probó casos con valores JSON solo en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT2-7B emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de la familia Hunyuan de Tencent orientado a traducción. La model card del checkpoint cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la model card upstream, que no se incluye en la información disponible.

La innovación técnica de este checkpoint es la cuantización MXFP4: 224 pesos lineales fueron cuantizados con AMD Quark 0.12.post1 usando round-to-nearest, sin calibración, AWQ ni GPTQ, con activaciones de entrada MXFP4 dinámicas (W4A4). Los tensores preservados se verificaron byte a byte. El autor incluye un `runtime_patch.py` que corrige una incompatibilidad del kernel AITER MXFP4 de vLLM: el kernel asume entrada 2D mientras que el backend de Transformers de Hy pasa tensores 3D; el parche aplana las dimensiones iniciales antes del mismo GEMM nativo y restaura la forma de salida, sin cambiar la precisión ni sustituir por una ruta emulada.

## Capacidades

- Traducción automática: es la tarea principal del modelo base (`pipeline_tag: translation`).
- Generación de texto condicionada por plantilla de chat del tokenizador.
- Salida estructurada en JSON: el autor validó sintaxis, claves, recuento y preservación de placeholders en 18 casos construidos.
- Modo de razonamiento opcional: la model card menciona que las peticiones de traducción del índice usan `enable_thinking=false`, lo que implica soporte de etiquetas think en el modelo base.
- Capacidades multilingües: presumibles por el modelo base de traducción, aunque no se enumeran idiomas en la información disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión: el checkpoint conserva módulos de visión en precisión original, pero no se documenta su uso en esta model card.

## Casos de uso

- Traducción por lotes en infraestructura AMD: el checkpoint está validado en AMD Instinct MI355X con vLLM y ROCm, por lo que encaja en pipelines de traducción desplegados sobre aceleradores AMD donde se busca reducir huella de memoria.
- Servicio de traducción con salida JSON: útil para integraciones que requieren respuestas estructuradas con claves y placeholders preservados, como localización de interfaces o gestión de contenidos.
- Reducción de coste de VRAM en despliegues de traducción: al pasar de ~16 GB a ~5,8 GB de pesos, permite servir el modelo en GPUs con menos memoria que las necesarias para BF16.
- Prototipado e investigación en cuantización de 4 bits: sirve como referencia reproducible de un flujo Quark MXFP4 con parche de compatibilidad para vLLM sobre ROCm.
- Evaluación comparativa BF16 frente a MXFP4: el autor reporta mediciones de throughput (C1: 289,1 vs 447,1 tokens/s; C8: 979,0 vs 1603,1 tokens/s) que pueden usarse como punto de partida para pruebas propias.
- Traducción con contexto moderado: para documentos o conversaciones que quepan en 4096 tokens, el límite validado por el autor, aunque el contexto máximo upstream no se verificó.
- Generación con decodificación determinista: los smoke tests usaron greedy (`temperature=0`, seed 42, hasta 1024 tokens de salida), adecuado para pruebas de regresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) en la información disponible. El autor solo reporta mediciones de throughput y una validación de humo:

| Metrica | BF16 | MXFP4 | Ratio |
|---|---:|---:|---:|
| Throughput C1 (tokens/s de salida reales) | 289,1 | 447,1 | 1,55x |
| Throughput C8 (tokens/s de salida reales) | 979,0 | 1603,1 | 1,64x |
| Salidas greedy idénticas tras round-trip | — | 15/18 | — |
| Sintaxis/claves/recuento/placeholders JSON correctos | — | True | — |

Estas cifras son medianas de dos observaciones cortas tras warmup, con longitudes de salida reales y EOS, y no establecen una aceleración general ni un SLA de producción. La reproducibilidad exacta no está certificada: tres variantes de redacción quedaron sin explicar pese a pesos idénticos.

## Requisitos de hardware

- VRAM estimada para inferencia: los safetensors cuantizados ocupan 5.808.268.696 bytes (~5,8 GB); con overhead de runtime y caché KV para 4096 tokens, se puede estimar un consumo superior a 8-10 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: AMD Instinct MI355X es la única plataforma validada explícitamente (TP1, vLLM 0.33.0+rocm100, Torch 2.13.0+rocm10.0.0, Transformers 5.20.2).
- GPU de consumo: no disponible; no se documenta compatibilidad con GPUs consumer AMD o NVIDIA.
- Opciones de despliegue: vLLM sobre ROCm con la imagen fijada `docker.io/vllm/vllm-openai-rocm@sha256:4fcd39b7...` más `runtime_patch.py`, y `VLLM_ROCM_USE_AITER=1`. No se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; C1 447,1 tokens/s y C8 1603,1 tokens/s en MI355X con MXFP4.
- Configuración de servicio probada: `--max-model-len 4096 --max-num-batched-tokens 8192 --max-num-seqs 16 --gpu-memory-utilization 0.80 --enable-prefix-caching --enable-chunked-prefill`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jackhan-amd/Hy-MT2-7B-MXFP4 | 4.539.879.424 (safetensors) | no disponible (validado a 4096) | MXFP4 W4A4 | Apache 2.0 | Hugging Face, 31 descargas |
| tencent/Hy-MT2-7B (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor lo etiqueta como tal y advierte que MXFP4 puede cambiar la redacción y el significado de las traducciones.
- Validación insuficiente: la suite de 18 casos construidos no es un benchmark de calidad de traducción, ni una evaluación humana, ni una garantía de contexto largo, ni una prueba de precisión sin cambios.
- Determinismo no certificado: solo 15 de 18 salidas greedy coincidieron exactamente tras el round-trip de descarga; tres variantes de redacción quedaron sin explicar.
- Contexto no validado: el máximo upstream no se comprobó; las pruebas se limitaron a 4096 tokens.
- Dependencia de un parche de runtime: requiere `runtime_patch.py` sobre la imagen fijada de vLLM ROCm; el autor aclara que es una corrección de compatibilidad, no una optimización de rendimiento demostrada.
- Precisión mixta: no todos los tensores son de 4 bits; embeddings, cabeza de salida, módulos de visión, normas, convoluciones y estado recurrente conservan precisión original.
- Sesgos y alucinaciones: no documentados en la información disponible; deben evaluarse con datos representativos antes de desplegar.
- Idiomas: no se enumeran en la model card; la cobertura multilingüe debe verificarse empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de licencia y atribución al modelo base.
- Trazabilidad de rendimiento: TraceLens detectó que la grabación de grafos estaba subregistrada, por lo que no se hacen afirmaciones de cuello de botella por capa ni de eficiencia.

## Enlaces

- Checkpoint cuantizado: https://huggingface.co/jackhan-amd/Hy-MT2-7B-MXFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT2-7B/tree/125aa8a93ef1467be31637a92d434fe3fb78e15f
- Imagen de runtime fijada: `docker.io/vllm/vllm-openai-rocm@sha256:4fcd39b758b660c4e9c345c021e2ea8f0ccdb31e3c32507d676cc3005ae83fba`
- Parche de compatibilidad: `runtime_patch.py` (incluido en el repositorio del checkpoint)
- Informes de validación citados: `quantization_report.json`, `validation_results.json`, `validation_smoke.json`
- AMD Quark: no se proporciona URL en la información disponible
- Paper, blog o demo adicionales: no disponible
