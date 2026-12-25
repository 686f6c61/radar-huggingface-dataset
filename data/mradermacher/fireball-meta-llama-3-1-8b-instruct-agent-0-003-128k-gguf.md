# mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-GGUF

## Resumen

Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-GGUF es la version cuantizada en formato GGUF del modelo EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K, un ajuste fino de Meta-Llama-3.1-8B-Instruct orientado a tareas de agente y con una ventana de contexto extendida a 128K tokens. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos populares para su uso con llama.cpp, Ollama y otros motores de inferencia local.

El modelo base pertenece a la familia Llama 3.1 de Meta, con 8.030 millones de parametros y licencia Apache 2.0. El ajuste fino de EpistemeAI esta orientado a comportamiento de agente (agentic), lo que lo hace relevante para desarrolladores que necesitan un modelo ligero capaz de ejecutar tareas multi-paso, uso de herramientas y razonamiento extendido en hardware de consumo.

La version GGUF facilita el despliegue local sin necesidad de GPUs de datacenter, ofreciendo cuantizaciones desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que permite ejecutar el modelo en equipos con 8-16 GB de VRAM o incluso en CPU con las cuantizaciones mas agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (segun nombre del modelo) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Meta-Llama-3.1-8B-Instruct, un transformer decoder-only con atencion por grupos (GQA) y 8.030 millones de parametros. La model card del repositorio cuantizado no proporciona detalles sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino de EpistemeAI. Los tags del repositorio mencionan `unsloth` y `trl`, lo que sugiere que el ajuste fino se realizo con las herramientas de Unsloth y la libreria TRL de Hugging Face, pero no se especifican hiperparametros ni composicion del dataset.

La innovacion principal respecto al Llama 3.1-8B-Instruct original es la extension del contexto a 128K tokens (indicada en el nombre del modelo, `128K`) y el enfoque en comportamiento de agente (`Agent-0.003`). La cuantizacion GGUF realizada por mradermacher es estatica (no imatrix en este repositorio; las versiones imatrix estan en un repositorio separado `i1-GGUF`). El proceso de cuantizacion utiliza `quantize_version: 2` y `output_tensor_quantised: 1` segun los metadatos de la model card.

## Capacidades

- Generacion de texto conversacional en ingles, con formato instruct.
- Comportamiento orientado a agente: el ajuste fino `Agent-0.003` sugiere capacidad para tareas multi-paso y uso de herramientas, aunque no se detallan las capacidades exactas en la model card.
- Razonamiento y generacion de codigo heredados de Llama 3.1-8B-Instruct.
- Ventana de contexto extendida a 128K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Compatibilidad con text-generation-inference (TGI) y transformers, segun los tags del repositorio.
- Soporte de cuantizacion GGUF para inferencia local con llama.cpp, Ollama y motores compatibles.
- Capacidad multilingue limitada: el modelo esta etiquetado solo para ingles (`en`).

## Casos de uso

- Agentes autonomos en local: el modelo puede ejecutar bucles de razonamiento multi-paso y llamadas a herramientas en entornos con recursos limitados, gracias a su tamano de 8B y a las cuantizaciones Q4_K_M (5,0 GB) que caben en GPUs de consumo.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos sin truncamiento, algo relevante para analisis de contratos, informes o codebases completos.
- Asistentes de codigo en IDE: con cuantizacion Q4_K_M o Q5_K_M se puede integrar en extensiones de editor para autocompletado y generacion de codigo con latencia aceptable en una RTX 4090 o similar.
- Chatbots de atencion al cliente en ingles: el formato instruct y el contexto largo permiten mantener conversaciones multi-turno con historial extenso, desplegable via Ollama o llama.cpp en servidores modestos.
- Pipelines de CI/CD para revision de codigo: el modelo puede analizar diffs y ficheros completos (gracias al contexto de 128K) y generar comentarios de revision, integrándose en flujos automatizados.
- Prototipado rapido de agentes en investigacion: al ser un GGUF ligero con licencia Apache 2.0, es adecuado para experimentar con frameworks de agentes (LangChain, LlamaIndex) en estaciones de trabajo sin GPU de datacenter.
- Inferencia en CPU: las cuantizaciones Q2_K (3,3 GB) e IQ3_XS (3,6 GB) permiten ejecutar el modelo en equipos sin GPU, util para demos y entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,3 GB
  - IQ3_XS: ~3,6 GB
  - Q3_K_S / IQ3_S: ~3,8 GB
  - Q4_K_S: ~4,8 GB
  - Q4_K_M: ~5,0 GB (recomendado por el autor como "fast, recommended")
  - Q5_K_M: ~5,8 GB
  - Q6_K: ~6,7 GB
  - Q8_0: ~8,6 GB
  - f16: ~16,2 GB
- Con contexto de 128K tokens, el overhead de KV cache puede anadir varios GB adicionales segun la implementacion; para contextos largos se recomienda GPU con 16-24 GB o cuantizaciones agresivas.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o f16 con contexto largo; RTX 3090/4080 (16 GB) para Q6_K o Q8_0 con contexto moderado; RTX 3060/4060 (8-12 GB) para Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI, segun tags), transformers con soporte GGUF, y motores compatibles con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-GGUF | 8,03B | 128K | Apache 2.0 | GGUF | Ajuste fino agentic de Llama 3.1-8B |
| Meta-Llama-3.1-8B-Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Modelo original de Meta |
| Llama-3.1-8B-Instruct-GGUF (mradermacher u otros) | 8,03B | 128K | Llama 3.1 Community License | GGUF | Cuantizaciones del original sin ajuste agentic |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa multilingue con contexto largo |

Nota: no se dispone de datos de benchmarks comparativos en la informacion proporcionada. La licencia Apache 2.0 del ajuste fino de EpistemeAI es mas permisiva que la Llama 3.1 Community License del modelo original de Meta, lo que puede ser relevante para uso comercial.

## Limitaciones y advertencias

- El modelo esta etiquetado solo para ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior al de Llama 3.1 original, que soporta multiples idiomas.
- No se han publicado benchmarks del ajuste fino `Agent-0.003`, por lo que no hay evidencia cuantitativa de mejora sobre el Llama 3.1-8B-Instruct base en tareas de agente.
- La model card del repositorio GGUF no documenta el dataset de entrenamiento ni el proceso de ajuste fino, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- Riesgo de alucinacion inherente a modelos de 8B, especialmente en tareas de razonamiento complejo o contextos muy largos.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_M o superiores para uso general.
- El contexto de 128K en GGUF puede requerir configuracion especifica de `n_ctx` en llama.cpp y consume VRAM adicional por el KV cache; no todos los motores soportan 128K de forma eficiente.
- Aunque la licencia del ajuste fino es Apache 2.0, el modelo base Llama 3.1 de Meta tiene su propia licencia (Llama 3.1 Community License) con restricciones para empresas con mas de 700 millones de usuarios mensuales; conviene revisar la compatibilidad legal en uso comercial.
- El repositorio tiene muy pocas descargas (98) y 0 likes, lo que sugiere poca validacion comunitaria del ajuste fino.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-GGUF
- Modelo base (ajuste fino): https://huggingface.co/EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
