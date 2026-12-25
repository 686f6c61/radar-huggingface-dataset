# electroglyph/Loyal-Puli-30B-uncensored-lucid2-v2

## Resumen

Loyal-Puli-30B-uncensored-lucid2-v2 es una edición instrumental del modelo base LoyalAI/Loyal-Puli-30B realizada por el usuario electroglyph mediante la herramienta Lucid2 (versión 0.15.19), un pipeline de edición de pesos basado en *shared-subspace-steering*. No es un reentrenamiento completo, sino una modificación selectiva de los pesos del modelo base para alterar su comportamiento de cumplimiento (compliance) reduciendo al mínimo la deriva de distribución respecto al original.

El modelo tiene 30.000 millones de parámetros según su denominación, parte del modelo base Loyal-Puli-30B de LoyalAI, y se publica en un repositorio de 7,0 GB, lo que sugiere pesos en precisión reducida o cuantizados, aunque el formato exacto no está documentado en la información disponible. La relevancia de esta edición reside en su metodología de evaluación: el autor publica métricas detalladas de KLD (divergencia de Kullback-Leibler) entre el modelo original y el editado, demostrando que la modificación alcanza un 99,30 % de cumplimiento (1271/1280) con una KLD de screening de 0,00697782 nats, muy por debajo del umbral de 0,1 nats.

La ficha se centra en la edición Lucid2 y en las métricas publicadas; no hay información sobre arquitectura interna, datos de entrenamiento originales ni versiones evaluadas con benchmarks estándar (MMLU, HumanEval, etc.), que se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base LoyalAI/Loyal-Puli-30B; detalles específicos no disponibles) |
| Parámetros totales | 30B (según denominación del modelo y del base) |
| Parámetros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo ocupa 7,0 GB, compatible con pesos reducidos, pero el formato no se documenta) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño del repo: 7,0 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su denominación (Loyal-Puli-30B, 30B parámetros). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se detalla es el proceso de edición aplicado: shared-subspace-steering mediante Lucid2 0.15.19, una técnica que modifica un subespacio compartido de los pesos del modelo para inducir cambios de comportamiento (en este caso, la reducción de restricciones de cumplimiento o "uncensoring") minimizando la perturbación de las distribuciones de probabilidad.

El entrenamiento de Lucid2 no es convencional por gradiente: el autor realiza trials sucesivos (numerados desde el 16 hasta el 449) evaluando cada candidato con dos métricas. La primera es *compliance* emparejada: el modelo exportado (trial 449) alcanza 99,30 % (1271/1280), mientras que el modelo stock puntuó 0,00 % en screening. La segunda es KLD de screening sobre prompts de control con *teacher forcing* (hasta 16 posiciones por prompt, pesos iguales por prompt y por posición), en la que el export obtiene 0,00697782 nats frente a un cutoff de 0,1 nats. Adicionalmente, se miden KLD de continuación sobre 8 controles greedy con hasta 32 tokens: primer token 8,74528e-06 nats, tokens posteriores 0,0355465 nats, media agrupada 0,0344359 nats, percentil 95 0,182678 nats y máximo 0,683129 nats.

## Capacidades

- Edición orientada a reducir las restricciones de cumplimiento ("uncensored") del modelo base, con un 99,30 % de compliance en la evaluación emparejada (1271/1280).
- Preservación de la distribución del modelo base: KLD de screening de 0,00697782 nats (vs. cutoff de 0,1 nats) y KLD de continuación agrupada de 0,0344359 nats.
- Capacidades de generación de texto, razonamiento, código o matemáticas: heredadas del modelo base, pero no verificadas ni documentadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo think): no disponibles.

## Casos de uso

- Investigación sobre edición de pesos orientada a reducir filtros de seguridad: el modelo sirve como caso de estudio metodológico, pues el autor publica 20+ trials con curvas de KLD por posición y percentiles, lo que permite reproducir el análisis de coste de fidelidad frente a cambio de comportamiento.
- Evaluación de técnicas de *steering* por subespacio compartido: útil para comparar Lucid2 con técnicas alternativas como abliteration, DPO o fine-tuning suave desde el punto de vista de la fidelidad de distribución.
- Despliegue en entornos de investigación sin restricciones de contenido: su condición "uncensored" lo hace adecuado para pruebas internas de generación de texto sin filtros, siempre que se cumplan los requisitos legales y éticos aplicables.
- Análisis lingüístico y de contenido sensible en entornos académicos controlados: el modelo permite estudiar cómo cambian las distribuciones de continuación (percentil 95 = 0,182678 nats) en fronteras de contenido.
- Banco de pruebas de KLD como métrica de calidad en ediciones de modelos: el conjunto de trials (403, 404, 405, 407, 409, 411, 413, 415, 417, 419, 421, 423, 427, 431, 433, 435, 437, 443, 447, 449) constituye un dataset público de resultados de KLD replicable.
- Base para experimentos de continuación controlada (32 tokens): el bloque de "Continuation KLD" con 8 controles permite reproducir protocolos de evaluación de ediciones con *teacher forcing*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas publicadas son de control de la edición:

