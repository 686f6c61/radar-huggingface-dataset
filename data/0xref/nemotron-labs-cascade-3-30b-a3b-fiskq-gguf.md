# 0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF es una coleccion de cuantizaciones GGUF de "stock" (compatibles con llama.cpp sin forks) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicado por el usuario 0xref. El modelo original es un hibrido Mamba-2 + MoE de NVIDIA con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientado a generacion de texto, razonamiento y coding agentico.

La aportacion de este repositorio es doble: por un lado, ofrece cuatro niveles de cuantizacion (Q5_0_XL, Q5_0, IQ4_NL y MXFP4) con metricas de divergencia KL frente al modelo en precision completa, lo que permite elegir el compromiso tamano/calidad de forma cuantitativa; por otro, todos los ficheros se generan con la herramienta FiskQ y funcionan en llama.cpp estandar, sin necesidad de builds personalizados.

Su relevancia practica radica en que el quant Q5_0 (21,82 GB) cabe en una GPU de 24 GB de VRAM (RTX 3090/4090) con una divergencia KL media de 0,02029, y el IQ4_NL (18,53 GB) permite contextos muy largos en el mismo hardware. El repositorio acumula mas de 11.000 descargas y 17 likes en el Hub, con un tamano total de 180,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE (familia nemotron_h) |
| Parametros totales | 31.577.940.288 (segun metadatos del Hub) |
| Parametros activos | ~3B (indicado en el nombre del modelo, 30B-A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa -c 32768) |
| Tipos de cuantizacion | Q5_0_XL, Q5_0, IQ4_NL, MXFP4 (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp stock) |

## Arquitectura y entrenamiento

El modelo base es un hibrido que combina capas Mamba-2 (State Space Model) con capas de mezcla de expertos (MoE), segun los tags del repositorio (mamba2, moe, nemotron_h). Esta combinacion busca reducir el coste de atencion en contextos largos manteniendo la capacidad de un transformer de gran tamano: solo ~3B de los ~30B parametros se activan por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, si hubo RLHF/DPO ni innovaciones concretas de entrenamiento del modelo original. La unica informacion tecnica adicional del repositorio se refiere al proceso de cuantizacion: los GGUF se generaron con la herramienta FiskQ (codigo abierto en GitHub), que produce quants compatibles con llama.cpp estandar y publica metricas de divergencia KL frente al modelo de referencia en cuatro dominios (FineWeb, WT2 OOD, Code+Math y LongCtx).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y modo de pensamiento: el repositorio menciona ajustes de muestreo oficiales de NVIDIA (--temp 1.0 --top-p 0.95) para evitar bucles de pensamiento, lo que indica soporte de etiquetas think.
- Coding agentico: el tag agentic-coding sugiere capacidad para tareas de programacion con uso de herramientas y pasos multiples.
- Razonamiento matematico: el benchmark de cuantizacion incluye un dominio Code+Math, aunque no se publican resultados absolutos del modelo.
- Soporte multilingue: no disponible.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: con el quant Q5_0 (21,82 GB) en una RTX 4090 se puede ejecutar un modelo de 30B con ~3B activos para autocompletado, refactorizacion y generacion de codigo en el IDE, con latencia baja gracias al MoE disperso.
- Agente de codigo multi-paso: el tag agentic-coding y el modo de pensamiento permiten encadenar llamadas a herramientas (lectura de ficheros, ejecucion de tests) en pipelines de CI/CD, usando llama-server con --jinja para plantillas de chat.
- Razonamiento con contexto largo: el quant IQ4_NL (18,53 GB) deja margen en 24 GB de VRAM para ventanas de contexto extensas (el ejemplo usa 32.768 tokens), adecuado para analisis de repositorios o documentos largos.
- Despliegue en Mac con memoria unificada: el Q5_0_XL (24,41 GB) esta pensado para equipos con 36+ GB de memoria unificada, util para desarrolladores que quieren inferencia local sin GPU dedicada.
- Servidor de inferencia self-hosted: llama-server con -ngl 99 y flash attention (--jinja) permite exponer una API compatible con endpoints en infraestructura propia, con el quant MXFP4 (17,12 GB) como opcion compacta para mayor throughput.
- Evaluacion y comparacion de cuantizaciones: las metricas KL por dominio permiten a investigadores medir el impacto de la cuantizacion en tareas de codigo, matematicas y contexto largo antes de elegir un tier para produccion.

## Benchmarks y rendimiento

El repositorio publica metricas de divergencia KL frente al modelo de referencia (menor es mejor) para cada tier de cuantizacion:

| Tier | Tamano | FineWeb KL | WT2 OOD KL | Code+Math KL | LongCtx KL | Mean KL |
|---|---:|---:|---:|---:|---:|---:|
| Q5_0_XL | 24,41 GB | 0,02306 | 0,02776 | 0,01400 | 0,01494 | 0,01675 |
| Q5_0 | 21,82 GB | 0,02785 | 0,03519 | 0,01439 | 0,01861 | 0,02029 |
| IQ4_NL | 18,52 GB | 0,05026 | 0,05832 | 0,02188 | 0,03049 | 0,03405 |
| MXFP4 | 17,12 GB | 0,08395 | 0,10264 | 0,03684 | 0,05606 | 0,06033 |

No se han publicado resultados de benchmarks absolutos del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q5_0_XL ~24,4 GB (32 GB GPU o 36+ GB Mac); Q5_0 ~21,8 GB (24 GB VRAM, RTX 3090/4090); IQ4_NL ~18,5 GB (24 GB VRAM con contexto amplio); MXFP4 ~17,1 GB (24 GB VRAM, FP4 rapido).
- GPU recomendadas: RTX 3090 / RTX 4090 para los tiers de 24 GB; GPUs de 32 GB o Apple Silicon con 36+ GB de memoria unificada para Q5_0_XL. No se especifican requisitos para A100/H100 en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con Q5_0, IQ4_NL o MXFP4.
- Opciones de despliegue: llama.cpp (llama-server), con flags -ngl 99 -fa on --jinja; compatible con endpoints. No se mencionan vLLM, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. El ejemplo oficial recomienda --temp 1.0 --top-p 0.95 --top-k 0 para evitar bucles de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B total / 3B activos | no disponible | openmdw-1.1 | safetensors (modelo original) | Referencia en precision completa; este repo lo cuantiza |
| Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF (este) | 30B total / 3B activos | no disponible | openmdw-1.1 | GGUF (4 tiers) | Quants stock llama.cpp con metricas KL publicadas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: el Mean KL pasa de 0,01675 (Q5_0_XL) a 0,06033 (MXFP4), casi 3,6 veces mayor; para tareas sensibles conviene usar Q5_0 o superior.
- Riesgo de bucles de pensamiento si no se aplican los ajustes de muestreo oficiales (--temp 1.0 --top-p 0.95 --top-k 0); el propio autor lo advierte.
- Licencia openmdw-1.1: es una licencia "other" en el Hub; conviene revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar como Apache 2.0 o MIT.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue sin evaluacion previa.
- Longitud de contexto maxima no documentada en la informacion; el ejemplo usa 32.768 tokens, pero no se confirma el limite real del modelo.
- El repositorio ocupa 180,8 GB por incluir los cuatro tiers; descargar solo el fichero necesario.
- No hay benchmarks absolutos publicados en la informacion, solo metricas KL relativas al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Herramienta FiskQ: https://github.com/daboisadasd/fiskq
- Inspiracion (ISTA-DASLab): https://huggingface.co/ISTA-DASLab
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
