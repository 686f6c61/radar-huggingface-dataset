# mradermacher/SatellaCortex-35B-A3B-v0.1-GGUF

## Resumen

SatellaCortex-35B-A3B-v0.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por EphAsad y distribuido en formato GGUF por mradermacher. El modelo parte de una arquitectura etiquetada como qwen4 y esta orientado a tareas de razonamiento, uso de herramientas (tool calling) y comportamiento agentico, con enfasis declarado en la autoverificacion y el anclaje (grounding) de respuestas. La nomenclatura del identificador sugiere 35B de parametros totales y 3B activos por token, aunque el recuento real de safetensors del repositorio asciende a 56.376.690.560 parametros, una discrepancia que conviene tener en cuenta.

El modelo se publica bajo licencia Apache 2.0 y se distribuye exclusivamente en ingles segun los metadatos de la model card. Su interes practico radica en que combina un perfil MoE (coste de inferencia reducido frente a un denso equivalente) con cuantizaciones GGUF listas para usar en llama.cpp y Ollama, lo que facilita su despliegue en hardware de consumo. El repositorio incluye ademas un componente multimodal (mmproj) que anade soporte de vision.

Esta ficha describe la version cuantizada en GGUF; el modelo base original es EphAsad/SatellaCortex-35B-A3B-v0.1. No se han publicado en la informacion disponible datos sobre longitud de contexto, composicion exacta del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en qwen4, transformer |
| Parametros totales | 56.376.690.560 (segun safetensors); el nombre indica 35B |
| Parametros activos | 3B (segun el identificador A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |
| Tamano del repositorio | 413,0 GB |
| Cuantizado por | mradermacher |
| Modelo base | EphAsad/SatellaCortex-35B-A3B-v0.1 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos sobre una base identificada como qwen4. En un MoE solo se activa un subconjunto de parametros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano total. El identificador A3B sugiere 3B de parametros activos, aunque la model card no detalla el numero de expertos, el mecanismo de enrutamiento ni la dimension oculta.

El entrenamiento combina varios datasets publicos: argilla/apigen-function-calling para capacidades de llamada a funciones, HuggingFaceH4/ultrachat_200k para dialogo conversacional, y nvidia/OpenMathReasoning y nvidia/OpenMathInstruct-2 para razonamiento matematico. La model card menciona el uso de LoRA y un ajuste en bf16, e incluye etiquetas que apuntan a tecnicas de autoverificacion y grounding, aunque no se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. No se documentan innovaciones de atencion o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento de varios pasos (multi-step reasoning) y modo de pensamiento con etiquetas think, segun las etiquetas del modelo.
- Llamada a herramientas y funciones (tool calling / function calling), respaldada por el dataset apigen-function-calling.
- Comportamiento agentico y autoverificacion de respuestas.
- Grounding, es decir, anclaje de respuestas a fuentes o contexto proporcionado.
- Razonamiento matematico, apoyado en los datasets OpenMathReasoning y OpenMathInstruct-2.
- Soporte multimodal (vision) mediante el componente mmproj incluido en el repositorio.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Agentes autonomos con llamada a herramientas: el modelo puede orquestar funciones externas (APIs, bases de datos) gracias a su entrenamiento especifico en function calling, integrandose en frameworks de agentes que encadenan varias llamadas.
- Asistente de atencion al cliente en ingles: gestiona conversaciones multi-turno y puede consultar sistemas internos mediante tool calling para resolver incidencias sin intervencion humana.
- Razonamiento matematico asistido: util para resolver problemas paso a paso y verificar resultados, aprovechando el entrenamiento sobre datasets de matematicas de NVIDIA.
- Generacion y revision de codigo con verificacion: su capacidad de autoverificacion permite usarlo en pipelines que generan parches y luego los validan antes de aplicarlos.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (35-37 GB) permiten ejecutarlo en GPU de consumo con suficiente VRAM mediante llama.cpp u Ollama.
- Analisis de documentos con componente visual: el mmproj habilita el procesamiento de imagenes junto a texto, util para extraer informacion de capturas o formularios.
- Sistemas de respuesta con grounding: en escenarios de recuperacion aumentada (RAG), el modelo puede anclar sus respuestas al contexto recuperado y reducir respuestas no fundamentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K en torno a 26 GB, Q4_K_M en torno a 37 GB, Q6_K en torno a 52 GB, Q8_0 en torno a 60 GB. El componente mmproj anade entre 0,7 y 1,0 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) no basta en una sola tarjeta; se requiere A100 40/80 GB, H100 o configuraciones multi-GPU. Las cuantizaciones Q2_K y Q3_K_S pueden caber en GPUs de 24-32 GB con offloading parcial.
- Cabe en GPU de consumo: solo las cuantizaciones mas agresivas (Q2_K, Q3_K_S) y con offloading parcial a RAM; el resto requiere hardware profesional o memoria unificada (por ejemplo, Apple Silicon con 64 GB o mas).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles; al ser MoE con pocos parametros activos, el throughput por token deberia ser superior al de un denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SatellaCortex-35B-A3B-v0.1 | 56,4B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | GGUF, safetensors | Razonamiento, tool calling, vision |
| Qwen2.5-32B | 32B densos | 128K (referencia) | Apache 2.0 | safetensors, GGUF | Denso, sin MoE; contexto amplio conocido |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K (referencia) | Apache 2.0 | safetensors, GGUF | MoE de referencia, sin tool calling nativo |

La comparativa es orientativa: no se dispone de datos de contexto ni benchmarks del modelo evaluado, por lo que las cifras de los alternativos corresponden a sus especificaciones publicas conocidas y no a una evaluacion directa frente a SatellaCortex.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B) y el recuento real de parametros (56,4B); conviene verificar el tamano efectivo antes de planificar hardware.
- Idiomas limitados al ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- No se documenta la longitud de contexto, lo que impide planificar tareas de contexto largo con garantias.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el grounding declarado no elimina este riesgo.
- No se publican benchmarks ni evaluaciones independientes, por lo que el rendimiento real es incierto.
- La model card es escasa en detalles de entrenamiento (tokens, composicion, alineacion), lo que dificulta reproducir o auditar el modelo.
- Aunque la licencia es Apache 2.0, el cumplimiento de las licencias de los datasets de entrenamiento debe verificarse de forma independiente.
- El soporte multimodal depende de usar el archivo mmproj junto al modelo; sin el, la capacidad de vision no esta disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SatellaCortex-35B-A3B-v0.1-GGUF
- Modelo base: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/SatellaCortex-35B-A3B-v0.1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#SatellaCortex-35B-A3B-v0.1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
