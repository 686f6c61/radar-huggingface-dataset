# mohsincsv/qwen2.5-7b-quiet-swarm-aodr

## Resumen

`mohsincsv/qwen2.5-7b-quiet-swarm-aodr` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el usuario mohsincsv. Su propósito no es la conversación general, sino el entrenamiento de agentes LLM descentralizados que operan en enjambre (swarm) sobre contextos fragmentados en shards: cada agente ve solo una porción privada del contexto y debe emitir la etiqueta `<SILENT/>` cuando su shard es irrelevante, o publicar hechos concisos y literales cuando contiene pistas útiles para sus pares.

El adaptador se entrena con GRPO y una técnica propuesta por el autor llamada Active-Only Difference Replay (AODR), dentro del proyecto quiet-swarm, sobre los datasets MuSiQue y GraphWalks (8 agentes por enjambre). El problema que aborda es el sesgo excesivo hacia el silencio de Qwen2.5-7B-Instruct (89% de falsos silencios en MuSiQue bajo un prompt de silencio estándar): AODR reduce ese falso silencio al 41,4% en entrenamiento y más que duplica el rendimiento zero-shot de CoMO en LongMemEval-S no visto (0,250 frente a 0,120, p < 0,001) manteniendo un 97,2% de agentes distractores en silencio.

Es relevante ahora porque propone una receta reproducible (LoRA r=16, 48 pasos, una sola H100) para coordinar enjambres de hasta 128 agentes sobre memoria distribuida, un patrón emergente en sistemas multi-agente con contexto largo. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA PEFT |
| Parámetros totales | 7B en el modelo base; adaptador LoRA con r=16, lora_alpha=32, lora_dropout=0.0 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería `peft` |

Módulos objetivo del LoRA: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen2.5-7B-Instruct (transformer decoder-only con atención completa y arquitectura densa de 7B parámetros). El adaptador se entrena con GRPO (Group Relative Policy Optimization) combinando el crédito leave-one-out entre pares de CoMO (Wang & Yue, 2026) con Active-Only Difference Replay (AODR), que añade replay contrafactual exacto estrictamente sobre locutores activos para corregir el sesgo hacia el silencio.

Los datos de entrenamiento son MuSiQue (QA multi-salto con respuesta) y GraphWalks (travesía de grafos), fragmentados en shards con 8 agentes por enjambre. La optimización usa 48 pasos, 4 rollouts por pregunta, learning rate 2e-5, coeficiente KL 0,02, clip epsilon 0,2, temperatura de muestreo 0,9 en la ronda 1 y 0,2 en la ronda 2 para la respuesta. El entrenamiento se ejecutó en una única NVIDIA H100 con vLLM y PyTorch PEFT co-localizados. La evaluación se realiza con decodificación greedy (T=0,0) y métrica F1 ponderada por ítem sobre todos los agentes, en tamaños de enjambre de hasta 128 agentes.

## Capacidades

- Generación de texto orientada a la comunicación en tablero compartido de enjambres multi-agente.
- Protocolo de silencio selectivo mediante la etiqueta `<SILENT/>` para shards irrelevantes, con 97,2% de silencio correcto en agentes distractores.
- Emisión de hechos verbatim concisos (menos de 96 tokens) extraídos del shard privado, sin adivinación.
- Razonamiento multi-salto mediado por la agregación de pistas entre agentes pares (multi-hop QA y travesía de grafos).
- Comportamiento cooperativo en enjambres descentralizados de hasta 128 agentes en evaluación.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Multilingüismo: solo inglés.

## Casos de uso

- Recuperación multi-salto en memoria distribuida: dividir un corpus de documentos en shards, asignar un agente por shard y usar el adaptador para que solo los shards con entidades puente publiquen hechos. El enjambre agrega los hechos en el tablero y un agente final responde; reduce el coste en tokens del tablero de miles a decenas (p. ej. 2.977 a 98 tokens en MuSiQue con G=64).
- Búsqueda sobre grafos de conocimiento: adaptado explícitamente a GraphWalks (travesía de grafos con T=2), útil en pipelines donde cada agente inspecciona una partición del grafo y publica vecinos o aristas relevantes para la consulta.
- Sistemas de memoria a largo plazo tipo LongMemEval: el adaptador duplica el F1 zero-shot frente a CoMO (0,250 vs 0,120) en escenarios de memoria conversacional de largo alcance, lo que lo hace apto para asistentes que deben consultar historiales particionados.
- Filtrado de ruido en arquitecturas RAG con muchos recuperadores: cada recuperador actúa como agente y el adaptador decide si su fragmento aporta una pista verbalizable; el tablero resultante es más corto y apto para un LLM agregador con presupuesto de contexto limitado.
- Orquestación multi-agente con presupuesto de tokens: al emitir `<SILENT/>` en lugar de texto, se reduce drásticamente el número de tokens consumidos por el tablero compartido (hasta dos órdenes de magnitud en BABILong: 5.034 a 72 tokens con G=128), lo que baja el coste por consulta en despliegues de alto volumen.
- Investigación reproducible en RL para coordinación de agentes: la receta (48 pasos GRPO, LoRA r=16, una H100) permite reproducir o extender experimentos de crédito entre pares (CoMO) sustituyendo el adaptador en el pipeline de quiet-swarm.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (T=0,0), F1 ponderada por ítem sobre todos los agentes; adaptadores entrenados solo en MuSiQue y GraphWalks (8 agentes) y evaluados zero-shot en splits retenidos y en LongMemEval-S y BABILong no vistos (hasta 128 agentes).

