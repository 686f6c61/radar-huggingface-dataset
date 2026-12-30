# IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-NVFP4

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-NVFP4 es una version cuantizada en NVFP4 (esquema `compressed-tensors` W4A16) del modelo multimodal Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicado por IteraCompute. El modelo base parte de Qwen/Qwen3.5-9B y fusiona 16 especialistas de dominio (codigo, GUI, OCR, medicina, razonamiento, traduccion, comercio electronico e instrucciones multilingues) en una arquitectura unica `Qwen3_5ForConditionalGeneration` con 32 capas hibridas DeltaNet + atencion completa, codificador visual y cabeza MTP.

La aportacion principal de esta variante es la compresion: reduce el peso de 17,98 GiB en BF16 a 8,73 GiB (-51,5 %), lo que permite ejecutarla en una sola GPU consumer de 12-16 GB. La cuantizacion afecta solo a 200 matrices lineales del decodificador, mientras que el codificador visual, los 15 tensores MTP de decodificacion especulativa, las puertas recurrentes de Gated DeltaNet, los embeddings, `lm_head` y todas las normalizaciones se conservan en BF16 nativo.

Es relevante porque combina tres tendencias actuales: fusion de multiples especialistas en un solo modelo, cuantizacion FP4 de ultima generacion compatible con inferencia en AMD/NVIDIA de gamas variadas, y preservacion de componentes sensibles a precision (vision y decodificacion especulativa) para no degradar capacidades multimodales ni velocidad de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido DeltaNet (recurrente) + atencion completa, con codificador visual ViT y cabeza MTP; 32 capas |
| Parametros totales | No disponible (el autor indica que el recuento de parametros del modelo base no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (valor de `--max-model-len` recomendado en el quick start; no se declara maximo nativo en la informacion) |
| Tipos de cuantizacion | NVFP4 (W4A16, E2M1, grupo 16 con escala de bloque FP8 E4M3 y escala global FP32); matrices BF16 preservadas |
| Idiomas soportados | Ingles, chino, frances, tailandes y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en `compressed-tensors` (`nvfp4-pack-quantized`), 2 shards, 8,73 GiB (9,37 GB) |
| Pipeline | image-text-to-text (multimodal) |
| Tamano del repositorio | 9,4 GB |
| Modelo base | inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (revision `1a1982b9ded9c205fb7b44168044992ee32642ae`), derivado de Qwen/Qwen3.5-9B |
| Compatibilidad de runtime | vLLM >= 0.8.5, transformers >= 4.51.0, compressed-tensors; Marlin FP4 en Ampere/Ada/Hopper/Blackwell |

## Arquitectura y entrenamiento

El modelo base fusiona 16 especialistas de dominio sobre Qwen3.5-9B. La arquitectura resultante es un transformer hibrido con 32 capas que combinan Gated DeltaNet (recurrencia con estado lineal) y atencion completa, acompanado de un codificador visual de 27 bloques (`model.visual.*`) y una cabeza MTP para decodificacion especulativa con 15 tensores. El codificador visual procesa imagenes y las integra en el flujo de texto para tareas image-text-to-text.

La cuantizacion de IteraCompute convierte 200 matrices lineales del decodificador (3,62 GiB empaquetados) a NVFP4 con escalas de bloque de grupo 16 y escala global FP32, mientras mantiene en BF16 (5,11 GiB) las puertas de estado y convolucion de Gated DeltaNet (`A_log`, `conv1d`, `dt_bias`, `in_proj_a`, `in_proj_b`), el codificador visual, la cabeza MTP, los embeddings, `lm_head` y todas las normalizaciones. Las proyecciones hermanas (`gate_proj`/`up_proj`, `q/k/v_proj`, `in_proj_qkv`/`in_proj_z`) comparten escalas globales para ejecutar ejecucion Marlin FP4 sin advertencias. La calidad de reconstruccion medida alcanza un SQNR medio de 20,470 dB (minimo 20,44 dB, RMSE equivalente 9,47 %) sobre 1175 tensores de salida frente a la revision fijada del modelo base. No se dispone de informacion sobre los datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-step.
- Comprension de imagenes (OCR, descripcion, preguntas visuales) mediante el codificador visual preservado en BF16.
- Generacion de codigo y tareas de programacion, gracias a la fusion de especialistas de coding.
- Matematicas y razonamiento aritmetico.
- Traduccion y capacidades multilingues (ingles, chino, frances, tailandes).
- Tareas de dominio especializado: GUI, OCR, medicina, comercio electronico, instrucciones generales.
- Decodificacion especulativa habilitada por la cabeza MTP (15 tensores protegidos).
- Compatible con tool calling y agentes siempre que el modelo base lo sea (el modelo base no detalla estas capacidades en la informacion disponible).

## Casos de uso

- Atencion al cliente multimodal: integracion en un chatbot capaz de responder preguntas sobre capturas de pantalla o documentos escaneados, aprovechando el codificador visual y la ventana de 32K tokens para conversaciones largas multi-turno.
- Extraccion de informacion de documentos: pipelines de OCR y extraccion de campos sobre facturas y formularios, usando la combinacion de vision y razonamiento de dominio medico/comercial heredada de los 16 especialistas.
- Asistente de codigo en IDE: generacion y explicacion de codigo en produccion con un modelo de 9B en FP4 que cabe en una RTX 4070, ideal para despliegue local con vLLM y validacion de sintaxis.
- Traduccion multilingue en comercio electronico: traduccion de fichas de producto y descripciones entre ingles, chino, frances y tailandes con contexto visual para imagenes de catalogo.
- Automatizacion de agentes GUI: interpretacion de pantallas y generacion de acciones sobre interfaces, heredera del especialista GUI del modelo fusionado, con bajo coste de inferencia en GPU consumer.
- Analisis de imagenes medicas de baja criticidad: clasificacion y descripcion asistencial con GPU de 16 GB en entornos locales; el modelo base incorpora un especialista medico fusionado, pero no sustituye validacion clinica.
- Servicio de inferencia economico: despliegue con vLLM y `--gpu-memory-utilization 0.90` en una unica GPU de 12-16 GB, cubriendo multimodalidad y especulacion MTP en un solo servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` del modelo esta vacio (`results: []`) y no se ofrecen datos de MMLU, HumanEval, GSM8K ni otras metricas de calidad. El unico dato cuantitativo de la model card es la metrica interna de reconstruccion de pesos (SQNR medio 20,470 dB, RMSE 9,47 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto cuantizado ocupa 8,73 GiB; con activaciones y cache de contexto a 32K el requisito practico es de 12-16 GB en una sola GPU. La version BF16 original requiere 1x 24 GB.
- GPU recomendadas: RTX 4060 Ti 16G, RTX 4070, RTX 4080 para uso consumer; A100, H100 y Blackwell para produccion con Marlin FP4.
- Cabe en GPU consumer: si, en modelos de 12-16 GB con cuantizacion NVFP4.
- Opciones de despliegue: vLLM (recomendado por el autor, `vllm>=0.8.5` con `compressed-tensors`); la model card indica compatibilidad con Marlin FP4 en Ampere/Ada/Hopper/Blackwell. No se confirma soporte para llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP puede mejorar el throughput pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion disponible | Licencia | Estado |
|---|---|---|---|---|---|
| IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-NVFP4 | 9B (no verificado) | 32 768 tokens recomendado | NVFP4 W4A16 | Apache 2.0 | Publicado 2026-12-30 |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (BF16) | 9B | No disponible en la informacion | BF16 | Apache 2.0 | Version upstream |
| IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-MXFP4 | 9B | No disponible en la informacion | MXFP4 | Apache 2.0 | Variante MXFP4 del mismo autor |
| Qwen/Qwen3.5-9B (modelo base original) | 9B | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Modelo original de Alibaba |

La comparativa se limita a las variantes del mismo modelo y a su progenitor, ya que no hay datos de rendimiento publicados que permitan comparar con alternativas de otros autores.

## Limitaciones y advertencias

- No se han publicado benchmarks de calidad tras la cuantizacion; la unica metrica objetiva es el SQNR de reconstruccion (20,470 dB). Es recomendable evaluar en tareas concretas antes de usarlo en produccion.
- El recuento de parametros no esta verificado en la informacion de Hugging Face; inferir tamano, VRAM o rendimiento a partir de ese dato no es fiable.
- La cuantizacion W4A16 implica que los activos de las matrices cuantizadas se ejecutan en FP16/BF16; la velocidad puede depender del soporte de kernels Marlin FP4, no disponible en GPUs mas antiguas que Ampere.
- Riesgo de alucinacion inherente a modelos de 9B en tareas complejas de razonamiento y codigo; la fusion de 16 especialistas no garantiza rendimiento uniforme en todos los dominios.
- Sesgos conocidos: no se documentan en la model card; heredados de los datasets de entrenamiento de Qwen3.5-9B y de los 16 especialistas, sin informacion detallada.
- El soporte de tool calling y agentes depende del modelo base y no esta confirmado explicitamente para esta variante cuantizada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen3.5-9B e inclusionAI) y de los datasets de los especialistas fusionados.
- El modelo esta etiquetado como multilingue con soporte confirmado para ingles, chino, frances y tailandes; no se garantiza calidad en otros idiomas, entre ellos el castellano.
- Uso en entornos medicos: el modelo base incorpora un especialista medico, pero no es un dispositivo medico regulado; no debe usarse en decision clinica sin validacion profesional.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-NVFP4
- Modelo base upstream: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Modelo original Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante MXFP4: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-MXFP4
- Coleccion de cuantizaciones NVFP4/MXFP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/
- Producto IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/51_colab_uni_merge_qwen3_5_9b_domainmix_16in1_nvfp4_mxfp4.ipynb
