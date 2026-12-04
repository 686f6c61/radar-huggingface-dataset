# atakans/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una compilacion cuantizada en NVFP4 del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y adaptado aqui por el usuario atakans mediante NVIDIA ModelOpt 0.48. El modelo base es un transformer causal con codificador de vision de arquitectura MoE (mixture of experts), con 35B parametros totales y 3B activos por token, al que se anaden una tabla de embeddings n-gram de 20B parametros y una capa MTP (multi-token prediction) de 2B. El contexto nativo alcanza 1.048.576 tokens.

El proposito de esta version es reducir el peso en disco y los requisitos de memoria del modelo original: pasa de 114 GB en BF16 a 36 GB, manteniendo en BF16 todos los componentes sensibles (atencion, routers, expertos compartidos, embeddings, codificador de vision y capa MTP) y cuantizando unicamente a NVFP4 los 256 expertos enrutados y la tabla n-gram. Esta pensada para desplegarse en hardware Blackwell de consumo profesional y en estaciones DGX Spark (GB10).

La relevancia actual radica en que permite ejecutar un modelo de casi 40.000 millones de parametros con contexto de un millon de tokens en una sola GPU de 96 GB o en un dispositivo de 128 GB unificado, algo inviable con los pesos originales. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision y MoE; 40 capas en el patron 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Parametros totales | 39.858.509.680 (≈39,9B, segun safetensors) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escala FP8 E4M3 por cada 16 valores) en expertos enrutados y tabla n-gram; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 37,9 GB |

## Arquitectura y entrenamiento

El modelo base combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un esquema hibrido por capas, intercalando bloques MoE. Cada bloque MoE dispone de 256 expertos, de los que se activan 8 enrutados mas 1 compartido por token, lo que explica la relacion entre 35B parametros totales y 3B activos. Incorpora residuales con compuerta de cuatro ramas, una tabla de embeddings n-gram (PLE) de 20B parametros en la capa 2 y una capa MTP de 2B que actua como borrador para decodificacion especulativa.

Esta compilacion concreta no reentrena el modelo: parte de los pesos BF16 de Qwen/Qwen4-35B-A3B (commit 849378c) y aplica cuantizacion con NVIDIA ModelOpt 0.48.0 sobre transformers 5.26.0 y PyTorch 2.14.1 (CUDA 13.0). La calibracion se realizo con 512 muestras de 2.048 tokens, renderizadas con la plantilla de chat del modelo, procedentes de seis conjuntos post-entrenamiento de NVIDIA (ciencia, programacion competitiva, agentes, matematicas, SWE y multilingue), correspondientes al mix `nemotron-post-training-v3` sin su conjunto de instrucciones conversacionales. El proceso duro 57 minutos en 2× NVIDIA RTX PRO 6000 Blackwell. Los expertos enrutados usan W4A4 (pesos y activaciones FP4), mientras que la tabla n-gram se cuantiza solo en pesos (sin calibracion, al ser una busqueda sin activaciones) y cada proyeccion gate/up de un experto comparte una escala global, como esperan los kernels MoE fusionados.

## Capacidades

- Generacion de texto, razonamiento y matematicas, con modo de razonamiento activado por defecto (`reasoning_effort="high"`), niveles `xhigh`, `high`, `low` y `off`, y etiquetas think en la plantilla de chat.
- Comprension de imagenes: el pipeline declarado es image-text-to-text y conserva el codificador de vision intacto en BF16.
- Generacion de codigo y tareas de ingenieria de software, incluidas en el conjunto de calibracion.
- Razonamiento agentico multi-paso y uso de herramientas, segun los conjuntos agenticos empleados en la calibracion.
- Capacidades multilingues (el mix de calibracion incluye un conjunto multilingue).
- Decodificacion especulativa nativa mediante la capa MTP conservada en BF16.
- Contexto ultra-largo de hasta 1.048.576 tokens, apto para documentos extensos y conversaciones multi-turno prolongadas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la imagen `vllm/vllm-openai:qwen4`.

