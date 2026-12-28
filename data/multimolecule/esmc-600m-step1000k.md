# multimolecule/esmc-600m-step1000k

## Resumen

multimolecule/esmc-600m-step1000k es un checkpoint de 600 millones de parámetros (574.974.757 parámetros reales según los metadatos del Hub) del modelo de lenguaje de proteínas ESM Cambrian (ESMC) en el paso 1.000.000 de su estudio de escalado. Lo publica el equipo de MultiMolecule como implementación no oficial del trabajo "Language Modeling Materializes a World Model of Protein Biology" de Biohub (Candido, Hayes, Derry, Rao, Lin, Rives y colaboradores), y deriva del checkpoint oficial biohub/ESMC-600M-step1000k.

Es un modelo encoder-only entrenado de forma auto-supervisada con objetivo de modelado de lenguaje enmascarado (MLM) sobre secuencias de proteínas: predice aminoácidos enmascarados a partir del contexto de la secuencia. Se usa con la librería `multimolecule` mediante la tarea `fill-mask`, con el token de máscara `<mask>`.

Su relevancia es doble: por un lado, ofrece una reimplementación verificada por MultiMolecule que reproduce las representaciones intermedias de la implementación original de Biohub, lo que facilita su uso en pipelines de investigación sin depender del repositorio oficial; por otro, forma parte de una familia de checkpoints del estudio de escalado (250k, 500k, 750k, 1M pasos) que permite analizar cómo evolucionan las representaciones con el entrenamiento. La licencia AGPL-3.0 es un condicionante importante para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (familia ESMC / ESM Cambrian) |
| Parámetros totales | 574.974.757 (metadatos del Hub; etiquetado como 600M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | No aplica / no disponible (entrada y salida son secuencias de aminoácidos, no lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch); tamaño del repositorio 4,6 GB |

## Arquitectura y entrenamiento

ESMC es un modelo de lenguaje de proteínas encoder-only de la familia ESM Cambrian. Aprende representaciones de proteínas prediciendo tokens de aminoácidos enmascarados a partir del contexto de la secuencia, con un token de máscara `<mask>` y un vocabulario de aminoácidos que, según los ejemplos de la model card, incluye las 20 letras estándar, caracteres especiales como `*`, `?`, `<null>` y la letra `J`. Este checkpoint concreto corresponde al tamaño de 600M del estudio de escalado y al paso de entrenamiento 1.000.000.

Los datasets declarados en los metadatos son multimolecule/uniref, multimolecule/mgnify y multimolecule/jgi, es decir, bases de secuencias de proteínas de UniRef, MGnify y el Joint Genome Institute. La model card indica que el entrenamiento es auto-supervisado sobre miles de millones de secuencias de proteínas, pero no detalla el número exacto de tokens, la composición del dataset ni si hubo fases de ajuste como RLHF o DPO (no aplicables de forma habitual a un encoder MLM). Tampoco se documentan innovaciones técnicas específicas de este checkpoint más allá del propio objetivo MLM y de su pertenencia al estudio de escalado.

MultiMolecule advierte de que se trata de una implementación no oficial y de que el equipo de Biohub no escribió esta model card, aunque confirma que el modelo y los checkpoints publicados producen las mismas representaciones intermedias que la implementación original.

## Capacidades

- Predicción de aminoácidos enmascarados (`fill-mask`) sobre secuencias de proteínas, con puntuaciones de probabilidad por token candidato.
- Extracción de representaciones intermedias de proteínas, verificadas como equivalentes a las de la implementación oficial de Biohub.
- Procesamiento de secuencias de proteínas de origen diverso: en los ejemplos de la model card aparecen proteínas humanas (proteína prión, interleucina 10, insulina, CDKN2A), virales (Zaire ebolavirus, SARS coronavirus, VPH tipo 16 E6), lo que sugiere cobertura amplia de taxones.
- Manejo de caracteres especiales en secuencia (`*`, `?`, `<null>`, `J`), útil para alineamientos con ambigüedades o gaps.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües: no aplica; no es un modelo de lenguaje natural.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Anotación funcional por mutagénesis in silico: enmascarar una posición concreta de una proteína y consultar la distribución de aminoácidos predicha para estimar qué sustituciones son plausibles, como ilustran los ejemplos de insulina y CDKN2A de la model card.
- Priorización de variantes en genética clínica: puntuar la probabilidad de una variante missense comparando la probabilidad del residuo observado frente al de referencia en el contexto de la secuencia completa, como caso de uso de filtrado previo antes de validación experimental.
- Ingeniería de proteínas y diseño de librerías: generar y ordenar candidatos de sustitución en regiones de interés (por ejemplo, en una proteína prión o una citocina) para reducir el espacio de búsqueda experimental.
- Extracción de embeddings para modelos downstream: usar las representaciones intermedias del encoder como entrada de clasificadores de localización subcelular, familia enzimática o interacción proteína-proteína, aprovechando que MultiMolecule confirma la equivalencia con la implementación oficial.
- Análisis de proteínas virales: caracterizar regiones conservadas y variantes en proteínas de virus como SARS-CoV o VPH, donde los ejemplos de la model card muestran predicciones con caracteres ambiguos y `*`.
- Estudio de escalado y ablaciones de entrenamiento: comparar este checkpoint de 1.000.000 pasos con los de 250k, 500k y 750k de la misma familia para medir la evolución de la calidad de las representaciones y del loss de MLM.
- Búsqueda de motivos y restauración de secuencias incompletas: completar posiciones desconocidas en fragmentos de UniRef o MGnify antes de un análisis filogenético o de anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo incluye ejemplos cualitativos de `fill-mask` con sus puntuaciones (por ejemplo, para la proteína prión, L con 0,276597 y V con 0,17459; para la insulina, L con 0,404437 y A con 0,321126). No hay métricas cuantitativas de MMLU, HumanEval, GSM8K ni de benchmarks de proteínas (pLDDT, contactos, secundaria, etc.) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 574.974.757 parámetros en precisión completa (fp32) se necesitan aproximadamente 2,3 GB solo de pesos; en fp16/bf16, unos 1,15 GB. A ello hay que sumar el estado de atención y activaciones, que dependen de la longitud de la secuencia, no especificada en la información disponible.
- GPU recomendadas: el modelo cabe con holgura en GPU de consumo como RTX 4090, RTX 3090 o RTX 4080; para procesar lotes grandes o secuencias muy largas son preferibles A100 o H100.
- Cabe en GPU de consumo: sí, dado el tamaño de pesos en bf16 (en torno a 1,2 GB) y el tamaño del repositorio de 4,6 GB, que incluye peso fp32 y otros artefactos.
- Opciones de despliegue: la model card declara la librería `multimolecule` con pipeline `fill-mask`; no se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados. Al ser un encoder MLM y no un modelo generativo autoregresivo, las herramientas orientadas a LLM generativos no son el camino natural.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-600m-step1000k | 574.974.757 | No disponible | Protein MLM (fill-mask) | AGPL-3.0 | Hugging Face (este repo) y checkpoint base biohub/ESMC-600M-step1000k |
| multimolecule/esmc-600m | 600M (aprox.) | No disponible | Protein MLM | No disponible en la información | Hugging Face; la model card indica que sus pesos difieren del checkpoint de 1,5M de pasos |
| multimolecule/esmc-300m | 300M (aprox.) | No disponible | Protein MLM | No disponible en la información | Hugging Face |
| multimolecule/esmc-6b | 6.000M (aprox.) | No disponible | Protein MLM | No disponible en la información | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos de rendimiento entre estos modelos ni frente a alternativas de otros proyectos (por ejemplo, ESM-2 u otros encoders de proteínas), por lo que la comparación se limita a tamaño, tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el código derivado bajo la misma licencia en caso de distribución o de uso en red, lo que es restrictivo para productos comerciales cerrados.
- Modelo no oficial: la model card la ha escrito el equipo de MultiMolecule, no Biohub, aunque se confirma la equivalencia de representaciones intermedias. Para resultados de referencia conviene contrastar con el repositorio oficial Biohub/esm y con el checkpoint base.
- Sesgos conocidos: los sesgos vienen determinados por la sobrerrepresentación taxonómica de UniRef, MGnify y JGI; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación en sentido literal no aplica (no genera texto), pero la predicción de aminoácidos puede producir residuos improbables o sin sentido biológico; secuencias con caracteres ambiguos (`?`, `*`, `<null>`) pueden degradar las puntuaciones, como se observa en los ejemplos virales de la model card.
- Longitud de contexto no documentada: no se especifica la longitud máxima de secuencia soportada, un dato crítico para proteínas largas.
- No apto para tareas generativas, de instrucciones, tool calling o agentes: es un encoder exclusivamente de representación y MLM.
- Restricción de idioma: no procesa lenguaje natural; cualquier uso fuera de secuencias de proteínas no está soportado.
- Es un checkpoint de un estudio de escalado en un paso concreto (1.000.000); no está indicado como versión final de producción, y la propia model card señala que los checkpoints de 300M y 600M a 1.500.000 pasos tienen pesos distintos de los modelos listados como variantes.
- Advertencia de la model card en formato de cita textual: "TO BE COMPLETED"; es decir, la documentación de detalles de entrenamiento está incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-600m-step1000k
- Modelo base: https://huggingface.co/biohub/ESMC-600M-step1000k
- Variante 600M final: https://huggingface.co/multimolecule/esmc-600m
- Variante 300M: https://huggingface.co/multimolecule/esmc-300m
- Variante 6B: https://huggingface.co/multimolecule/esmc-6b
- Checkpoint 6B step250k: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint 6B step500k: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint 6B step750k: https://huggingface.co/multimolecule/esmc-6b-step750k
- Repositorio oficial de ESMC: https://github.com/Biohub/esm
- Artículo: "Language Modeling Materializes a World Model of Protein Biology": https://doi.org/10.64898/2026.06.03.729735
