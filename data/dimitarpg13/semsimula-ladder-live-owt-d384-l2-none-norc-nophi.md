# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi` es un modelo de lenguaje de investigación de 76,4 millones de parámetros desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un modelo generativo de tipo energy-based, "conservative language model", derivado de mecánica lagrangiana y con dinámica de integración tipo BAOAB sobre un potencial escalar, sin atención ni mecanismo de pares. Se entrenó desde cero sobre OpenWebText con un presupuesto de 532,48 millones de tokens.

Su relevancia es metodológica más que de producto: forma parte de un estudio pre-registrado ("ladder study", generación 3) que ablaciona dos mecanismos concretos, el paso de modo rígido ("split" frente a flujo amortiguado exacto) y la fuerza de pares enrutada V_φ. Este checkpoint es la celda VF0, entrenada sin fuerza de pares, y sirve para medir cuánto vale realmente ese mecanismo. Su perplejidad de validación asentada es 61,06 en bloques de 512 tokens, frente a 57,76 del modelo F3.1 que sí incluye la fuerza de pares.

El modelo está pensado para reproducibilidad y análisis de mecanismos, no para despliegue en producción. La model card documenta predicciones pre-registradas, aciertos y fallos, y compara explícitamente contra un brazo emparejado con GPT-2 (perplejidad 49,81), que sigue siendo mejor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo conservativo basado en potencial escalar lagrangiano, con canales de contexto ξ enrutados por contenido, potencial gaussiano anisotrópico y geometría riemanniana (métrica de Jacobi); integrador BAOAB con paso de modo rígido "split" |
| Parametros totales | 76.434.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,9 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula de "conservative language models": en lugar de atención y capas transformer, la dinámica del estado se define mediante un potencial escalar y una formulación lagrangiana, integrada numéricamente con el esquema BAOAB. La variante concreta de este checkpoint incluye cinco canales de contexto ξ enrutados por contenido, un potencial gaussiano anisotrópico y una formulación "fully conservative" con geometría riemanniana (geodésicas y métrica de Jacobi). El paso de modo rígido es la variante "split". No hay red de score, ni enrutado top-k, ni fuerza de pares V_φ: los tokens se influyen únicamente a través de los canales ξ.

El entrenamiento se realizó desde cero sobre Skylion007/openwebtext con 32.500 pasos × 32 × 512 = 532.480.000 tokens, el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la escalera. Se usó un solo seed por celda. El registro de salud del run indica que la norma global del gradiente superó 1,0 en 5 de 650 pasos registrados (todos entre los pasos 20.500 y 22.650, máximo 1,36), y que el entrenamiento consumió 0,81 s por paso incluyendo evaluaciones sobre una GPU de 102 GB, con pico de 14,8 GB (18,9 GB con evaluación). El estudio es pre-registrado: las llamadas VF-a, VN1 y VN2 se fijaron antes del run, con resultados HIT, HIT y MISS respectivamente.

## Capacidades

- Generación de texto autoregresiva en inglés, evaluada mediante perplejidad en OpenWebText (validación, bloques de 512).
- Modelado de lenguaje de tipo energy-based con dinámica conservativa, útil como objeto de estudio de mecanismos internos.
- Ablación controlada: permite comparar el efecto de la fuerza de pares y del paso de modo rígido frente a checkpoints hermanos (F3.1, SR2, SR2-NP).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo está declarado solo para inglés.
- Modo "thinking", visión o audio: no disponible.

## Casos de uso

