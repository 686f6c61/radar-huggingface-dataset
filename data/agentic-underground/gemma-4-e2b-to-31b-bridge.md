# agentic-underground/gemma-4-e2b-to-31b-bridge

## Resumen

El Gemma 4 E2B → Gemma 4 31B bridge es un artefacto de pesos, no un modelo de lenguaje completo. Lo publica el colectivo agentic-underground y consiste en un conjunto de mapas lineales que traducen el estado interno (residual stream) de Gemma 4 E2B al espacio de claves y valores (KV cache) que Gemma 4 31B habría construido al leer el mismo prompt. El modelo pequeño lee la entrada y el grande responde a partir de esa memoria traducida, leyendo únicamente un token del prompt original.

La técnica aplicada es LatentPort, el método de puentes KV descrito por Simon Villani en el paper arXiv:2609.25053, aquí adaptado a la familia Gemma 4 de Google DeepMind. El resultado es una reducción medible del tiempo hasta el primer token: en dos ejecuciones independientes sobre dos RTX 3090, el 31B puenteado emitió su primer token entre 1,95 y 1,97 veces antes que el 31B leyendo el prompt completo (307 ms frente a 154 ms en la primera ejecución).

El interés práctico es que permite explotar la calidad de un modelo de 31B con el coste de prefill de un modelo de aproximadamente 2B de cómputo efectivo, a cambio de un acoplamiento estricto a una cuantización concreta (Q4K en las capas lineales del 31B), de una ventana de prompt medida de solo unos 256 tokens y de una advertencia de seguridad relevante: el modelo grande no lee el system prompt y el puente no transporta sus instrucciones de forma fiable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Puente KV (mapas lineales residual → K/V) sobre Gemma 4; no es un transformer completo |
| Parámetros totales | No disponible (el fichero ocupa 2,77 GB; no contiene pesos de ninguno de los dos Gemma) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Medido con prompts de ~256 tokens; a ~1024 tokens el 31B leyendo el prompt agota 24 GB en el runtime de referencia |
| Tipos de cuantización | Puente en f16; requiere 31B con capas lineales en Q4K y E2B en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sin bloque `__metadata__`), leído por `prattle_core::bridge` en Rust |

## Arquitectura y entrenamiento

Gemma 4 31B tiene 60 capas de dos formas distintas: 50 capas de ventana deslizante con 16 cabezas KV de anchura 256, y 10 capas globales con 4 cabezas KV de anchura 512, en las que claves y valores son el mismo tensor. El puente ajusta cada capa en su propia forma, de modo que el mapa de una capa global produce directamente sus 4 × 512 filas. Los tensores `k.<l>` y `v.<l>` de las capas deslizantes son de forma 3073 × 4096 en f16; los de las capas globales, 3073 × 2048. El fichero incluye además `shapes` (cabezas KV y anchura por capa destino), `layer_of` (qué capa de E2B alimenta cada capa del 31B) y `meta` (constantes de forma que necesita el lector).

El lector es Gemma 4 E2B, el modelo "efectivo 2B" de la familia: unos 2B parámetros de cómputo más embeddings por capa, con anchura oculta 1536 y 35 capas. El 31B tiene anchura oculta 5376 y 60 capas. Ambos pesos base son de Google DeepMind bajo Apache-2.0, fijados a los commits `4adf15748de9e1a0097b6274cee9c15836c41c37` (E2B) y `842da3794eaa0b77d5f08bae87a17459d91ff475` (31B). El ajuste se realizó con el método de puente de LatentPort y herramientas propias de agentic-underground no publicadas. Los prompts emplean el turno plano de Gemma 4 con thinking desactivado; el 31B escribe su canal de pensamiento vacío y después responde. No se entrenó ninguna pasada de corrección porque el puente ya responde correctamente a todas las preguntas que el 31B acierta por sí solo.

## Capacidades

- Generación de texto y razonamiento heredados de Gemma 4 31B, condicionados a la memoria KV traducida desde E2B.
- Transferencia de estado interno entre modelos de distinta escala y anchura oculta mediante mapas lineales por capa y por forma de atención.
- Handoff de un solo token: el 31B consume únicamente un token del prompt, no el historial completo.
- Reducción del coste de prefill: el trabajo de lectura del prompt recae en el modelo de ~2B de cómputo.
- Compatibilidad con el runtime Rust `prattle_not` (`prattle_core::bridge`), no con `transformers`.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo thinking de forma verificada en la información disponible.

## Casos de uso

