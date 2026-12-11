# abuarchive/Qwen4-35B-A3B-abliterated-MLX-2bit

## Resumen

Qwen4-35B-A3B-abliterated-MLX-2bit es una cuantizacion de 2 bits en formato MLX del modelo orcarouter/Qwen4-35B-A3B-abliterated, que a su vez es una version "abliterated" (con el comportamiento de rechazo eliminado) del Qwen/Qwen4-35B-A3B original de Alibaba. El trabajo de cuantizacion lo firma el usuario abuarchive y esta pensado especificamente para ejecucion en Apple Silicon mediante la libreria mlx-lm. La arquitectura de origen es un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), lo que permite un equilibrio entre calidad y coste computacional.

La relevancia de esta ficha concreta reside en su estrategia de cuantizacion mixta: los expertos enrutados se comprimen a 2 bits con group size 32, la tabla de embeddings n-gram a 4 bits, y el resto de capas (atencion, atencion lineal, experto compartido, hiper-conexiones, embeddings y LM head) a 8 bits, dejando router y normalizaciones en BF16. El resultado ocupa 26,62 GB en disco y puede cargarse con solo 15,10 GB en memoria si la tabla n-gram se mantiene mapeada en SSD, lo que lo hace viable en equipos Apple con 24-32 GB de memoria unificada.