- Investigación sobre arquitecturas no transformer: el checkpoint sirve para reproducir y auditar la ablación VF0 dentro de la escalera de generación 3, comparando su perplejidad (61,06) con F3.1 (57,76) y SR2-NP (58,51) bajo el mismo presupuesto de tokens.
- Estudio de mecanismos de interacción entre tokens: al eliminar la fuerza de pares, permite aislar cuánta información se transmite exclusivamente por los cinco canales ξ enrutados por contenido.
- Validación de estudios pre-registrados: el modelo documenta predicciones previas (VF-a, VN1, VN2) con sus probabilidades asignadas y resultados, lo que lo hace útil como caso práctico de metodología experimental reproducible.
- Experimentos de física estadística aplicada al lenguaje: la formulación lagrangiana con integrador BAOAB y potencial gaussiano anisotrópico permite estudiar estabilidad numérica y coste computacional de integradores simplécticos en modelado de lenguaje.
- Benchmark de eficiencia de entrenamiento: con 0,81 s por paso y 14,8 GB de pico en una GPU de 102 GB, sirve como referencia de coste para comparar esquemas de integración (split frente a flujo amortiguado exacto).
- Docencia y divulgación técnica: como ejemplo ejecutable de modelo de lenguaje sin atención, es adecuado para explicar modelos basados en energía, mecánica lagrangiana y métricas riemannianas en un contexto real de entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Paso de modo rígido | Fuerza de pares | Parámetros | PPL asentada (OpenWebText val, bloque 512) | vs GPT-2 emparejado |
|---|---|---|---:|---:|---:|
| Este modelo (VF0) | split | ninguna | 76.434.307 | 61,06 | 1,226× |
| F3.1 | split | entrenada | 76.572.110 | 57,76 | 1,160× |
| SR2 | flujo amortiguado exacto | entrenada | 76.572.110 | 58,32 | 1,171× |
| SR2-NP | flujo amortiguado exacto | ninguna | 76.434.307 | 58,51 | 1,175× |
| gpt2-matched | no aplica | no aplica | no disponible | 49,81 | 1,000× |

Notas del autor: la PPL asentada es la media de las tres últimas evaluaciones (61,01, 61,10, 61,08); el mejor valor fue 59,23 en el paso 31.000, considerado una evaluación baja aislada. La diferencia frente a F3.1 equivale a v₀ = ln(61,06 / 57,76) = 0,056 nats, con un error estándar de la diferencia de medias asentadas cercano a 0,012 nats. El modelo tiene 137.803 parámetros menos que F3.1 (fuerza de pares, cabeza de score y escala por capa).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,9 GB, coherente con pesos en fp32 de 76,4 M de parámetros (unos 306 MB) más artefactos de entrenamiento.
- Pico de memoria durante entrenamiento: 14,8 GB (18,9 GB con evaluación) sobre una GPU de 102 GB.
- GPU recomendadas: el autor reporta entrenamiento en una GPU de 102 GB (clase A100/H100 de 80-102 GB); para inferencia, un modelo de 76 M de parámetros es manejable en GPUs de consumo, aunque no se han publicado mediciones específicas.
- Cabe en GPU de consumo: sí por tamaño de pesos, pero no hay datos publicados de latencia ni de compatibilidad con runtimes de inferencia.
- Opciones de despliegue: no disponible. La librería declarada es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer sin atención es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponible para inferencia; en entrenamiento, 0,81 s por paso incluyendo evaluaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OWT val, 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (VF0) | 76,43 M | no disponible | 61,06 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| F3.1 | 76,57 M | no disponible | 57,76 | no disponible | Hugging Face (dimitarpg13) |
| SR2 | 76,57 M | no disponible | 58,32 | no disponible | Hugging Face (dimitarpg13) |
| SR2-NP | 76,43 M | no disponible | 58,51 | no disponible | Hugging Face (dimitarpg13) |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face (dimitarpg13) |

La comparativa natural es interna a la escalera semsimula: todos los modelos comparten corpus, tokenizador, presupuesto de tokens y lotes de validación. Frente a SR2-NP, este modelo es peor en 4,4 % con el mismo coste de CPU, por lo que el autor concluye que SR2-NP domina a este checkpoint. Frente al brazo emparejado con GPT-2, la diferencia es de 22,6 % en perplejidad.

## Limitaciones y advertencias

- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Perplejidad de 61,06, un 22,6 % peor que el brazo emparejado con GPT-2 (49,81): no es competitivo como modelo de propósito general.
- Un solo seed por celda y una interacción entre mecanismos medida con un error estándar de ~0,012 nats frente a un margen de ~0,056 nats: la conclusión VF-a es "cerca de dos errores estándar", según el propio autor.
- La predicción VN2 falló (se esperaba ≤ 58,51 y se obtuvo 61,06), lo que indica que el diseño sin fuerza de pares no alcanza el objetivo previsto.
- Evaluaciones no verificadas (`verified: false` en el model-index).
- Al ser un modelo de investigación sin atención, es improbable que sea compatible con los runtimes de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) sin trabajo de adaptación.
- No hay datos publicados de cuantización, latencia de inferencia, tool calling ni despliegue en producción.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan términos adicionales ni evaluación de riesgos de uso.
- Riesgo de alucinación no evaluado; no se han publicado benchmarks de tareas downstream (MMLU, HumanEval, GSM8K, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- Modelo F3.1 (referencia con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo emparejado con GPT-2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota VF0 (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/VF0_F31_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
