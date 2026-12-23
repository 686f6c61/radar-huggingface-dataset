# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2` (abreviado SR2-NP) es un modelo de lenguaje de investigación de 76,4 millones de parámetros entrenado desde cero por el autor dimitarpg13 dentro del programa *semsimula*. Su particularidad es que no es un transformer: no tiene bloque de atención ni mecanismo de atención, sino un núcleo conservativo basado en mecánica lagrangiana con un potencial escalar, canales de contexto enrutados por contenido (ξ) y un integrador exacto de osciladores amortiguados (BAOAB) para los modos rígidos.

Esta variante concreta (SR2-NP) se entrenó sin la fuerza de par enrutada V_φ: ni red de puntuación (*score network*), ni enrutamiento top-k, ni potencial de pares. La única vía de comunicación entre tokens son los cinco canales de contexto ξ. El objetivo del experimento es medir si el núcleo conservativo puede prescindir de esa fuerza de pares sin degradar el rendimiento, y el resultado es que la perplejidad de validación en OpenWebText (bloque de 512 tokens) se queda en 58,51 frente a 58,32 de SR2, apenas un 0,3 % peor, con 137.803 parámetros menos.

Es relevante ahora porque forma parte de una ablación pre-registrada de "escalera" (*ladder study*) sobre arquitecturas alternativas al transformer, con presupuesto de tokens igualado (532.480.000 tokens) al resto de brazos del estudio, y porque demuestra que la fuerza de pares no es imprescindible para el núcleo conservativo, lo que abarata la inferencia de cara a su "productización".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; núcleo conservativo lagrangiano con potencial escalar, canales de contexto enrutados por contenido (ξ), integrador exacto BAOAB y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 76.434.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 del programa semsimula y se describe como un modelo de lenguaje conservativo: en lugar de atención, el estado se propaga mediante un potencial escalar anisótropo gaussiano y una dinámica de mecánica lagrangiana integrada con el esquema BAOAB (integrador exacto para los modos rígidos, tratados como osciladores amortiguados). La geometría del espacio de estados sigue geodésicas riemannianas con métrica de Jacobi. No hay bloque de atención ni mecanismo de atención, y en esta variante tampoco hay fuerza de pares: se eliminaron la red de puntuación, el enrutamiento top-k y el potencial de pares V_φ, de modo que la única interacción entre tokens son los cinco canales de contexto ξ enrutados por contenido. El entrenamiento se realiza con gradientes vivos (*live gradients*) y un esquema de ablación pre-registrado.

Los datos de entrenamiento son OpenWebText (Skylion007/openwebtext), con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico en corpus, tokenizador y lotes de validación al de los demás modelos de la tabla comparativa. El entrenamiento consumió 0,68 s por paso en una A100 de 40 GB, con pico de memoria de 15,1 GB (19,4 GB con evaluación), sin pasos omitidos ni disparos de watchdog o picos en la salida superviviente hasta el paso 28.000; la norma global del gradiente superó 1,0 en 1 de 560 pasos registrados (paso 300, 1,08, durante el warm-up). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo evaluado por perplejidad en OpenWebText.
- Núcleo conservativo con dinámica física integrada exactamente (BAOAB) y potencial gaussiano anisótropo.
- Interacción entre tokens mediante cinco canales de contexto enrutados por contenido (ξ).
- No dispone de atención, tool calling, function calling, modo de razonamiento (*thinking*), visión, audio ni capacidades de agente: no hay evidencia de ninguna de ellas en la información disponible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como brazo de ablación controlado para estudiar si la fuerza de pares es necesaria en un núcleo conservativo, comparando su perplejidad (58,51) con SR2 (58,32) bajo el mismo presupuesto de tokens.
- Reproducción de experimentos pre-registrados: las predicciones NP1, NP2 y NP3 se formularon antes del entrenamiento y se puntúan literalmente, por lo que el modelo es útil para validar protocolos de ciencia reproducible en IA.
- Estudio de modelos de energía y mecánica lagrangiana aplicados a lenguaje: permite analizar cómo se forman las representaciones sin atención ni potencial de pares, y dónde aparece la brecha frente a SR2 a lo largo del entrenamiento.
- Evaluación de eficiencia de inferencia: al eliminar la fuerza de pares, la red de puntuación y el enrutamiento top-k, el modelo es un candidato para medir el coste de inferencia del núcleo conservativo "desnudo" frente a variantes con pares.
- Docencia y divulgación técnica: ilustra de forma concreta una arquitectura no transformer con integrador físico exacto, útil para explicar mecánica lagrangiana en el contexto de modelos de lenguaje.
- Base para palancas posteriores del programa de productización: el autor lo declara explícitamente como la base sobre la que se medirán las siguientes mejoras del núcleo conservativo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, asentada, media de las tres últimas evaluaciones de 500 pasos) | 58,51 |

