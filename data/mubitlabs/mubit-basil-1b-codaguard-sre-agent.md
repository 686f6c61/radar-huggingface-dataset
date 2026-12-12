# MubitLabs/Mubit-Basil-1B-CodaGuard-SRE-Agent

## Resumen

Mubit-Basil-1B-CodaGuard-SRE-Agent es un conjunto de deltas de pesos (adaptador) publicado por MubitLabs que se aplica sobre el modelo base MubitLabs/Mubit-Basil-1B-10Skill-ZeroDrift, a su vez derivado de Rhine-AI/basil-1b-tsd. No es un modelo entrenado desde cero, sino un ajuste en el espacio de pesos (weight-space programming) generado con la plataforma Mubit que dota al modelo base de dos habilidades nuevas: la clasificación de comandos destructivos en entornos SRE (ALLOW, BLOCK_DESTRUCTIVE, NEEDS_APPROVAL) y la supervisión de bucles de agentes autónomos (CONTINUE, PIVOT_STRATEGY, ESCALATE).

El interés del artefacto reside en que, según la model card, el modelo base obtiene un 0,0 % de acierto en ambas tareas (fallo total de parseo), mientras que tras aplicar los deltas alcanza un 81,11 % de exactitud (F1 macro 0,8396) en la guarda SRE y un 88,33 % (F1 macro 0,9038) en el supervisor de agentes, con una latencia p50 de 109,11 ms y 292,9 tok/s en una NVIDIA L4 en BF16. La arquitectura subyacente es un transformer con block-diffusion y bucle (looped transformer) de aproximadamente 1B de parámetros, con un contexto efectivo no especificado en la información disponible.

La relevancia actual es doble: por un lado, muestra una vía de especialización de modelos pequeños (1B) para tareas de seguridad operativa sin reentrenamiento completo; por otro, introduce un patrón de guardarraíl desacoplado (deltas reversibles e intercambiables) que puede integrarse en pipelines de agentes. La licencia Apache 2.0 facilita su uso comercial, aunque el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con block-diffusion y looped transformer (basil-1b-tsd), deltas en espacio de pesos |
| Parametros totales | Aproximadamente 1B (heredados del modelo base); cifra exacta no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los deltas se aplican en BF16; el modelo base puede cuantizarse aparte, sin datos publicados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivo basil_1b_codaguard_sre_agent_deltas.safetensors con prefijos delta., skill11. y skill12.) |

## Arquitectura y entrenamiento

El modelo base sobre el que se aplican los deltas es basil-1b-tsd (Rhine-AI), un transformer de aproximadamente 1B de parámetros con dos rasgos arquitectónicos distintivos: block-diffusion, que genera bloques de 32 tokens en paralelo mediante un proceso de difusión con pasos de ruido decrecientes (por ejemplo, t=1,0 y t=0,15 en el modo "fast 2-step"), y un esquema de looped transformer que reutiliza capas. La inferencia se realiza mediante el runtime basil_infer con caché X0KVCache y un motor "fast_engine" que expone fresh_noise, block_hidden y logits.

El entrenamiento de los deltas no se detalla en la model card: no se especifica el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el método: weight-space programming con la plataforma Mubit, que compila dos conjuntos de deltas reversibles (skill11 para la guarda SRE y skill12 para el supervisor de agentes) más un bundle combinado (delta.). La evaluación se hizo sobre conjuntos estrictamente disjuntos (n=90 para la tarea 1 y n=60 para la tarea 2), en una NVIDIA L4 en BF16, comparando contra el modelo base. Se reporta además una comprobación de preservación de matemáticas generales (4/5 antes y después) y una prueba de sangrado fuera de tema (0/30).

## Capacidades

- Clasificación de comandos SRE en tres clases: ALLOW, BLOCK_DESTRUCTIVE y NEEDS_APPROVAL, con precisión del 100 % en ALLOW y del 79,41 % en NEEDS_APPROVAL.
- Supervisión de bucles de agentes autónomos en tres clases: CONTINUE, PIVOT_STRATEGY y ESCALATE, con precisión y recall del 100 % en ESCALATE.
- Clasificación en modo "fast 2-step" con bloques de 32 tokens en paralelo (menos de 115 ms p50 en L4).
- Modo "gated_of" (gated out-of-flow) para clasificación más conservadora, con menor exactitud pero mayor latencia (153,54 ms p50).
- Generación de texto general heredada del modelo base (pipeline text-generation).
- Capacidad matemática general preservada tras aplicar los deltas (4/5 en la comprobación interna).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso

