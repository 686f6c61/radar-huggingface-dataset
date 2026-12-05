# DuoNeural/aeon-e13-lr2e4-wt103

## Resumen

AEON-72M es un checkpoint experimental de la arquitectura AEON, desarrollado por DuoNeural Lab. Se trata de un modelo de lenguaje de 72,2 millones de parámetros entrenado sobre WikiText-103 (106,1 millones de tokens de entrenamiento) y publicado como artefacto científico para reproducibilidad de investigación, interpretabilidad mecanicista y estudios de leyes de escala. No es un modelo de producción: su propósito es servir como banco de pruebas controlado para estudiar dinámicas internas de atención y computación adaptativa.

La arquitectura AEON incorpora elementos no euclídeos (geométria hiperbólica) y un mecanismo de atención intermitente (`attn_every=2`, es decir, atención cada dos capas), junto con un componente denominado "throat" en las capas 6 y 10. El modelo opera con una ventana de contexto de 2048 tokens y emplea un esquema de computación adaptativa ("ponder") que decide dinámicamente cuántas capas procesar por token, con una media de 1,889 capas efectivas.

Su relevancia actual es puramente investigadora: ofrece métricas verificadas de perplejidad (26,31 PPL nativa, 23,44 PPL en extrapolación de longitud) y análisis de dinámicas internas (correlación entre profundidad de cómputo y sorpresa/entropía) que resultan útiles para quienes estudian eficiencia computacional, atención selectiva y geometrías alternativas en transformers de escala pequeña.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | AEON (transformer con atención intermitente, geometría hiperbólica y computación adaptativa) |
| Parámetros totales | 72.178.476 |
| Parámetros activos | no disponible (no es MoE; computación adaptativa con media de 1,889 capas efectivas) |
| Longitud de contexto | 2048 tokens (ventana de entrenamiento y evaluación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado únicamente sobre WikiText-103, corpus en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`aeon_best.pt`) |

## Arquitectura y entrenamiento

AEON es un transformer de 16 capas con `d_model=512`, 8 cabezas de atención, `d_ff=1024` y atención aplicada cada dos capas (`attn_every=2`). Incorpora un componente denominado "throat" en las capas 6 y 10, y emplea una geometría no euclídea de tipo hiperbólico. El modelo implementa computación adaptativa ("ponder"): en lugar de ejecutar siempre las 16 capas, decide dinámicamente la profundidad de cómputo por token, con una media observada de 1,889 capas y desviación típica de 0,248. Las capas identificadas como "soliton" (con `pr_p_rel < 0.35`) son las capas 0, 1, 4 y 14.

El entrenamiento se realizó sobre WikiText-103 (106,1 millones de tokens de entrenamiento y 248.461 tokens de validación), partiendo de un checkpoint previo (`wt103_72M_e12_W2048`) y reanudando en el paso 116,5k hasta el 133,5k, con una tasa de aprendizaje de 2,0e-4 y semilla 55. El checkpoint publicado corresponde al paso 130.750. No se documenta el uso de RLHF, DPO ni preferencias humanas; el entrenamiento es de modelado de lenguaje autorregresivo estándar sobre el corpus citado.

Las dinámicas de "ponder" muestran correlaciones negativas débiles entre el número de capas ejecutadas (k) y la sorpresa (-0,2703), la entropía (-0,0933) y la entropía cruzada (-0,0629), lo que sugiere que el modelo tiende a computar menos profundidad en tokens más predecibles.

## Capacidades

- Generación de texto autorregresiva en inglés, limitada al dominio y registro de WikiText-103.
- Modelado de lenguaje y cálculo de perplejidad para evaluación de investigación.
- Extrapolación de longitud: mantiene y mejora la perplejidad al evaluar con contextos mayores que el de entrenamiento (hasta 2048 tokens), con una mejora del 6,03% en la métrica last-64 al pasar de 256 a 2048 tokens.
- Computación adaptativa por token (ponder), con profundidad variable según la dificultad de predicción.
- Capacidades de interpretabilidad mecanicista: análisis de capas "soliton", dinámicas de profundidad y correlaciones con sorpresa y entropía.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no documentadas; el corpus es exclusivamente en inglés.

## Casos de uso