Comparativa interna declarada por el autor:

| Modelo | Fuerza de pares | Parámetros | PPL asentada | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| Este modelo (SR2-NP) | ninguna | 76.434.307 | 58,51 | — | 1,175× |
| SR2 (Gen 3) | entrenada con ella | 76.572.110 | 58,32 | +0,3 % | 1,171× |
| K4-R6 (Gen 3, banco menor) | entrenada con ella | 64.761.802 | 59,61 | −1,8 % | 1,197× |
| Brazo gpt2-matched | — | — | 49,81 | +17,5 % | 1,000× |

Notas del autor: la PPL asentada es la media de las tres últimas evaluaciones (58,45; 58,54; 58,55); el mejor valor fue 56,71 en el paso 31.000 (SR2: 56,49, también en el paso 31.000). Eliminar la fuerza de pares de un SR2 ya entrenado cuesta un 1,8 % en 16 ventanas de validación de 512 tokens (59,36 frente a 58,28), mientras que este modelo, entrenado sin ella, obtiene 58,41 en esas mismas ventanas. En la fase estable (pasos 5.000 a 21.000) la brecha frente a SR2 es de −0,0041 nats, y la diferencia nunca supera 0,009 nats en las 65 evaluaciones compartidas. Las tres predicciones pre-registradas (NP1, NP2, NP3) se marcaron como acertadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,6 GB, lo que sugiere que los pesos en precisión de entrenamiento caben en una GPU de consumo, pero no se publican cifras de inferencia.
- GPU recomendadas: no disponible. El único dato de hardware es de entrenamiento: una A100 de 40 GB con 0,68 s por paso y pico de 15,1 GB (19,4 GB con evaluación).
- GPU de consumo: no confirmado; por tamaño de repo (0,6 GB) es plausible que quepa en GPUs de consumo, pero no hay datos publicados.
- Opciones de despliegue: no disponible. La librería es `pytorch` y no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura no transformer con integrador físico, el soporte en esos motores no está garantizado.
- Latencia y throughput: no disponibles para inferencia; solo se conoce el tiempo por paso de entrenamiento (0,68 s en A100 40 GB).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| SR2-NP (este modelo) | Conservativa lagrangiana, sin fuerza de pares | 76.434.307 | no disponible (evaluado a 512) | 58,51 | CC-BY-4.0 | Hugging Face, PyTorch |
| SR2 (Gen 3) | Conservativa lagrangiana con fuerza de pares enrutada | 76.572.110 | no disponible (evaluado a 512) | 58,32 | no disponible en la información | Hugging Face |
| K4-R6 (Gen 3) | Conservativa lagrangiana, banco menor | 64.761.802 | no disponible (evaluado a 512) | 59,61 | no disponible en la información | Hugging Face |
| gpt2-matched | Transformer GPT-2 (brazo emparejado) | no disponible | no disponible | 49,81 | no disponible en la información | Hugging Face |

Frente a GPT-2 emparejado, este modelo es un 17,5 % peor en perplejidad; frente a SR2, la diferencia es de solo +0,3 %. No se dispone de comparativas con modelos de la misma categoría fuera del programa semsimula.

## Limitaciones y advertencias

- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Perplejidad de validación de 58,51, un 17,5 % peor que el brazo GPT-2 emparejado (49,81): no es competitivo con transformers equivalentes en calidad de lenguaje.
- La métrica declarada no está verificada (`verified: false`) y procede del propio autor.
- Arquitectura experimental de investigación: no hay soporte documentado en motores de inferencia estándar (vLLM, llama.cpp, TGI, Ollama) ni datos de cuantización.
- Sin capacidades de tool calling, agentes, razonamiento explícito, visión ni audio.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo pequeño entrenado con 532 millones de tokens, la fidelidad factual es limitada.
- Sesgos: no se documentan sesgos conocidos, pero el corpus (OpenWebText) y el tamaño implican los sesgos típicos de ese tipo de datos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos de la licencia antes de producción.
- Longitud de contexto no especificada; las evaluaciones se hicieron a bloques de 512 tokens, por lo que no hay garantía de comportamiento con contextos más largos.
- Estado del proyecto: brazo de ablación pre-registrado dentro de un programa de investigación, no un modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (modelo de referencia): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- K4-R6: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 de fuerza de pares de campo medio: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota de la etapa 3 (configuración y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3_SR2_Without_Pair_Force.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