## Casos de uso

- Analisis de repositorios completos: con un millon de tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y responder preguntas de arquitectura o dependencias sin trocear el contenido.
- Agentes de ingenieria de software: integrado en pipelines de CI/CD mediante tool calling para leer errores de compilacion, proponer parches y ejecutar pruebas en bucle, aprovechando el razonamiento multi-paso.
- Atencion al cliente con historial largo: gestiona conversaciones multi-turno de decenas de miles de tokens conservando el contexto de la cuenta, con modo de razonamiento desactivable para reducir latencia.
- Procesamiento de documentos con imagenes: al conservar el codificador de vision, puede extraer y razonar sobre tablas, diagramas y formularios escaneados junto con el texto asociado.
- Despliegue en estacion de trabajo DGX Spark (GB10): su tamano de 36 GB permite ejecutarlo en un dispositivo de memoria unificada de 128 GB, adecuado para prototipado local de agentes y asistentes de codigo.
- Investigacion en matematicas y programacion competitiva: el conjunto de calibracion incluye dominios especificos, y el modo `xhigh` permite forzar cadenas de razonamiento mas largas en problemas complejos.
- Servicio de inferencia con vLLM: la imagen `vllm/vllm-openai:qwen4` y la compatibilidad con endpoints permiten exponerlo como API compatible con OpenAI en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de velocidad de decodificacion, rendimiento en contexto largo, GPQA Diamond e IFEval frente a la version FP8 oficial de Qwen estan pendientes de publicacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 36 GB de pesos en disco; con overhead de KV cache y activaciones, se recomienda al menos 48 GB para contexto moderado y 80-96 GB para contexto largo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), H100 80 GB, A100 80 GB; el formato NVFP4 requiere soporte de FP4 nativo, por lo que el rendimiento optimo se obtiene en Blackwell.
- Cabe en consumer GPU de gama alta con 48 GB o mas (por ejemplo, RTX 6000 Ada o RTX PRO 6000); en GPUs de 24 GB no cabe sin cuantizacion adicional.
- Despliegue: imagen `vllm/vllm-openai:qwen4` con vLLM; el autor indica que anadira un comando probado para una DGX Spark (GB10). No se menciona soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor afirma que publicara mediciones de velocidad de decodificacion y contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 1.048.576 | BF16, 114 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | 1.048.576 | FP8, 60 GB | Apache-2.0 | Hugging Face |
| atakans/Qwen4-35B-A3B-NVFP4 | 39,9B totales / 3B activos | 1.048.576 | NVFP4 + BF16, 36 GB | Apache-2.0 | Hugging Face |
| atakans/Qwen4-35B-A3B-NVFP4A16 | 39,9B totales / 3B activos | 1.048.576 | NVFP4 W4A16 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 de los expertos puede degradar la calidad frente a BF16 o FP8, especialmente en tareas de razonamiento fino; el autor no ha publicado aun comparativas de GPQA Diamond ni IFEval.
- El formato NVFP4 exige hardware Blackwell para aprovechar los kernels FP4; en GPUs anteriores el rendimiento puede ser inferior o requerir emulacion.
- El repositorio tiene 0 descargas y 0 likes, y las mediciones prometidas estan pendientes: es una compilacion reciente y sin validacion comunitaria.
- El tokenizer de referencia de Qwen requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- No se especifican los idiomas soportados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en contexto muy largo si la informacion relevante queda diluida entre un millon de tokens.
- La calibracion excluye el conjunto de instrucciones conversacionales, lo que podria afectar ligeramente al comportamiento en dialogos de instrucciones.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de las dependencias (ModelOpt, vLLM) por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atakans/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version W4A16 del mismo autor: https://huggingface.co/atakans/Qwen4-35B-A3B-NVFP4A16
