# jackhan-amd/gemma-4-26B-A4B-MXFP4

## Resumen

Gemma 4 26B-A4B-MXFP4 es una version cuantizada en formato MXFP4 del modelo base Gemma 4 26B-A4B de Google DeepMind, un transformer de arquitectura mixture-of-experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. La cuantizacion la ha realizado el usuario jackhan-amd utilizando AMD Quark sobre una GPU AMD Instinct MI355X, con un esquema weight-only de 4 bits por peso y escalas E8M0 en grupos de 32.

El modelo resultante ocupa 17,29 GB repartidos en dos shards de SafeTensors, lo que reduce el espacio de almacenamiento frente a los pesos originales en precision completa y facilita el despliegue en una unica GPU Instinct MI355X mediante vLLM con ROCm. La ventana de contexto configurada en el modelo es de 262.144 tokens, aunque el ejemplo de servicio del autor utiliza 131.072 tokens.

Su relevancia actual radica en que demuestra un flujo de cuantizacion MXFP4 reproducible (formato abierto de OCP) para modelos MoE de gran tamano sobre hardware AMD, con el objetivo de servir inferencia de texto de alta eficiencia en una sola aceleradora. Se trata de un artefacto derivado del modelo base pretrained, sin fine-tuning conversacional ni evaluacion de precision publicada todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 30 capas decoder |
| Parametros totales | 26B (segun model card); 14.119.310.926 segun metadatos del Hub |
| Parametros activos | Aproximadamente 4B por token |
| Longitud de contexto | 262.144 tokens en config; 131.072 en ejemplo de servicio |
| Tipos de cuantizacion | MXFP4 weight-only (grupos de 32 pesos, escalas E8M0); KV cache FP8 E4M3 en el ejemplo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (2 shards, 17,29 GB) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B-A4B es un transformer de tipo mixture-of-experts con 30 capas decoder y enrutamiento de expertos por token. La cuantizacion aplicada en esta release actua sobre las proyecciones MLP de texto, incluyendo los expertos enrutados de las 30 capas, y mantiene en precision original las proyecciones de atencion, el router de expertos, los componentes de vision y la cabeza de salida. El esquema MXFP4 utiliza bloques de 32 pesos con escalas E8M0, sin dataset de calibracion, delegando la precision de activaciones y de KV cache al runtime de servicio.

No se dispone de informacion detallada sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La validacion del export comprobo los pesos empaquetados de expertos y los tensores de escala en las 30 capas de expertos enrutados, y se verifico la descarga del artefacto publicado. La validacion de rendimiento en servicio y con AgentX estaba en curso en el momento de la publicacion, y la precision y el comportamiento multimodal de esta version cuantizada aun no se han evaluado.

## Capacidades

- Generacion de texto y completado de prompts, al tratarse de un modelo base pretrained.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4, aunque no se han publicado evaluaciones especificas para esta cuantizacion.
- Capacidades multimodales (componentes de vision) presentes en la arquitectura, ya que los pesos de vision se mantienen en precision original, pero sin evaluacion publicada en esta release.
- Soporte de contexto largo: hasta 262.144 tokens en configuracion, con 131.072 tokens en el ejemplo de servicio.
- No incluye plantilla de chat por defecto; para uso conversacional debe proporcionarse una plantilla compatible explicitamente.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Completado de texto en produccion: el modelo puede servir como endpoint de `/v1/completions` mediante vLLM sobre ROCm, con `--enable-prefix-caching` para reutilizar prefijos comunes y reducir computo en cargas con prompts repetidos.
- Procesamiento de documentos largos: con hasta 262.144 tokens de contexto configurados, es adecuado para tareas de resumen, extraccion o analisis sobre documentos extensos en una sola pasada, aunque el ejemplo de servicio limita a 131.072 tokens.
- Despliegue en una unica GPU AMD Instinct MI355X: el tamano de 17,29 GB y el esquema MXFP4 permiten servir el modelo con `--tensor-parallel-size 1` y `--gpu-memory-utilization 0.90`, simplificando la infraestructura frente a modelos densos equivalentes.
- Evaluacion de cuantizacion MXFP4 en pipelines de investigacion: sirve como referencia reproducible para comparar precision y latencia entre pesos originales y MXFP4 en arquitecturas MoE.
- Integracion en flujos de generacion aumentada por recuperacion (RAG): el contexto largo y el soporte de prefix caching en vLLM favorecen escenarios donde se inyectan muchos fragmentos recuperados en cada consulta.
- Base para fine-tuning o adaptacion posterior: al estar bajo licencia Apache 2.0 y en formato SafeTensors, puede cargarse en frameworks de entrenamiento para tareas especificas, siempre que se valide primero la precision tras la cuantizacion.
- Servicio de inferencia con KV cache en FP8 E4M3: el ejemplo del autor configura `--kv-cache-dtype fp8_e4m3`, lo que reduce el consumo de memoria de la cache y permite mayor numero de secuencias concurrentes (`--max-num-seqs 64`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la validacion de rendimiento en servicio y con AgentX estaba en progreso, y que la precision y el comportamiento multimodal de esta release cuantizada aun no se han evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 17,29 GB en MXFP4; con KV cache FP8 E4M3, prefijo cacheado y `--gpu-memory-utilization 0.90`, el ejemplo del autor esta pensado para una unica AMD Instinct MI355X.
- GPU recomendadas: AMD Instinct MI355X (hardware usado para la cuantizacion y el ejemplo de servicio). No se proporcionan recomendaciones para otras GPU.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el ejemplo de servicio esta orientado a ROCm y AITER en Linux con Docker.
- Opciones de despliegue: vLLM 0.35.0 sobre ROCm 10.1 con AITER 0.1.33 (imagen `hanjack/vllm-rocm:v0.35.0-aiter0.1.33`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jackhan-amd/gemma-4-26B-A4B-MXFP4 | 26B totales / ~4B activos | 262.144 (config) | MXFP4 weight-only | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B | 26B totales / ~4B activos | No disponible en la informacion | Pesos originales | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Es un modelo base pretrained sin plantilla de chat; aplicar una plantilla cambia la forma en que el modelo interpreta el prompt y los pesos conservan el comportamiento de modelo base.
- La precision tras la cuantizacion MXFP4 no ha sido evaluada; puede degradarse respecto al modelo original, especialmente en tareas sensibles a precision numerica.
- El comportamiento multimodal no ha sido evaluado en esta release, aunque los componentes de vision se mantienen en precision original.
- La validacion de rendimiento en servicio y con AgentX estaba en curso, por lo que no hay garantias publicadas de latencia o throughput.
- Riesgo de alucinacion inherente a modelos de lenguaje generativos; no se han publicado evaluaciones de fidelidad para esta version.
- Sesgos conocidos: no disponible en la informacion proporcionada; deben consultarse las limitaciones del modelo base Gemma 4.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base original de Google DeepMind.
- El ejemplo de servicio depende de ROCm, AITER y una imagen Docker concreta; la portabilidad a otros runtimes no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/jackhan-amd/gemma-4-26B-A4B-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Pesos base fijados (commit): https://huggingface.co/google/gemma-4-26B-A4B/tree/24548b62aa021d562695c04aaf7758a1ea47990b
- Codigo de Quark: https://github.com/amd/Quark/tree/ea877394e1c2427d7a47184eba9db417274b8169
- Documentacion de cuantizacion file-to-file de Quark: https://quark.docs.amd.com/latest/pytorch/file2file_quantization.html
