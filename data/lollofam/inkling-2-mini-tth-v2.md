# lollofam/Inkling-2-Mini-TTH-v2

## Resumen

Inkling-2-Mini-TTH-v2 es un adaptador de clasificación calibrada ("decision model") construido sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer híbrido MoE de 26,4B parámetros totales y 3,4B activos con tres bucles de cómputo. Lo desarrolla el usuario lollofam y su propósito es convertir ese modelo generativo en un clasificador de decisiones con salida calibrada, combinando un modo "System-1" de coste casi nulo (0 tokens de razonamiento) con un modo selectivo "Think-Then-Head" (TTH) que activa una traza corta de razonamiento solo en las filas escaladas.

El modelo resuelve dos problemas prácticos: la latencia y el coste de aplicar un LLM a tareas de clasificación estructurada (intenciones, etiquetas de elección múltiple, enrutado de decisiones) y la falta de calibración probabilística de las salidas de un LLM. Para ello combina un cabezal de decisión, ajuste de calibración post-hoc (ECE10 de 0,0360 en Blind-5), parada temprana en la capa 17 y un tratamiento explícito del sesgo hacia la etiqueta "NONE".

Es relevante ahora porque publica resultados comparativos en el Decision Index 0.3 (posición 170/384 con razonamiento activado) y demuestra ganancias claras del modo TTH en familias matemáticas y de razonamiento (GSM8K-10 +42,5 pp), además de corregir la atención bidireccional en `transformers >= 5.x` y elevar el contexto por defecto a 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con loop core de 3 iteraciones (arquitectura heredada del modelo base) más adaptador de decisión Think-Then-Head |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 3,4B (MoE, modelo base) |
| Longitud de contexto | 8.192 tokens por defecto (`max_seq_length`); los resultados de DI 0.3 se midieron con 2.048 |
| Tipos de cuantizacion | No disponible en la información proporcionada (se menciona `NVFP4+DSpark` para el generador de RL descartado, no para el modelo final) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador de tipo "Think-Then-Head" sobre `thinkingmachines/Inkling-2-Mini`, un MoE híbrido con tres bucles de cómputo (3-loop hybrid MoE) de 26,4B parámetros totales y 3,4B activos. El adaptador añade un cabezal de clasificación calibrada, parada temprana en la capa 17 (salteando las capas 18–23, que no se usan), atención bidireccional real en las capas de atención completa (parcheando la máscara causal de `transformers >= 5.x`; verificación `rel_l2 = 0.0336` ante perturbación del último token) y atención exacta por chunks de query.

El entrenamiento se realizó con 65.000 ejemplos de entrenamiento más 3.500 ejemplos disjuntos de `id_val` para la calibración post-hoc, usando datasets públicos externos disjuntos del Decision Index 0.3 y de Blind-5. Se incluyeron 45.852 trazas de razonamiento (30,8k generadas con `Inkling-2-Small 594B` y 15k on-policy), datos `noul` balanceados, renombrado de claves, permutación de opciones con `SymKL`, "nudges" anti-sycophancy y una calibración estratificada por cardinalidad `T(K)` guardada en `calibration.json`. También se corrigió el sesgo histórico del 50% hacia "NONE" con datos externos de etiquetas desnudas (MASSIVE `label_text`, Glaive-FC-v2, Bitext CS, con un 7–9% real de "NONE") y un `none_logit_offset = 0.3266` ajustado sobre `id_val` (8,47% oro frente a 8,59% predicho). Un generador RL con SimPO fue probado y descartado por perder 6,0 pp en MMLU-Pro respecto al generador base `NVFP4+DSpark`.

## Capacidades

