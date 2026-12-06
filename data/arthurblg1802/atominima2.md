# arthurblg1802/AtoMinima2

## Resumen

AtoMinima2 es un artefacto de juguete publicado por el usuario arthurblg1802 en Hugging Face. Se presenta explícitamente como un modelo de lenguaje a nivel de carácter con tan solo 2 parámetros, descrito por su propio autor como "toy artifact, not a usable model" (artefacto de juguete, no un modelo utilizable). No resuelve ningún problema práctico de generación de lenguaje: su interés es exclusivamente didáctico o de coleccionismo dentro del ecosistema de modelos.

Técnicamente es un bigrama de caracteres: los logits del siguiente carácter se calculan como `w[x_t] · wᵀ`, donde `w` es una única matriz de 2×1 que actúa simultáneamente como embedding y como cabeza de salida (pesos atados). El vocabulario consta de 2 símbolos: espacio (id 1) y `<unk>` (id 0), que absorbe cualquier otro carácter. Los pesos concretos son `[-1.5894, 0.7842]`.

El entrenamiento consistió en un único paso de Adam (lr 0.5) sobre un bloque de 2 caracteres del dataset `HuggingFaceFW/fineweb` (muestra `sample-10BT`), con pérdida de entropía cruzada de siguiente carácter. En total vio 2 tokens. No dispone de pipeline declarado en Hugging Face, no tiene descargas ni likes, y su relevancia actual es nula fuera del ámbito de la curiosidad técnica o la docencia sobre qué es realmente un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bigrama de caracteres con pesos atados (embedding = cabeza de salida), matriz 2×1 |
| Parámetros totales | 2 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó un bloque de 2 caracteres) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (vocabulario de 2 símbolos: espacio y `<unk>`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `vocab.json`, `config.json` y `model.py` |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo neuronal profundo: es un bigrama de caracteres implementado como una multiplicación de una matriz 2×1 consigo misma transpuesta. La matriz `w` (forma 2×1) se usa a la vez como tabla de embeddings y como proyección de salida, de modo que los logits del siguiente carácter son `w @ w.T`, una matriz de 2×2 que se normaliza con log-softmax. El vocabulario mapea `<unk>` a 0 y el espacio a 1, por lo que cualquier carácter distinto del espacio se colapsa en `<unk>`.

El entrenamiento fue mínimo: un solo paso de Adam con tasa de aprendizaje 0.5 sobre un bloque de 2 caracteres extraído de `HuggingFaceFW/fineweb` (`sample-10BT`), optimizando entropía cruzada de predicción del siguiente carácter. El modelo vio un total de 2 tokens. No hubo RLHF, DPO, ni ninguna fase de alineación. No hay innovaciones técnicas destacables (ni decodificación especulativa, ni atención lineal, ni mezcla de expertos); el interés del artefacto es precisamente su minimalismo extremo.

## Capacidades

- Generación de texto: no viable. Con un vocabulario de 2 símbolos y 2 parámetros, la "generación" se reduce a alternar entre espacio y `<unk>` según una matriz de logits constante.
- Razonamiento, código, matemáticas: no disponible / inexistente.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el vocabulario no distingue idiomas ni caracteres.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso didáctico: sirve para ilustrar el cálculo de log-verosimilitud de una secuencia con un bigrama y para demostrar el flujo de carga de safetensors en PyTorch puro.

## Casos de uso

- Docencia introductoria sobre modelos de lenguaje: el modelo permite mostrar en pocas líneas de código qué es un bigrama, cómo se calculan logits y log-probabilidades, y por qué un vocabulario de 2 símbolos es insuficiente para lenguaje real.
- Prueba de infraestructura de carga de safetensors: útil como caso mínimo para verificar que un pipeline de carga de pesos, tokenizador y cálculo de log-verosimilitud funciona de extremo a extremo sin coste computacional.
- Test de integración en frameworks de evaluación: al ser un modelo de 2 parámetros, sirve para validar que un arnés de evaluación (por ejemplo, lm-eval) ejecuta tareas y produce números, aunque estos sean de azar.
- Ejemplo de licencia y empaquetado de modelos: ilustra la estructura mínima de un repositorio de modelo (`model.safetensors`, `vocab.json`, `config.json`, `model.py`) con licencia MIT.
- Demostración de pesos atados: permite explicar visualmente el concepto de weight tying entre embedding y cabeza de salida con un caso de 2×1.
- Reproducción de un experimento de un solo paso de optimización: sirve para estudiar cómo un único paso de Adam con lr 0.5 modifica dos pesos y cómo se refleja en métricas que oscilan alrededor del azar.

## Benchmarks y rendimiento

Datos publicados por el autor con lm-eval 0.4.13, zero-shot `acc_norm`, splits completos. El propio autor advierte que el modelo está en el nivel de azar y que las puntuaciones varían más de un punto entre pasos de entrenamiento adyacentes, por lo que no reflejan capacidad real.

| Tarea | Accuracy | Azar |
|---|---|---|
| HellaSwag | 26.72 | 25 |
| ARC-Easy | 26.26 | 25 |
| ARC-Challenge | 26.88 | 25 |
| PIQA | 50.71 | 50 |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; los pesos son 2 valores float (unos pocos bytes). Cabe en cualquier dispositivo, incluida CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema. Cualquier GPU (A100, H100, RTX 4090 o inferior) es sobredimensionada para este artefacto.
- Cabe en GPU de consumo: sí, en todas, y también en CPU y en microcontroladores.
- Opciones de despliegue: no hay clase de `transformers`; se ejecuta con PyTorch puro y `safetensors.torch.load_file`, o mediante el `model.py` incluido. No aplica vLLM, llama.cpp, Ollama ni TGI al no ser un transformer con tokenizador estándar.
- Latencia y throughput: no disponibles como métricas significativas; el cálculo es una multiplicación 2×1 y un log-softmax 2×2, con coste computacional nulo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Por su naturaleza (bigrama de 2 parámetros, vocabulario de 2 símbolos, entrenamiento de 1 paso), no existe una categoría estándar de comparación; los modelos de lenguaje de juguete habituales en Hugging Face suelen tener al menos miles de parámetros y vocabularios de decenas o cientos de símbolos, pero no se aportan datos concretos de alternativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AtoMinima2 | 2 | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo utilizable: el propio autor lo califica de artefacto de juguete. No debe emplearse en producción ni en ninguna tarea real de generación de lenguaje.
- Vocabulario de 2 símbolos: cualquier carácter que no sea espacio se colapsa en `<unk>`, por lo que no puede representar texto real.
- Entrenamiento insuficiente: un solo paso de Adam sobre 2 tokens no produce ningún aprendizaje significativo; las métricas están en el nivel de azar.
- Riesgo de alucinación: irrelevante en la práctica porque el modelo no genera lenguaje coherente; cualquier salida es esencialmente constante.
- Sesgos conocidos: no documentados; el dataset de entrenamiento (`fineweb`) no se explotó de forma significativa.
- Limitaciones de idioma: no soporta ningún idioma de forma efectiva.
- Licencia: MIT, permite uso comercial y modificación, pero el valor práctico del artefacto es nulo independientemente de la licencia.
- Caveat para producción: no integra la API de `transformers` (no hay clase de modelo), lo que complica su uso con herramientas estándar de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthurblg1802/AtoMinima2
- Dataset de entrenamiento citado: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Herramienta de evaluación citada (lm-eval): no se proporciona enlace en la información disponible.
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
