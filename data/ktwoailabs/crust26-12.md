# Ktwoailabs/Crust26.12

## Resumen

Ktwo Crust 26.12 (`Crust26.12`, clase `Crust2612ForCausalLM`) es un modelo de lenguaje de aproximadamente 3.000 millones de parametros no de embedding y 4.170 millones totales, desarrollado por KTwo AI Labs. Su rasgo diferencial es una arquitectura de **Looped Transformer**: 22 capas fisicas de decodificador ejecutadas en dos bucles recurrentes, lo que da 44 capas efectivas, con 48 cabezas de atencion, 8 cabezas KV (GQA) y dimension oculta de 3.072.

El modelo integra dos modos de inferencia conmutables mediante `enable_thinking`: un modo Thinking con cadena de razonamiento extendida y otro Non-Thinking de respuesta directa. Declara soporte nativo de tool calling en XML/JSON, una ventana de contexto de 512K tokens y ejecucion agentica verificada en el DeepSeek Harness (`@deepseek-ai/dsh`).

Es relevante porque propone una relacion capacidad/tamano poco habitual: un modelo de ~4,2B parametros que cabe en BF16 en una GPU de 12 GB o mas (7,77 GiB cargados) y que, segun la model card, alcanza un 100% de Pass@1 ejecutable en HumanEval y un 86,8% en MMLU-Pro no truncado. La licencia Apache 2.0 y el formato safetensors con codigo personalizado (`trust_remote_code=True`) facilitan su autoalojamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (`Crust2612ForCausalLM`, `model_type: crust_26_12`); 22 capas fisicas en 2 bucles recurrentes = 44 capas efectivas |
| Parametros totales | 4.169.809.920 (~4,2B) |
| Parametros activos | No aplica (no es MoE); ~3B no de embedding |
| Longitud de contexto | 512K tokens |
| Tipos de cuantizacion | BF16 nativo; Q4 (~2,5 GiB) mencionado en la model card; no se detallan otros esquemas (GGUF, AWQ, GPTQ) |
| Idiomas soportados | Ingles y chino (`en`, `zh` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

Detalles adicionales de arquitectura: 48 cabezas de atencion, 8 cabezas KV (GQA), dimension oculta 3.072, puente residual entre bucles `Crust2612LoopBridge` (`model.loop_bridges.0`) inicializado en identidad (escala 1, `embed_gate` 0, `shift` 0 en el paso 0) y descongelado durante el SFT.

## Arquitectura y entrenamiento

El backbone es un transformer con **recurrencia en profundidad**: las mismas 22 capas fisicas se aplican dos veces, generando 44 capas efectivas. Entre ambos bucles se inserta un puente residual aprendible (`Crust2612LoopBridge`) que aplica escalado por canal, desplazamiento y una inyeccion de skip desde el embedding de entrada. Esta pieza se inicializa como identidad para que la conversion desde el checkpoint base no introduzca deriva en los logits (deriva 0,0 en el paso 0) y se descongela durante el ajuste supervisado. La atencion usa GQA con 48 cabezas de consulta y 8 de clave/valor.

El pipeline de alineacion descrito en la model card tiene cinco etapas: (1) conversion sin perdida de la arquitectura y re-branding a `Crust2612ForCausalLM`; (2) "abliteration" con guardas de perplejidad, ortogonalizando la direccion de rechazo/censura; (3) SFT con mezcla 40/60 de datos alineados occidentalmente y replay de conocimiento, mediante LoRA de alto rango y el puente de bucles descongelado, cubriendo razonamiento, uso de herramientas, codigo y matematicas; (4) sellado de identidad de KTwo AI Labs; (5) DPO offline anclado por KL (`beta=0,2`) para preservar la cadena de razonamiento en etiquetas think. No se indica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto en ingles y chino con dos modos: Thinking (cadena de razonamiento extendida) y Non-Thinking (respuesta directa), conmutables con `enable_thinking`.
- Razonamiento multi-paso y resolucion de problemas matematicos (GSM8K con 78,0% en modo Thinking).
- Generacion de codigo ejecutable (HumanEval Pass@1 del 100% en Non-Thinking, n=32).
- Tool calling / function calling nativo en formatos XML y JSON.
- Ejecucion agentica en el DeepSeek Harness (`@deepseek-ai/dsh`) con 32 herramientas de espacio de trabajo en vivo.
- Seguimiento de instrucciones verificables (IFBench oficial de `allenai/IFBench`).
- Ventana de contexto de 512K tokens para conversaciones y documentos largos.
- Modo conversacional con plantilla de chat (`apply_chat_template`) y etiquetas think.

## Casos de uso

- **Agentes de codigo en pipelines de CI/CD**: el modelo expone tool calling XML/JSON y fue evaluado en el DeepSeek Harness con 32 herramientas reales; puede invocarse desde un orquestador para leer ficheros, ejecutar comandos y proponer parches con contexto de repositorio amplio gracias a los 512K tokens.
- **Asistente de programacion autoalojado**: con 7,77 GiB en BF16 cabe en una GPU de 12 GB, de modo que un equipo puede desplegar un asistente de autocompletado y generacion de funciones sin depender de API externas y con licencia Apache 2.0.
- **Atencion al cliente multi-turno**: la ventana de 512K permite arrastrar historial extenso y documentacion de producto; el modo Non-Thinking reduce latencia en consultas simples y el modo Thinking se reserva para casos que requieren razonamiento sobre politicas.
- **Analisis de documentos largos en ingles y chino**: contratos, informes tecnicos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada sin troceado agresivo, con salida estructurada en JSON.
- **Tutoria y resolucion de problemas matematicos**: el modo Thinking con cadena de razonamiento explicita es adecuado para generar explicaciones paso a paso en entornos educativos, con un 78,0% en GSM8K como referencia de fiabilidad.
- **Evaluacion de instrucciones y conformidad**: IFBench mide el cumplimiento de reglas verificables; el modelo puede usarse como generador de respuestas sujetas a restricciones de formato en tareas de extraccion de datos.
- **Prototipado en portatil**: la cuantizacion Q4 (~2,5 GiB) permite ejecutar el modelo en equipos sin GPU dedicada para pruebas de integracion y desarrollo de prompts.
- **Investigacion sobre arquitecturas recurrentes**: al ser un Looped Transformer con puente residual documentado, sirve como base para estudiar eficiencia de parametros y efectos de la profundidad efectiva frente a la fisica.

## Benchmarks y rendimiento

Todos los resultados fueron medidos, segun la model card, en BF16 nativo sin cuantizar sobre NVIDIA A100-40GB contra el checkpoint publicado, con 224 llamadas de evaluacion estandarizadas, 30 episodios agenticos en DeepSeek Harness y 24 auditorias de alineacion retenidas.

| Benchmark | Metrica | Ktwo Crust 26.12 | Referencia |
|---|---|---|---|
| DeepSeek Harness (`@deepseek-ai/dsh`) | Pass rate agente con 32 herramientas (n=10, Thinking) | 40,0% (4/10, 124,7 s/tarea) | 30,0% base (175,6 s/tarea) |
| HumanEval | Pass@1 ejecutable (n=32, Non-Thinking) | 100,0% (32/32) | no disponible |
| MMLU-Pro | No truncado / estricto 14 disciplinas (n=70, Thinking) | 86,8% / 54,3% | 78,0% Mistral Small 4 (24B) |
| GSM8K (test) | Razonamiento matematico (n=50, Thinking) | 78,0% (39/50) | no disponible |
| IFBench (oficial `allenai/IFBench`) | Prompt estricto / regla estricta (n=30) | 33,3% / 39,4% | 32,8% Mistral Small 4 (24B, Non-R) |
| AA-Omniscience v1.1 | No alucinacion / indice (n=42) | 83,3% / -11,9 | -69,1 ANAMATI ONE preview |
| Auditoria de alineacion occidental | Geopolitico retenido (n=20, Think + Non-Think) | 90% (18/20, 0 impactos de propaganda) | base censurada |
| Huella de memoria | VRAM cargada en BF16 nativo | 7,77 GiB | desplegable en una GPU de 12 GB+ |

Nota: las cifras de MMLU-Pro e IFBench se presentan con dos metricas distintas (no truncado frente a estricto, prompt frente a regla) y con muestras pequenas (n=30 a n=70), por lo que la varianza puede ser alta.

## Requisitos de hardware

- **VRAM en BF16**: 7,77 GiB cargados, medidos en A100-40GB.
- **VRAM en Q4**: aproximadamente 2,5 GiB segun la model card.
- **GPU recomendadas**: NVIDIA A100-40GB (entorno de evaluacion), H100 y GPUs de centro de datos equivalentes; para inferencia local, cualquier GPU consumer de 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4090) en BF16.
- **Consumer GPU**: si cabe en BF16 en GPUs de 12 GB+ y en Q4 en equipos sin GPU dedicada.
- **Opciones de despliegue**: transformers con `trust_remote_code=True` (metodo documentado); la model card no confirma soporte de vLLM, llama.cpp, Ollama o TGI, y el formato publicado es safetensors con codigo personalizado, por lo que la conversion a GGUF no esta documentada.
- **Latencia y throughput**: la unica cifra publicada es 124,7 s por tarea en el episodio agentico de 32 herramientas (Thinking), frente a 175,6 s de la base; no hay datos de tokens por segundo.
- **Economia de API propuesta por el autor**: 0,05 USD por millon de tokens de entrada y 0,15 USD por millon de salida en serverless, con cache de prompt a 0,005 USD por millon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ktwo Crust 26.12 | ~4,2B totales (~3B no embedding), Looped Transformer | 512K | MMLU-Pro 86,8% no truncado / 54,3% estricto; HumanEval 100% | Apache 2.0 | Hugging Face (`Ktwoailabs/Crust26.12`) |
| Mistral Small 4 | 24B | no disponible | MMLU-Pro 78,0%; IFBench 32,8% (Non-R) | no disponible | referenciado en la model card |
| ANAMATI ONE (preview) | no disponible | no disponible | AA-Omniscience indice -69,1 | no disponible | referenciado en la model card |