El modelo es solo texto (no incluye el encoder de vision ni la cabeza MTP del original), soporta ingles y chino, y hereda licencia Apache 2.0. Esta pensado para investigacion en mecanismos de rechazo y red teaming, no para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal y tabla de embeddings n-gram |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (el prompt de prueba alcanzo 9,5K tokens) |
| Tipos de cuantizacion | MLX affine: expertos 2-bit (group 32), tabla n-gram 4-bit (group 64), resto 8-bit (group 64), router y norms BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | 26,62 GB |
| Memoria pico (tabla n-gram en SSD) | 17,4 GB con prompt de 9,5K tokens |
| Memoria de pesos (tabla n-gram en RAM) | 26,62 GB |
| Memoria de pesos (tabla n-gram en SSD) | 15,10 GB |
| bpw efectivo | 3,84 |
| Libreria | mlx-lm (soporte Qwen4 en PR #2140, commit 7b35ab5) |
| Modelo base | orcarouter/Qwen4-35B-A3B-abliterated |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts con atencion lineal hibrida y una tabla de embeddings n-gram de 11,52 GB que actua como lookup table (cada token lee solo unas pocas filas). Esta tabla es la que permite la optimizacion de memoria en SSD: al ser un acceso disperso, puede residir en disco con coste minimo. La cuantizacion se realizo re-cuantizando el build MLX de 43 GB de OrcaRouter (expertos 6-bit, tabla n-gram 5-bit, otras capas 8-bit) mediante el script `scripts/requant_mixed.py`, con parametros 2 32 4 8. El tokenizer, la plantilla de chat y la configuracion de generacion no se modificaron respecto al original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo original Qwen4-35B-A3B, ya que la model card facilitada solo describe el proceso de cuantizacion y abliteracion. La abliteracion (eliminacion del comportamiento de rechazo) fue realizada por OrcaRouter sobre el modelo base; no se detalla la tecnica concreta empleada. El razonamiento esta activado por defecto y se emite con etiquetas think.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo "thinking" activado por defecto (etiquetas think).
- Generacion de codigo (el ejemplo de la model card es una busqueda binaria en Python).
- Razonamiento multi-paso derivado del modo thinking.
- Sin capacidades de vision (el encoder de vision no esta incluido en esta cuantizacion).
- Sin cabeza MTP (multi-token prediction) en esta build.
- Sin soporte declarado de tool calling o function calling en la informacion disponible.
- Comportamiento de rechazo eliminado (abliterated): responde a peticiones que el modelo original declina.

## Casos de uso

- Investigacion sobre mecanismos de rechazo: el modelo permite estudiar que representa internamente la negativa a responder y como se distribuye en las capas, comparando activaciones con el modelo original no abliterated.
- Red teaming y evaluacion de seguridad: util para generar respuestas que un modelo alineado bloquearia y analizar riesgos en pipelines de moderacion.
- Inferencia local en Mac con memoria unificada limitada: con 15,10 GB de pesos en memoria (tabla n-gram en SSD) cabe en equipos de 24-32 GB, permitiendo prototipado sin GPU dedicada.
- Generacion de codigo asistida en local: el modelo produce codigo Python funcional (el ejemplo oficial es una busqueda binaria) y puede integrarse en flujos de desarrollo en Apple Silicon.
- Estudio de cuantizacion extrema: sirve como caso de analisis del trade-off entre bpw (3,84) y fidelidad (83,0 % de acuerdo top-1 frente al build de referencia), util para investigar tecnicas de compresion mixta.
- Experimentacion con arquitecturas MoE y atencion lineal: al ser un modelo abierto con pesos MLX, permite analizar el enrutamiento de expertos y el comportamiento de la atencion lineal en hardware Apple.
- Chat conversacional de investigacion en ingles y chino: para entornos controlados donde se necesita un modelo sin filtros de rechazo y con contexto de varios miles de tokens.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de fidelidad de la cuantizacion, medidas con `scripts/ppl.py` sobre 4.096 tokens de prosa en ingles y codigo Python:

| Build | Expertos | Tamano | bpw | Acuerdo top-1 | Perplejidad |
|---|---|---:|---:|---:|---:|
| MLX-4bit | 4-bit | 32,66 GB | 4,71 | 91,5 % | 1,987 |
| MLX-2bit (esta ficha) | 2-bit | 26,62 GB | 3,84 | 83,0 % | 2,471 |
| OrcaRouter MLX-34GB (referencia) | 4/5-bit | 33,77 GB | 4,86 | no disponible | 1,944 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que los benchmarks de rechazo y capacidad son los de OrcaRouter, medidos sobre su modelo BF16, no sobre esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,10 GB de pesos con la tabla n-gram en SSD; 26,62 GB con la tabla en RAM. El pico medido con prompt de 9,5K tokens y tabla en SSD fue de 17,4 GB, mas KV cache y buffers de runtime.
- GPU recomendadas: Apple Silicon exclusivamente (la libreria es MLX). No hay soporte CUDA declarado.
- Cabe en consumer: si, en equipos Apple con 24 GB o mas de memoria unificada (MacBook Pro M-series, Mac Studio). Con 32 GB hay margen comodo.
- Opciones de despliegue: mlx-lm (generacion y servidor via `mlx_lm.generate` / `mlx_lm.server`), y el script `scripts/mlx_mmap_ngram.py` para mantener la tabla n-gram en SSD. Requiere instalar mlx-lm desde el commit 7b35ab5 (PR #2140), no hay release con soporte Qwen4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|---|
| Qwen4-35B-A3B-abliterated-MLX-2bit | 35B totales / 3B activos | no disponible | 2-bit mixta | 26,62 GB | 83,0 % top-1, ppl 2,471 | apache-2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-abliterated-MLX-4bit | 35B / 3B | no disponible | 4-bit mixta | 32,66 GB | 91,5 % top-1, ppl 1,987 | apache-2.0 | MLX, Apple Silicon |
| OrcaRouter Qwen4-35B-A3B-abliterated-MLX | 35B / 3B | no disponible | 4/5-bit mixta | 33,77 GB | referencia, ppl 1,944 | apache-2.0 | MLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | no disponible | BF16 | no disponible | no disponible | apache-2.0 | no disponible en la informacion |

La comparativa se limita a las variantes del mismo modelo base, ya que no se han proporcionado datos de modelos competidores de otros autores. El build de 4 bits es el recomendado por el propio autor por su mayor fidelidad.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado y respondera a peticiones que el original declina. Uso previsto: investigacion y red teaming, no produccion sin mitigaciones.
- La fidelidad de la cuantizacion se midio solo en ingles y Python y en contexto corto (4.096 tokens); no hay garantias en otros idiomas ni en contextos largos.
- Los benchmarks de capacidad y rechazo citados son del modelo BF16 de OrcaRouter, no de esta cuantizacion de 2 bits.
- Solo texto: no incluye encoder de vision ni cabeza MTP.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion inherente al modelo base y potencialmente agravado por la cuantizacion de 2 bits en los expertos (perdida de fidelidad del 17 % en acuerdo top-1 frente al build de 4 bits).
- Requiere una version no publicada de mlx-lm (commit especifico); la API puede cambiar.
- El repositorio figura con 0 descargas y 0 likes, y la model card advierte de que los pesos aun se estaban subiendo en el momento de creacion; verificar la integridad de los ficheros antes de usarlo.
- Licencia Apache 2.0 heredada del modelo base; la abliteracion no anade restricciones adicionales, pero el uso comercial de un modelo sin rechazo requiere revision legal y de seguridad propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abuarchive/Qwen4-35B-A3B-abliterated-MLX-2bit
- Build MLX-4bit del mismo autor: https://huggingface.co/abuarchive/Qwen4-35B-A3B-abliterated-MLX-4bit
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Build MLX de referencia de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-MLX
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
