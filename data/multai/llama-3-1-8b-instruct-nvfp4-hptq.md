# MultAI/Llama-3.1-8B-Instruct-NVFP4-HPTQ

## Resumen

MultAI/Llama-3.1-8B-Instruct-NVFP4-HPTQ es una version cuantizada del modelo Llama-3.1-8B-Instruct de Meta, publicada por MultAI el 2 de enero de 2027. La cuantizacion se ha realizado con la herramienta propia MultAI NEXUS Edge, empleando un esquema denominado HPTQ sobre el formato NVFP4 (4 bits de punto flotante) con kernels nativos para arquitecturas sm_120a (m16n8k64.kind::mxf4nvf4), orientado a GPUs Blackwell como la RTX 5090.

El modelo conserva la arquitectura transformer decoder-only de 8.030 millones de parametros del Llama 3.1 original (contexto de 128.000 tokens y licencia Llama 3.1), pero comprimido a un checkpoint de aproximadamente 4.750 millones de parametros almacenados y 5,3 GB de repositorio, lo que reduce significativamente la huella de VRAM en inferencia (en torno a 4,9-5,5 GiB segun configuracion, frente a ~15,3 GiB en BF16).

Su relevancia radica en que demuestra una ruta de cuantizacion de 4 bits con calidad medida (KLD medio frente a BF16 de 0,107-0,112 en HPTQ-INT4 y 0,656 en SmoothRot-NVFP4) y con rendimiento de decodificacion superior al BF16 de PyTorch en RTX 4090 (52,26 tok/s frente a 43,09 tok/s), aunque con un prefill notablemente menor (226,25 frente a 587,02 tok/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado a 4 bits (HPTQ-NVFP4) |
| Parametros totales | 8.030 millones en el modelo base; 4.751.307.312 en el checkpoint cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el quickstart del autor usa `--max-seq 8192` |
| Tipos de cuantizacion | NVFP4 (HPTQ-INT4), SmoothRot-NVFP4; el repo tambien etiqueta GGUF y menciona variantes llama.cpp Q4_K_M e IQ4_XS en benchmarks |
| Idiomas soportados | no disponible (heredados de Llama 3.1: ingles y otros idiomas oficiales de la familia, sin detalle en la ficha) |
| Licencia | Llama 3.1 |
| Formato de pesos | GGUF (archivo Llama-3.1-8B-Instruct-NVFP4-HPTQ.gguf) y tokenizer.json; libreria multai-nexus-edge |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.1-8B-Instruct, un transformer decoder-only con atencion por grupos (GQA), activacion SwiGLU y RoPE, entrenado por Meta con instrucciones y ajuste por preferencias. Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento con la herramienta MultAI NEXUS Edge bajo el metodo HPTQ sobre el formato NVFP4, utilizando kernels nativos sm_120a (m16n8k64.kind::mxf4nvf4) disenados para GPUs Blackwell.

La ficha del autor compara varias configuraciones: HPTQ-INT4, HPTQ-INT4 con decodificacion especulativa SpecNgram y SmoothRot-NVFP4 (con y sin SpecNgram), ademas de referencias llama.cpp Q4_K_M e IQ4_XS. No se documenta el dataset de calibracion, el numero de tokens empleados ni el proceso de ajuste posterior a la cuantizacion.

## Capacidades

- Generacion de texto conversacional e instructiva, heredada de Llama-3.1-8B-Instruct.
- Razonamiento de cadena de pensamiento y matematicas basicas-intermedias (no hay benchmarks publicados que lo confirmen).
- Generacion de codigo y soporte de tool calling / function calling del modelo base.
- Uso en agentes y razonamiento multi-paso, limitado por el contexto efectivo y por la degradacion introducida por la cuantizacion.
- Capacidades multilingues del modelo base (no detalladas en la ficha).
- Decodificacion especulativa opcional mediante SpecNgram (variante de la herramienta NEXUS Edge).
- Modo thinking nativo: no disponible (Llama 3.1-Instruct no usa etiquetas think).

## Casos de uso

- Inferencia local en RTX 4090 o RTX 5090 con el runtime NEXUS Edge: el checkpoint ocupa unos 4,9-5,5 GiB de VRAM, permitiendo ejecutar un modelo de 8B en 4 bits con decodificacion de 52-55 tok/s.
- Asistente conversacional en edge/server con presupuesto de VRAM ajustado: el formato NVFP4 reduce el consumo frente a BF16 (~15,3 GiB) sin perder la licencia Llama 3.1.
- Generacion de codigo asistida en estaciones de trabajo: soporta tool calling del modelo base y puede integrarse en plugins de IDE en GPUs consumer.
- Pipelines de agentes con llamadas a herramientas: el modelo base admite function calling; la ventana configurable a 8192 tokens en el quickstart es adecuada para sesiones agenticas de corta duracion.
- Experimentos academicos de cuantizacion: la ficha incluye KLD medio frente a BF16, lo que permite evaluar el impacto de HPTQ frente a SmoothRot-NVFP4.
- Comparativa de motores (NEXUS Edge vs llama.cpp): la ficha reporta metricas de prefill/decode y energia por token en RTX 4090 y RTX 5090, util para seleccionar backend.
- Prototipado en entornos con GPUs Blackwell sm_120a, donde los kernels m16n8k64.kind::mxf4nvf4 aportan aceleracion nativa NVFP4.

## Benchmarks y rendimiento

| GPU | Engine / Formato | Prefill (tok/s) | Decode (tok/s) | Energia (tok/J) | VRAM (MiB) | KLD medio vs BF16 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| RTX 4090 (24 GB) | PyTorch-2.8-BF16-SDPA | 587,02 | 43,09 | 0,2183 | 15.316,5 | n/a |
| RTX 4090 (24 GB) | NEXUS-Edge-v050-HPTQ-INT4 | 226,25 | 52,26 | 0,2559 | 4.918,5 | 0,10762 |
| RTX 4090 (24 GB) | NEXUS-Edge-v050-HPTQ-INT4-SpecNgram | 226,1 | 44,18 | 0,2393 | 4.918,5 | n/a |
| RTX 5090 (32 GB) | PyTorch-2.8-BF16-SDPA | 904,19 | 81,58 | 0,2573 | 15.316,5 | n/a |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-HPTQ-INT4 | 219,63 | 54,81 | 0,222 | 4.918,5 | 0,11158 |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-HPTQ-INT4-SpecNgram | 219,39 | 43,09 | 0,1847 | 4.918,5 | n/a |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-SmoothRot-NVFP4 | 209,17 | 37,35 | 0,1347 | 5.518,3 | 0,65575 |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-SmoothRot-NVFP4-SpecNgram | 208,97 | 33,73 | 0,1345 | 5.518,3 | n/a |
| RTX 5090 (32 GB) | llama.cpp-Q4_K_M | 12.350,43 | 284,97 | 1,6117 | n/a | n/a |
| RTX 5090 (32 GB) | llama.cpp-IQ4_XS | 13.643,86 | 305,33 | 1,9301 | n/a | n/a |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El KLD medio frente a BF16 es la unica metrica de fidelidad numerica reportada.

## Requisitos de hardware

- VRAM estimada: ~4.918,5 MiB (HPTQ-INT4) y ~5.518,3 MiB (SmoothRot-NVFP4) segun las mediciones del autor; ~15.316,5 MiB en BF16.
- GPU recomendadas: RTX 4090 (24 GB) y RTX 5090 (32 GB) segun los datos publicados; los kernels nativos sm_120a apuntan a GPUs Blackwell (serie RTX 50).
- Cabe en GPU consumer: si, en cualquier GPU con 8 GB o mas de VRAM segun la carga del KV cache (configuracion `--kv k8v4` en quickstart).
- Despliegue: CLI propia `nexus-cli` de MultAI NEXUS Edge; tambien se evalua llama.cpp como motor alternativo (Q4_K_M, IQ4_XS). No se mencionan vLLM ni TGI.
- Rendimiento: en RTX 4090, 52,26 tok/s de decode con HPTQ-INT4 (frente a 43,09 tok/s en BF16 PyTorch); en llama.cpp sobre RTX 5090, 284,97 tok/s con Q4_K_M y 305,33 tok/s con IQ4_XS, aunque el prefill de llama.cpp se reporta entre 12.350 y 13.644 tok/s. La energia por token es de 0,218-0,256 tok/J en NEXUS Edge frente a 1,61-1,93 tok/J en llama.cpp (valor mayor, menos energia por token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultAI Llama-3.1-8B-Instruct-NVFP4-HPTQ | 8,03B (4,75B almacenados) | 128.000 (config. quickstart 8192) | NVFP4 / HPTQ-INT4 | Llama 3.1 | Hub de Hugging Face; runtime multai-nexus-edge |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 | BF16 | Llama 3.1 | Hub de Hugging Face; compatible con vLLM, TGI, llama.cpp |
| Llama-3.1-8B-Instruct en llama.cpp Q4_K_M / IQ4_XS | 8,03B | 128.000 | GGUF 4 bits | Llama 3.1 | Ampliamente soportado; los benchmarks del autor muestran mayor throughput que NEXUS Edge |
| MultAI Llama-3.1-8B-Instruct NVFP4 SmoothRot | 8,03B | 128.000 | SmoothRot-NVFP4 | Llama 3.1 | Mismo repositorio/proveedor; KLD medio 0,657 |

No se han incluido modelos de otras familias (Mistral, Qwen) por no disponer de datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion numerica: KLD medio 0,107-0,112 frente a BF16 en HPTQ-INT4 y 0,656 en SmoothRot-NVFP4.
- El prefill en NEXUS Edge es entre 2,5 y 4 veces mas lento que PyTorch BF16 y ordenes de magnitud inferior al de llama.cpp; no es adecuado para cargas con prompts largos masivos.
- Los kernels nativos sm_120a estan optimizados para GPUs Blackwell; otras arquitecturas pueden no aprovechar el formato NVFP4 y requerir llama.cpp.
- La licencia Llama 3.1 impone condiciones de uso comercial, atribucion y politicas de uso aceptable; hay que revisar los terminos de Meta antes de desplegar en produccion.
- El idioma, la composicion del dataset de calibracion y las salidas de calidad (alucinaciones, sesgos) no estan documentados en la ficha.
- El modelo tiene 0 descargas y 0 likes en el Hub; no existe evidencia externa de validacion independiente.
- La ventana efectiva del quickstart esta limitada a 8192 tokens pese a que el modelo base soporta 128.000, por lo que despliegues con prompts largos requieren ajustar `--max-seq` y el presupuesto de KV cache.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MultAI/Llama-3.1-8B-Instruct-NVFP4-HPTQ
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