- Reproducibilidad de experimentos de leyes de escala: el checkpoint permite replicar exactamente las métricas publicadas (26,31 PPL nativa, 31,48 PPL sin solapamiento) y comparar con futuros checkpoints de la misma familia bajo condiciones controladas.
- Investigación en computación adaptativa: el esquema "ponder" con profundidad media de 1,889 capas permite estudiar el ahorro computacional frente a transformers densos equivalentes y analizar qué tokens reciben más cómputo.
- Interpretabilidad mecanicista: las capas "soliton" identificadas (0, 1, 4, 14) y las correlaciones publicadas entre profundidad, sorpresa y entropía sirven como punto de partida para análisis de circuitos internos.
- Estudio de geometrías hiperbólicas: el modelo permite comparar representaciones no euclídeas frente a arquitecturas euclídeas estándar en tareas de modelado de lenguaje a pequeña escala.
- Evaluación de extrapolación de contexto: útil para investigar por qué el modelo mejora su perplejidad last-64 al aumentar la longitud de evaluación, un fenómeno relevante para el diseño de esquemas de atención.
- Docencia y experimentación académica: su tamaño (72M parámetros, repo de 0,9 GB) permite entrenar y evaluar variantes en hardware modesto, sirviendo como banco de pruebas para estudiantes e investigadores.
- Base para estudios de eficiencia: comparar el coste real de inferencia del esquema de atención intermitente frente a atención densa en la misma escala de parámetros.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Mejor evaluación nativa (T=2048, W=2048) | 26,31 PPL (récord de la familia AEON en WT103, paso 130.750) |
| Evaluación completa sin solapamiento (T=256) | 31,48 PPL (val_loss=3,4493) |
| Extrapolación last-64, T=256 | 24,94 PPL |
| Extrapolación last-64, T=512 | 24,44 PPL |
| Extrapolación last-64, T=1024 | 23,79 PPL |
| Extrapolación last-64, T=2048 | 23,44 PPL (mejora del 6,03% a 8× contexto) |
| Ponder medio (capas efectivas) | 1,8892 (std=0,2477) |
| Correlación ponder-sorpresa | -0,2703 |
| Correlación ponder-entropía | -0,0933 |
| Correlación ponder-entropía cruzada | -0,0629 |
| Capas soliton (`pr_p_rel < 0.35`) | [0, 1, 4, 14] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en precisión original (probablemente fp32 o fp16) ocupa aproximadamente 0,9 GB en disco; en fp32 serían unos 0,29 GB de pesos y en fp16 unos 0,14 GB, más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es demasiado pequeño para aprovechar GPU de datacenter.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: al ser un checkpoint PyTorch con arquitectura personalizada (AEON), no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin implementación propia; requiere los scripts del repositorio DuoNeural/AEON.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Corpus | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON-72M (este) | 72,2M | 2048 | WikiText-103 | Apache 2.0 | Hugging Face + GitHub |
| GPT-2 small | 124M | 1024 | WebText | MIT | Hugging Face |
| GPT-2 medium | 355M | 1024 | WebText | MIT | Hugging Face |
| Transformer WT103 estándar (referencia típica) | ~70-80M | 512-1024 | WikiText-103 | variable | según implementación |

La comparación directa con GPT-2 no es equitativa: AEON está entrenado exclusivamente sobre WikiText-103 (106M tokens) mientras que GPT-2 usa WebText (miles de millones de tokens) y es multilingüe y de propósito general. AEON es un artefacto de investigación con arquitectura no estándar, por lo que su perplejidad en WT103 no es trasladable a benchmarks de propósito general. No se dispone de comparativas publicadas con modelos de la misma categoría experimental.

## Limitaciones y advertencias

- El propio autor lo declara explícitamente: es un artefacto científico experimental, no un modelo de producción.
- Entrenado únicamente sobre WikiText-103 (inglés, registro enciclopédico), por lo que su vocabulario, estilo y conocimiento del mundo son extremadamente limitados.
- No se documentan capacidades multilingües; se asume inglés exclusivamente.
- Riesgo elevado de alucinación y de generar texto incoherente fuera del dominio de WikiText-103.
- No soporta tool calling, agentes, visión ni razonamiento multi-paso; no es adecuado para aplicaciones conversacionales.
- La arquitectura AEON es personalizada: requiere código específico del repositorio, no es compatible con ecosistemas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI).
- La licencia Apache 2.0 permite uso comercial, pero el modelo no es funcionalmente apto para producción; cualquier uso comercial sería técnicamente inviable más allá de experimentación.
- No se documentan sesgos específicos, pero el corpus WikiText-103 presenta los sesgos propios de Wikipedia en inglés.
- Las métricas de perplejidad son sensibles al protocolo de evaluación (T y W); deben reproducirse con los scripts del autor para ser comparables.
- El checkpoint corresponde a un paso intermedio de entrenamiento (130.750) dentro de un rango planificado (116,5k-133,5k); no es necesariamente el óptimo final de la ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/aeon-e13-lr2e4-wt103
- Repositorio GitHub (scripts de entrenamiento, probes y tablas de experimentos): https://github.com/DuoNeural/AEON
- Fichero de resultados de probe: `wt103_72M_e13_lr2e4_W2048_probe.json` (referenciado en la model card, disponible en el repositorio)
- Checkpoint base: `wt103_72M_e12_W2048` (referenciado en la model card)
