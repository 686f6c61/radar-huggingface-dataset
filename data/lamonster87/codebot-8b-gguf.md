# lamonster87/codebot-8b-gguf

## Resumen

CodeBot 8B es un ajuste fino de Qwen2.5-Coder-7B-Instruct publicado por el usuario lamonster87, orientado a la depuracion automatica de scripts cientificos en Python y a la generacion de herramientas reutilizables verificables. Se distribuye unicamente como archivo GGUF cuantizado en Q4_K_M (4,68 GB) y forma parte del denominado SideQuestAI Lawrence 4-Brain Autonomous Research Cluster, un conjunto de modelos coordinados para investigacion autonoma.

El modelo se entrena mediante QLoRA SFT seguido de DPO contrastivo de reparacion sobre trazas de error reales de Python cientifico (solvers numericos con NumPy/SciPy, cargadores de series de deformacion de ondas gravitacionales en HDF5, catalogos astrofisicos en JSON poco densos y comprobaciones dimensionales del SI). Su proposito es reparar scripts de experimentos roto y promover modulos de herramientas cientificas verificadas dentro del cluster.

Su relevancia actual es acotada: es un modelo de nicho, con cero descargas y cero likes en el momento de la ficha, pensado para un pipeline concreto (firewall de seguridad AST + sandbox de ejecucion Python aislado). No aporta parametros nuevos respecto al modelo base; el valor anadido esta en el ajuste de dominio y en el formato de despliegue empaquetado para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct); detalles internos no disponibles |
| Parametros totales | 7B nominales (el nombre del repo indica 8B; tamaño real derivado del modelo base no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto nativo del modelo base no disponible; el Modelfile usa num_ctx=3072 por defecto |
| Tipos de cuantizacion | Q4_K_M (unica publicada, 4,68 GB) |
| Idiomas soportados | No disponibles en la model card (heredados de Qwen2.5-Coder-7B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

CodeBot 8B parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal estandar. Sobre ese modelo base se aplica QLoRA SFT y, a continuacion, DPO contrastivo de reparacion. El dataset de ajuste se compone de miles de trazas de error (tracebacks) reales de Python cientifico, con ejemplos de solvers numericos NumPy/SciPy, carga de series de deformacion de ondas gravitacionales desde HDF5, catalogos astrofisicos en JSON y verificaciones dimensionales del sistema internacional.

No se publican cifras de tokens de entrenamiento, composicion exacta del dataset, hiperparametros ni detalles del pipeline de DPO. La model card tampoco describe innovaciones tecnicas propias mas alla del ajuste de dominio; el grueso de la arquitectura es el del modelo base de Alibaba. El repositorio incluye un Modelfile para Ollama y recomienda ejecutar el modelo junto a un firewall de seguridad AST y un sandbox aislado de Python con numpy, scipy, sympy y h5py.

## Capacidades

- Generacion de codigo Python, con especial enfasis en codigo cientifico (NumPy, SciPy, SymPy, h5py).
- Depuracion de scripts a partir de tracebacks: diagnostico de errores y generacion de parches.
- Reparacion AST-safe: el autor indica que el modelo se disena para emitir cambios compatibles con un firewall AST previo a la ejecucion.
- Manejo de catalogos JSON poco densos y ficheros HDF5.
- Comprobaciones dimensionales y de unidades del SI.
- Generacion de herramientas reutilizables para promover en el sandbox del cluster.
- Capacidad multilingue: no disponible (no declarada en la model card).
- Soporte de tool calling y function calling: no disponible (no declarado en la model card).
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito en su rol dentro del cluster, pero no documentado como capacidad formal.
- Modo de pensamiento o etiquetas think: no mencionado.

## Casos de uso

- Reparacion automatica de scripts de investigacion: el modelo recibe un traceback junto con el codigo fuente y propone un parche; encaja en un pipeline donde un firewall AST valida el cambio antes de aplicarlo.
- Depuracion de solvers numericos: para errores de convergencia o dimensiones en codigo NumPy/SciPy, el ajuste con trazas reales de solvers permite proponer correcciones especificas del dominio.
- Carga de datos cientificos en HDF5: generacion y correccion de codigo que lee series de deformacion de ondas gravitacionales, un caso presente en el dataset de entrenamiento.
- Validacion de unidades y dimensiones: revision de calculos fisicos para detectar inconsistencias en el sistema internacional antes de ejecutar el experimento.
- Generacion de herramientas de sandbox: creacion de modulos Python autonomos que, tras verificacion, se promueven como herramientas reutilizables del cluster.
- Parsing de catalogos astrofisicos en JSON: escritura de codigo robusto para catalogos poco densos y con campos variables.
- Orquestacion dentro del Lawrence 4-Brain: uso como "cerebro" de herramientas dentro de un sistema multi-modelo que coordina ScienceBot, MathWhiz y el meta-brain.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita cifras de actividad del cluster (48 modulos verificados, mas de 4.394 reparaciones correctas registradas, 79 parches aplicados), pero no incluye evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB con Q4_K_M (el archivo pesa 4,68 GB), mas overhead de contexto (num_ctx=3072 por defecto).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para mayor throughput, A10, L4 o A100/H100 sobran.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM con Q4_K_M.
- Opciones de despliegue: Ollama (la model card incluye un Modelfile), llama.cpp, y cualquier runtime GGUF (LM Studio, text-generation-webui). vLLM y TGI requeririan pesos en safetensors, no publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CodeBot 8B (este) | 7B base / nombre 8B | 3072 por defecto en Modelfile | Apache 2.0 | Solo GGUF Q4_K_M en HF | Ajuste de nicho en depuracion cientifica Python |
| Qwen2.5-Coder-7B-Instruct | 7B | 32K nativo (segun modelo base) | Apache 2.0 | Pesos y cuantizaciones multiples | Modelo base; mas generalista |
| Qwen2.5-Coder-14B-Instruct | 14B | 32K nativo | Apache 2.0 | Pesos y cuantizaciones multiples | Mayor capacidad general, no ajustado a trazas cientificas |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16K | Licencia propia (restricciones) | Pesos y cuantizaciones | Alternativa generalista de codigo |

Comparativa basada en modelos conocidos; no se dispone de datos de rendimiento de CodeBot 8B frente a ellos.

## Limitaciones y advertencias

- Riesgo de alucinacion en parches de codigo: al ser un modelo de 7B ajustado sobre un dominio muy especifico, los parches deben validarse siempre con un firewall AST y un sandbox aislado antes de ejecutarse.
- Sesgos: no disponibles; no hay documentacion sobre sesgos de idioma, dominio o estilo.
- Contexto efectivo limitado: el Modelfile usa 3072 tokens; scripts de experimentos largos pueden requerir truncado o dividir la tarea.
- Idiomas: no se documentan; el codigo Python y los tracebacks son en gran parte en ingles, con riesgo de bajo rendimiento en castellano.
- Unica cuantizacion publicada: Q4_K_M; no hay versiones en safetensors, FP16 ni con cuantizacion mayor, lo que limita la precision maxima alcanzable.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales documentadas.
- Madurez: repo con 0 descargas y 0 likes; el modelo esta pensado para un sistema concreto (SideQuestAI Lawrence) y su uso generalizado no esta acreditado.
- La model card describe el modelo con categorias muy especializadas (sandbox toolsmith, AST-safe repair); conviene tratarlo como componente de un pipeline y no como asistente de codigo general.

## Enlaces

- Hugging Face: https://huggingface.co/lamonster87/codebot-8b-gguf
- Pesos Q4_K_M: https://huggingface.co/lamonster87/codebot-8b-gguf/resolve/main/codebot-8b.Q4_K_M.gguf
- Modelfile para Ollama: https://huggingface.co/lamonster87/codebot-8b-gguf/resolve/main/Modelfile.codebot-8b
- Sitio del cluster: https://sidequestai.org
- Telemetria del cluster: https://sidequestai.org/stats.json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio hermano (ScienceBot 8B): https://huggingface.co/lamonster87/sciencebot-8b-gguf
- Repositorio hermano (Lawrence Meta-Brain): https://huggingface.co/lamonster87/lawrence-metabrain
- Repositorio hermano (MathWhiz Prover): https://huggingface.co/lamonster87/mathwhiz-prover
- Repositorio hermano (ScienceBot 4B): https://huggingface.co/lamonster87/sciencebot-4b-gguf
