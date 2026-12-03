# amitportal/india-delimitation-civic-slm

## Resumen

India Open Delimitation Civic Parser SLM es un ajuste fino supervisado de Qwen2.5-0.5B-Instruct, publicado por el usuario amitportal en Hugging Face. Su proposito es actuar como un analizador de lenguaje natural especializado en el contexto civico de la delimitacion electoral india: recibe textos de ciudadanos (quejas, propuestas de reglas, consultas, hechos geograficos locales) en cualquiera de los 13 idiomas y escrituras indias soportadas, o en ingles, y devuelve un objeto JSON estricto con campos como `channel`, `intent`, `language`, `rule_level`, `anti_rigging_blocked`, `simulator_hint` y `summary_en`.

El modelo esta disenado explicitamente para detectar y bloquear intentos de manipulacion partidista de fronteras (gerrymandering), clasificando demandas de tipo partidista, de banco de votos, de incumbent o comunal como `blocked_rigging_attempt`. Se trata, por tanto, de una herramienta de nicho orientada a civic tech y ciencia politica, no de un modelo de proposito general.

Con 494 millones de parametros, es un SLM compacto que puede ejecutarse en hardware modesto. El autor reporta metricas perfectas (100%) en su conjunto de test multilingue retenido, si bien estas cifras deben interpretarse con cautela dado el caracter sintetico y acotado del dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona un cabezal destilado en JSON) |
| Idiomas soportados | en, hi, ta, bn, mr, te, kn, ml, gu, or, pa, as, ur |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1.0 GB); existe un cabezal destilado en `civic_slm_weights.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con atencion causal estandar. Sobre esa base se aplica un ajuste fino supervisado orientado a una tarea de extraccion estructurada: dado un texto libre multilingue, generar JSON con un esquema fijo de claves. El prompt de sistema incluido en la model card define el rol de "Constitutional Civic Parser" y las reglas de clasificacion de intentos de manipulacion.

El conjunto de entrenamiento es `amitportal/india-delimitation-civic-dataset`, un dataset propio del autor. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona ademas un "distilled subword head" (`civic_slm_weights.json`) que reproduce casi exactamente el comportamiento del modelo completo con latencia inferior a 5 ms, lo que sugiere un componente ligero de clasificacion derivado del modelo grande. No se documentan innovaciones arquitectonicas mas alla del ajuste fino.

## Capacidades

- Clasificacion de intencion y canal en textos civicos multilingues (13 idiomas indios mas ingles).
- Extraccion de estructuras JSON estrictas con un esquema predefinido de siete claves.
- Deteccion de intentos de manipulacion de fronteras electorales (anti-rigging) con clasificacion como `blocked_rigging_attempt`.
- Identificacion del nivel de regla (`rule_level`) y generacion de pistas para simulador (`simulator_hint`).
- Resumen en ingles (`summary_en`) de la submission original en cualquier idioma soportado.
- Capacidad conversacional heredada de la base Instruct, aunque el uso previsto es de extraccion estructurada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Recepcion de quejas ciudadanas: el modelo recibe una submission en hindi, tamil o bengali y devuelve el canal, la intencion y un resumen en ingles listos para el backend, lo que permite normalizar entradas multilingues sin traduccion manual.
- Moderacion anti-gerrymandering: cualquier propuesta de frontera con sesgo partidista, comunal o de incumbent se marca como `blocked_rigging_attempt`, lo que permite filtrar automaticamente entradas manipuladoras antes de que lleguen a un simulador.
- Enrutado a simuladores: el campo `simulator_hint` indica al sistema que simulador de delimitacion debe ejecutar la propuesta, reduciendo la logica de enrutado manual.
- Construccion de un registro publico auditable: el JSON estructurado resultante se puede almacenar en el "public citizen ledger" del proyecto para trazabilidad y escrutinio publico.
- Investigacion en ciencia politica: el modelo permite etiquetar grandes volumenes de texto civico multilingue para estudios sobre participacion y propuestas de delimitacion.
- Despliegue en portal ciudadano de bajo coste: al ser un modelo de 0.5B, puede servirse en una sola GPU consumer o incluso en CPU con cuantizacion, lo que abarata el mantenimiento de un portal publico.
- Prototipado rapido de pipelines civic tech: el cabezal destilado en JSON con latencia inferior a 5 ms permite integrar la clasificacion en flujos de alta frecuencia sin coste de inferencia del modelo completo.

## Benchmarks y rendimiento

Resultados reportados por el autor en su conjunto de test multilingue retenido:

| Modelo | Intent accuracy | Channel accuracy | Anti-rigging recall | JSON validity |
|---|---:|---:|---:|---:|
| Fine-tuned Qwen2.5-0.5B (bf16 mergeado) | 100.0% | 100.0% | 100.0% | 100.0% |
| Cabezal subword destilado (`<5 ms`) | 99.1% | 99.1% | 100.0% | 100.0% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1 GB para los pesos (494 M parametros), mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 0.5 GB; en 4 bits: en torno a 0.3 GB (estimaciones a partir del tamano de parametros, no confirmadas por el autor).
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas o CPU.
- Opciones de despliegue: transformers (como se muestra en la model card), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no publicados). El cabezal destilado en JSON puede servirse sin GPU.
- Latencia: el autor reporta menos de 5 ms para el cabezal destilado; no se proporcionan cifras de throughput para el modelo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|
| India Delimitation Civic SLM | 494 M | no disponible | Apache 2.0 | Extraccion JSON civica multilingue India |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32 768 (segun documentacion de Qwen) | Apache 2.0 | Instrucciones generales multilingues |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32 768 (segun documentacion de Qwen) | Apache 2.0 | Instrucciones generales, mayor capacidad |
| SmolLM2-360M-Instruct | 360 M | 8 192 (segun documentacion) | Apache 2.0 | Instrucciones generales en ingles |

La comparacion con modelos de proposito general no es directa: el Civic SLM esta especializado en una tarea de extraccion estructurada y no compite en benchmarks generales. Frente a su base Qwen2.5-0.5B-Instruct, la diferencia clave es la adherencia al esquema JSON y la capacidad anti-rigging, no una mejora general de razonamiento.

## Limitaciones y advertencias

- Las metricas del 100% proceden de un test retenido propio del autor, presumiblemente muy alineado con el dataset de entrenamiento; no deben extrapolarse a textos civicos reales sin validacion independiente.
- El modelo no ha sido evaluado en benchmarks estandar; su calidad fuera del dominio de delimitacion indio es desconocida.
- Riesgo de alucinacion en el JSON: aunque el autor reporta validez del 100%, un modelo de 0.5B puede desviarse del esquema ante entradas atipicas o muy largas.
- La clasificacion anti-rigging puede producir falsos positivos que bloqueen propuestas legitimas; requiere supervision humana en produccion.
- Sesgos potenciales derivados del dataset de entrenamiento y de la vision politica del autor; el modelo incorpora juicios normativos sobre que constituye manipulacion.
- Cobertura linguistica declarada para 13 idiomas, pero sin datos publicos de rendimiento por idioma; el rendimiento en escrituras minoritarias (odisha, assames, urdu) puede ser inferior.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad del uso en contextos electorales sensibles.
- No se documentan la longitud de contexto efectiva ni el comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amitportal/india-delimitation-civic-slm
- Dataset de entrenamiento: https://huggingface.co/datasets/amitportal/india-delimitation-civic-dataset
- Registro publico ciudadano: https://huggingface.co/datasets/amitportal/india-delimitation-public-docket
- Portal publico: https://india-open-delimitation.vercel.app
- Repositorio GitHub y paper: https://github.com/amitportal/india-open-delimitation
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
