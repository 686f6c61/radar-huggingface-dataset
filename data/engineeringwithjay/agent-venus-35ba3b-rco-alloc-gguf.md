# EngineeringWithJay/Agent-Venus-35BA3B-RCO-alloc-GGUF

## Resumen

Agent-Venus-35BA3B-RCO-alloc-GGUF es una cuantizacion GGUF no uniforme del modelo inclusionAI/Agent-Venus-35BA3B, publicada por EngineeringWithJay. El modelo base es un MoE de tipo Qwen4MoeForConditionalGeneration con 40 capas, 256 expertos enrutados con top-8, un experto compartido de 512 y una atencion hibrida GatedDeltaNet / QSA sparse attention. Los autores del modelo base son inclusionAI y el repo cuantizado se distribuye bajo licencia Apache-2.0.

La cuantizacion aplica la asignacion por tensor Q3_K RCO publicada por ISTA-DASLab para Qwen4-35B-A3B (objetivo 3,50 bpw, medido 3,4985 bpw sobre 34,53B pesos) usando `llama-quantize` con una imatrix de wikitext-2. El resultado es un unico fichero GGUF de 57,58 GB que contiene 16,61 GB de tensores cuantizados y 40,96 GB de tabla n-gram en F16.

Es relevante porque permite ejecutar un MoE de 35B activos en entornos con memoria limitada sin reentrenar, a costa de una degradacion medida de perplejidad del +3,92% frente al donante F16. La ausencia de evaluacion en benchmarks y de conversor de vision lo limita a cargas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE con atencion hibrida GatedDeltaNet / QSA sparse attention), 40 capas, 256 expertos enrutados top-8, experto compartido de 512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura del repo indica 35BA3B, sin desglose oficial en los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K con asignacion RCO no uniforme (3,50 bpw objetivo, 3,4985 bpw medido); tabla n-gram en F16; 22 tensores `indexer.q_proj`/`indexer.k_proj` en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 57.575.669.792 bytes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 40 capas, 256 expertos enrutados con seleccion top-8 y un experto compartido de 512 unidades. La atencion es hibrida: combina GatedDeltaNet con QSA sparse attention, e incluye una tabla n-gram de 160.003.584 x 128 entradas (20,5B parametros) denominada `per_layer_token_embd.weight`. Los tensores se cuantizaron a partir de un donante F16 de 112,8 GB convertido con `convert_hf_to_gguf.py --outtype f16` de llama.cpp master `fd36a77cf` (912 tensores).

La cuantizacion es no uniforme: se aplica la asignacion Q3_K RCO de ISTA-DASLab diseñada para Qwen4-35B-A3B, con cobertura de 911/911 tensores de la asignacion, 0 ausentes y 1 extra (la tabla n-gram, fuera de la busqueda RCO). La imatrix se construyo con `llama-imatrix` sobre wikitext-2-raw (64 chunks, ctx 512, `-ngl 34`). No se ejecuto refinamiento GSQ ni busqueda RCO en este build; la asignacion se tomo sin modificar del repositorio de ISTA-DASLab. La tabla n-gram se mantuvo en F16 (40,96 GB) para evitar perdidas, y 22 tensores `indexer.q_proj`/`indexer.k_proj` permanecieron en F16 en lugar de BF16 porque `llama-quantize` rechaza cuantizarlos.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo texto.
- Soporte de tool calling y function calling, segun la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso; la card recomienda esfuerzo de razonamiento `xhigh`/`high` y definiciones propias de herramientas.
- Soporte multilingue: no disponible.
- Capacidad de vision: no incluida en este GGUF (la torre de vision del modelo HF no se convirtio).
- Compatible con endpoints (tag `endpoints_compatible`).
- La model card no documenta etiquetas think; no se publica ninguna referencia explicita a modos de pensamiento en esta build.

## Casos de uso

- Agente conversacional de atencion al cliente: el modelo puede mantener conversaciones multi-turno y hacer tool calling para consultar sistemas internos; la cuantizacion reduce la memoria necesaria para desplegarlo en servidores GPU de gama media.
- Automatizacion de busquedas y extraccion de datos: el modelo puede invocar APIs externas via function calling en flujos multi-paso, encadenando consultas y resumiendo resultados.
- Generacion de codigo asistida en entornos con restricciones de VRAM: la version Q3_K permite ejecutar inferencia local en estaciones de trabajo con GPU de consumo, integrándose en editores o scripts CLI.
- Analisis de documentos con conversaciones largas: el modelo de texto puede resumir y responder preguntas sobre documentos cuando se gestiona la ventana de contexto en aplicaciones tipo RAG; el contexto oficial no esta publicado en la informacion disponible.
- Prototipado de flujos agenticos con herramientas personalizadas: permite iterar sobre definiciones de herramientas y prompts de razonamiento `high`/`xhigh` antes de migrar a un despliegue mayor.
- Evaluacion de cuantizaciones MoE: el fichero es util como referencia reproducible para comparar perplejidad de Q3_K RCO frente al donante F16 en tareas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (AIME, GPQA, LiveCodeBench) en la informacion disponible. Solo existe una comprobacion de perplejidad sobre wikitext-2-raw (`wiki.test.raw`, 5 chunks, ctx 512):

