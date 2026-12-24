# ggufvault/AgentCPM-Explore-GGUF

## Resumen

AgentCPM-Explore-GGUF es la version cuantizada en formato GGUF del modelo openbmb/AgentCPM-Explore, un modelo de lenguaje de 4.020 millones de parametros orientado a tareas de agente y generacion conversacional. La cuantizacion la publica el usuario ggufvault, que distribuye pesos estaticos K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) pensados para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base deriva de la linea Qwen/Qwen3-4B-Thinking-2507, por lo que hereda una arquitectura Qwen3ForCausalLM de 4.020 millones de parametros y una ventana de contexto maxima de 262.144 tokens.

El modelo resuelve el problema de ejecutar un modelo agentico de 4B con plantilla de chat tipo ChatML y soporte de tool calling en entornos locales sin GPU de centro de datos. Su relevancia actual radica en la combinacion de contexto extremadamente largo (256K tokens), una licencia permisiva Apache 2.0 y paquetes GGUF listos para consumir en runtimes de amplia adopcion, lo que facilita prototipar agentes multi-paso en portatiles o estaciones de trabajo con GPU de consumo.

La ficha se centra en la variante GGUF publicada por ggufvault; los datos de arquitectura, entrenamiento y benchmarks proceden del modelo base y de su ancestro Qwen3-4B-Thinking-2507, que la model card cita como referencia previa a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.411.424.256 (metadatos del Hub); 4.02B indicado en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant via llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/AgentCPM-Explore-i1-GGUF |
| Idiomas soportados | ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio etiquetado con library_name: transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only con attention causal. La ventana de contexto maxima es de 262.144 tokens y la plantilla de chat embebida en el GGUF es ChatML ("Qwen / Thinking-Ready", 4.168 caracteres, compatible con `--jinja`) con tokens de parada `<|im_end|>` y `<|im_start|>`. La plantilla incluye soporte nativo de function calling mediante bloques `<tools>` y `<tool_call>` en XML, con argumentos en JSON, y un mecanismo de multi-step tool use rastreado en la plantilla Jinja2.

La model card no detalla la composicion del dataset de preentrenamiento ni el uso de RLHF o DPO en el modelo base openbmb/AgentCPM-Explore; unicamente indica que la cuantizacion se calibro con el corpus `bartowski_v6` de GGUFVault, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. El ancestro declarado es Qwen/Qwen3-4B-Thinking-2507.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con cadena de pensamiento (lineage Qwen3 Thinking; la model card lo describe como "Thinking-Ready").
- Soporte de tool calling / function calling mediante bloques `<tools>` y `<tool_call>` con argumentos JSON.
- Razonamiento multi-paso orientado a agentes (la plantilla Jinja2 gestiona `multi_step_tool`).
- Matematicas y razonamiento simbolico (rendimiento medido en AIME25, HMMT25 y GSM8K en la calibracion del ancestro).
- Generacion y resolucion de codigo (LiveCodeBench v6, CFEval, OJBench en el ancestro).
- Instrucciones y alineacion (IFEval, Arena-Hard v2, WritingBench en el ancestro).
- Capacidad multilingue limitada al ingles segun el campo `language`.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos de incidencias sin truncar, y usar tool calling para consultar sistemas internos de pedidos o facturacion.
- Agentes de automatizacion de tareas con APIs: la plantilla embebida soporta `<tools>` y `<tool_call>`, de modo que un orquestador puede pasar un conjunto de funciones JSON y el modelo emitira llamadas estructuradas aptas para un bucle ReAct.
- Asistentes de codigo en IDE local: con Q4_K_M o Q5_K_M cabe en una GPU de consumo y puede atender tareas de autocompletado, explicacion y refactorizacion sobre el contexto de un repositorio pequeno dentro de los 256K tokens.
- Analisis de documentos extensos en local: la ventana de 256K permite cargar contratos, informes tecnicos o expedientes completos en una sola pasada sin chunking, util para resumen y extraccion de datos con Ollama o llama.cpp.
- Resolucion de problemas matematicos y razonamiento paso a paso: el linaje Qwen3 Thinking exhibe resultados en AIME25 (81,3) y HMMT25 (55,5) en su version de referencia, por lo que sirve para tutoria asistida y generacion de soluciones razonadas.
- Prototipado de agentes con evaluacion local: el repo incluye cuantizaciones de 8 a 4 bits y una calibracion orientada a tool/CoT, lo que permite medir trade-offs de precision frente a rendimiento en portatiles antes de desplegar en produccion.
- Generacion asistida de codigo en pipelines CI/CD: como modelo pequeno y ejecutable en CPU o GPU modesta, puede integrarse como paso de revision estatica o generacion de parches en entornos con restricciones de coste.

## Benchmarks y rendimiento

La model card reproduce los resultados del ancestro Qwen/Qwen3-4B-Thinking-2507 (cifras previas a la cuantizacion). No se publican resultados del modelo AgentCPM-Explore ni de las cuantizaciones GGUF concretas.