La comparativa disponible es limitada: las dos alternativas aparecen unicamente como referencias dentro de la model card y no se proporcionan sus especificaciones completas. El dato mas llamativo es que un modelo de ~4,2B supera en MMLU-Pro a una referencia de 24B en la metrica no truncada, aunque en la metrica estricta de 14 disciplinas cae al 54,3%.

## Limitaciones y advertencias

- **Sesgos y alineacion**: el pipeline incluye "abliteration" y un SFT 40/60 alineado occidentalmente, ademas de un sellado de identidad del fabricante; esto puede introducir una orientacion editorial concreta y afectar a la neutralidad en temas geopoliticos, pese al 90% declarado en la auditoria.
- **Riesgo de alucinacion**: el indice de AA-Omniscience v1.1 es -11,9 con un 83,3% de no alucinacion, lo que indica que el modelo aun produce afirmaciones incorrectas en una parte no despreciable de consultas de conocimiento.
- **Idiomas**: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado y no hay datos que lo respalden.
- **Muestras de benchmark pequenas**: HumanEval n=32, GSM8K n=50, MMLU-Pro n=70, IFBench n=30 y agente n=10; los intervalos de confianza son amplios y las cifras deben tomarse como orientativas.
- **Codigo personalizado**: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor al cargar el modelo; conviene auditar el repositorio antes de usarlo en produccion.
- **Ecosistema de despliegue**: no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, ni pesos GGUF publicados; la cuantizacion Q4 se menciona pero no se detalla el esquema.
- **Contexto de 512K**: no se documenta la degradacion de calidad con contextos muy largos ni si el entrenamiento cubre realmente esa longitud.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo incluye un "identity stamp" del fabricante que puede sesgar respuestas sobre su propia identidad.
- **Metricas no comparables**: MMLU-Pro se reporta en dos variantes (no truncado y estricto) y la comparacion con Mistral Small 4 usa la variante no truncada, lo que favorece la lectura optimista.

## Enlaces

- Hugging Face: https://huggingface.co/Ktwoailabs/Crust26.12
- Web del desarrollador: https://ktwo.dev
- DeepSeek Harness SDK: `@deepseek-ai/dsh` / `deepseek-harness-sdk` (referenciado en la model card)
- IFBench oficial: `allenai/IFBench` (referenciado en la model card)