| Benchmark | N retenido | Broadcast | Prompt Silence | CoMO LoRA | AODR (este adaptador) | Tokens máx. en tablero (Broadcast -> AODR) |
|---|---:|---:|---:|---:|---:|---:|
| MuSiQue | 96 | 0,061 | 0,119 | 0,160 | **0,196** | 2.977 -> 98 (G=64) |
| GraphWalks (T=2) | 72 | 0,293 | 0,325 | 0,392 | **0,403** | 1.161 -> 174 (G=32) |
| LongMemEval-S (no visto) | 72 | 0,151 | 0,154 | 0,120 | **0,250** | 2.115 -> 38 (G=64) |
| BABILong (no visto) | 54 | 0,036 | 0,074 | **0,091** | 0,077 | 5.034 -> 72 (G=128) |

Falso silencio en entrenamiento: 41,4% con AODR (frente al 89% del modelo base bajo prompt de silencio estándar). Silencio correcto en agentes distractores: 97,2%. Significación del LongMemEval-S sobre CoMO: p < 0,001 (N=72); la mejora en MuSiQue sobre CoMO (+0,036, p=0,118, N=96) es positiva pero por debajo de p < 0,05.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del base (7B) se infiere que en bf16 ronda los 14-16 GB y en cuantizaciones de 4 bits aproximadamente 4-5 GB, aunque el autor no publica estimaciones.
- GPU recomendadas: H100 (usada en entrenamiento, con vLLM y PyTorch PEFT co-localizados). Para inferencia, cualquier GPU con memoria suficiente para el base Qwen2.5-7B-Instruct.
- Cabe en GPU de consumo: probable en GPUs de 16-24 GB en bf16 (p. ej. RTX 4090) y en GPUs de 8-12 GB con cuantización, pero no hay confirmación del autor.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); no se han publicado instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Repositorio: 0,2 GB (solo el adaptador, requiere cargar el modelo base por separado).

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Rendimiento clave | Licencia |
|---|---|---|---|---|---|
| AODR (este adaptador) | Qwen2.5-7B-Instruct | 7B (LoRA r=16) | No disponible | F1 0,196 MuSiQue; 0,403 GraphWalks; 0,250 LongMemEval-S | Apache 2.0 |
| CoMO LoRA | Qwen2.5-7B-Instruct | 7B (LoRA) | No disponible | F1 0,160 MuSiQue; 0,392 GraphWalks; 0,120 LongMemEval-S; 0,091 BABILong | No disponible |
| Prompt Silence (sin RL) | Qwen2.5-7B-Instruct | 7B | No disponible | F1 0,119 MuSiQue; 0,325 GraphWalks; 0,154 LongMemEval-S | Apache 2.0 |
| Broadcast (sin silencio) | Qwen2.5-7B-Instruct | 7B | No disponible | F1 0,061 MuSiQue; 0,293 GraphWalks; 0,151 LongMemEval-S | Apache 2.0 |

Comparaciones adicionales con otros adaptadores o modelos de la misma tarea (coordinción enjambre/agente): no disponibles en la información proporcionada. En el escenario visible, AODR supera a CoMO en MuSiQue, GraphWalks y LongMemEval-S, pero queda ligeramente por debajo en BABILong (0,077 frente a 0,091).

## Limitaciones y advertencias

- Dependencia fuerte del formato de prompt: solo funciona con el protocolo de tablero compartido y la etiqueta `<SILENT/>`; no es un checkpoint de chat general.
- Techo de dos saltos en una sola ronda: en tareas BABILong de 2 saltos (qa2) con T=1, los shards puente cuyas entidades no aparecen nombradas en la pregunta permanecen en silencio; se requieren al menos dos rondas (T >= 2) para multi-salto con entidades puente no mencionadas.
- Sensibilidad al prior del modelo base: los coeficientes de precio de silencio de AODR están calibrados para Qwen2.5-7B-Instruct (sobre-silencioso) y no se transfieren sin cambios a bases más conversadoras como Meta-Llama-3.1-8B-Instruct sin cotas adaptativas de silencio.
- Alcance estadístico: la mejora sobre CoMO en MuSiQue (+0,036, p=0,118, N=96) no alcanza significación al 5%; solo LongMemEval-S es concluyente (p < 0,001, N=72).
- Idioma: solo inglés; no hay evaluación multilingüe.
- Riesgo de alucinación: la model card pide hechos verbatim "sin adivinar", pero no se cuantifica la tasa de hechos erróneos publicados por los agentes activos.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero la responsabilidad sobre el modelo base Qwen2.5-7B-Instruct y su propia licencia aplica al despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin garantías de mantenimiento.
- En BABILong el adaptador no supera a CoMO; no debe asumirse mejora universal sobre todos los benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsincsv/qwen2.5-7b-quiet-swarm-aodr
- Repositorio quiet-swarm: https://github.com/mohsincsv/quiet-swarm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset MuSiQue: https://huggingface.co/datasets/bdsaglam/musique
- Dataset GraphWalks: https://huggingface.co/datasets/openai/graphwalks
- Paper CoMO (Wang & Yue, 2026): referencia citada en la model card; enlace no disponible en la información proporcionada.
