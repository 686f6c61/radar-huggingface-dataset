# Aisaieve/Ternary-Bonsai-2.5-24B-GGUF

## Resumen

Ternary-Bonsai-2.5-24B es una variante podada en profundidad del modelo ternario Ternary-Bonsai-2.5-27B de Prism ML, publicada por el usuario Aisaieve en Hugging Face. Se obtiene eliminando 8 capas intermedias (9, 10, 15, 16, 17, 28, 29 y 31) de un checkpoint ternario de 64 capas, copiando los pesos byte a byte sin entrenamiento de recuperación. El resultado es un modelo de 56 capas y 23.851.848.896 parámetros (23,85 B) que pesa 4,95 GiB en formato GGUF PTQ1_0 (1,58 bits por peso), un 11,3 % menos que el modelo profesor.

La relevancia de esta ficha está en su enfoque: no es un modelo nuevo entrenado desde cero, sino un experimento de poda estructurada sobre un modelo ternario ya cuantizado, orientado a inferencia en dispositivo (on-device) con llama.cpp. El autor publica tres variantes con el mismo esqueleto de 56 capas pero distinto ritmo de generación (v1, Terse y Flat), y documenta de forma explícita las pérdidas de capacidad: MMLU cae 10,2 puntos porcentuales y HellaSwag 4,75 pp respecto al profesor de 27B.

El modelo está pensado exclusivamente para inglés, con licencia Apache-2.0 y sin respaldo oficial de Prism ML. Su interés práctico reside en el tamaño reducido (4,95 GiB), la velocidad de decodificación superior al profesor (34,70 t/s frente a 28,65 t/s en el hardware de referencia) y su idoneidad para entornos con poca VRAM, a costa de una degradación medible en conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (14 capas de atención completa de 56 totales) |
| Parametros totales | 23.851.848.896 (23,85 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no medida por el autor) |
| Tipos de cuantizacion | PTQ1_0 ternario (1,58 bits por peso, bloques ternarios de 1,75 bits); no se probaron bf16, Q8_0 ni Q4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (modelo modificado, cambios declarados bajo §4(b)) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de un transformer con atención híbrida: de las 56 capas que conserva, solo 14 son de atención completa, mientras que el resto emplea un mecanismo de atención más económico. Esta estructura hace que la parte de la caché KV que crece con la longitud solo exista en las capas de atención completa, lo que el autor señala como una ventaja neta en contexto largo. El profesor de 64 capas tenía 16 capas de atención completa; las capas 15 y 31, eliminadas en la poda, eran precisamente de atención completa, de ahí que el modelo resultante baje a 14.

No hay entrenamiento de recuperación ni ajuste fino: los pesos se copian byte a byte del GGUF ternario PTQ1_0 de `prism-ml/Ternary-Bonsai-2.5-27B-gguf`. La única intervención es la eliminación de 8 capas intermedias (poda de profundidad estructurada). El autor advierte que todas las conclusiones se refieren exclusivamente a la cuantización PTQ1_0 a 1,58 bpw y no deben extrapolarse a otras precisiones del mismo modelo base. Las tres variantes publicadas (v1, n2 Terse y m1p Flat) comparten el mismo presupuesto de eliminación (8 capas borradas, 56 conservadas) y difieren en una sola capa respecto a v1, lo que produce diferencias de cadencia pero no de conocimiento medible.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de diálogo multi-turno.
- Razonamiento de conocimiento general y respuesta a preguntas de opción múltiple (evaluado en MMLU).
- Comprensión de sentido común y continuidad narrativa (evaluado en HellaSwag).
- Roleplay y narración creativa (evaluado con RP-Bench en la variante v1).
- Tres "voces" de estilo diferenciadas: v1 (equilibrada, con guiones largos), n2 Terse (respuestas más cortas, menos diálogo) y m1p Flat (frases más cortas, ritmo uniforme, sin guiones largos).
- Inferencia en dispositivo mediante llama.cpp, con compatibilidad con endpoints.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Asistente conversacional local en inglés: el modelo cabe en 4,95 GiB y puede ejecutarse en un portátil con GPU de 8 GB, lo que permite desplegar un chatbot privado sin conexión a servicios en la nube.
- Generación de texto creativo y narrativa: las tres variantes permiten elegir el ritmo adecuado (Terse para diálogos compactos, Flat para narración staccato, v1 para uso general), lo que resulta útil en herramientas de escritura asistida.
- Roleplay y personajes: la variante v1 tiene una puntuación RP-Bench de 2,40 sobre 5, adecuada para prototipos de experiencias conversacionales con personajes, aunque con calidad limitada.
- Prototipado rápido en investigación: al ser un GGUF ternario de bajo peso, sirve para experimentar con poda estructurada y medir el impacto de eliminar capas en un modelo ya cuantizado.
- Inferencia en hardware modesto: con 34,70 t/s de generación en una RTX 4060 Laptop, es viable para aplicaciones interactivas que no requieran baja latencia extrema.
- Evaluación comparativa de técnicas de compresión: el modelo documenta métricas de PPL, KLD, acuerdo top-1, MMLU y HellaSwag frente al profesor, lo que lo convierte en un caso de estudio para investigar el equilibrio entre tamaño, velocidad y capacidad.
- Despliegue educativo y demos: su licencia Apache-2.0 y su formato GGUF facilitan incluirlo en tutoriales y entornos de aprendizaje sobre cuantización ternaria y llama.cpp.

## Benchmarks y rendimiento