- Reducción de latencia en asistentes conversacionales: con prompts de ~256 tokens, el primer token llega aproximadamente al doble de velocidad que con el 31B leyendo la entrada, lo que mejora la percepción de respuesta en interfaces interactivas.
- Despliegue en hardware limitado: permite servir la calidad de un 31B cuantizado a Q4K repartiendo E2B en bf16 y el 31B en Q4K entre dos GPU de 24 GB, como las RTX 3090 del experimento.
- Investigación sobre interpretabilidad y transferencia de representaciones: los tensores `layer_of` y `shapes` documentan el mapeo entre capas y permiten estudiar qué capa del modelo pequeño alimenta a cada capa del grande.
- Evaluación de métodos de puente KV: sirve como referencia reproducible para comparar LatentPort con otras técnicas de compresión o reutilización de caché.
- Prototipado de pipelines de inferencia en Rust: el formato y el lector `prattle_core::bridge` facilitan integrar el puente en servicios escritos en Rust sin depender del stack de Python.
- Experimentos de escalado cruzado: útil para medir cuánto de la capacidad de un modelo grande se recupera a partir del estado de uno pequeño en tareas de generación abierta.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| NCR (native-closure ratio) de los mapas solos | 0,809 |
| NCR desde un donante incorrecto | 0,448 |
| Aciertos sobre 7 preguntas retenidas (puente) | 7 |
| Aciertos sobre 7 preguntas retenidas (31B solo) | 7 |
| Aciertos sobre 7 preguntas retenidas (E2B solo) | 7 |
| Pérdida por token del 31B leyendo todo | 0,100 |
| Pérdida por token del 31B puenteado | 1,104 |
| Pérdida por token del 31B sin leer nada | 5,355 |
| Pérdida por token del 31B con memoria de otra pregunta | 3,001 |
| Aceleración hasta el primer token, ejecución 1 | 1,97× (1,94–2,00); 307 ms → 154 ms |
| Aceleración hasta el primer token, ejecución 2 | 1,95× (1,93–1,98) |
| Techo de la ejecución 1 (31B solo ÷ E2B solo) | 5,10× |
| Techo de la ejecución 2 | 5,06× |

El NCR se define según la ecuación 8 del paper como `(ℓ_empty − ℓ_bridged) / (ℓ_empty − ℓ_native)`, con cada pérdida evaluada de forma teacher-forced sobre la respuesta nativa del propio 31B. Las mediciones de velocidad se hicieron con 8 prompts sintéticos × 3 repeticiones en orden rotado, un token de puente y verificación de contadores en cada ejecución para confirmar que el 31B puenteado no leyó historial del prompt.

## Requisitos de hardware

- VRAM: el puente ocupa 2,77 GB en disco y se carga en f16; el consumo dominante es el de los dos modelos base.
- Configuración validada: dos RTX 3090, con E2B en bf16 y el puente en una GPU y el 31B en Q4K en la otra.
- El 31B leyendo el prompt completo con atención en f32 agota una tarjeta de 24 GB a ~1024 tokens en el runtime de referencia; los prompts largos requieren una ruta de atención que aún no está implementada.
- Despliegue: exclusivamente mediante `prattle_not` (`prattle_core::bridge`, Rust) con las variables `PRATTLE_SOURCE_DTYPE=bf16`, `PRATTLE_TARGET_DTYPE=q4k` y `PRATTLE_DEVICES=cuda:0,cuda:1`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 154 ms hasta el primer token en el caso puenteado frente a 307 ms en el caso nativo, con prompts de ~256 tokens.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B → 31B bridge (este) | Puente KV | No aplica (2,77 GB de mapas) | ~256 tokens medidos | Apache-2.0 | Hugging Face |
| Gemma 4 31B-it | LLM denso | 31B | No disponible | Apache-2.0 | Hugging Face (Google) |
| Gemma 4 E2B-it | LLM denso | ~2B de cómputo efectivo | No disponible | Apache-2.0 | Hugging Face (Google) |

No se dispone de datos de otros puentes KV comparables en la información proporcionada.

## Limitaciones y advertencias

- Acoplamiento estricto a cuantización: el puente se ajustó contra el 31B con capas lineales en Q4K y E2B en bf16; usarlo con otras cuantizaciones invalida las métricas.
- Seguridad: el modelo que responde no lee el prompt ni el system prompt, y el puente no transporta sus instrucciones de forma fiable. En seis pares medidos, un conjunto de reglas en el system prompt se incumple con más frecuencia en modo puenteado que con el 31B leyendo el prompt. No deben usarse instrucciones de system prompt como barrera de seguridad; hay que hacer que el 31B lea el system prompt directamente o aplicar la política fuera del modelo.
- Ventana de prompt corta: solo hay cifras medidas a ~256 tokens; a ~1024 tokens el 31B nativo agota 24 GB en el runtime de referencia.
- El puente no es un modelo de `transformers` y no contiene pesos de ninguno de los dos Gemma; hay que descargarlos por separado desde Google.
- Idiomas soportados no documentados.
- Herramientas de ajuste no publicadas, lo que dificulta la reproducibilidad del entrenamiento más allá de la inferencia.
- Sin descargas ni valoraciones en el momento de la consulta, y sin resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados.
- Riesgo de alucinación inherente al modelo base, no mitigado por el puente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentic-underground/gemma-4-e2b-to-31b-bridge
- Paper LatentPort: https://huggingface.co/papers/2609.25053
- Sitio de LatentPort: https://latentport.com/
- Repositorio LatentPort: https://github.com/LatentPort/latentport
- Reproducción prattle_not: https://github.com/agentic-underground/prattle_not
- Gemma 4 E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Gemma 4 31B-it: https://huggingface.co/google/gemma-4-31B-it
