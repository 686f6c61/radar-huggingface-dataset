# mseo3/klear8b-planswap-pcdpo-h256-bcall-v1-s75

## Resumen

klear8b-planswap-pcdpo-h256-bcall-v1-s75 es un ajuste fino (fine-tune) del modelo base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, a su vez derivado de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. Se trata de un experimento de alineacion mediante DPO (Direct Preference Optimization) centrado en el formato de planes: el modelo aprende a generar el cuerpo de la respuesta condicionado al plan que lo precede, penalizando cuerpos que aparecen bajo un plan de contraste.

El modelo tiene 8.190.735.360 parametros (8,19 mil millones) en pesos bf16, con un repositorio de 16,4 GB en formato safetensors. El entrenamiento aplica DPO con perdida restringida a los primeros 256 tokens del cuerpo tras la cabecera de plan (arm h256), sobre 5.427 pares verificados por un juez, con beta 2.0, learning rate constante de 1e-6 y una epoca (169 pasos). Se ejecuto sobre 4 GPU H200 en el cluster brewster.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino una pieza dentro de una linea de investigacion sobre formato de planes y alineacion por preferencias. La model card es extremadamente tecnica y asume familiaridad con el pipeline (mopdRL, verl, FSDP). No se documentan idiomas, pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint Qwen3 de aproximadamente 8B parametros, pasado por una cadena de ajustes previos (SFT con formato de plan, variantes orth/revm2v2, brewster s800). Sobre esa base se aplica Plan-contrast DPO v1 (pcdpo): para cada par, el cuerpo y verificado por un juez se presenta como respuesta elegida bajo el plan que le corresponde, y como respuesta rechazada bajo un plan de contraste. La perdida DPO se calcula solo sobre los primeros 256 tokens del cuerpo tras la cabecera de plan (arm h256), con normalizacion por media (plan_dpo_norm=mean), tokens de respuesta (plan_dpo_tokens=response) y KL desactivada.

Los hiperparametros son beta 2.0, learning rate constante de 1e-6, 32 pares por paso, una epoca (169 pasos) y 5.427 pares totales extraidos de un dataset privado (plan_swap_points_v1/pcdpo_v1). El entrenamiento se realizo con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200, y los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto. El repositorio incluye un MANIFEST.md5 con el checksum de cada fichero, subido en ultimo lugar.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen3.
- Generacion condicionada a un plan previo: el ajuste refuerza que el cuerpo de la respuesta sea coherente con la cabecera de plan que lo precede.
- Formato de plan explicito (plan head seguido de cuerpo), segun la nomenclatura del pipeline de entrenamiento.
- Soporte de tool calling: el sufijo bcall del nombre sugiere entrenamiento con llamadas a herramientas, aunque la model card no lo detalla.
- Razonamiento multi-paso potencialmente estructurable via planes, no documentado formalmente.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion por preferencias: el modelo sirve como caso de estudio de DPO con perdida restringida a un span (256 tokens) y comparacion de planes de contraste, replicable con el codigo mopdRL.
- Generacion estructurada por planes: en pipelines donde se separa una fase de planificacion y otra de ejecucion, el modelo produce cuerpos alineados con el plan dado, lo que facilita la verificacion intermedia.
- Experimentos de formato de agente: el sufijo bcall y el replay de agente de respuesta fija apuntan a entornos de agente con llamadas a herramientas; util para probar consistencia plan-accion.
- Evaluacion de robustez frente a planes erroneos: al haberse entrenado con planes de contraste, permite medir si el modelo detecta o se deja arrastrar por un plan incorrecto.
- Base para nuevos ajustes DPO: al estar en bf16 exacto y con licencia Apache 2.0, es un punto de partida para experimentos de preferencias sobre formato.
- Reproducibilidad de pipelines FSDP/verl: el MANIFEST.md5 y la documentacion de fusion de pesos lo hacen util para validar flujos de entrenamiento distribuido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 20-24 GB para inferencia comoda.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits, alrededor de 4-5 GB, aunque no se publican GGUF oficiales.
- GPU recomendadas para bf16: A100 40/80 GB, H100, H200 (el entrenamiento uso 4x H200).
- Consumer GPU: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en RTX 3090 (24 GB) tambien, con margen ajustado; en GPUs de 16 GB requeriria cuantizacion.
- Despliegue: vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF (no se proporcionan ficheros GGUF en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-bcall-v1-s75 | 8,19B | no disponible | Apache 2.0 | Fine-tune DPO experimental sobre Qwen3 8B |
| Qwen3 8B (base de la familia) | ~8B | no disponible en esta ficha | Apache 2.0 | Modelo generalista original; referencia de capacidades |
| Modelo base klear8b-planfmt-sftg-v3orth-...-s800 | ~8B | no disponible | Apache 2.0 | Checkpoint previo del mismo pipeline, sin DPO de plan |

La comparacion con alternativas de proposito general no es significativa: este modelo esta especializado en formato de plan y no se han publicado metricas que permitan situarlo frente a otros 8B.

## Limitaciones y advertencias

- Modelo de investigacion: la model card no documenta evaluacion de calidad ni benchmarks; no se recomienda para produccion sin validacion propia.
- Sesgos: no documentados; al heredar de Qwen3, arrastra los sesgos del modelo base y de los datos de SFT/DPO, en su mayoria privados.
- Riesgo de alucinacion: no cuantificado; el ajuste sobre formato de plan no garantiza veracidad factual.
- Idiomas: no se declaran; el soporte multilingue depende del modelo base y no esta verificado.
- Contexto: no se especifica la longitud de contexto efectiva tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de preferencias es privado y no se detalla su procedencia, lo que limita la trazabilidad.
- El nombre y la configuracion (h256, bcall, s75) son muy especificos; replicar resultados exige el codigo mopdRL y el dataset privado.
- Solo 23 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-bcall-v1-s75
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset privado referenciado: mseo3/klear8b-planfmt-revmask-sft (data/plan_swap_points_v1/pcdpo_v1, commit @19ca293d)
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- Paper, blog o demo: no disponibles
