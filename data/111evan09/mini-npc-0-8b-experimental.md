# 111evan09/Mini-NPC-0.8B-Experimental

## Resumen
Mini-NPC-0.8B-Experimental es un modelo de lenguaje ultraligero orientado a la planificación autónoma y el diálogo de NPC en videojuegos, desarrollado por el usuario 111evan09 y publicado en 2026. Está ajustado a partir de Qwen/Qwen3.5-0.8B (arquitectura `qwen3_5_text`) y se focaliza en IA de juegos en la nube o, sobre todo, ejecutada en local dentro de mobile, indie o single-player. No resuelve una tarea generalista: su objetivo es controlar agendas, replanificar en tiempo real ante imprevistos y sostener conversaciones con memoria rodante y negociación social, con salidas estrictamente acotadas a cuatro etiquetas de dominio (`<reason>`, `<action>`, `<state>`, `<say>`). El repositorio incluye el checkpoint completo en BF16, una variante de vocabulario podado sin pérdida y distintos niveles GGUF (de 774,2 MB a 256,2 MB), con un rango de parámetros de 752,4M a 546,2M según el checkpoint elegido. Las métricas que reporta el autor (94 %–99,7 % de formato, ~100 % de "faithful", 100 % de buckets de afinidad sin aritmética y 100 % de cero falsos disparos de acción en charla trivial) avalan la idoneidad para inferencia en dispositivo. La limitación principal es que se trata de un prototipo experimental temprano: el propio autor recomienda no usarlo en producción y acudir a las versiones de 2027 (`Mini-NPC-2B-20270101` / `Mini-NPC-0.8B-20270101`) para evaluación seria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`), decodificador autoregresivo; cuantización con `imatrix` de dominio y experimentación con vocab pruning BPE sin reentrenamiento |
| Parametros totales | 752.393.024 (checkpoint completo BF16); 546,2M en la variante con vocabulario podado |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | GGUF: IQ3_M, IQ4_XS-q4emb, IQ4_XS, Q4_K_M, Q8_0; BF16 nativo |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (HF BF16 y `pruned-546m/`), GGUF |

Tamaños y pesos concretos publicados: BF16 completo de 1,50 GB (752M), IQ3_M de 256,2 MB, IQ4_XS-q4emb de 304,8 MB, IQ4_XS de 316,6 MB, Q4_K_M de 340,2 MB y Q8_0 de 774,2 MB. El vocabulario original de 248.320 tokens se reduce a 46.976 en la variante podada, manteniendo la tokenización idéntica.

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, una arquitectura transformer de decodificador de texto (`qwen3_5_text`). Sobre esa base se aplica un entrenamiento en cuatro fases descrito por el autor: (1) mid-training de dominio con 40.000 bloques empaquetados de narrativa y diálogo RPG/NPC en chino; (2) SFT unificado de cuatro etiquetas sobre 47.600 ejemplos anti-cliché, con pérdida enmascarada (`labels=-100`) en el prompt y ponderación por etiqueta (`<action>` 1,8x; `<reason>` 1,3x; `<say>` 1,3x; `<state>` 1,0x); (3) doble pulido con "model soup" en espacio de pesos que fusiona dos corridas (0,55 A + 0,45 B) sobre 38.200 ejemplos de alta densidad; y (4) poda de vocabulario BPE sin pérdida (248.320 → 46.976 tokens), que reduce el modelo de 752,4M a 546,2M de parámetros sin reentrenamiento y sin cambiar la tokenización, seguida de cuantización GGUF con matriz importance `imatrix` de dominio obtenida de 512 muestras NPC (reducción de tamaño del 83 %).

La innovación destacable no es arquitectónica en sentido estricto, sino de alineación con el dominio del juego: el modelo genera un protocolo de cuatro etiquetas que el motor del juego parsea, con *buckets* discretos de afinidad (`无 / 小幅+1 / 中幅+2 / 大幅+3 / 小幅-1 / 中幅-2 / 大幅-3`) para evitar que el LLM haga aritmética, y una etiqueta de acción que puede ser explícitamente vacía para charla trivial. No hay datos en la información proporcionada sobre RLHF, DPO u otras técnicas de alineación por preferencias.

## Capacidades
- Generación de texto de dominio específico para rol y NPC en juegos (en chino, con etiquetas de razonamiento y estado).
- Planificación autónoma de agenda diaria: de 2 a 6 tareas ejecutables separadas por `;`, ponderando hambre, energía, lesiones, dinero y objetivos de largo plazo.
- Replanificación de estrategia en tiempo real: aborta planes obsoletos o riesgosos cuando aparecen resultados inesperados, golpes de suerte, heridas o interrupciones del jugador.
- Negociación social y diálogo multiturno con memoria rodante, regateo, rechazo de abusadores ("freeloaders"), tolerancia a erratas y monólogos internos automáticos ante eventos del sistema.
- Protocolo de salida de cuatro etiquetas (`<reason>`, `<action>`, `<state>`, `<say>`) controlable por el motor del juego; *buckets* de afinidad discretos sin fuga aritmética (100 % "math-free" en sus evaluaciones).
- Cero falsos disparos de acción en charla trivial (el modelo devuelve `<action>无</action>` en conversación social sin acción).
- Multilingüe: chino e inglés.
- No se mencionan en la información proporcionada capacidades de *tool calling* genérico, agentes con herramientas, visión, audio o matemáticas fuera del dominio; el "autonomous-agent" se refiere a la planificación interna del NPC, no a agentes con llamada a herramientas.
- No se ha documentado soporte de modos de "thinking" explícitos; sí un etiquetado de razonamiento (`<reason>`) que funciona como modo de pensamiento estructurado.

## Casos de uso
- **NPC con agenda diaria en juego indie o single-player**: el modelo produce de 2 a 6 tareas encadenadas con criterios de hambre, energía, dinero y objetivos a largo plazo, y puede consumirse en un bucle de simulación por turnos sin backend en la nube.
- **Replanificación ante eventos en juego de gestión**: cuando el jugador interrumpe, el personaje sufre una lesión o el sistema reporta un imprevisto, el modelo reescribe el plan mostrando razonamiento y estado actualizado, con coste de inferencia mínimo en GGUF Q4/IQ4.
- **Diálogo con memoria rodante y negociación**: conversaciones multi-turno con regateo, rechazo de personajes que intentan aprovecharse y tolerancia a faltas de ortografía en el chat del jugador; encaja en RPGs con sistemas de reputación y trapicheo.
- **Recepción de cambios de estado desde el motor sin aritmética del LLM**: el motor envía eventos y el modelo devuelve buckets de afinidad (+1/+2/+3/-1) y un campo `<state>` con emoción y estado del plan; el motor aplica los deltas numéricos reales, evitando que el LLM calcule.
- **Prototipado rápido de NPCs en Web Playground**: el repositorio incluye código de playground interactivo; útil para validar guiones y personalidades antes de integrar en motor real.
- **Despliegue en móvil o hardware de borde**: las variantes GGUF IQ3_M (256,2 MB) e IQ4_XS-q4emb (304,8 MB) caben en hardware de borde con poca VRAM/RAM y mantienen >97 % de formato y 100 % de "faithful" en la evaluación reportada.
- **Simulación de economías y trabajos**: el campo `<action>` separado por `;` permite que un sistema de simulación consuma directamente el plan y lo ejecute como una secuencia de operaciones discretas.

## Benchmarks y rendimiento
Evaluados por el autor sobre `v41_eval_300` más 5 probes en vivo:

| Nivel | Vocab / Params | Tamaño | Single-stream | Batch-8 | Formato | Faithful | Bucket | Math-Free | Monologue | Multi-Step | Probes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BF16 Full | 248K / 752M | 1.500 MB | ~65 tok/s | n.d. | 99,7 % | 100,0 % | 100 % | 100 % | 100 % | 100 % | 5/5 |
| Pruned Q4_K_M | 47K / 546M | 340,2 MB | 774,1 tok/s | 1957 tok/s | 94,33 % | 99,33 % | 100 % | 100 % | 99,67 % | 100 % | 5/5 |
| Pruned IQ4_XS | 47K / 546M | 316,6 MB | 711,2 tok/s | 1971 tok/s | 93,67 % | 100,0 % | 100 % | 100 % | 100,0 % | 100 % | 5/5 |
| Pruned IQ4_XS-q4emb | 47K / 546M | 304,8 MB | 725,1 tok/s | 2029 tok/s | 93,33 % | 100,0 % | 100 % | 100 % | 100,0 % | 100 % | 5/5 |
| Pruned IQ3_M | 47K / 546M | 256,2 MB | 663,1 tok/s | 1874 tok/s | 97,67 % | 99,0 % | 100 % | 100 % | 99,67 % | 100 % | 5/5 |

No se han reportado métricas estándar generalistas (MMLU, HumanEval, GSM8K). El autor recomienda IQ4_XS-q4emb como nivel "zero-loss" y Q4_K_M como el de mayor throughput single-stream (774,1 tok/s).

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: desde ~0,3 GB con IQ3_M (256,2 MB de pesos) hasta ~1,7–2 GB con BF16 completo (1,50 GB) contando overhead de contexto; los niveles de 4 bits rondan los 0,4–0,6 GB.
- Cabe en GPU de consumo ampliamente: RTX 3060 12 GB, RTX 4060, RTX 4090 o incluso tarjetas de 4–8 GB; también en Apple Silicon y en SoCs móviles de gama alta.
- Para BF16 y throughput alto en servidor son razonables A100, H100 o L40S, aunque el modelo está pensado para el borde más que para centross de datos.
- Despliegue: GGUF vía llama.cpp; el autor menciona `endpoints_compatible` en el Hub y un playground web en `code/`; Ollama y servidores GGUF genéricos son compatibles por formato; el BF16 safetensors puede cargarse en transformers/vLLM/TGI aunque los datos de rendimiento proporcionados son de GGUF.
- Throughput reportado (GGUF): 663–774 tok/s single-stream y 1874–2029 tok/s en batch-8; BF16 ~65 tok/s single-stream en el entorno del autor. Latencia por petición no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-NPC-0.8B-Experimental | 752M (546M tras poda) | n.d. | Formato 93–99 %, faithful ~100 %, math-free 100 % en su eval de dominio | Apache 2.0 | HuggingFace (safetensors + GGUF) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | n.d. (modelo base) | Generalista; no ofrece protocolo de cuatro etiquetas ni replanificación de dominio | Apache 2.0 (según base) | HuggingFace |
| Mini-NPC-2B-20270101 / Mini-NPC-0.8B-20270101 (sucesores anunciados) | 2B / 0,8B | n.d. | No disponible; anunciados por el autor como recomendados para producción | n.d. | No disponible todavía |
| Otros edge LLMs generalistas (0,5B–1B) | 0,5B–1B | n.d. | Generalistas; sin protocolo de juego ni buckets de afinidad | Variable | Amplia disponibilidad |

La comparativa carece de datos de modelos competidores específicos de NPC en la información proporcionada; la ventaja diferencial de este modelo es el protocolo de cuatro etiquetas estricto y el tamaño comprimido (256 MB), no un rendimiento generalista superior.

## Limitaciones y advertencias
- Es un prototipo experimental temprano: el autor advierte explícitamente que la calidad de planificación multi-día y la generalización están por debajo de las versiones siguientes y recomienda no usarlo en producción.
- Dominio muy restringido: chino RPG/NPC y rol; el inglés está declarado como soportado, pero el entrenamiento descrito es mayoritariamente en chino. No apto para tareas generales de texto, matemáticas, código o razonamiento tipo LLM generalista.
- Riesgo de alucinación: como cualquier LLM de 0,8B, puede inventar hechos o acciones fuera de las reglas del juego; el protocolo de etiquetas mitiga pero no elimina el problema en planes largos.
- Longitud de contexto no documentada; los planes de más de 2–6 tareas encadenadas pueden degradar, según la propia limitación admitida por el autor.
- La aritmética de afinidad es responsabilidad del motor del juego; si el motor no aplica los *buckets*, el sistema de reputación queda incompleto.
- Sesgos: no hay análisis publicado de sesgos; el entrenamiento anti-cliché reduce tics pero no garantiza neutralidad en personalidades NPC.
- Licencia Apache 2.0 permite uso comercial y modificación; no obstante, el propio autor advierte contra producción en este checkpoint concreto.
- El repositorio ocupa 4,7 GB por incluir pesos completos, podados y todos los niveles GGUF; no cargar directorios innecesarios.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/111evan09/Mini-NPC-0.8B-Experimental
- Dataset de entrenamiento: https://huggingface.co/datasets/111evan09/MiniNPC-v4-Dataset
- Repositorio de código y demos: https://github.com/evanchen2695/MiniNPC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- README en chino: https://huggingface.co/111evan09/Mini-NPC-0.8B-Experimental/blob/main/README_zh.md