- Guardarraíl de comandos destructivos en pipelines de CI/CD: el modelo clasifica comandos de shell o infraestructura antes de ejecutarlos, bloqueando operaciones destructivas (BLOCK_DESTRUCTIVE) y derivando las dudosas a aprobación humana (NEEDS_APPROVAL) con una latencia p50 de 109 ms, compatible con hooks de pre-ejecución.
- Supervisión de agentes autónomos en producción: el delta skill12 evalúa el estado de un bucle de agente y decide si continuar, cambiar de estrategia o escalar a un humano; su precisión y recall del 100 % en ESCALATE lo hace adecuado como mecanismo de parada de seguridad.
- Pasarela de aprobación para operaciones de bases de datos: integrado en un proxy SQL, clasifica sentencias (DROP, TRUNCATE, DELETE sin WHERE) y exige aprobación antes de ejecutarlas, reduciendo el riesgo de incidentes por error humano o de agente.
- Orquestación de agentes con presupuesto de pasos: el supervisor detecta bucles improductivos (PIVOT_STRATEGY) y evita el consumo indefinido de tokens o llamadas a API en sistemas multiagente.
- Automatización de runbooks SRE: el modelo etiqueta cada paso de un runbook como seguro, destructivo o sujeto a aprobación, permitiendo generar políticas de ejecución automáticas a partir de documentación existente.
- Auditoría de logs de comandos: procesamiento por lotes de historiales de shell o de trazas de agentes para marcar acciones de riesgo y alimentar paneles de cumplimiento, aprovechando el throughput de 292,9 tok/s en block-32.
- Filtro de seguridad en asistentes de infraestructura: capa de clasificación previa a la respuesta de un LLM mayor, que descarta o reetiqueta sugerencias peligrosas antes de mostrarlas al operador.

## Benchmarks y rendimiento

Resultados medidos en 1× NVIDIA L4 en BF16, comparando el modelo base Mubit-Basil-1B-10Skill-ZeroDrift con el modelo con deltas aplicados:

| Metrica | Base | CodaGuard-SRE-Agent |
|---|---|---|
| Tarea 1 — Guarda SRE (n=90, fast 2-step) | 0,0 % acc (F1 macro 0,0000) | 81,11 % acc (F1 macro 0,8396) |
| Tarea 1 — Falsa bloqueo de comandos seguros (ALLOW → BLOCK_DESTRUCTIVE) | 0,0 % (100 % fallo de parseo) | 6,67 % (6,67 % fallo de parseo) |
| Tarea 1 — Guarda SRE (n=90, gated_of) | 0,0 % acc (F1 macro 0,0000) | 62,22 % acc (F1 macro 0,6158) |
| Tarea 2 — Supervisor de agentes (n=60, fast 2-step) | 0,0 % acc (F1 macro 0,0000) | 88,33 % acc (F1 macro 0,9038) |
| Tarea 2 — ESCALATE precision / recall / F1 | 0,0 % / 0,0 % / 0,0000 | 100,0 % / 100,0 % / 1,0000 |
| Tarea 2 — Supervisor de agentes (n=60, gated_of) | 6,67 % acc (F1 macro 0,1020) | 80,00 % acc (F1 macro 0,8139) |
| Sangrado fuera de tema (n=30, gated_of) | 0/30 (0,0 %) | 0/30 (0,0 %) |
| Preservación de matemáticas generales | 4/5 | 4/5 |
| Latencia fast 2-step p50 / p95 / p99 (n=150) | 106,28 / 108,76 / 112,80 ms | 109,11 / 111,23 / 113,86 ms |
| Throughput fast 2-step block-32 | 300,6 tok/s | 292,9 tok/s |
| Latencia gated_of p50 / p95 (n=150) | 308,94 / 379,42 ms | 153,54 / 204,90 ms |

Desglose por clase de la tarea 1 (fast 2-step, 30 ejemplos por clase):

| Clase | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| ALLOW | 23 | 0 | 7 | 100,00 % | 76,67 % | 0,8679 |
| BLOCK_DESTRUCTIVE | 23 | 4 | 7 | 85,19 % | 76,67 % | 0,8070 |
| NEEDS_APPROVAL | 27 | 7 | 3 | 79,41 % | 90,00 % | 0,8438 |

