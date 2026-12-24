# hanzoai/zen7

## Resumen

Zen 7 (35B-A3B) es el modelo abierto insignia de Hanzo AI en colaboracion con Zoo Labs Foundation (Zen LM). Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para razonamiento, generacion de codigo y uso como agente autonomo en entornos locales y en la nube.

La propuesta tecnica combina 256 expertos enrutados (top-8 mas un experto denso compartido) con 40 capas hibridas que alternan atencion lineal Gated DeltaNet y atencion completa dispersa QSA (3:1), sobre una estructura de 4 flujos Hyper-Connection. Ademas, incorpora una recurrencia central de 3 pasadas sobre las capas L12..27 y soporte nativo de tool calling para las 19 herramientas MCP canonicas de Hanzo, lo que lo posiciona como una alternativa orientada a flujos agenticos de codigo.

Su relevancia actual radica en que el modelo integra identidad, alineamiento calibrado de rechazo y capacidades agenticas directamente en los pesos, sin adaptadores externos, y se distribuye bajo licencia Apache 2.0 con variantes en safetensors BF16, GGUF (de Q2_K a Q8_0) y MLX (de 2 a 8 bits) para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con 40 capas hibridas (Gated DeltaNet + QSA), Hyper-Connection de 4 flujos y recurrencia central de 3 pasadas en L12..27 |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q2_K a Q8_0), MLX (2, 3, 4, 6 y 8 bits), BF16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF y MLX |

## Arquitectura y entrenamiento

Zen 7 emplea un transformer MoE disperso con 256 expertos enrutados mediante top-8 y un experto denso compartido. Las 40 capas son hibridas: tres capas de atencion lineal Gated DeltaNet por cada capa de atencion completa dispersa QSA, lo que reduce el coste computacional frente a atencion completa en todas las capas. Sobre esta base se anade una Hyper-Connection de cuatro flujos que actua como autopista de informacion entre capas, y un mecanismo de recurrencia central de tres pasadas aplicado sobre las capas L12 a L27, configurado mediante el archivo `zen7_loop_weights.safetensors` y la clave `zen7_loop` del `config.json`.

