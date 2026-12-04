# mradermacher/vox-mens-qwen3.5-9b-GGUF

## Resumen

vox-mens-qwen3.5-9b-GGUF es la distribucion en formato GGUF del modelo brbrainerd/vox-mens-qwen3.5-9b, un ajuste fino del modelo Qwen 3.5 de 9.000 millones de parametros. La cuantizacion la ha realizado mradermacher, un autor habitual en el ecosistema de pesos cuantizados para llama.cpp, y ofrece 12 variantes que van desde 3,9 GB (Q2_K) hasta 18 GB (f16). El modelo base es un fine-tuning mediante QLoRA sobre Qwen 3.5, orientado a tareas de codigo y conversacion, con etiquetas que indican el uso de gated delta networks y compatibilidad con candle y transformers.

El modelo resuelve el problema de desplegar un LLM de ~9B en hardware de consumo o en entornos con recursos limitados, manteniendo la calidad del modelo original mediante cuantizaciones K-quant e IQ. Es relevante ahora porque Qwen 3.5 es una de las familias abiertas mas recientes y este paquete GGUF permite ejecutarlo con llama.cpp, Ollama o cualquier runtime compatible sin necesidad de GPU de datacenter.

La informacion publicada por el autor es escasa: no se detallan los datos de entrenamiento, la composicion del dataset ni los resultados de benchmarks. La model card del cuantizador remite al modelo base y a la guia de uso de GGUF de TheBloke, sin aportar metricas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5, con gated delta networks (segun etiquetas del autor) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen 3.5 de 9B realizado con QLoRA, segun las etiquetas del repositorio. La etiqueta gated-delta-networks sugiere la presencia de mecanismos de atencion lineal con compuertas delta, una variante de las arquitecturas hibridas que combinan atencion tradicional con capas recurrentes lineales para reducir el coste computacional en contextos largos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado.

El cuantizador no ha publicado imatrix ni cuantizaciones ponderadas, solo estaticas. La model card incluye las etiquetas code, conversational y not-trained, esta ultima probablemente indicando que el modelo base no fue entrenado para alguna capacidad concreta (posiblemente tool calling o vision), aunque no se aclara. No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational.
- Generacion de codigo, segun la etiqueta code.
- Ajuste fino mediante QLoRA sobre Qwen 3.5, lo que hereda las capacidades generales del modelo base.
- Soporte de tool calling / function calling: no disponible (la etiqueta not-trained sugiere que podria no estar entrenado para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base Qwen 3.5 suele ser multilingue; no confirmado.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (5,7 GB) el modelo cabe en GPUs de consumo de 8 GB o superiores, permitiendo ejecutar un LLM de ~9B sin conexion a servicios en la nube.
- Prototipado rapido de asistentes conversacionales: la variante Q4_K_S (5,5 GB) permite iterar en local con llama.cpp u Ollama antes de escalar a produccion.
- Generacion de codigo en entornos con recursos limitados: la etiqueta code indica que el modelo esta orientado a tareas de programacion; puede integrarse en editores o scripts CLI mediante el servidor de llama.cpp.
- Evaluacion de calidad de cuantizaciones: el paquete ofrece 12 variantes, lo que permite comparar el impacto de la cuantizacion en tareas concretas antes de fijar una version para produccion.
- Educacion e investigacion: al ser Apache 2.0 y caber en hardware asequible, es util para experimentos academicos sobre fine-tuning y evaluacion de LLMs.
- Despliegue en dispositivos edge con poca memoria: la variante Q2_K (3,9 GB) permite ejecutar el modelo en equipos con 6-8 GB de RAM, a costa de menor calidad.
- Integracion en pipelines de CI/CD para revision de codigo: mediante el binario llama-server se puede exponer una API compatible con OpenAI y conectar a herramientas de analisis estatico o revision automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4 GB (Q2_K) y 18 GB (f16), pasando por 5,5-5,7 GB en Q4_K_S/Q4_K_M y 9,6 GB en Q8_0.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para las variantes de mayor precision.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB o una RTX 4060 Ti 16 GB para Q4/Q5/Q6; las variantes Q2_K y Q3_K_S pueden caber en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El repositorio indica endpoints_compatible y compatibilidad con candle.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vox-mens-qwen3.5-9b-GGUF | ~8,95B | no disponible | Apache 2.0 | GGUF | Fine-tuning QLoRA de Qwen 3.5, solo ingles |
| Qwen 3.5 9B (base) | ~9B | no disponible | Apache 2.0 (segun Qwen) | safetensors | Modelo original sin ajuste, multilingue |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Alternativa ampliamente soportada, multilingue |
| Mistral 7B Instruct | 7,3B | 32K | Apache 2.0 | safetensors, GGUF | Menor tamano, contexto mas corto |

La comparativa es orientativa: no hay datos de benchmarks publicados para el modelo ajustado que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- No se han publicado benchmarks, por lo que la calidad real del ajuste fino frente al modelo base es desconocida.
- La etiqueta not-trained sugiere que algunas capacidades (posiblemente tool calling) no fueron entrenadas; conviene validar antes de usarlas en produccion.
- Riesgo de alucinacion inherente a los LLM de este tamano, agravado por la falta de datos de evaluacion.
- Las cuantizaciones Q2_K y Q3 degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen 3.5 y del ajuste fino original antes de uso comercial.
- No hay informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos eticos.
- El repositorio ocupa 81,4 GB en total; descargar solo la variante necesaria para evitar consumo innecesario de disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/vox-mens-qwen3.5-9b-GGUF
- Modelo base: https://huggingface.co/brbrainerd/vox-mens-qwen3.5-9b
- Dataset de evaluacion: https://huggingface.co/datasets/brbrainerd/vox-mens-eval-vox-lang-bench
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#vox-mens-qwen3.5-9b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
