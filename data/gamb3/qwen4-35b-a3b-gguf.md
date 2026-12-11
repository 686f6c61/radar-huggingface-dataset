# Gamb3/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de la familia Qwen (Alibaba) publicado a finales de 2026, con arquitectura Mixture-of-Experts (MoE) y capacidad multimodal image-text-to-text. Este repositorio concreto, `Gamb3/Qwen4-35B-A3B-GGUF`, no es el modelo original sino una cuantizacion GGUF optimizada para llama.cpp, orientada específicamente a preservar la calidad en codigo y razonamiento. El autor, Gamb3, parte de los pesos oficiales sin modificar (incluida la actualizacion MTP del 7 de diciembre de 2026) y genera dos variantes: una de 30 GB (Q4-code) y otra de 20 GB (IQ2-code).

La relevancia de esta ficha radica en que demuestra que un MoE de gran tamano puede ejecutarse en hardware de consumo (16 GB de VRAM) gracias a la tecnica `--n-cpu-moe`, que mantiene los expertos enrutados en RAM del sistema mientras el resto del modelo reside en GPU. El repositorio incluye matrices de importancia (imatrix) generadas a partir de las propias salidas del modelo, lo que permite cuantizaciones agresivas con perdida de calidad medida y acotada.

El modelo base declara 56.376.690.560 parametros totales segun los safetensors, aunque el nombre comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal, hyper-connections y cabeza MTP; multimodal (vision) |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); nombre comercial 35B |
| Parametros activos | aproximadamente 3B (segun denominacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en los comandos de ejemplo; maximo nativo no disponible) |
| Tipos de cuantizacion | GGUF: Q4-code (4.25 bpw), IQ2-code (2.83 bpw); proyector vision f16; imatrix incluida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con componentes de atencion lineal, hyper-connections y una cabeza MTP (multi-token prediction) incluida en la actualizacion oficial del 7 de diciembre de 2026. La presencia de una tabla de embeddings n-gram (PLE, probablemente "positional/lexical embedding") y de expertos enrutados confirma el diseno MoE con enrutamiento disperso. El repositorio es multimodal: incluye un proyector de vision (`mmproj-Qwen4-35B-A3B-f16.gguf`) que habilita entrada image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Lo que si documenta el autor de la cuantizacion es el proceso de calibracion: una importance matrix generada con 1,15 millones de tokens de conversaciones producidas por el propio modelo original, con 615 conversaciones de codigo (Python, JS/TS, SQL, Java, C/C++, Rust, Go, shell, C#, PHP) y 390 generales ponderadas hacia razonamiento (150 de matematicas estilo GSM8K, 60 de ciencia ARC-Challenge, 160 instrucciones generales, 20 historias). Aproximadamente la mitad uso esfuerzo de razonamiento alto (515 alto / 286 bajo / 204 desactivado), de modo que las trazas de pensamiento estan bien representadas en la calibracion.

La innovacion tecnica destacable es la cuantizacion por tensor con tipos mixtos elegidos mediante `llama-quantize --target-size` y optimizados contra la imatrix. En Q4-code, atencion, atencion lineal, hyper-connections y experto compartido se fijan en Q8_0; la tabla PLE en IQ4_NL; los expertos enrutados gate/up mayoritariamente en IQ3_S y down en IQ4_XS. En IQ2-code los mismos tensores se fijan en Q6_K (mejor que Q8_0 a ese tamano: divergencia KL 0,137 frente a 0,145), la tabla PLE en Q2_0 y los expertos enrutados gate/up en IQ2_XS/IQ2_S y down en IQ3_S. El embedding de tokens y la cabeza de salida van en Q8_0 en ambas variantes.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento con modo de pensamiento (etiquetas think) y control de esfuerzo mediante `reasoning_effort` (high, low, off).
- Generacion y completado de codigo en multiples lenguajes: Python, JavaScript/TypeScript, SQL, Java, C/C++, Rust, Go, shell, C#, PHP.
- Razonamiento matematico (evaluado en MATH-500 y GSM8K).
- Comprension de imagenes mediante el proyector de vision (pipeline image-text-to-text).
- Capacidad multimodal integrada con el modelo de lenguaje.
- Soporte de decodificacion especulativa implicita via cabeza MTP (multi-token prediction).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: con la variante Q4-code (30 GB) y `--n-cpu-moe 16` en una GPU de 16 GB, el modelo completa funciones y resuelve tareas de codigo con HumanEval pass@1 de 0,835, practicamente identico al bf16 original (0,863), lo que lo hace viable para entornos sin acceso a la nube.
- Razonamiento matematico asistido: con MATH-500 al 96,6% y GSM8K al 86,0% en modo low effort, es adecuado para tutoria o verificacion de calculos en pipelines educativos.
- Generacion de codigo en produccion con restricciones de memoria: la variante IQ2-code (20 GB) permite desplegar en 16 GB de VRAM con `--n-cpu-moe 8`, a costa de una caida medible en HumanEval (0,729) que sigue siendo util para tareas de baja exigencia.
- Procesamiento de documentacion tecnica con imagenes: el proyector de vision permite extraer y razonar sobre diagramas, capturas de pantalla o figuras en manuales, combinando entrada image-text-to-text con contexto de 32k tokens.
- Analisis de codigo legacy multi-lenguaje: la calibracion incluye diez lenguajes distintos (Python, JS/TS, SQL, Java, C/C++, Rust, Go, shell, C#, PHP), lo que reduce la degradacion de cuantizacion en tareas de migracion o refactorizacion entre lenguajes.
- Agente de razonamiento de bajo consumo: con esfuerzo bajo, IQ2-code responde en una mediana de 2,3k tokens en tareas de codigo dificiles (12/12 resueltas), adecuado para agentes que necesitan latencia moderada en hardware limitado.
- Evaluacion de calidad de cuantizaciones: el repositorio sirve como referencia metodologica para investigadores que quieran replicar el proceso de imatrix y comparacion de divergencia KL en sus propios modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando las cuantizaciones con el bf16 original (llama.cpp `b3dceab`, decodificacion greedy, medias de 2 ejecuciones):

| Metrica | bf16 original | Q4-code (30 GB) | IQ2-code (20 GB) |
|---|---|---|---|
| Divergencia KL en codigo retenido (con trazas de pensamiento) | 0 | 0,048 | 0,137 |
| Mismo token top que bf16 | 100% | 93,5% | 89,2% |
| Perplejidad en codigo retenido | 1,768 | +2,8% | +9,7% |
| HumanEval pass@1 | 0,863 | 0,835 | 0,729 |
| MBPP pass@1, 3-shot | 0,577 | 0,576 | 0,567 |
| GSM8K 5-shot, estricto / flexible | 0,868 / 0,850 | 0,860 / 0,851 | 0,822 / 0,802 |
| Tareas de codigo dificiles, esfuerzo alto: respondidas / terminadas en 12k tokens | 11/12 / 5/12 | 11/12 / 10/12 | 7/12 / 4/12 |
| Mismas tareas, esfuerzo bajo | — | — | 12/12 / 11/12 (mediana 2,3k tokens) |

Errores estandar: HumanEval ±2,8 puntos, MBPP ±2,2, GSM8K ±1,0. Q4-code esta dentro del ruido respecto a bf16 en todas las pruebas; las caidas de IQ2-code en HumanEval y GSM8K son reales. El test de tareas dificiles muestrea a temperatura 0,6 sobre 12 ejecuciones; diferencias de 1-3 ejecuciones son ruido.

Comparacion con modelos conocidos (Q4-code con llama.cpp, esfuerzo bajo, frente a puntuaciones reportadas por los fabricantes; harness y prompts distintos, referencia aproximada):

| Benchmark | Este GGUF (Q4-code) | Claude 3 Opus | Claude 3.5 Sonnet (jun 2024) | Claude 3.5 Sonnet (oct 2024) | GPT-4o | Gemini 1.5 Pro (002) | Llama 3.1 405B |
|---|---|---|---|---|---|---|---|
| MATH | 96,6 (MATH-500) | 60,1 | 71,1 | 78,3 | 76,6 | 86,5 (4-shot CoT) | 73,8 |
| MMLU-Pro | 84,3 (subconjunto de 560 preguntas) | 67,9 | 75,1 | 78,0 | — | 75,8 | 73,3 |
| HumanEval | 83,5 (sin pensamiento) | 84,9 | 92,0 | 93,7 | 90,2 | — | 89,0 |

Notas de la model card: MATH-500 es el subconjunto estandar de 500 problemas, 0-shot, respuesta final en `\boxed{}`, corregido con `math-verify`; 483/500 aciertos, 7 de los 17 fallos alcanzaron el limite de 8k tokens; mediana de longitud de respuesta 446 tokens. MMLU-Pro usa 40 preguntas aleatorias de cada una de las 14 materias (semilla 0), 10 opciones, 0-shot, ±1,5 puntos de error estandar; materias mas debiles: historia 25/40, derecho 29/40, ingenieria y salud 30/40. HumanEval aqui es estilo completado sin pensamiento, mientras que los modelos de referencia se evaluaron como chat, lo que infravalora a este modelo en la comparacion. Ambas pruebas de razonamiento usaron `reasoning_effort: "low"`, temperatura 0,6, top-p 0,95, maximo 8192 tokens.

## Requisitos de hardware

- VRAM estimada: Q4-code entre 5,3 GiB (todos los expertos en RAM) y 15,1 GiB (12 capas de expertos en CPU); IQ2-code entre 4,9 y 15,2 GiB segun `--n-cpu-moe`.
- Configuracion recomendada para 16 GB de VRAM: Q4-code con `--n-cpu-moe 16` (13,7 GiB) o IQ2-code con `--n-cpu-moe 8` (13,3 GiB).
- GPU recomendadas: cualquier GPU con 16 GB o mas para las configuraciones recomendadas; para carga completa en GPU se necesita mas VRAM (IQ2-code con todo en GPU usa 15,2 GiB, "demasiado justo junto a un escritorio" segun el autor). No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, con 16 GB de VRAM usando `--n-cpu-moe`; requiere RAM del sistema suficiente para alojar los expertos enrutados.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de flash attention (`-fa on`), `--jinja` y proyector de vision. Otros motores (vLLM, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles como cifras absolutas; la model card indica que menos expertos en CPU implica generacion mas rapida pero mas VRAM. En tareas dificiles con esfuerzo bajo, IQ2-code responde en una mediana de 2,3k tokens.
- Contexto medido: 32k tokens con flash attention y proyector de vision cargado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MATH | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (Q4-code, este repo) | 56,4B totales / ~3B activos | 32k | 83,5 | 96,6 (MATH-500) | Apache 2.0 | GGUF en HF |
| Llama 3.1 405B | 405B | no disponible | 89,0 | 73,8 | Llama 3.1 Community | pesos abiertos |
| Claude 3.5 Sonnet (oct 2024) | no disponible | no disponible | 93,7 | 78,3 | propietaria | API |
| GPT-4o | no disponible | no disponible | 90,2 | 76,6 | propietaria | API |

La comparacion con modelos propietarios debe leerse con cautela: los harness y prompts difieren y el HumanEval de este modelo es estilo completado sin pensamiento, lo que lo infravalora. Frente a Llama 3.1 405B, este modelo ofrece un rendimiento en MATH muy superior con una fraccion de los parametros activos, a costa de un HumanEval algo inferior. No se dispone de comparaciones con otros MoE de tamano similar (por ejemplo, variantes de Qwen3 o Mixtral) en la informacion proporcionada.

## Limitaciones y advertencias

- La variante IQ2-code pierde calidad de forma medible: HumanEval cae 11 puntos frente a bf16 (0,729 frente a 0,863) y GSM8K estricto baja a 0,822; la model card la desaconseja para tareas de codigo exigentes.
- IQ2-code "tiende a pensar en circulos" (texto truncado en la model card) y requiere esfuerzo de razonamiento bajo para ser practica; con esfuerzo alto solo resuelve 7/12 tareas dificiles y termina 4/12 en 12k tokens.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir codigo o respuestas plausibles pero incorrectas, especialmente en IQ2-code.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue mas alla del ingles tecnico de los benchmarks.
- Materias debiles en MMLU-Pro: historia (25/40), derecho (29/40), ingenieria y salud (30/40), lo que sugiere menor fiabilidad en dominios no tecnicos.
- En MATH-500, 7 de los 17 fallos se debieron al limite de 8k tokens, lo que indica que tareas de razonamiento muy largo pueden truncarse con la configuracion de ejemplo.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el autor de la cuantizacion no anade restricciones adicionales segun la model card; conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene solo 1 like y 1643 descargas en el momento de la consulta, lo que limita la validacion independiente de los resultados.
- El uso de `--n-cpu-moe` requiere RAM del sistema suficiente; con todos los expertos en RAM (n-cpu-moe 40) la VRAM baja a 5,3 GiB pero el rendimiento depende del ancho de banda de memoria del sistema.
- No se confirma soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gamb3/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Claude 3 model card addendum (octubre 2024, tabla 7): https://assets.anthropic.com/m/61e7d27f8c8f5919/original/Claude-3-Model-Card.pdf
