# master-is-six/Jumping-Forge-Muse-Glimmer-1.5-30B-Uncensored-UltraLowVRAM-GGUF

## Resumen

Jumping-Forge Muse-Glimmer-1.5-30B-Uncensored-UltraLowVRAM-GGUF es una familia de cuantizaciones GGUF de precisión mixta publicada por el usuario master-is-six a partir del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, en su variante "abliterated" (sin rechazos, publicada por OBLITERATUS). Su objetivo es hacer viable un modelo de unos 27.850 millones de parámetros en GPUs de consumo de 10, 12 y 16 GB de VRAM, un rango que una cuantización uniforme Q3_K_S (11,64 GiB) no cubre con la caché KV activada.

El mecanismo diferenciador es el planificador Jumping-Forge AutoKL-DP, que resuelve una asignación de bits por capa mediante programación dinámica MCKP (multiple-choice knapsack) bajo el techo de VRAM objetivo: mantiene el 100 % de las capas de atención en Q3_K o superior, protege las capas de frontera y la matriz de salida (Q5_K/Q6_K/Q8_0), y emplea una imatrix disjunta del conjunto de evaluación. El resultado son tres paquetes GGUF principales (9,69 GiB, 10,79 GiB y 13,80 GiB) más un proyector multimodal mmproj-Q8_0 de 1,91 GiB.

Un dato relevante para evaluar el proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 25 de diciembre de 2026, por lo que se trata de una publicación reciente y sin validación independiente. Todas las métricas publicadas provienen del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; no se detalla si es transformer denso o híbrido) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como máximo oficial; las configuraciones de ejemplo usan -c 8192 (variante 10 GB) y -c 16384 (variantes 12 GB y 16 GB) |
| Tipos de cuantizacion | Precisión mixta GGUF (AutoKL-DP): atención en Q3_K o superior, capas de frontera y output.weight en Q5_K/Q6_K/Q8_0; imatrix incluida; caché KV en q8_0 recomendada; proyector multimodal Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj separado en GGUF |

| Variante | Tamano | GPU objetivo |
|---|---|---|
| JF-16GB-AutoKL | 13,80 GiB | 16 GB (RTX 4060 Ti 16G, 4080, 5060 Ti 16G) |
| JF-12GB-AutoKL | 10,79 GiB | 12 GB (RTX 3060 12G, 4070, 5070) |
| JF-10GB-AutoKL | 9,69 GiB | 10 GB (RTX 3080 10G, 12G) |
| mmproj-Q8_0 | 1,91 GiB | Proyector de visión (compartido) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Meta Muse-Glimmer-1.5-30B en la información proporcionada: no consta si es un transformer denso, un modelo de mezcla de expertos ni un híbrido, ni el número de capas, dimensiones, cabezas de atención o mecanismo de atención. Sí se conoce que es un modelo multimodal de tipo image-text-to-text, que el pipeline del Hub es image-text-to-text (con vision) y que el proyector multimodal se distribuye aparte como mmproj en GGUF Q8_0 (reducido de 3,59 GiB a 1,91 GiB frente a BF16).

De la capa de entrenamiento solo consta el proceso de cuantización: la variante OBLITERATUS del modelo tiene un 0,00 % de rechazo duro ("hard refusal") en una batería ("gauntlet") de 1.000 prompts según la model card, es decir, sufrió una ablación ("abliteration") destinada a eliminar los rechazos. No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni refinamiento de instrucciones. La innovación técnica destacable de esta publicación concreta es el planificador Jumping-Forge AutoKL-DP: una asignación de bits por capa resuelta como problema exacto de mochila (MCKP DP) bajo el límite de VRAM de la GPU, combinada con una imatrix calculada sobre datos excluidos del conjunto de evaluación y con el uso de atención flash y caché KV cuantizada a q8_0.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta "conversational" en el Hub).
- Procesamiento de imágenes y texto (pipeline image-text-to-text), mediante el proyector mmproj.
- Programación y agentes: la model card la describe como "frontier coding & agentic multimodal model" y los tests de humo incluyen la generación de una función Python (`def add`) y una prueba aritmética (17×23 = 391).
- Modo "sin rechazos" (uncensored/abliterated): no se apoya en la información disponible que soporte tool calling explícito ni llamadas a funciones, ni thinking mode, ni audio.
- Compatibilidad con plantillas Jinja de llama-server (instrucción `--jinja`), lo que implica soporte de plantillas de chat.
- Idiomas: no disponibles.
- Capacidades de razonamiento multi-paso y uso de herramientas: no confirmadas en la documentación proporcionada.