El modelo incorpora alineamiento de rechazo calibrado (`zen7_align`) orientado a reducir falsos rechazos en tareas tecnicas y de seguridad benignas sin relajar la proteccion frente a peticiones daninas. Tambien incluye soporte nativo de tool calling con etiquetas de tipo tool_call para las 19 herramientas MCP canonicas de Hanzo (fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills y hanzo) y un modo de ejecucion minimalista denominado Freehand, con un prompt de ejecucion de aproximadamente 165 palabras, timeouts establecidos por el modelo, gestion propia del contexto y medicion por turno. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento interno basado en recurrencia central de 3 pasadas.
- Generacion y edicion de codigo en contextos agenticos.
- Tool calling nativo compatible con 19 herramientas MCP canonicas de Hanzo.
- Ejecucion agentica multi-paso mediante el modo Freehand, con gestion autonoma de contexto y timeouts.
- Capacidades multilingues en ingles, chino y otros idiomas.
- Identidad y conocimiento del ecosistema Hanzo/Lux/Zoo integrados en los pesos, sin system prompt externo.
- Alineamiento de rechazo calibrado para tareas tecnicas y de seguridad.
- Decodificacion especulativa DFlash 2 (block-diffusion) y Latent Sparse Attention (LSA) en hanzo-engine.
- No se mencionan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede resolver tareas de edicion, refactorizacion y generacion de codigo con soporte nativo de tool calling sobre `fs`, `code`, `git` y `exec`, integrándose en extensiones de editor o agentes CLI.
- Agente autonomo de tareas de desarrollo: mediante el modo Freehand, el modelo planifica, ejecuta y verifica subtareas con timeouts propios y medicion por turno, adecuado para pipelines de integracion continua o entornos sandbox.
- Automatizacion de navegacion y control de interfaz: las herramientas `browser`, `computer` y `ui` permiten orquestar flujos de automatizacion sobre paginas web y aplicaciones de escritorio.
- Analisis y gestion de repositorios: con las herramientas `git`, `workspace` y `code`, el modelo puede auditar cambios, resumir commits o generar propuestas de parche en repositorios grandes.
- Ejecucion local en portatiles Apple Silicon: las variantes MLX de 2 a 8 bits permiten desplegar el modelo en Mac con memoria unificada moderada, manteniendo acceso a las capacidades agenticas.
- Servicio de asistencia tecnica especializado: el alineamiento de rechazo calibrado reduce negativas innecesarias en consultas tecnicas legitimas, lo que mejora la experiencia en soporte de seguridad y sistemas.
- Investigacion y experimentacion con arquitecturas hibridas: la combinacion de DeltaNet, QSA, Hyper-Connection y recurrencia central lo convierte en una plataforma para estudiar atencion lineal y enrutamiento MoE a escala 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las paginas oficiales hanzo.ai/zen7 y hanzo.ai/benchmarks#zen7 para resultados de producto, pero no incluye cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 70 GB de pesos; en GGUF Q8_0, en torno a 35-38 GB; en Q4, unos 18-20 GB; en Q2_K, aproximadamente 12-14 GB. Los parametros activos (~3B) reducen el coste por token, no la huella de memoria.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; L40S o RTX 6000 Ada para cuantizaciones Q8/Q4; RTX 4090 (24 GB) viable en Q4 con contexto moderado.
- Consumer GPU: cabe en RTX 4090 y tarjetas de 24 GB en cuantizaciones Q4 o inferiores; en 16 GB solo con Q2_K/Q3 y contexto recortado.
- Apple Silicon: variantes MLX de 2 a 8 bits; la MLX 2-bit es la opcion mas ligera para Mac con memoria unificada reducida; la 4-bit es la recomendada por el autor para Mac.
- Opciones de despliegue: hanzo-engine (Metal, CUDA y ROCm), llama.cpp y Ollama con los GGUF de zenlm, y MLX en Apple Silicon. Compatibilidad con vLLM o TGI no se menciona en la informacion disponible.
- Latencia y throughput: no disponibles. La model card cita decodificacion especulativa DFlash 2 y Latent Sparse Attention (LSA) como aceleradores, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B / ~3B | no disponible | Apache 2.0 | Safetensors BF16, GGUF, MLX |
| zen6-nano (2B/4B/9B) de Hanzo AI | 2B, 4B y 9B | no disponible | no disponible en la informacion proporcionada | MLX |
| zen7-max (roadmap) | 2T+ | no disponible | no disponible | Anunciado |
| Zen 8 (roadmap) | 3T+ objetivo | no disponible | no disponible | Anunciado |

La model card no incluye comparaciones con modelos de terceros de tamano o categoria equivalentes, por lo que la comparativa se limita a la propia familia Zen.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad independientes en la informacion disponible.
- Riesgo de alucinacion no cuantificado; como todo modelo MoE de gran tamano, requiere verificacion en tareas de codigo y ejecucion de herramientas.
- La longitud de contexto no esta especificada, lo que dificulta planificar despliegues con ventanas largas.
- El soporte de idiomas se limita a ingles, chino y "multilingue" generico; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar avisos de atribucion y las condiciones de las herramientas MCP y del ecosistema Hanzo referenciadas.
- El alineamiento de rechazo calibrado busca reducir falsos rechazos; en entornos sensibles conviene evaluar con casos propios antes de produccion.
- El modelo depende funcionalmente de hanzo-engine para aprovechar DFlash 2, LSA y las optimizaciones nativas; con otros runners se pierden prestaciones.
- El proyecto se presenta con descargas y likes nulos en el momento de la consulta y con fecha de creacion reciente (diciembre de 2026), por lo que la comunidad y el soporte son todavia limitados.
- La model card esta en ingles y presenta elementos promocionales (roadmap de zen7-max y Zen 8) que no corresponden a capacidades actuales del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen7
- Safetensors BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- MLX 2-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- MLX 6-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- MLX 8-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7: https://github.com/hanzoai/zen7
- Pagina de producto: https://hanzo.ai/zen7
- Benchmarks: https://hanzo.ai/benchmarks#zen7
- White paper: https://papers.hanzo.ai/pdfs/zen7_whitepaper.pdf
- Blog de investigacion: https://papers.hanzo.ai y https://hanzo.blog
- Zen 8 (diseno abierto): https://hanzo.ai/zen8 y https://hanzo.ai/beta/zen8
- Zoo Labs Foundation: https://zoo.ngo
- Otros: https://hips.hanzo.ai, https://zips.zoo.ngo, https://hanzo.ai
