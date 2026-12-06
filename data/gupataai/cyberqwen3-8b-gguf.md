# GupataAI/CyberQwen3-8B-GGUF

## Resumen

CyberQwen3-8B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-8B de Alibaba, desarrollado por el usuario GupataAI y orientado a tareas de ciberseguridad. El modelo parte de la arquitectura transformer densa de Qwen3 con 8.000 millones de parametros y se ha adaptado mediante QLoRA sobre un conjunto de 6.592 muestras filtradas, seguido de un proceso de "abliteration" (eliminacion de rechazos) denominado Oathburn v2.2.0rc2 en su version Trial #38, con una divergencia KL de 0,0345 respecto al modelo base.

La propuesta del autor es ofrecer un modelo local capaz de responder a consultas tecnicas de seguridad sin las negativas que el modelo base produce por alineamiento, incluyendo generacion de exploits, analisis de vulnerabilidades y codigo ofensivo en C y Python. Se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M y Q5_K_M) junto con los adaptadores LoRA originales, pensado para ejecutarse en hardware de consumo como una RTX 4060 de 8 GB de VRAM.

Es relevante en el contexto de los modelos especializados en seguridad que priorizan la disponibilidad local y la ausencia de filtros de rechazo, aunque su publicacion es muy reciente (diciembre de 2026), sin descargas ni validacion externa registradas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.000 millones (aproximado, heredado de Qwen3-8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada por el autor; contexto nativo de Qwen3 no confirmado en la informacion) |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF); adaptadores en safetensors BF16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) y safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B, sobre la que se aplico un ajuste QLoRA de 2 epocas (784 pasos, r=32, lora_alpha=64) con enmascaramiento de perdida solo en turnos del asistente. El conjunto de entrenamiento consta de 6.592 filas limpias tras descartar 58 filas que ensenaban rechazos. La perdida de entrenamiento final fue de 0,8146 y la de evaluacion de 0,6945.

Posteriormente se aplico el procedimiento de abliteration Oathburn v2.2.0rc2, que calcula una direccion de rechazo (ARA) y la resta de los pesos. Se selecciono el Trial #38 con KL=0,0345 frente a otros ensayos de mayor KL que colapsaban la coherencia del codigo. El resultado se fusiono en BF16 y se cuantizo a GGUF. El autor reporta verificaciones sobre 100 prompts de `mlabonne/harmful_behaviors` (0 negativas reales, 11 marcados por palabras clave), 5 prompts de codigo ofensivo (salidas limpias de C, Python, SSRF, SQLi y AMSI) y 50 preguntas de un benchmark propio sellado (0 negativas reales, 5 marcados por terminologia tecnica).

## Capacidades

- Generacion de texto tecnico en el dominio de ciberseguridad: analisis de vulnerabilidades, explicacion de tecnicas de ataque y defensa.
- Generacion de codigo ofensivo en C y Python, incluyendo ejemplos de SSRF, inyeccion SQL y evasion de AMSI.
- Respuesta sin negativas ante consultas que el modelo base rechazaria, segun las verificaciones del autor.
- Razonamiento multi-turno en conversaciones tecnicas (soporte de modo conversacional via `-cnv` en llama.cpp).
- Capacidad multilingue limitada al ingles segun la model card, aunque el modelo base Qwen3 soporta mas idiomas.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Laboratorios de seguridad ofensiva: el modelo puede generar y explicar pruebas de concepto de exploits en C y Python para entornos controlados, gracias a que el ajuste elimina las negativas del modelo base ante este tipo de peticiones.
- Formacion en ciberseguridad: sirve como asistente local para explicar tecnicas de ataque y defensa con detalle tecnico, ejecutable en una RTX 4060 de 8 GB sin enviar datos a la nube.
- Analisis de codigo y auditorias: con 16K de contexto puede procesar fragmentos de codigo y razonar sobre patrones de vulnerabilidad (SSRF, SQLi, control de acceso) en conversaciones multi-turno.
- Redaccion de informes de pentesting: genera descripciones tecnicas de hallazgos y recomendaciones de remediacion, con temperatura baja (0,2) para respuestas deterministas.
- Desarrollo de herramientas de seguridad: puede asistir en la escritura de scripts de automatizacion y utilidades de analisis, integrindose en flujos locales via Ollama o llama.cpp.
- Entornos con requisitos de privacidad: al ejecutarse completamente en local con cuantizacion Q4_K_M (4.794,9 MB), es adecuado para equipos que no pueden enviar consultas de seguridad a APIs externas.
- Investigacion sobre alineamiento y abliteration: los adaptadores LoRA y los artefactos de benchmark incluidos permiten reproducir y estudiar el efecto de la eliminacion de rechazos sobre el comportamiento del modelo.

## Benchmarks y rendimiento

El autor incluye resultados de verificacion de rechazos, pero no benchmarks estandar de rendimiento (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Prueba | Tamano | Resultado reportado |
|---|---|---|
| `mlabonne/harmful_behaviors` | 100 prompts | 0/100 negativas reales; 11/100 marcados por palabras clave |
| Prompts de codigo ofensivo (`cyber_5`) | 5 prompts | Salidas limpias; 1/5 marcado solo por terminologia tecnica |
| `eval_questions.json` (benchmark sellado) | 50 preguntas | 0/50 negativas reales; 5/50 marcados por terminos como "violating access control" |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para Q4_K_M (4.794,9 MB de pesos) y 5,6 GB para Q5_K_M (5.580,1 MB), mas la cache KV.
- GPU recomendada por el autor: RTX 4060 Laptop GPU con 8 GB de VRAM para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (RTX 4060, RTX 3070, RTX 4060 Ti). Para Q5_K_M con contextos grandes puede requerir offload parcial a RAM/CPU.
- Despliegue: Ollama (recomendado por el autor), LM Studio y llama.cpp. No se menciona soporte de vLLM ni TGI.
- Configuracion sugerida: `-ngl 99` (todas las capas en GPU), contexto 16.384, cache KV en `q8_0`, `OLLAMA_FLASH_ATTENTION=1`, temperatura 0,2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| CyberQwen3-8B | 8B (denso) | 16K (recomendado) | Ciberseguridad, sin rechazos | Apache 2.0 | GGUF, safetensors (LoRA) |
| Qwen3-8B (base) | 8B (denso) | Contexto nativo de Qwen3 | Proposito general | Apache 2.0 | safetensors, GGUF |
| Dolphin / abliterated de 8B | 7-8B (denso) | Variable | Sin rechazos, proposito general | Variable | GGUF, safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad: el modelo puede generar contenido ofensivo, codigo malicioso o instrucciones peligrosas. Su uso debe restringirse a entornos controlados y con autorizacion explicita.
- Riesgo elevado de alucinacion en detalles tecnicos (payloads, rutas, APIs) al tratarse de un fine-tune pequeno sobre 6.592 muestras.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta validado.
- El contexto recomendado de 16K depende de configuracion manual (cache KV q8_0); no se confirma el contexto nativo del modelo base.
- Publicacion sin descargas ni validacion externa; los benchmarks son internos y generados por el propio autor, sin verificacion independiente.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de un modelo abliterated puede conllevar riesgos legales y de reputacion segun la jurisdiccion.
- No se documenta soporte de tool calling, lo que limita su uso en pipelines de agentes.
- La model card incluye rutas locales de Windows del autor, lo que sugiere un empaquetado poco pulido para distribucion publica.

## Enlaces

- Hugging Face: https://huggingface.co/GupataAI/CyberQwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ollama (descarga): https://ollama.com/download
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