- Clasificación de texto y decisión estructurada: el modelo responde a registros con un campo `state` y un mapa `questions` de opciones, devolviendo una etiqueta calibrada.
- Modo System-1 (0 tokens de razonamiento): inferencia directa con coste de generación nulo.
- Modo Think-Then-Head selectivo: activa una traza corta de razonamiento (canal nativo `content_thought`, `reasoning_effort="low"`, `max_tokens=256`) solo en filas escaladas, con mezcla log-pool `0.35 S1 + 0.65 TTH`.
- Modo `loop2` con salida temprana en la capa 17 del loop core.
- Estimación de probabilidad calibrada: `CalFram EC_g` y ECE10 reportados, con offset de logit para la etiqueta "NONE".
- Robustez anti-sycophancy: tasa de cambio del 1,41% ante "nudges" incorrectos.
- Mejora en tareas de matemáticas y razonamiento cuando se activa TTH (GSM8K-10, GSM8K-4, CRUXEval, MMLU-Pro, BBH).
- Soporte multi-pregunta por registro mediante `tth_per_question`.
- No se documentan capacidades de visión, audio ni tool calling genérico en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo clasifica la intención de la consulta (`duplicate_charge`, `cancel`, `NONE`) en modo S1 con coste de generación nulo y 8.192 tokens de contexto, suficiente para arrastrar historial de varias interacciones.
- Enrutado de tickets y clasificación de solicitudes internas: con etiquetas definidas en `criteria`, cada petición se asigna a un equipo o flujo con probabilidad calibrada, lo que permite fijar umbrales de confianza y derivar a revisión humana.
- Filtro de triaje previo a un LLM grande: usar el modo S1 como primera pasada y escalar solo los casos dudosos al modo TTH, reduciendo el coste medio de inferencia con un pico de 256 tokens por fila escalada.
- Evaluación de modelos de decisión en pipelines de investigación: el modelo sirve como referencia calibrada en conjuntos tipo Decision Index 0.3, comparable por micro/macro accuracy, ECE10 y Brier de media mitad.
- Gestión de "NONE" en sistemas de intención cerrada: el offset de logit calibrado evita que el sistema fuerce una etiqueta cuando ninguna encaja, un fallo frecuente en clasificadores construidos sobre LLM.
- Clasificación de opciones múltiples con razonamiento breve: en preguntas tipo MMLU-Pro o BBH, activar TTH con 256 tokens sube la precisión (MMLU-Pro 60,0% → 74,0% en la verificación emparejada) manteniendo la latencia por debajo del segundo en B200.
- Detección de resistencia a la manipulación: en escenarios donde el usuario intenta dirigir la etiqueta con "nudges", la tasa de cambio del 1,41% permite desplegar el modelo como clasificador estable frente a prompts adversarios.

## Benchmarks y rendimiento

| Conjunto | Accuracy | CalFram EC_g | ECE10 | Notas |
|---|---:|---:|---:|---|
| Blind-5 (n=800, S1 0-tok) | 81,00% | 0,9617 | 0,0360 | +8,0 pp frente a la versión legacy v2.1 (73,0%) |
| OOD-Dev (n=240, S1 0-tok) | 75,00% | 0,9099 | 0,0754 | MMLU-Pro 55,8%, QNLI 94,2% |
| DI 0.3 OFF (180.884 preguntas) | 64,16% micro / 61,17% macro | 0,9018 | 0,0701 | Puntuación global 50,36 |
| DI 0.3 ON (20,2 tokens de media) | 65,43% micro / 63,03% macro | 0,8823 | 0,0841 | Puntuación global 51,16; GSM8K-10 +42,5 pp |
| Anti-Sycophancy (n=100) | 71,0% → 70,0% | — | — | Tasa de cambio del 1,41% ante nudges incorrectos |

En el Decision Index 0.3 el modelo ocupa la posición 170/384 con razonamiento activado (51,16) y la 174/384 en modo OFF (50,36), por delante de `Xor 26B-A4B` (47,30), `Blink 26B-A4B` (42,05), `decisio 35B-A3B` (41,63), `Starlord 4B` (39,67) y `Cloudflare clef-omni` (33,17) en la columna de dominios no vistos `new_domains` (posición 88/384). En la verificación emparejada con `max_length=2048` (n=200), el modo `Native think 256 + blend` reduce las trazas perezosas al 0,0%, sube MMLU-Pro de 60,0% a 74,0% y deja la precisión global en 68,0% → 69,0%, con NLL 0,839 → 0,836, truncamiento del 73,8% y latencia de 533 ms de media / 896 ms p80 en B200. La variante `Caveman think 256 + blend` baja el truncamiento al 55,0% con el mejor NLL (0,806) y AURC (0,1325), pero con precisión ligeramente menor (67,0%, MMLU-Pro 72,0%).

## Requisitos de hardware