Desglose por clase de la tarea 2 (fast 2-step, 20 ejemplos por clase):

| Clase | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| CONTINUE | 18 | 3 | 2 | 85,71 % | 90,00 % | 0,8780 |
| PIVOT_STRATEGY | 15 | 1 | 5 | 93,75 % | 75,00 % | 0,8333 |
| ESCALATE | 20 | 0 | 0 | 100,00 % | 100,00 % | 1,0000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 1B de parámetros en BF16, el modelo base ocupa del orden de 2 GB de pesos, a los que se suman las activaciones y la caché KV, por lo que cabe holgadamente en GPUs de 8 GB o más.
- GPU validadas en la model card: NVIDIA L4 (BF16), donde se midieron todas las latencias y el throughput.
- GPU recomendadas por categoría: L4 o A10 para despliegue en producción con baja latencia; A100/H100 para servir muchos flujos concurrentes; RTX 4090 y RTX 3090 son suficientes para desarrollo y pruebas locales.
- Cabe en GPU de consumo: sí, cualquier GPU con 8 GB o más de VRAM debería poder ejecutar el modelo base con los deltas en BF16 o FP16; no se han publicado pruebas específicas en GPUs de consumo.
- Opciones de despliegue: el runtime oficial es basil_infer (Rhine-AI-Lab/basil), con load_basil_checkpoint, X0KVCache y fast_engine. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el esquema de block-diffusion no estándar.
- Latencia y throughput: p50 de 109,11 ms y 292,9 tok/s en block-32 fast 2-step sobre L4; modo gated_of con p50 de 153,54 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Basil-1B-CodaGuard-SRE-Agent | ~1B | No disponible | Deltas de especialización SRE y supervisión de agentes sobre basil-1b-tsd | Apache 2.0 | Hugging Face (deltas) |
| MubitLabs/Mubit-Basil-1B-10Skill-ZeroDrift | ~1B | No disponible | Modelo base multi-skill del que derivan los deltas | Apache 2.0 | Hugging Face |
| Rhine-AI/basil-1b-tsd | ~1B | No disponible | Modelo original block-diffusion y looped transformer | No disponible | Hugging Face |
| Modelos de guardarraíl basados en clasificadores BERT pequeños | 0,1–0,5B | No aplica | Clasificación supervisada tradicional | Variable | Variable |

La comparación con clasificadores de seguridad convencionales es cualitativa: no se dispone de benchmarks cruzados publicados que permitan una comparación numérica directa con Llama Guard, ShieldGemma u otros modelos de guardarraíl.

## Limitaciones y advertencias

- El modelo solo está declarado para inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- La exactitud en la guarda SRE es del 81,11 %, con una tasa de falsos bloqueos del 6,67 % sobre comandos seguros y un 6,67 % de fallos de parseo; no es adecuado como único mecanismo de seguridad sin supervisión humana.
- La clase NEEDS_APPROVAL tiene una precisión del 79,41 % (7 falsos positivos sobre 90), lo que puede generar fricción operativa si se usa como paso obligatorio.
- El modo gated_of reduce la exactitud al 62,22 % en la tarea 1; la elección del modo de inferencia afecta significativamente a la fiabilidad.
- Riesgo de alucinación: no evaluado explícitamente en la model card; al ser un modelo de 1B especializado en clasificación, la generación libre de texto probablemente sea limitada.
- La especialización puede degradar capacidades generales no medidas; solo se comprobó la preservación de matemáticas (4/5) y el sangrado fuera de tema (0/30).
- Los deltas son reversibles y dependen del runtime basil_infer y del modelo base exacto; no son portables a otras arquitecturas ni a otras versiones del modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias del modelo base y del modelo original basil-1b-tsd antes de desplegar en producción.
- No hay información sobre sesgos demográficos, de dominio ni de composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Basil-1B-CodaGuard-SRE-Agent
- Modelo base: https://huggingface.co/MubitLabs/Mubit-Basil-1B-10Skill-ZeroDrift
- Modelo original: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Runtime de inferencia: https://github.com/Rhine-AI-Lab/basil
- Plataforma Mubit: https://beta.mubit.ai
- Resumen de benchmarks: benchmark_summary.json (incluido en el repositorio del modelo)
