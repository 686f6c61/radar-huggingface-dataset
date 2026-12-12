# MercuriusDream/reasoning_extraction

## Resumen

`reasoning_extraction` es un modelo de lenguaje causal de tipo decoder-only, desarrollado por el usuario MercuriusDream, que se presenta como un estudio controlado sobre generalizacion de formatos de prompt y compromisos de retencion en un modelo pequeno de 97.573.632 parametros. No es un modelo de proposito general, sino un artefacto de investigacion disenado para responder una pregunta concreta: puede un decoder de ~98M de parametros aprender a seleccionar evidencias literales distintas de una misma respuesta cuando solo cambia la pregunta, incluso ante formatos de prompt no vistos durante el entrenamiento.

El modelo emplea una arquitectura transformer clasica de 12 capas, dimension oculta 768, 12 cabezas de atencion y FFN SwiGLU de 2048, con una innovacion estructural llamada Block AttnRes (3 capas por bloque), descrita en el paper arXiv:2603.15031, y un optimizador MuonClip (arXiv:2507.20534). Su vocabulario es de 16.384 tokens y su ventana de contexto es de solo 256 tokens, lo que lo confina a tareas de extraccion y resumen de fragmentos cortos en ingles.

Su relevancia actual es metodologica: el repositorio incluye cinco ramas (revisiones) con checkpoints, hashes SHA-256, gates de elegibilidad KL y evaluacion ciega sellada, lo que lo convierte en un ejemplo de trazabilidad experimental. El nombre hace referencia a la etiqueta anti-destilacion de Anthropic, pero el autor aclara explicitamente que no se extrajeron ni destilaron trazas de razonamiento de Claude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, 12 capas, hidden 768, 12 cabezas, FFN SwiGLU 2048, Block AttnRes (3 capas/bloque) |
| Parametros totales | 97.573.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (float32), con codigo custom (`modeling_foundation005.py`) |
| Vocabulario | 16.384 tokens |
| Tokens especiales | 0=`<|pad|>`, 1=`<|q|>`, 2=`<|a|>`, 3=`<|summary|>`, 4=`<|end|>` |
| Cache de inferencia | desactivada (`use_cache: false`) |
| Libreria | transformers (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un decoder causal directo (non-CoT) de 12 capas con atencion multi-cabeza estandar y FFN SwiGLU. La singularidad arquitectonica es Block AttnRes, un esquema de atencion residual por bloques de 3 capas descrito en arXiv:2603.15031, que el autor cita como referencia. El entrenamiento emplea MuonClip (arXiv:2507.20534), una variante del optimizador Muon con clipping, y el checkpoint primario se selecciono mediante un gate de elegibilidad KL sobre un conjunto de desarrollo disjunto antes de la evaluacion ciega.

El proceso de entrenamiento parte de un baseline DPO padre (rama `base`) y produce variantes con distintos niveles de regularizacion KL (`tight-kl`, `plain-control`, `unpinned-rep1`). Los datos de entrenamiento no se detallan en la model card: no se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF adicional mas alla del DPO parental. La innovacion destacable no es de inferencia (no hay decodificacion especulativa ni atencion lineal), sino de metodologia experimental: evaluacion ciega sellada con pares emparejados, hashes SHA-256 por rama y publicacion de checkpoints inelegibles para transparencia.

## Capacidades

- Generacion de texto causal en ingles, limitada a secuencias de hasta 256 tokens.
- Extraccion literal de evidencia: dado un par pregunta-respuesta, selecciona la frase exacta que responde a la pregunta.
- Generalizacion a formatos de prompt no vistos: el checkpoint `main` mejora la precision exacta emparejada en formatos ciegos de 0/768 a 162/768.
- Resumen de respuestas: soporta prompts de resumen (`<|summary|>`) y prompts conjuntos ("Quote then summarize").
- Prompts reworded: maneja reformulaciones de la pregunta con una precision exacta emparejada de 120/576 en el checkpoint primario.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (es un decoder directo, no CoT).
- Multilingue: solo ingles.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Extraccion de evidencia en QA extractivo: el modelo recibe una pregunta y una respuesta y devuelve la frase literal que la responde; es adecuado porque su entrenamiento esta especificamente orientado a esta tarea y su contexto de 256 tokens basta para fragmentos cortos.
- Investigacion sobre generalizacion de prompts: sirve como banco de pruebas controlado para medir si un modelo pequeno aprende a seleccionar evidencia distinta ante reformulaciones, gracias a sus ramas con gates KL y evaluacion ciega.
- Estudio de compromisos retencion-generalizacion: las cinco ramas publicadas permiten reproducir el trade-off entre precision en formatos nuevos y retencion en formatos originales (por ejemplo, la caida de resumen en tercera persona de 100,0% a 39,8%).
- Prototipado de pipelines de extraccion en dominios acotados: con 98M de parametros y float32, se puede desplegar en CPU o GPU de gama baja para experimentos de extraccion de frases en documentos cortos en ingles.
- Docencia y reproducibilidad: el repositorio incluye hashes, `NOTICE.md` y `SHA256SUMS` por rama, lo que facilita su uso como ejemplo de buenas practicas de publicacion de artefactos de investigacion.
- Evaluacion de robustez ante formatos: util para comparar como distintos formatos de prompt (plain, reworded, summary, joint) afectan a la seleccion de evidencia en un modelo de escala pequena.

## Benchmarks y rendimiento

Los datos disponibles son de evaluacion interna del autor, no de benchmarks estandar (MMLU, HumanEval, GSM8K no se reportan).

| Metrica | `base` (DPO padre) | `main` (v7-varied-rep1-cool-tight) |
|---|---|---|
| Precision exacta emparejada ciega | 0/768 (0,00%) | 162/768 (21,09%, +21,09 pp) |
| Precision exacta emparejada reworded | 0/576 (0,00%) | 120/576 (20,83%, +20,83 pp) |
| Pares intercambiados con salida identica | no disponible | 440/768 (57,29%) |
| Cross-entropy en participantes held-out | 4,1896 nats/token | 4,2617 nats/token (+0,0721) |
| Grounding top-1 | 100,0% | 97,7% |
| Evidencia estricta plain | 51,6% | 20,3% |
| Resumen en tercera persona reworded | 100,0% | 39,8% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float32 (97,6M parametros x 4 bytes), mas overhead de activaciones y del wrapper custom; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el bucle greedy manual documentado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (los pesos son float32 y el wrapper custom valida argumentos estrictos de contexto y mascara).
- Latencia y throughput: no disponibles; la cache esta desactivada (`use_cache: false`), por lo que la generacion es autoregresiva completa en cada paso y el throughput sera bajo en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `reasoning_extraction` (MercuriusDream) | 97,6M | 256 | CC-BY-4.0 | Extraccion de evidencia y estudio de generalizacion de prompt |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Generacion de texto general en ingles |
| TinyLlama-1.1B (TinyLlama) | 1,1B | 2.048 | Apache-2.0 | Generacion y razonamiento basico |
| Qwen2.5-0.5B (Alibaba) | 0,5B | 32.768 | Apache-2.0 | Generacion multilingue y tool calling |

La comparativa es orientativa: `reasoning_extraction` no compite en capacidades generales con estos modelos, sino que es un artefacto de investigacion especializado. Frente a GPT-2 small, ofrece menos contexto (256 vs 1.024) y un vocabulario menor (16.384 vs 50.257), pero esta afinado para una tarea concreta de extraccion. Frente a TinyLlama y Qwen2.5-0.5B, carece de soporte multilingue, tool calling y contextos largos.

## Limitaciones y advertencias

- Contexto muy limitado: 256 tokens restringen las entradas a fragmentos cortos; el propio ejemplo de uso lanza error si prompt mas `max_new_tokens` supera 256.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion: aunque el grounding top-1 es del 97,7%, la evidencia estricta plain cae del 51,6% al 20,3% y el resumen reworded del 100,0% al 39,8%, lo que indica perdida de fidelidad en formatos no vistos.
- Pares intercambiados: el 57,29% de los pares con pregunta intercambiada producen salidas identicas, lo que revela que el modelo no siempre discrimina la pregunta.
- Deriva de cross-entropy: +0,0721 nats/token en participantes held-out, senal de sobreajuste al formato de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo es un artefacto de investigacion sin garantias de produccion.
- Dependencia de codigo custom: requiere `trust_remote_code=True` y fijar un commit SHA inmutable en produccion; el wrapper valida estrictamente contexto y mascaras.
- Cache desactivada: `use_cache: false` degrada el rendimiento en generacion larga.
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval ni GSM8K, por lo que no se puede comparar con modelos de proposito general.
- Nombre potencialmente confuso: la referencia a la etiqueta anti-destilacion de Anthropic es solo nominal; el autor aclara que no se extrajeron trazas de Claude.

## Enlaces

- Hugging Face: https://huggingface.co/MercuriusDream/reasoning_extraction
- Paper Block AttnRes: https://arxiv.org/abs/2603.15031
- Paper MuonClip: https://arxiv.org/abs/2507.20534
- Repositorio con ramas y hashes: https://huggingface.co/MercuriusDream/reasoning_extraction/tree/main
- Requisitos de entorno: `requirements-hf.txt` en el repositorio
- Codigo de modelado custom: `modeling_foundation005.py` en el repositorio
- Modelo nativo: `native_model.py` en el repositorio