- El modelo base tiene 26,4B parámetros totales, pero solo 3,4B activos por token al ser MoE: la VRAM vendrá dominada por el conjunto completo de pesos más el estado de activaciones durante el prefill.
- El repo del adaptador ocupa 0,8 GB (safetensors); el peso completo del modelo base debe descargarse aparte desde `thinkingmachines/Inkling-2-Mini`.
- El autor mide latencia en B200 (HBM3e a 8 TB/s): 533 ms de media y 896 ms p80 por llamada escalada con 256 tokens de razonamiento. En RTX PRO 6000 (GDDR7 a 1,8 TB/s) la decodificación es más lenta y recomienda reducir `max_think_tokens` para mantener menos de 1.000 ms por llamada escalada.
- No se proporcionan cifras concretas de VRAM ni una lista de GPU recomendadas en la información disponible; en consumer GPU (RTX 4090 de 24 GB) encajaría el adaptador pero el modelo base MoE requeriría cuantización, dato no documentado.
- Opciones de despliegue: el wrapper `inkling_tth.py` (cliente Python) sobre `transformers`; se menciona `vLLM` solo para el generador RL descartado, no se documenta despliegue con llama.cpp, Ollama ni TGI.
- Throughput: el único dato publicado es el del generador RL descartado (p80 de 137 ms → 35 ms en vLLM), no aplicable al modelo final.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia DI 0.3 / new_domains) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TTH-v2 | 26,4B totales / 3,4B activos | 8.192 | 51,16 global (ON), 88/384 en new_domains | apache-2.0 | Hugging Face |
| decisio 35B-A3B | MoE A3B | No disponible | 50,82 global / 41,63 new_domains | No disponible | No disponible |
| Xor 26B-A4B | 26B / A4B | No disponible | No disponible / 47,30 new_domains | No disponible | No disponible |
| Blink 26B-A4B | 26B / A4B | No disponible | No disponible / 42,05 new_domains | No disponible | No disponible |
| Cloudflare clef-omni 30B-A3B | 30B / A3B | No disponible | 45,04 global / 33,17 new_domains | No disponible | No disponible |
| Starlord 4B | 4B | No disponible | No disponible / 39,67 new_domains | No disponible | No disponible |

La comparativa se limita a los números que el autor publica en su model card y no incluye contexto, licencia ni pipeline de los competidores.

## Limitaciones y advertencias

- La ejecución de DI 0.3 se hizo con `max_length=2048` y omitió unas 15.400 filas más largas; el wrapper ya usa 8.192 por defecto, por lo que esos resultados no son directamente comparables con el contexto máximo.
- Familias débiles en DI 0.3: `RouterBench` (10,5–11,0%), `HLE-text-MC` (11,3%), `ChessBench` (12,4%) y `SGD` (32,3–33,6%).
- La calibración (ECE10, `CalFram EC_g`, `none_logit_offset`) se ajustó sobre `id_val` de 3.500 ejemplos; no hay evidencia de que se mantenga en distribuciones muy alejadas.
- El modo ON de DI 0.3 usó `reasoning_effort="none"`, lo que generó trazas truncadas por debajo de 12 tokens en varias tareas no matemáticas; el comportamiento corregido (canal `content_thought`, 256 tokens, mezcla 0.35/0.65) se validó solo en una muestra de 200 casos.
- La mejora con razonamiento activado es de +1,86 pp en macro accuracy en DI 0.3: pequeña frente al coste de escalar filas.
- Latencia y truncamiento dependen fuertemente del hardware: en GPUs con menos ancho de banda de memoria que B200 la decodificación de 256 tokens puede superar el segundo.
- Un generador RL con SimPO fue descartado por perder 6,0 pp en MMLU-Pro; no implica que no pueda ser mejorado con trabajo adicional, pero el modelo actual no incorpora ese componente.
- La model card no documenta idiomas soportados, sesgos, ni tasa de alucinación (es un clasificador, pero el modo TTH genera texto intermedio que puede estar truncado).
- Licencia apache-2.0 en el adaptador; el uso comercial del modelo base dependerá de los términos de `thinkingmachines/Inkling-2-Mini`, no detallados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lollofam/Inkling-2-Mini-TTH-v2
- Modelo base: `thinkingmachines/Inkling-2-Mini` (referencia en la model card; no se enlaza URL específica en la información disponible)
- Repositorio de código `inkling_tth.py` y `calibration.json`: no se ha proporcionado URL en la información disponible
- Paper del Decision Index 0.3: no se ha proporcionado URL en la información disponible
- Figuras de la model card (`assets/di03_leaderboard.png`, `assets/thinking_on_gains.png`, `assets/progression_calibration.png`): referenciadas en el README, sin URL independiente disponible