## Casos de uso

- Asistencia de programación local en un puesto de trabajo: las tres variantes permiten ejecutar un modelo de ~27,85B parámetros en una única GPU de 10, 12 o 16 GB con llama-server y `-ngl 99`, lo que sirve para autocompletado, revisión de código y generación de funciones en entornos sin conexión a servicios externos.
- Análisis de imágenes en escritorio con presupuesto de VRAM reducido: la combinación de la variante JF-16GB y el proyector mmproj-Q8_0 (1,91 GiB) permite un flujo image-text-to-text en RTX 4060 Ti 16GB o 4080, con ahorro de 1,68 GiB frente al proyector BF16.
- Agentes de automatización con presupuesto de memoria estricto: el mantenimiento de todas las capas de atención en Q3_K o superior evita los fallos típicos de las cuantizaciones de 2 bits en proyecciones de atención, lo que resulta relevante si el modelo se encadena en pasos multi-turno largos.
- Evaluación local de modelos sin censura: la ablación con 0,00 % de rechazo declarado en 1.000 prompts la hace adecuada para estudios de seguridad, medición de sesgos o análisis de comportamiento ante contenido sensible en entornos de investigación.
- Prototipado de asistentes conversacionales multilingües: el modelo base está marcado como conversacional, aunque no hay lista de idiomas verificada; sirve para pruebas internas antes de validar idiomas.
- Despliegue con cuantización en la nube de gama baja: la model card reporta verificación en Tesla T4 con llama-server `--jinja`, de modo que la variante de 10 GB encaja en GPUs de 16 GB de datacenter con margen para la caché KV.
- Integración en flujos de trabajo con llama.cpp: la disponibilidad de un imatrix GGUF separado y de checksums SHA-256 facilita reproducir la cuantización y auditar los pesos antes de producción.

## Benchmarks y rendimiento

Los únicos datos disponibles son la perplejidad en WikiText-2 (20 fragmentos de 512 tokens) medida por el autor en una Tesla T4 con llama-server `--jinja` y la misma imatrix, junto a pruebas de humo de aritmética y Python. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales en la información disponible.

| Variante | Tamano | WikiText-2 PPL (↓) | Prueba 17×23 | Prueba Python |
|---|---|---|---|---|
| JF-16GB-AutoKL | 13,80 GiB | 7,700 ± 0,287 | 391 | `def add` correcto |
| JF-12GB-AutoKL | 10,79 GiB | 8,909 ± 0,333 | 391 | `def add` correcto |
| JF-10GB-AutoKL | 9,69 GiB | 8,898 ± 0,333 | 391 | `def add` correcto |
| Baseline Q3_K_S uniforme | 11,64 GiB | 7,960 ± 0,300 | no realizadas | no realizadas |
| mmproj-Q8_0 | 1,91 GiB | no aplica | — | — |

Nota técnica relevante: la variante JF-10GB (9,69 GiB) obtiene una perplejidad ligeramente inferior a la JF-12GB (10,79 GiB) según los propios datos del autor, y la baseline uniforme Q3_K_S tiene mejor perplejidad (7,960) que las dos variantes de 10 y 12 GB, aunque no cabe en 12 GB con la caché KV. Es decir, el planificador prioriza la ocupación de memoria y la protección de capas concretas, no la perplejidad pura.

## Requisitos de hardware

- VRAM estimada: 9,69 GiB (JF-10GB), 10,79 GiB (JF-12GB) y 13,80 GiB (JF-16GB) solo para los pesos; hay que añadir el proyector de visión mmproj-Q8_0 (1,91 GiB) y la caché KV en q8_0 para el contexto elegido (8.192 o 16.384 tokens según los ejemplos).
- GPUs objetivo declaradas: RTX 3080 10GB, RTX 3060 12GB, RTX 4070 12GB, RTX 4060 Ti 16GB y RTX 5070; también RTX 4080 y RTX 5060 Ti 16GB en la tabla de variantes.
- Cabe en GPU de consumo: sí, con restricciones; la JF-10GB está pensada para GPUs de 10 GB y la JF-16GB incluye visión en 16 GB.
- Verificación en datacenter: Tesla T4 (reportada por el autor).
- Opciones de despliegue: llama.cpp / llama-server (b13712 o superior, con `--jinja`, `-ngl 99`, `-fa on` y `--cache-type-k q8_0 --cache-type-v q8_0`). No se mencionan vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput: no disponibles (no se publican valores de tokens por segundo).

