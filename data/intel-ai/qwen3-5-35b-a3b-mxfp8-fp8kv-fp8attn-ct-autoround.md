# intel-ai/Qwen3.5-35B-A3B-MXFP8-FP8KV-FP8Attn-CT-AutoRound

## Resumen

Este repositorio contiene una version cuantizada del modelo Qwen3.5-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. La cuantizacion la ha realizado el equipo de Intel mediante AutoRound, su herramienta de redondeo de pesos con descenso de gradiente, aplicando un esquema MXFP8 (W8A8 con grupo de 32) sobre los expertos enrutados y las capas de atencion, mientras que el router, los embeddings y el lm_head se mantienen en BF16.

El resultado es un checkpoint que reduce el peso de los tensores cuantizados a 8 bits manteniendo una recuperacion media del 99,79 % respecto al modelo original en BF16 sobre los benchmarks reportados (GSM8K, MMLU, PIQA y HellaSwag). Ademas, incorpora cache KV estatica en FP8 y atencion en FP8, lo que reduce el consumo de memoria en inferencia con contextos largos y mejora el throughput en GPUs que soportan estas rutas.

Es relevante ahora porque permite desplegar un modelo MoE de gran capacidad en hardware con memoria limitada sin renunciar practicamente a calidad, y porque el formato `compressed-tensors` junto con vLLM 0.28.1rc1 permite servirlo de forma directa. El repo ocupa 39,4 GB y declara 1.489.835.406 parametros en los safetensors publicados, un dato que no coincide con el nombre comercial del modelo base (35B-A3B) y que conviene verificar antes de dimensionar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (qwen3_5_moe) |
| Parametros totales | 1.489.835.406 segun safetensors del repo (el nombre del modelo base indica 35B-A3B; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 W8A8 con group_size 32 en expertos enrutados y atencion; BF16 en router, embeddings y lm_head; cache KV estatica en FP8; atencion en FP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con formato `compressed-tensors` (llm_compressor) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B es un transformer con capas MoE, tal como indica el tag `qwen3_5_moe` y el sufijo A3B del nombre (probablemente 3B de parametros activos por token). Sobre esa arquitectura, Intel aplica AutoRound con esquema MXFP8: los pesos de los expertos enrutados y de las capas de atencion se cuantizan a 8 bits con granularidad de grupo 32, mientras que el router, los embeddings y el lm_head permanecen en BF16 para preservar la calidad de enrutamiento y de salida.

La cuantizacion se ha realizado con `--iters 0`, es decir, en modo RTN (round-to-nearest) sin optimizacion iterativa de redondeo, lo que explica que el proceso sea rapido pero deja margen de mejora frente a configuraciones con iteraciones. Ademas se aplica cache KV estatica en FP8 y atencion en FP8, innovaciones que reducen el footprint de memoria en decodificacion y permiten servir contextos largos con menos VRAM. No se detalla en la model card el volumen de datos de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`), lo que sugiere capacidad multimodal heredada del modelo base.
- Razonamiento y matematicas: GSM8K con 95,75 en la version cuantizada.
- Conocimiento general y comprension lectora: MMLU 82,57 y HellaSwag 62,22.
- Razonamiento fisico y de sentido comun: PIQA 82,43.
- Soporte de tool calling y agentes: no confirmado en la model card; no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de gran capacidad en servidores con VRAM limitada: gracias a la cuantizacion MXFP8 y a la cache KV en FP8, el modelo cabe en configuraciones de una o dos GPUs de datacenter, reduciendo el coste por token frente al BF16.
- Inferencia de alto throughput en vLLM: el checkpoint es compatible con `vllm serve` y `--kv-cache-dtype fp8`, lo que permite servir peticiones concurrentes con menor presion de memoria en la cache KV.
- Razonamiento matematico en produccion: con GSM8K al 95,75 %, es adecuado para asistentes de resolucion de problemas y tutoria automatica.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extraer y razonar sobre contenido visual combinado con texto, por ejemplo en digitalizacion de facturas o informes.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir la recuperacion de calidad de MXFP8 frente a BF16 en un MoE, con datos publicados de cuatro benchmarks.
- Integracion en pipelines de generacion aumentada por recuperacion (RAG): el modelo puede consumir contextos largos y combinarse con bases vectoriales para atencion al cliente o busqueda semantica.
- Prototipado de agentes conversacionales: aunque el soporte de tool calling no esta confirmado, el tag `conversational` y el pipeline permiten construir asistentes multi-turno con contexto extenso.

## Benchmarks y rendimiento

| Benchmark | BF16 | MXFP8 | Recuperacion |
|---|---:|---:|---:|
| GSM8K | 96,13 | 95,75 | 99,60 % |
| MMLU | 82,57 | 82,57 | 100,00 % |
| PIQA | 82,64 | 82,43 | 99,75 % |
| HellaSwag | 62,32 | 62,22 | 99,84 % |
| Media | 80,91 | 80,74 | 99,79 % |

No se han publicado en la informacion disponible resultados de HumanEval, MBPP ni otros benchmarks de codigo o agentes.

## Requisitos de hardware

- VRAM estimada: el repo pesa 39,4 GB en safetensors; en inferencia hay que sumar cache KV en FP8 y activaciones. Con una GPU de 48 GB (A6000, L40S) es probable que quepa con contexto moderado; con 80 GB (A100, H100) hay margen amplio.
- GPU recomendadas: H100, H100 NVL, A100 80 GB, L40S y A6000. La atencion y la cache KV en FP8 requieren GPUs con soporte de FP8 (Hopper o Ada Lovelace en adelante).
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin offloading o cuantizacion adicional a 4 bits, que no se ofrece en este repo.
- Opciones de despliegue: vLLM 0.28.1rc1.dev312+g41848caa6 con `--kv-cache-dtype fp8` y transformers 5.16.1, segun la model card. llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (BF16) | 35B-A3B (segun nombre) | no disponible | BF16 | apache-2.0 | Hugging Face |
| intel-ai/Qwen3.5-35B-A3B-MXFP8 (este) | 1,49B en safetensors (discrepancia) | no disponible | MXFP8 + KV FP8 | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | no disponible | no disponible | 4/8 bits | apache-2.0 | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede generar contenido facticamente incorrecto; la model card advierte explicitamente de que no debe usarse como fuente de informacion veraz sin verificacion.
- Riesgo de sesgos y contenido ofensivo heredado del modelo base y de sus datasets de ajuste.
- Discrepancia entre el nombre comercial (35B-A3B) y los parametros reales declarados en safetensors (1,49B): conviene verificar el checkpoint antes de dimensionar infraestructura.
- La cuantizacion se hizo con RTN (`--iters 0`), sin optimizacion iterativa; una configuracion con iteraciones podria recuperar mas calidad en tareas sensibles.
- La cache KV y la atencion en FP8 requieren hardware con soporte FP8; en GPUs anteriores el checkpoint puede no ser utilizable directamente.
- No hay informacion sobre idiomas soportados ni sobre tool calling, lo que limita la planificacion de despliegues multilingues o agenticos.
- Licencia apache-2.0 permite uso comercial, pero la model card recomienda consultar a un abogado antes de usos comerciales y realizar pruebas de seguridad previas al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Qwen3.5-35B-A3B-MXFP8-FP8KV-FP8Attn-CT-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- AutoRound (GitHub): https://github.com/intel/auto-round
- Paper AutoRound: https://arxiv.org/abs/2309.05516
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Wheels de vLLM indicados en la model card: https://wheels.vllm.ai/41848caa63b131f931618055d3ece0b487ce8edb/cu130
