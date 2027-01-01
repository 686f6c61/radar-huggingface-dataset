# 111evan09/MiniNPC-0.8B-v4

## Resumen

MiniNPC-0.8B-v4 es un modelo de lenguaje ultraligero desarrollado por 111evan09, derivado de Qwen/Qwen3.5-0.8B y especializado en la generación de comportamiento para NPC (personajes no jugadores) en videojuegos, con soporte para planificación autónoma, replanificación estratégica en tiempo real y diálogo natural multilingüe (zh/en). Su propósito es ejecutar inferencia en dispositivo (móvil, indie, un jugador) sin depender de APIs en la nube.

El modelo parte de 752,4 millones de parámetros (vocabulario de 248.320 tokens) y, tras una poda de vocabulario BPE sin reentrenamiento, reduce su tamaño a 546,2 millones de parámetros con 46.976 tokens, manteniendo una tokenización equivalente. El repositorio ofrece pesos en safetensors y múltiples cuantizaciones GGUF desde 256,2 MB hasta 774,2 MB, lo que lo hace viable en GPUs de consumo y hardware móvil.

La propuesta técnica se apoya en un protocolo estructurado de cuatro etiquetas (`reason`, `action`, `state`, `say`) con buckets discretos de afinidad y métricas, evitando que el modelo realice aritmética y delegando el cálculo exacto al motor del juego. Su relevancia radica en combinar un tamaño extremadamente reducido con capacidades de agente autónomo y negociación social, algo poco habitual en modelos de menos de 1.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (qwen3_5_text) |
| Parametros totales | 752.393.024 (752,4 M); 546,2 M tras poda de vocabulario |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, IQ4_XS, IQ4_XS-q4emb, IQ3_M |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, una arquitectura transformer de texto. El entrenamiento se divide en cuatro fases documentadas: (1) mid-training de dominio con 40.000 bloques empaquetados de narrativa y diálogo RPG/NPC en chino; (2) SFT unificado con protocolo de cuatro etiquetas sobre 47.600 ejemplos anti-cliché, con enmascaramiento estricto de la pérdida del prompt (`labels=-100`) y pesos balanceados por etiqueta (`action` 1,8x, `reason` 1,3x, `say` 1,3x, `state` 1,0x); (3) pulido dual y "model soup" con 38.200 ejecuciones de alta densidad fusionadas en el espacio de pesos (`0,55 A + 0,45 B`); y (4) poda de vocabulario BPE sin pérdidas (de 248.320 a 46.976 tokens, 752,4 M a 546,2 M parámetros, sin reentrenamiento y con tokenización idéntica) más cuantización con `imatrix` de dominio sobre 512 muestras NPC.

La innovación principal es el protocolo de salida controlable por el motor del juego: cuatro etiquetas que producen valores discretos de afinidad y métricas (`无 / 小幅+1 / 中幅+2 / 大幅+3 / 小幅-1 / 中幅-2 / 大幅-3`), con fuga aritmética cero, de modo que el motor aplica los deltas numéricos exactos. La cuantización de dominio se aplica específicamente a pesos de embeddings de 4 bits (`q4emb`) y ofrece varios niveles que equilibran tamaño, velocidad y fidelidad.

## Capacidades

- Planificación autónoma de tareas diarias: genera entre 2 y 6 tareas ejecutables secuenciales separadas por `;`, equilibrando hambre, resistencia, salud, fondos y objetivos a largo plazo.
- Replanificación estratégica en tiempo real: aborta planes obsoletos o peligrosos ante resultados inesperados, lesiones o interrupciones del jugador.
- Diálogo natural y negociación social: memoria rodante multi-turno, regateo, rechazo de aprovechados, evasión de trampas, robustez frente a erratas.
- Protocolo de cuatro etiquetas (`reason`, `action`, `state`, `say`) con buckets discretos y sin aritmética generada por el modelo.
- Disparo de acciones nulo en charla trivial (`<action>无</action>`), evitando activaciones espurias.
- Monólogo interior automático ante eventos autónomos del sistema.
- Soporte de tool calling / function calling: no disponible de forma explícita; la interfaz de acciones discretas actúa como mecanismo estructurado de invocación.
- Soporte multilingüe limitado a chino e inglés.
- Modo de razonamiento: no disponible.

## Casos de uso

- Planificación diaria de NPC autónomo: el modelo genera una lista de 2 a 6 tareas priorizadas según estado interno (hambre, dinero, salud) y las encadena con `;`, permitiendo simular rutinas de vida sin lógica hardcodeada.
- Replanificación en juegos de estrategia o simulación: ante un evento inesperado (robo, lesión, visita del jugador), el modelo descarta el plan vigente y produce uno nuevo en una sola generación, manteniendo coherencia con el estado del personaje.
- Diálogo multirrol con negociación: en un mercado o taberna, el NPC puede regatear precios, rechazar peticiones abusivas y adaptar el tono a la reputación del jugador gracias a su memoria rodante de turnos recientes.
- Comportamiento de agentes en juegos indie y móviles: al pesar solo 256,2–340,2 MB en GGUF y ejecutar a cientos de tokens por segundo en una sola hebra, puede correr íntegramente en el dispositivo del jugador, eliminando coste y latencia de API en la nube.
- Evaluación de sistemas multi-NPC en un mismo mundo: con cuantizaciones como IQ4_XS-q4emb alcanzando ~2029 tok/s en lote de 8, un servidor modesto puede alimentar decenas de NPC simultáneos con presupuesto energético reducido.
- Prototipado de narrativa emergente: escritores técnicos e investigadores pueden iterar el dataset, la poda y el protocolo de cuatro etiquetas sobre el código abierto publicado, ejecutando demos locales con el Web Playground incluido.
- Enrutado de intenciones y control de motor sin parsing complejo: gracias a que la salida enmarca las acciones y los deltas discretos de afinidad, el motor del juego puede consumir las etiquetas directamente sin interpretar texto libre ni confiar en aritmética generada por el LLM.

