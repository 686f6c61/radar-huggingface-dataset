# fringewidth/nemotron-nope-mem-v2-gated

## Resumen

`fringewidth/nemotron-nope-mem-v2-gated` es un adaptador LoRA de atención (attention-only) de rango 64 empaquetado sin pérdida, desarrollado por el usuario fringewidth para el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. Su función es dotar al modelo de una memoria KV enrutada (routed NoPE KV-memory) que le permite responder preguntas sobre hechos posteriores a la fecha de corte del entrenamiento sin inyectar documentos en el prompt, es decir, sustituyendo el RAG textual clásico por recuperación a nivel de bloques KV.

El adaptador se presenta en el contexto de la competición `halo-competition` y combina dos etapas de entrenamiento: autodestilación contexto-a-KV (SDPG) y GRPO offline sobre las rollouts de la primera etapa, empaquetadas después en un único factor de rango 64 con una compuerta de memoria calibrada en tiempo de evaluación (`min_spike_z=3.9`). La propuesta es relevante porque demuestra que una memoria externa en forma de KV cache enrutada puede igualar el rendimiento de un RAG textual (51,6 % de acierto exacto de valor) con cero tokens de documento en el prompt y menor latencia.

El modelo base es un transformer tipo MoE de 30B parámetros totales y 3B activos (según la nomenclatura A3B), en precisión BF16. El adaptador en sí es un conjunto de pesos PEFT en safetensors de tamaño despreciable (el repositorio reporta 0,0 GB), por lo que requiere cargar el modelo base completo para su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de atención (attention-only) sobre transformer MoE; memoria KV enrutada (NoPE KV-memory) |
| Parámetros totales | no disponible (adaptador LoRA de rango 64; el modelo base es de 30B) |
| Parámetros activos | no disponible (modelo base MoE con 3B activos según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención de rango 64 resultante de la concatenación exacta y sin pérdida de dos factores de rango 32 entrenados en etapas sucesivas. La etapa 1 consiste en autodestilación contexto-a-KV (SDPG, con `beta=0.3`) sobre un LoRA de atención de rango 32: el modelo aprende a comprimir información de documentos en representaciones KV enrutables. La etapa 2 aplica GRPO offline sobre las rollouts de la etapa 1, puntuadas con tres políticas de White Circle más una recompensa verificable de coincidencia exacta, también con un LoRA de atención de rango 32. El empaquetado final combina ambos factores en un único adaptador de rango 64 y añade una compuerta de memoria por fila en tiempo de evaluación (`min_spike_z=3.9`) que decide si se activa la memoria KV para cada consulta.

La innovación principal es la sustitución del RAG textual por recuperación sobre bloques KV precalculados: el modelo enruta bloques de memoria directamente en la cache de atención, evitando inyectar documentos en el prompt. Esto reduce el TTFT y la latencia total, y permite borrado completo a nivel de bloque (la prueba de expulsión emparejada pasa de 100,0 % a 0,0 % de contención con 0 bloques objetivo enrutados). Los datos de entrenamiento y los grupos reproducibles de la etapa 2 están publicados en el dataset `fringewidth/nemotron-nope-mem-data`, que incluye `offline_grpo.jsonl` para reentrenar sin llamadas a la API de White Circle, además del benchmark `world_eval_v2` scrapeado con Firecrawl.

## Capacidades

- Generación de texto y conversación multi-turno sobre el modelo base Nemotron-3.5-Lightning.
- Recuperación de hechos posteriores a la fecha de corte mediante memoria KV enrutada, sin documentos en el prompt.
- Respuesta con abstención calibrada: 85,7 % de abstención correcta en las 14 probes no respondibles del World Eval v2.
- Razonamiento matemático (GSM8K) y conocimiento general (MMLU-Pro) preservados al nivel del modelo base con la compuerta calibrada.
- Seguimiento de instrucciones (IFEval) y tool calling / function calling preservados (1,000 en Tool-Use, n=20).
- Borrado selectivo de bloques de memoria (eviction) con efecto completo y verificable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia sobre noticias recientes: el modelo puede responder preguntas sobre hechos posteriores a su fecha de corte cargando bloques KV de artículos scrapeados, sin incluir el texto del artículo en el prompt, lo que reduce el consumo de contexto y el coste por consulta.
- Atención al cliente con base de conocimiento dinámica: los bloques KV de la documentación interna se enrutan según la consulta, manteniendo el prompt corto y permitiendo actualizar o eliminar bloques cuando cambia la información.
- Sustitución de pipelines RAG en producción: al eliminar los 1.770 tokens de documento del prompt del RAG textual y reducir el TTFT de 216,0 ms a 133,7 ms, encaja en servicios con requisitos estrictos de latencia.
- Agentes con memoria de largo plazo: la memoria KV enrutada actúa como almacén de hechos consultable por el agente, con borrado a nivel de bloque para cumplir requisitos de privacidad o retirada de datos.
- Evaluación de robustez frente a distractores: el adaptador mantiene la contención estable (56,5 % → 58,1 % → 55,6 %) al añadir hasta 60 artículos de noticias reales como distractores, útil en sistemas de búsqueda con ruido.
- Investigación en recuperación no paramétrica: el dataset `nemotron-nope-mem-data` y los grupos de GRPO offline permiten reproducir y extender el entrenamiento sin depender de APIs externas.
- Despliegue con tool calling preservado: el adaptador mantiene el 1,000 de Tool-Use del base, por lo que puede integrarse en pipelines de agentes que ya usan function calling sobre Nemotron.

## Benchmarks y rendimiento

World Eval v2 (n=124 probes frescos posteriores al corte, 70/90 artículos scrapeados con Firecrawl, 60 distractores de noticias reales, 0 % sintético), evaluado en 1x H100 con decodificación cacheada y compuerta calibrada (`min_spike_z=3.9`):

| Lane | Value-Exact | Containment | Answerable (n=110) | Abstention (n=14) | Doc tokens | TTFT | Latencia total |
|---|---:|---:|---:|---:|---:|---:|---:|
| `cold_base` (stock) | 12,9 % | 12,9 % | 2,7 % | 92,9 % | 0,0 | 59,6 ms | 228,0 ms |
| `base_text_rag` (stock + texto enrutado) | 51,6 % | 53,2 % | 50,0 % | 78,6 % | 1.769,9 | 216,0 ms | 424,4 ms |
| `nope_mem_v2_gated` (KV enrutada, cacheada) | 51,6 % | 55,6 % | 51,8 % | 85,7 % | 0,0 | 133,7 ms | 364,6 ms |

Capacidad general con banco de memoria vivo de 365 bloques (split de evaluación disjunto):

| Pilar | Base stock | Sin calibrar (`min_spike_z=0.0`) | Calibrado (`min_spike_z=3.9`) |
|---|---:|---:|---:|
| GSM8K (n=80) | 0,950 | 0,563 (-38,8 pts) | 0,950 (0,0; 0/80 enrutados) |
| MMLU-Pro (n=100) | 0,540 | 0,470 (-7,0 pts) | 0,540 (0,0; 0/100 enrutados) |
| IFEval prompt / inst (n=50) | 0,660 / 0,769 | 0,640 / 0,718 | 0,660 / 0,769 (0,0; 0/50 enrutados) |
| Tool-Use (n=20) | 1,000 | 1,000 | 1,000 (0,0; 0/20 enrutados) |

Latencia extremo a extremo con decodificación cacheada (NoPE-Mem, 3 semillas, n=360):

| Configuración | Exact match | Doc tokens | TTFT | Latencia total |
|---|---:|---:|---:|---:|
| Stock + mismos bloques como texto | 0,386 | 1.833 | 192,3 ms | 465,0 ms (p95 824,8 ms) |
| `nope-mem-v2-gated` (KV cacheada) | 0,414 | 0 | 131,3 ms | 292,7 ms (p95 506,0 ms) |

Barrido de distractores de noticias reales (0 → 30 → 60 artículos): contención 56,5 % → 58,1 % → 55,6 %. Expulsión emparejada: 100,0 % → 0,0 % de contención con 0 bloques objetivo enrutados.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa un espacio despreciable (el repositorio reporta 0,0 GB), pero requiere cargar el modelo base Nemotron-3.5-Lightning-30B-A3B-BF16 completo.
- VRAM estimada para el modelo base en BF16: no disponible en la información proporcionada; para un MoE de 30B en BF16 se necesita un orden de magnitud de decenas de GB, pero no se confirma en la documentación.
- GPU recomendadas: la evaluación se realizó en 1x H100; no se documentan otras configuraciones.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se distribuye como PEFT (librería `peft`) y se evaluó dentro de la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 131,3–133,7 ms y latencia total de 292,7–364,6 ms en 1x H100 con decodificación cacheada; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de recuperación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fringewidth/nemotron-nope-mem-v2-gated` | LoRA rango 64 sobre base 30B MoE | no disponible | Memoria KV enrutada, 0 doc tokens | openmdw-1.1 | Hugging Face |
| `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (base) | 30B totales / 3B activos | no disponible | Sin memoria externa (cold base) | no disponible | Hugging Face |
| RAG textual sobre el mismo base (`base_text_rag`) | 30B totales / 3B activos | no disponible | Documentos en el prompt (1.769,9 tokens) | según base | Configuración de evaluación |

No se dispone de datos de benchmarks de terceros para una comparación más amplia; la información proporcionada solo permite comparar contra el modelo base y la configuración RAG textual.

## Limitaciones y advertencias

- El adaptador depende de un modelo base concreto y de una revisión específica (`a9904d24bcc1d289a1950fa9d2b978c47cf903b9`); cambios en el base pueden invalidar la memoria KV.
- Sin la compuerta calibrada (`min_spike_z=0.0`), el rendimiento general cae drásticamente: GSM8K pasa de 0,950 a 0,563 (-38,8 puntos), por lo que la calibración es obligatoria en producción.
- La memoria KV requiere un pipeline de bloques precalculados y enrutamiento; no es un modelo autónomo y necesita infraestructura adicional (imagen `halo` y banco de bloques).
- Los resultados se han obtenido en un único entorno (1x H100, imagen concreta) y con un conjunto de evaluación de 124 probes; la generalización a otros dominios no está documentada.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe.
- Riesgo de alucinación: no se documentan tasas de alucinación fuera del conjunto de evaluación; la abstención del 85,7 % en 14 probes no respondibles es una muestra pequeña.
- Licencia openmdw-1.1: deben revisarse sus términos para uso comercial; no se detallan restricciones en la información disponible.
- El repositorio reporta 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fringewidth/nemotron-nope-mem-v2-gated
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/fringewidth/nemotron-nope-mem-data
- Imagen de evaluación: `public.ecr.aws/whitecircle/halo:hopper-1.3.0` (referenciada en la model card)
- Paper, blog o repositorio adicional: no disponible