## Comparativa con modelos similares

| Modelo / variante | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JF-10GB-AutoKL (esta ficha) | 27,85B | no disponible (ejemplo a 8.192) | PPL WikiText-2 8,898 | Apache 2.0 | GGUF en el Hub |
| JF-12GB-AutoKL (esta ficha) | 27,85B | no disponible (ejemplo a 16.384) | PPL WikiText-2 8,909 | Apache 2.0 | GGUF en el Hub |
| JF-16GB-AutoKL (esta ficha) | 27,85B | no disponible (ejemplo a 16.384) | PPL WikiText-2 7,700 | Apache 2.0 | GGUF en el Hub |
| Q3_K_S uniforme (referencia del autor) | 27,85B | no disponible | PPL WikiText-2 7,960 | Apache 2.0 | 11,64 GiB, sin cabida en 12 GB con KV |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | 27,85B | no disponible | 0,00 % de rechazo en 1.000 prompts | Apache 2.0 | Q8_0 / BF16 en el Hub |
| meta-models/Muse-Glimmer-1.5-30B | 27,85B | no disponible | no disponible | Apache 2.0 | Modelo base en el Hub |

No se dispone de información sobre modelos comparables de otras familias (por ejemplo, Qwen, Llama o Gemma) en el mismo rango de tamaño y presupuesto de VRAM.

## Limitaciones y advertencias

- Ausencia de benchmarks estándar: no hay datos de MMLU, HumanEval, GSM8K, MT-Bench ni benchmarks multimodales; la única métrica es la perplejidad en WikiText-2 medida por el autor sobre una Tesla T4.
- Riesgo de alucinación no cuantificado: no se publica ninguna evaluación de fidelidad ni de tasa de alucinación.
- Sesgos: no hay información sobre sesgos del modelo base ni sobre el efecto de la ablación en la calidad y la calibración de las respuestas.
- Idiomas: el Hub marca los idiomas como no disponibles; no se puede asumir cobertura multilingüe más allá del inglés.
- Cuantización agresiva: pese a mantener la atención en Q3_K o superior, la perplejidad de las variantes de 10 y 12 GB (8,898 y 8,909) es peor que la de la baseline uniforme Q3_K_S (7,960). Para tareas sensibles a precisión conviene usar la JF-16GB cuando la VRAM lo permita.
- Efecto de la ablación: la eliminación de rechazos (0,00 % en 1.000 prompts según el autor) implica que el modelo responderá a solicitudes para las que el modelo base se negaría; es responsabilidad del despliegue aplicar filtros propios o políticas de uso.
- Licencia Apache 2.0 declarada en el Hub y en la model card, con la base de Meta Superintelligence Labs también Apache 2.0; no obstante, conviene revisar las condiciones de uso del modelo base y la nota de créditos del autor antes de uso comercial.
- Validación independiente: el repositorio tiene 0 descargas y 0 likes y fue creado horas antes de esta ficha; las cifras proceden exclusivamente del autor.
- Formato: solo GGUF para llama.cpp; no hay pesos en safetensors en este repositorio.
- No hay información sobre tool calling, agentes o modo de razonamiento, por lo que no deben darse por soportados sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/master-is-six/Jumping-Forge-Muse-Glimmer-1.5-30B-Uncensored-UltraLowVRAM-GGUF
- Modelo base ablacionado: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Publicación del planificador Jumping-Forge AutoKL-DP (DOI): https://doi.org/10.5281/zenodo.25171690
- Métricas crudas: `isobyte_eval.json` (en el repositorio)
- Checksums SHA-256: `SHA256SUMS.txt` (en el repositorio)
- Imatrix: `Muse-Glimmer-1.5-30B-Uncensored.imatrix.gguf` (en el repositorio)
- Proyector multimodal: `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (en el repositorio)