| Benchmark | Qwen3-4B-Thinking-2507 | Qwen3-4B Thinking | Qwen3-30B-A3B Thinking |
|---|---|---|---|
| MMLU-Pro | 74.0 | 70.4 | 78.5 |
| MMLU-Redux | 86.1 | 83.7 | 89.5 |
| GPQA | 65.8 | 55.9 | 65.8 |
| SuperGPQA | 47.8 | 42.7 | 51.8 |
| AIME25 | 81.3 | 65.6 | 70.9 |
| HMMT25 | 55.5 | 42.1 | 49.8 |
| LiveBench 20241125 | 71.8 | 63.6 | 74.3 |
| LiveCodeBench v6 | 55.2 | 48.4 | 57.4 |
| CFEval | 1852 | 1671 | 1940 |
| OJBench | 17.9 | 16.1 | 20.7 |
| IFEval | 87.4 | 81.9 | 86.5 |
| Arena-Hard v2 | 34.9 | 13.7 | 36.3 |
| Creative Writing v3 | 75.6 | 61.1 | 79.1 |
| WritingBench | 83.3 | 73.5 | 77.0 |
| BFCL-v3 | 71.2 | 65.9 | 69.1 |
| TAU1-Retail | 66.1 | 33.9 | 61.7 |
| TAU1-Airline | 48.0 | 32.0 | 32.0 |
| TAU2-Retail | 53.5 | 38.6 | 34.2 |
| TAU2-Airline | 58.0 | 28.0 | 36.0 |

## Requisitos de hardware

- VRAM estimada para inferencia (4.020 millones de parametros): Q8_0 aproximadamente 4,5-5 GB con overhead de contexto; Q6_K en torno a 3,5-4 GB; Q5_K_M alrededor de 3-3,3 GB; Q4_K_M en el entorno de 2,5-2,8 GB. Con la ventana de 256K tokens el consumo de KV cache crece de forma proporcional y puede superar con creces el peso del modelo.
- GPU recomendadas para cuantizaciones Q8_0/Q6_K: RTX 4080, RTX 4090 (24 GB), L4 (24 GB), A100 (40/80 GB) o H100 (80 GB) si se usa el contexto completo.
- Cabe en GPU de consumo: si, con Q4_K_M o Q5_K_M en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 4070) para contextos moderados; en CPU con llama.cpp o Ollama funciona, aunque con latencias mayores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repo declara `endpoints_compatible`.
- Latencia y throughput: no disponible; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentCPM-Explore-GGUF (este repo) | 4.02B | 256K | Benchmarks no publicados para el modelo cuantizado | apache-2.0 | GGUF en HF (ggufvault) |
| Qwen3-4B-Thinking-2507 (ancestro directo) | 4.02B | 256K | AIME25 81,3; MMLU-Pro 74,0; BFCL-v3 71,2 | apache-2.0 (según Qwen3) | Pesos originales en HF |
| Qwen3-4B Thinking | 4.02B | 256K (heredado) | AIME25 65,6; MMLU-Pro 70,4 | apache-2.0 | Pesos originales en HF |
| Qwen3-30B-A3B Thinking | 30,5B totales (3B activos, MoE) | 256K (heredado) | MMLU-Pro 78,5; AIME25 70,9 | apache-2.0 | Pesos originales en HF |

Las cifras de referencia de la tabla proceden de la model card del repo cuantizado; no constan comparativas independientes del propio AgentCPM-Explore frente a otros agentes de 4B.

## Limitaciones y advertencias

- La model card solo declara ingles como idioma soportado; el rendimiento en castellano no esta validado.
- El modelo base es AgentCPM-Explore, pero los unicos benchmarks listados son los de Qwen3-4B-Thinking-2507; no hay evidencia publicada del rendimiento tras el ajuste agentico ni tras la cuantizacion GGUF.
- La cuantizacion introduce perdida de precision respecto a los pesos originales; Q4_K_M puede degradar la exactitud en tareas de matematicas y tool calling, por lo que conviene validar Q6_K o Q8_0 en produccion.
- Uso de contexto muy largo (256K) incrementa el consumo de KV cache y puede ralentizar la generacion; los runtimes GGUF pueden requerir configuraciones especificas de RoPE scaling.
- Riesgo de alucinacion y de llamadas a herramientas con argumentos erroneos, como en cualquier modelo de 4B con razonamiento encadenado; conviene validar el JSON de salida con esquema.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero el repositorio es una cuantizacion de terceros (ggufvault) y no el modelo oficial de OpenBMB; revisar atribuciones y trazabilidad antes de uso en produccion.
- Repositorio sin descargas ni likes registrados en el momento de la ficha; no es un artefacto ampliamente validado por la comunidad.
- El field `library_name: transformers` del repo GGUF indica compatibilidad con la libreria de Transformers, pero el formato nativo de los pesos es GGUF; para cargarlo en transformers puede requerir librerias adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/AgentCPM-Explore-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repo de cuantizaciones iMatrix: https://huggingface.co/ggufvault/AgentCPM-Explore-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/AgentCPM-Explore
- Ancestro declarado: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp
