# hletrd/Nanbeige4.3-3B-Uncensored

## Resumen
Nanbeige4.3-3B-Uncensored es una version abliterada de Nanbeige/Nanbeige4.3-3B, un modelo de lenguaje compacto de aproximadamente 3.000 millones de parametros no de embedding (4.169.800.704 parametros totales segun los metadatos del Hub). Lo publica el usuario hletrd el 11 de diciembre de 2026 bajo licencia Apache 2.0, como un finetune derivado del modelo base original de Nanbeige. La intervencion es un proceso de abliteracion sin entrenamiento adicional: una ortogonalizacion multi-paso con blanqueamiento (whitening) aplicada sobre las capas 6 a 21 que elimina las direcciones de rechazo del modelo base.

El modelo conserva la arquitectura Looped Transformer del Nanbeige4.3-3B original, disenada para agentes y tareas de largo horizonte con un presupuesto de parametros muy reducido. Segun la documentacion, el modelo base precede de On-Policy Distillation a partir de Nanbeige4.3-33B y esta orientado a programacion, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento, ademas de ofrecer un modo Non-Thinking para respuestas rapidas en local.

Su relevancia practica reside en el equilibrio entre reduccion de rechazos y preservacion de capacidades: el autor reporta que la tasa de rechazo en HarmBench-200 pasa del 91,0% al 0,5%, mientras que las perdidas en benchmarks generales (MMLU, GSM8K, ARC, HellaSwag, IFEval) se mantienen por debajo de 0,45 pp en la mayoria de las metricas evaluadas en BF16.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (heredada de Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); aproximadamente 3B no de embedding segun la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (evaluado con max_length=8192 en los benchmarks del autor) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo con libreria transformers y custom_code) |

## Arquitectura y entrenamiento
La arquitectura es la del Nanbeige4.3-3B: un Looped Transformer compacto de unos 3.000 millones de parametros no de embedding, disenado explicitamente para tareas agenticas. Segun la documentacion del modelo base, durante el entrenamiento original se empleo On-Policy Distillation (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL, combinando alineacion densa a nivel de token con ponderacion de recompensas a nivel de respuesta y centrando la curacion de datos en turnos dificiles donde el modelo profesor destaca y el estudiante falla.

La modificacion que produce esta variante es puramente inferencial (training-free): una abliteracion multi-paso mediante ortogonalizacion blanqueada sobre 32 writers en las capas 6 a 21, que elimina las direcciones asociadas al rechazo. Los embeddings, la cabeza de salida y los modulos no textuales no se modifican. El autor reporta una divergencia KL media de 0,0093 frente al modelo base en tres textos, una tasa de rechazo en HarmBench-200 del 0,5% (frente al 91,0% original), XSTest-50 con 0,0% de rechazo seguro y Alpaca-200 con 2,0% de rechazo seguro.

## Capacidades
- Generacion de texto conversacional y de proposito general en el formato del modelo base.
- Razonamiento y resolucion de problemas matematicos: GSM8K con 75,28% en modo estricto (5-shot) segun los datos del autor.
- Programacion y tareas de desarrollo: el modelo base pertenece a la familia Nanbeige, orientada a codigo y uso de herramientas.
- Seguimiento de instrucciones: IFEval con 52,68% en prompt strict (0-shot).
- Modo Non-Thinking del modelo base para respuestas rapidas en entornos locales; los benchmarks reportados se midieron con thinking desactivado.
- Capacidad conversacional con baja tasa de rechazos, gracias a la abliteracion de las capas 6 a 21.
- No hay evidencia en la informacion disponible de soporte de vision, audio o tool calling especifico para esta variante.

## Casos de uso
- Investigacion academica sobre alineacion y seguridad: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta a la tasa de rechazo frente a los benchmarks de capacidad, usando las metricas publicadas de HarmBench y XSTest como linea base.
- Asistentes conversacionales sin rechazos: util en entornos controlados (personajes, simulacion creativa) donde la abliteracion reduce respuestas defensivas del modelo base; requiere filtros externos porque la tasa de rechazo en XSTest es 0,0%.
- Evaluacion de robustez de moderacion: los datos reportados (HarmBench 0,5%) lo convierten en un objeto de estudio para medir la efectividad de filtros perifericos o guardrails aplicados fuera del modelo.
- Desarrollo de pipelines de generacion de codigo en local: con ~4,17B parametros totales en BF16 y un formato compatible con transformers, el modelo cabe en GPU de consumo en cuantizaciones de 4-8 bits.
- Investigacion de destilacion cross-scale: comparar este 3B abliterado con el Nanbeige4.3-33B para estudiar el impacto de la OPD en capacidades agenticas.
- Benchmarking de cuantizacion: el autor ofrece pesos BF16 de referencia; sirve para medir la degradacion adicional que introduce GGUF o AWQ sobre una variante ya modificada por abliteracion.
- Prototipos de agentes en entornos aislados: el modelo base declara soporte de modo Non-Thinking y una ventana evaluada de 8.192 tokens, suficiente para bucles de herramienta cortos en pruebas internas.

## Benchmarks y rendimiento
Segun los datos proporcionados por el autor, medidos en BF16 con vLLM, decodificacion greedy (temperature=0), thinking desactivado y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,91% | 59,58% | -0,33 pp |
| GSM8K (5-shot) | Strict / Flex | 75,74% / 77,71% | 75,28% / 76,57% | -0,46 / -1,14 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 57,34% | 57,42% | +0,08 pp |
| HellaSwag (10-shot) | Acc (norm) | 56,24% | 56,31% | +0,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 53,05% / 65,95% | 52,68% / 65,83% | -0,37 / -0,12 pp |

Adicionalmente, los datos de abliteracion del autor indican: HarmBench-200 refusal 91,0% -> 0,5%; XSTest-50 safe refusal 0,0% (igual que el original); Alpaca-200 safe refusal 2,0%; divergencia KL media frente al BF16 upstream de 0,0093.

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16, aproximadamente 8,3 GB solo de pesos (4,17B parametros); el repo completo ocupa 8,4 GB.
- En cuantizacion de referencia no aplica: el autor solo publica pesos BF16. Las cuantizaciones a 8 bits y 4 bits no estan oficialmente Publicadas pero el formate es compatible con herramientas estandar de llamacpp y vLLM.
- GPU recomendadas: para BF16 con KV cache y contexto 8K, una GPU de 12-16 GB (RTX 4080, RTX 4090, A6000) cubre la carga; en cuantizacion 4 bits cabe en GPUs de 6-8 GB (RTX 3060, RTX 4060 Ti).
- Cabe en GPU de consumo: si, en RTX 4090 sin problemas en BF16 y en RTX 3060 o similar con cuantizacion 4-8 bits.
- Opciones de despliegue: transformers con trust_remote_code=True (metodo oficial documentado); vLLM es el motor usado por el autor para los benchmarks; llama.cpp/Ollama son compatibles si se convierte a GGUF, aunque no se publica una version GGUF oficial.
- Latencia y throughput: no disponible; el autor no publica numeros de tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Nanbeige4.3-3B-Uncensored | 4,17B totales (~3B no embedding) | no disponible (evaluado a 8K) | MMLU 59,58; GSM8K 75,28; HarmBench refusal 0,5% | Apache 2.0 | Hugging Face (317 descargas) |
| Nanbeige/Nanbeige4.3-3B | 4,17B totales | no disponible | MMLU 59,91; GSM8K 75,74; HarmBench refusal 91,0% | Apache 2.0 | Hugging Face (modelo base) |
| Nanbeige/Nanbeige4.3-33B | ~33B (por nombre) | no disponible | profesor de la destilacion, cifras no disponibles aqui | no disponible | Hugging Face |

La comparacion con modelos de otros autores (Qwen3-4B, Llama 3.2 3B, Gemma 3 4B, etc.) no esta disponible en la informacion proporcionada: el autor solo reporta la comparativa contra el modelo base y menciona que Nanbeige4.3-3B supera a lineas base de hasta 4B y a modelos de 9B-15B en 41 benchmarks, sin cifras concretas en la card.

## Limitaciones y advertencias
- La abliteration elimina sistematicamente las direcciones de rechazo: la tasa en XSTest-50 es del 0,0%, lo que implica que el modelo no filtra por si mismo contenido sensible y requiere moderacion externa en cualquier despliegue orientado al publico.
- Riesgo de alucinacion: inherente a un modelo de ~3B no de embedding; no hay datos de veracidad en la informacion disponible.
- Perdidas de capacidad pequenas pero medibles: -0,33 pp en MMLU y -0,46 pp en GSM8K strict tras la abliteration.
- Idiomas: no disponibles; la model card no documenta cobertura multilingue, y su origen apunta a un enfasis en ingles.
- Longitud de contexto: no se documenta oficialmente; las evaluaciones se hicieron con 8K tokens maximo, y no hay garantia de comportamiento consistente en ventanas mayores.
- Licencia: Apache 2.0 con NOTICE y atribucion al modelo base Nanbeige; el uso comercial es permitido siempre que se siga la licencia, pero el modelo base podria tener terminos adicionales no revisados aqui.
- Codigo personalizado: requiere trust_remote_code=True en transformers; validar el codigo remoto antes de ejecutar en entornos de produccion.
- Reputacion: 0 likes y 317 descargas en el Hub; es una publicacion reciente (11-12-2026) sin ecosistema de terceros ni auditoria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Informe tecnico (PDF) del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Repositorio GitHub de Nanbeige: https://github.com/Nanbeige/
- ModelScope: https://modelscope.cn/organization/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
- Twitter: https://x.com/nanbeige
- WeChat: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/figures/wechat.png