Todas las cifras provienen del hardware del autor (i7-12650H, 15,8 GB de RAM, RTX 4060 Laptop de 8 GB, fork PrismML de llama.cpp b12262) sobre el corpus wikitext-2-raw v1 test.

| Metrica | Profesor 27B | 24B v1 | n2 (Terse) | m1p (Flat) | 22B (hermano menor) |
|---|---:|---:|---:|---:|---:|
| Capas / parametros | 64 / 26,90 B | 56 / 23,85 B | 56 / 23,85 B | 56 / 23,85 B | 52 / 22,32 B |
| Capas de atención completa | 16 | 14 | 14 | 14 | 14 |
| Tamano | 5,58 GiB | 4,95 GiB | 4,95 GiB | 4,95 GiB | 4,63 GiB |
| PPL@512x8 | 12,1476 | 11,2064 | — | — | 11,9528 |
| KLD@512 (profesor‖modelo) | — | 0,2545 ± 0,0099 | — | — | 0,3597 ± 0,0117 |
| Acuerdo top-1@512 | 99,951 % (self) | 78,53 % | — | — | 74,27 % |
| HellaSwag 1204 | — | 848 (70,43 %) | 852 (70,76 %) | 840 (69,77 %) | 798 (66,28 %) |
| MMLU 500 (zero-shot) | 390 (78,00 %) | 339 (67,80 %) | 342 (68,40 %) | 346 (69,20 %) | 284 (56,80 %) |
| RP-Bench global /5 | — | 2,40 | no ejecutado | no ejecutado | 1,70 |
| tg128 | 28,65 ± 1,37 t/s | 34,70 ± 1,40 t/s | igual | igual | 36,13 ± 1,45 t/s |
| pp512 | 414,89 ± 15,40 t/s | 584,43 ± 30,45 t/s | igual | igual | 573,74 ± 44,72 t/s |

El autor advierte que la PPL más baja del 24B (7,8 % por debajo del profesor) no debe interpretarse como una mejora: la KLD de 0,2545 y el acuerdo top-1 del 78,53 % indican que la distribución ya no es la misma y que uno de cada cinco tokens greedy difiere. La caída de MMLU de 10,2 pp es estadísticamente significativa (p = 6,5 × 10⁻⁷) y mayor que la registrada en versiones anteriores por un cambio de protocolo de evaluación. Las diferencias entre las tres variantes (4 items de MMLU, 12 de HellaSwag) se consideran ruido.

## Requisitos de hardware

- VRAM estimada: no medida sistemáticamente por el autor; el modelo pesa 4,95 GiB en disco, por lo que se necesita al menos esa cantidad de memoria para los pesos, más la caché KV y el overhead de llama.cpp.
- GPU recomendadas: RTX 4060 Laptop de 8 GB (hardware de referencia del autor); cualquier GPU consumer con 8 GB o más debería poder alojar los pesos.
- Cabe en GPU consumer: sí, con 8 GB de VRAM o superior, según el tamaño del modelo y la caché KV.
- Opciones de despliegue: llama.cpp (fork PrismML b12262 en las mediciones), formato GGUF; compatible con endpoints.
- Latencia y throughput medidos: 34,70 t/s de generación (tg128) y 584,43 t/s de prefill (pp512) en la RTX 4060 Laptop de 8 GB.
- El autor no publica cifras de VRAM máxima ni de contexto máximo; cualquier cifra al respecto sería inventada.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Tamano | MMLU 500 | HellaSwag 1204 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Ternary-Bonsai-2.5-24B v1 | 23,85 B | 56 | 4,95 GiB | 339 (67,80 %) | 848 (70,43 %) | Apache-2.0 | GGUF en HF |
| Ternary-Bonsai-2.5-27B (profesor) | 26,90 B | 64 | 5,58 GiB | 390 (78,00 %) | no disponible | Apache-2.0 (base) | GGUF en HF |
| Ternary-Bonsai-2.5-22B (hermano menor) | 22,32 B | 52 | 4,63 GiB | 284 (56,80 %) | 798 (66,28 %) | Apache-2.0 (base) | GGUF en HF |

La comparativa se limita a los modelos de la misma familia ternaria documentados por el autor. No se dispone de datos de benchmarks de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La poda no es gratuita: MMLU cae 10,2 pp y HellaSwag 4,75 pp respecto al profesor, con significación estadística.
- La PPL más baja no indica mejor calidad; el modelo es más "decidido" pero no más correcto, con un 78,53 % de acuerdo top-1 frente al profesor.
- Solo se ha evaluado la cuantización PTQ1_0 a 1,58 bpw; no hay datos de bf16, Q8_0 ni Q4.
- Solo inglés declarado; no se documentan capacidades multilingües.
- No hay soporte documentado de tool calling, agentes, visión ni audio.
- Solo la variante v1 tiene evaluación RP-Bench; no se debe transferir su comportamiento en roleplay a n2 ni a m1p.
- El autor no mide VRAM ni contexto máximo; no se deben asumir cifras no publicadas.
- No es una versión oficial de Prism ML; es un modelo modificado y no debe implicarse respaldo del autor original.
- Licencia Apache-2.0 permite uso comercial, pero al ser un modelo modificado conviene revisar las obligaciones de declaración de cambios (§4(b)).
- Riesgo de alucinación inherente a un modelo de 24B podado y cuantizado a 1,58 bits, sin datos específicos de tasas de alucinación en la información disponible.
- El protocolo de evaluación MMLU cambió respecto a versiones anteriores; los valores absolutos antiguos no son citables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-24B-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-gguf
- llama.cpp (fork PrismML, build b12262): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