## Benchmarks y rendimiento

Los datos provienen de la evaluación `v41_eval_300` más cinco probes en vivo publicados por el autor. No se han divulgado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

| Nivel | Vocab / Parametros | Tamano | Una hebra | Lote-8 | Formato | Fidelidad | Bucket | Sin aritmetica | Monologo | Multi-paso | Probes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| BF16 completo | 248K / 752M | 1.500 MB | ~65 tok/s | — | 99,7% | 100,0% | 100% | 100% | 100% | 100% | 5/5 |
| Podado `Q4_K_M` | 47K / 546M | 340,2 MB | 774,1 tok/s | 1957 tok/s | 94,33% | 99,33% | 100% | 100% | 99,67% | 100% | 5/5 |
| Podado `IQ4_XS` | 47K / 546M | 316,6 MB | 711,2 tok/s | 1971 tok/s | 93,67% | 100,0% | 100% | 100% | 100,0% | 100% | 5/5 |
| Podado `IQ4_XS-q4emb` | 47K / 546M | 304,8 MB | 725,1 tok/s | 2029 tok/s | 93,33% | 100,0% | 100% | 100% | 100,0% | 100% | 5/5 |
| Podado `IQ3_M` | 47K / 546M | 256,2 MB | 663,1 tok/s | 1874 tok/s | 97,67% | 99,0% | 100% | 100% | 99,67% | 100% | 5/5 |

## Requisitos de hardware

- VRAM estimada: 256,2 MB (IQ3_M) hasta ~1,5 GB (BF16) para los pesos; el margen adicional por contexto y KV cache no está documentado ("no disponible").
- Cabe en cualquier GPU de consumo, así como en hardware móvil y CPU: el tier BF16 arranca alrededor de ~65 tok/s en una hebra, y los GGUF cuantizados alcanzan 663–774 tok/s en una hebra.
- Rendimiento en lote: los GGUF podados llegan a ~1874–2029 tok/s con lote 8.
- Opciones de despliegue: los pesos safetensors son compatibles con `transformers` y endpoint de Hugging Face; los GGUF son compatibles con llama.cpp y motores derivados (Ollama, entre otros). vLLM y TGI no se mencionan explícitamente en la información disponible.
- El modelo incluye un Web Playground de demostración en el directorio `code/` del repositorio.
- La cuantización `IQ4_XS-q4emb` se presenta como el tier recomendado sin pérdida (100% de fidelidad y menú), con mejor rendimiento en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MiniNPC-0.8B-v4 | 752 M / 546 M podado | no disponible | Apache 2.0 | NPC y agentes de juego, 4 etiquetas | safetensors + GGUF en HF |
| Qwen/Qwen3.5-0.8B (base) | ~800 M | no disponible | Apache 2.0 | LLM generalista de texto | safetensors en HF |
| Alternativas de ~1B para juegos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos directamente comparables por tarea (NPC autónomo con protocolo estructurado). Aunque el tamaño es similar al de otros modelos de ~1B parámetros, la especialización de dominio y el protocolo de cuatro etiquetas no cuentan con equivalentes documentados en esta fuente.

## Limitaciones y advertencias

- El repositorio cubre únicamente chino (zh) e inglés (en); el uso en castellano requiere adaptación o ajuste y no está evaluado.
- El modelo está especializado en NPC de juegos; fuera de ese dominio el rendimiento y la calidad de razonamiento general no están medidos ni garantizados.
- La salida usa un protocolo de cuatro etiquetas; un parseo incorrecto o un motor que altere la semántica de los buckets discretos puede romper el control de afinidad y métricas.
- Riesgo de alucinación no cuantificado en la información disponible; la documentación reivindica ausencia de aritmética generada por el modelo pero no evalúa contra hechos externos.
- La poda de vocabulario está específicamente justificada para zh/en; usar el modelo en lenguas no cubiertas por el vocabulario podado puede degradar la tokenización respecto al vocabulario completo.
- La licencia Apache 2.0 permite uso comercial, pero persiste la obligación de conservar avisos de copyright y licencia junto a los artefactos redistribuidos.
- Los benchmarks comunicados por el autor (`v41_eval_300` + 5 probes) no cuentan con validación independiente en la información disponible.
- El repositorio está marcado como compatible con endpoints de Hugging Face, pero los tiempos de arranque en frío de un endpoint en la nube no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/111evan09/MiniNPC-0.8B-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/111evan09/MiniNPC-v4-Dataset
- Repositorio GitHub de referencia: https://github.com/evanchen2695/MiniNPC
- Readme en chino: https://huggingface.co/111evan09/MiniNPC-0.8B-v4/blob/main/README_zh.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