| Modelo | PPL |
|---|---:|
| Donante F16 GGUF (conversion llama.cpp) | 8,4257 ± 0,71582 |
| Agent-Venus-35BA3B-GSQ-RCO-Q3_K.gguf | 8,7563 ± 0,74095 |

Incremento relativo: +3,92% (+0,3306 PPL).

## Requisitos de hardware

- Tamaño en disco: 57,58 GB (fichero unico GGUF); el repo ocupa 57,6 GB.
- La tabla n-gram (41 GB, F16) y el embedding de tokens se mantienen en CPU/SSD por parte de llama.cpp independientemente de `-ngl`, segun la model card.
- Entran en GPU los 16,61 GB de tensores cuantizados; con `-ngl 99` el reparto real dependera del backend.
- VRAM estimada: no disponible de forma oficial; por logica de reparto, la parte cuantizada (~16,6 GB) mas cabeceras puede caber en GPUs de 24 GB (RTX 4090, A6000) y con holgura en A100/H100 de 40/80 GB, siempre que la tabla n-gram permanezca en CPU/RAM/SSD.
- RAM/SSD recomendados: no disponibles; el diseno sugiere al menos 41 GB de RAM o almacenamiento rapido para la tabla n-gram.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), con soporte Qwen4 requerido (rama master `fd36a77cf`, ver incidencia ggml-org/llama.cpp#33626). No se indica compatibilidad con vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Formato |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-RCO-alloc-GGUF (este) | 56,38B totales (metadatos Hub) | No disponible | Solo PPL wikitext-2: 8,7563 | Apache-2.0 | GGUF Q3_K RCO + tabla F16 |
| inclusionAI/Agent-Venus-35BA3B (base) | No disponible | No disponible | No disponible | Apache-2.0 | Pesos HF del modelo base |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | Apache-2.0 | GGUF GSQ-RCO (tabla n-gram BF16 o Q8_0) |
| Qwen4-35B-A3B (base sobre el que se diseño la asignacion) | 35B-A3B segun nomenclatura | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La imatrix se construyo con wikitext-2-raw, no con datos generados por el modelo ni con texto agentico/de tool use; para cargas de agentes conviene evaluar antes de desplegar.
- No hay evaluacion en benchmarks de razonamiento o codigo; solo una comprobacion de perplejidad (+3,92% relativo).
- No se ejecuto refinamiento GSQ ni busqueda RCO; la asignacion es la de ISTA-DASLab para Qwen4-35B-A3B aplicada tal cual a Agent-Venus.
- La cuantizacion Q3_K puede degradar tareas sensibles al detalle numerico; no se han medido efectos en tool calling ni agentes.
- No incluye torre de vision; el conversor de vision no se ejecuto y el `mmproj` de ISTA no se probo con este fichero, por lo que las capacidades visuales no estan disponibles.
- Los 22 tensores `indexer.q_proj`/`indexer.k_proj` quedan en F16 en lugar de BF16 por restriccion de `llama-quantize`; implica ligero incremento de tamaño sin penalizacion conocida.
- La tabla n-gram de 41 GB en F16 condiciona el despliegue: se mantiene en CPU/SSD, lo que puede introducir latencia y requiere suficiente RAM/almacenamiento.
- Licencia Apache-2.0 heredada del modelo base; verificar atribuciones de GSQ/RCO (IST-DASLab, Apache-2.0) y del modelo base.
- Sesgos conocidos: no disponibles.
- Idiomas e idioma de entrenamiento: no disponibles.
- La model card recomienda esfuerzo `xhigh`/`high` y definiciones propias de herramientas para el modelo base; no hay garantia de que la version cuantizada mantenga el mismo comportamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EngineeringWithJay/Agent-Venus-35BA3B-RCO-alloc-GGUF
- Modelo base: inclusionAI/Agent-Venus-35BA3B (referenciado en la model card)
- Asignacion RCO de referencia: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Incidencia de soporte Qwen4 en llama.cpp: ggml-org/llama.cpp#33626
- Repositorio GSQ: https://github.com/IST-DASLab/GSQ
- Repositorio RCO: https://github.com/IST-DASLab/RCO
- Evaluacion GSQ-RCO: https://github.com/IST-DASLab/GSQ-RCO-eval
- Herramienta de conversion y cuantizacion: https://github.com/ggml-org/llama.cpp
