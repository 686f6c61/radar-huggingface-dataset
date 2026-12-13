# mradermacher/Darwin-35B-ZTC-ColdWeight-GGUF

## Resumen

Darwin-35B-ZTC-ColdWeight es un modelo de lenguaje de tipo mixtura de expertos (MoE) dispersa desarrollado por FINAL-Bench, distribuido en formato GGUF por mradermacher. El nombre hace referencia a su mecanismo distintivo, "zero-token-confidence" (ZTC), orientado a la estimacion de confianza y la calibracion en tareas de razonamiento con computo adaptativo en tiempo de inferencia. El modelo se presenta como parte de la "familia Darwin" y esta construido sobre una base Qwen4-MoE segun las etiquetas del repositorio, con un tamano nominal de 35B y aproximadamente 3B de parametros activos (etiqueta "a3b").

La relevancia del modelo reside en su enfoque hacia el razonamiento adaptativo: combina generacion con etiquetas think, chain-of-thought y tecnicas de test-time scaling como self-consistency o majority voting, apoyandose en la estimacion de incertidumbre para decidir cuando detener el razonamiento. Ademas, incluye soporte multilingue ingles-coreano y capacidades orientadas a RAG y "knowledge grounding" sobre Wikipedia en coreano. La licencia Apache 2.0 y la disponibilidad de pesos abiertos lo hacen atractivo para despliegues en produccion.

El repositorio GGUF, sin embargo, presenta una discrepancia notable: los pesos en safetensors declaran 56.376.690.560 parametros totales (unos 56,4B), frente al "35B" del nombre comercial. Esta ficha refleja ambos datos cuando corresponde y senala la ambiguedad en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (sparse MoE), base Qwen4-MoE segun etiquetas |
| Parametros totales | 56.376.690.560 (safetensors); nombre comercial "35B" |
| Parametros activos | Aproximadamente 3B (etiqueta "a3b") |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mixtura de expertos dispersa (sparse MoE) con un total declarado de 56,4B parametros y aproximadamente 3B activos por token, lo que permite un coste de inferencia proximo al de un modelo denso de 3B pese a la capacidad total. Las etiquetas del repositorio lo vinculan a la familia Qwen4-MoE, aunque no se detalla la configuracion exacta de expertos, el numero de capas ni la dimension del modelo. El componente multimodal (archivos mmproj) sugiere soporte de entrada de imagen, aunque la model card no lo describe.

El entrenamiento incorpora tecnicas de razonamiento con chain-of-thought (etiquetas think), computo adaptativo en tiempo de test (adaptive-compute, test-time-compute) y mecanismos de estimacion de confianza ("zero-token-confidence") orientados a la calibracion y la deteccion de incertidumbre. Se mencionan ademas tecnicas de self-consistency y majority voting, asi como un proceso de "evolucion de modelo" (evolutionary-model, model-evolution). No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con chain-of-thought y etiquetas think.
- Razonamiento cientifico y STEM, con enfasis declarado en GPQA y GPQA-Diamond.
- Matematicas y resolucion de problemas de razonamiento multi-paso.
- Estimacion de confianza, incertidumbre y calibracion (ZTC).
- Computo adaptativo en tiempo de inferencia y test-time scaling (self-consistency, majority voting).
- Soporte de agentes y razonamiento multi-paso.
- RAG y "knowledge grounding", con mencion especifica a Wikipedia en coreano.
- Capacidades conversacionales e instruct (chat, conversational, instruct).
- Multilingue: ingles y coreano.
- Soporte multimodal aparente (archivos mmproj incluidos), aunque no documentado en la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico asistido: el modelo esta orientado a tareas STEM y GPQA-Diamond, por lo que puede emplearse como asistente de analisis de problemas de fisica, quimica o biologia con razonamiento explicito paso a paso.
- RAG con control de confianza: gracias a la estimacion de incertidumbre (ZTC), puede integrarse en pipelines de recuperacion aumentada para decidir cuando responder con el contexto recuperado y cuando abstenerse o escalar a revision humana.
- Agentes multi-paso: su soporte de razonamiento encadenado y computo adaptativo lo hace adecuado para flujos de agente que requieren decidir dinamicamente cuanta computo dedicar a cada paso.
- Atencion al cliente bilingue (ingles-coreano): con soporte nativo de ambos idiomas, puede gestionar conversaciones multi-turno en entornos de soporte para mercados angloparlantes y coreanos.
- Generacion de codigo y asistencia de desarrollo: aunque no se documenta tool calling, el razonamiento estructurado permite su uso como asistente de programacion y explicacion de codigo.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (36,7 GB) permiten ejecucion en GPUs de gran capacidad o en configuraciones multi-GPU, util para prototipado local.
- Analisis documental con grounding: su enfasis en knowledge grounding y contexto largo lo hace apto para resumir y verificar documentos extensos frente a fuentes de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas mencionan GPQA y GPQA-Diamond, pero no se incluyen cifras concretas.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~25,6 GB; Q3_K_M ~29,5 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB.
- El repositorio completo ocupa 412,8 GB, lo que refleja el conjunto de todas las cuantizaciones.
- GPU recomendadas: H200 y DGX Spark aparecen mencionadas en las etiquetas; por tamano, una A100 80 GB o H100 permiten ejecutar Q8_0 o Q6_K con holgura.
- GPU de consumo: Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) requieren al menos 48 GB de VRAM; no caben en RTX 4090 (24 GB) en una sola GPU. Las cuantizaciones Q2_K y Q3_K_S (~25-28 GB) tampoco caben en 24 GB sin offloading.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y Text Generation Inference (TGI) mencionados en las etiquetas para el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Darwin-35B-ZTC-ColdWeight | 56,4B (nominal 35B) | ~3B | no disponible | Apache 2.0 | GGUF / safetensors |
| Qwen4-MoE (referencia de base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos concretos.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica "35B" pero los safetensors declaran 56,4B totales; conviene verificar el consumo real de memoria antes de dimensionar el despliegue.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos; el mecanismo ZTC mitiga pero no elimina el problema.
- La model card del repositorio GGUF es una plantilla de cuantizacion y no documenta el entrenamiento, los datos ni las capacidades reales del modelo base.
- El soporte multimodal (archivos mmproj) no esta descrito en la documentacion disponible; su funcionamiento no esta garantizado.
- No se documenta soporte de tool calling ni de function calling.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base original (FINAL-Bench/Darwin-35B-ZTC-ColdWeight) por si impone restricciones adicionales.
- El modelo base aparece con fecha de creacion en 2026 y pocas descargas (2029) y likes (1), lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Darwin-35B-ZTC-ColdWeight-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Darwin-35B-ZTC-ColdWeight-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Darwin-35B-ZTC-ColdWeight-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