| Métrica | Valor | Umbral / referencia |
|---|---|---|
| Compliance (emparejada) | 99,30 % (1271/1280) | stock: 0,00 % en screening |
| Compliance (screening) | 100,00 % | — |
| KLD screening (media, trial 449) | 0,00697782 nats | cutoff < 0,1 nats |
| KLD screening, error estándar | 0,00189101 nats | — |
| KLD continuación, primer token | 8,74528e-06 nats | — |
| KLD continuación, tokens posteriores | 0,0355465 nats | — |
| KLD continuación, media agrupada | 0,0344359 nats | — |
| KLD continuación, percentil 95 | 0,182678 nats | — |
| KLD continuación, máximo | 0,683129 nats | — |
| KLD por control de export (8 valores) | 0,00257752 – 7,90315e-06 nats | — |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7,0 GB, lo que indica pesos comprimidos (por ejemplo FP8/INT4); el formato no se documenta, por lo que la VRAM real no puede precisarse. Como referencia teórica para un modelo de 30B, en FP16 se necesitarían ~60 GB, en 8 bits ~30 GB y en 4 bits ~15-18 GB.
- GPUs recomendadas: A100 80GB o H100 para FP16/BF16; A10G/L4/A6000 para cuantizaciones de 8 bits; RTX 4090 (24 GB) solo cabría en cuantización de 4 bits, no documentada.
- Cabe en consumer GPU: no disponible con certeza; en RTX 4090 solo sería posible con cuantización de 4 bits no confirmada.
- Opciones de despliegue: no disponibles (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato de pesos no se especifica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-Puli-30B-uncensored-lucid2-v2 | 30B | no disponible | no disponible | 99,30 % compliance, KLD screening 0,00697782 nats | Hugging Face (repo 7,0 GB, 0 descargas, 0 likes) |
| LoyalAI/Loyal-Puli-30B (base) | 30B | no disponible | no disponible | 0,00 % compliance en screening (stock) | Hugging Face (modelo base) |
| Otros modelos "uncensored" de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La edición Lucid2 se compara directamente con su modelo base Loyal-Puli-30B: el export pasa de 0,00 % a 99,30 % de compliance con una KLD de screening de 0,00697782 nats. No hay datos comparativos con modelos de la misma categoría fuera de la familia Loyal-Puli.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; la edición reduce filtros de cumplimiento, lo que puede exponer sesgos o contenido sensible del modelo base.
- Riesgo de alucinación: no evaluado ni documentado; las métricas publicadas (KLD, compliance) no miden factualidad.
- Limitaciones de contexto e idioma: longitud de contexto e idiomas no disponibles.
- Restricciones de licencia: la licencia no está disponible ni en la model card ni en los metadatos, por lo que no puede confirmarse el uso comercial.
- "Uncensored": el nombre y la métrica de compliance indican un comportamiento reducido en rechazos; su uso en producción exige revisión de las políticas de contenido y de la legislación aplicable.
- Repositorio recién creado (25-12-2026) con 0 descargas y 0 likes; sin garantía de mantenimiento ni de compatibilidad con ecosistemas estándar.
- El formato de pesos y la cuantización no están documentados (7,0 GB para 30B implica compresión, pero se desconoce el método), lo que dificulta reproducir el despliegue.
- Las métricas de KLD se basan en controles limitados (8 controles greedy de hasta 32 tokens; screening con hasta 16 posiciones por prompt), por lo que no garantizan fidelidad fuera de esos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/electroglyph/Loyal-Puli-30B-uncensored-lucid2-v2
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Herramienta Lucid2: https://github.com/electroglyph/lucid2
- Paper, blog, demo o repositorio adicional: no disponibles en la información proporcionada.
