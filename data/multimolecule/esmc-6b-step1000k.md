# multimolecule/esmc-6b-step1000k

## Resumen

ESMC-6B-step1000k es un checkpoint de 6.351.866.917 parámetros del estudio de escalado de ESM Cambrian (ESMC), un modelo de lenguaje de proteínas encoder-only preentrenado con objetivo de modelado enmascarado (masked language modeling) sobre miles de millones de secuencias proteicas. El modelo original lo desarrolla Biohub (antiguo EvolutionaryScale) y esta es una implementación no oficial publicada por el equipo de MultiMolecule, que confirma haber replicado las representaciones intermedias de la implementación original.

El checkpoint corresponde al paso 1.000.000 del estudio de escalado de 6B y su tarea principal es fill-mask sobre secuencias de aminoácidos, es decir, predecir el residuo enmascarado a partir del contexto de la cadena. Es relevante porque permite obtener representaciones de proteínas reutilizables para tareas downstream (anotación funcional, diseño de variantes, predicción estructural) sin entrenar desde cero, y porque forma parte de una familia de checkpoints por paso de entrenamiento que facilita estudios de dinámica de aprendizaje.

No hay información disponible sobre la longitud de contexto máxima ni sobre los idiomas soportados: en la model card el campo de idiomas figura como no disponible y la entrada y salida son secuencias de aminoácidos, no texto natural. La ventana efectiva queda por tanto sin especificar en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only de tipo transformer para proteínas (ESM Cambrian, ESMC); detalles de capas y dimensiones no disponibles |
| Parametros totales | 6.351.866.917 |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se distribuyen en safetensors y el tamaño del repositorio (50,8 GB) corresponde a precisión completa o bf16 |
| Idiomas soportados | No disponible (modelo de secuencias de proteínas, no multilingüe de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch), librería `multimolecule` |

## Arquitectura y entrenamiento

ESMC es un modelo de lenguaje de proteínas encoder-only entrenado de forma autosupervisada sobre miles de millones de secuencias proteicas. Aprende representaciones prediciendo tokens de aminoácidos enmascarados a partir del contexto de la secuencia. El token de máscara es `<mask>`, y la cabeza de salida opera sobre el vocabulario de residuos (en los ejemplos de la model card aparecen predicciones con etiquetas como A, L, V, G, T, S, J, además de tokens especiales `<null>`, `?` y `*`).

El checkpoint step1000k pertenece a un estudio de escalado con 14 checkpoints intermedios de 6B (250k, 500k, 750k y 1000k, entre otros), lo que permite analizar la evolución de las representaciones durante el entrenamiento. Los conjuntos de datos de preentrenamiento citados son `multimolecule/uniref`, `multimolecule/mgnify` y `multimolecule/jgi`, tres fuentes de secuencias proteicas a gran escala. No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición proporcional del dataset ni sobre si se aplicó ajuste con RLHF o DPO; al tratarse de un modelo de autoencodaje con objetivo MLM, no se documenta en la información disponible ninguna etapa de preferencia.

El trabajo de referencia es "Language Modeling Materializes a World Model of Protein Biology" (Candido, Hayes, Derry, Rao, Lin, Rives et al., 2026), citado en la model card. La implementación original se encuentra en el repositorio oficial Biohub/esm, y MultiMolecule declara que su implementación reproduce las mismas representaciones intermedias.

## Capacidades

- Predicción de residuos enmascarados (fill-mask) de aminoácidos en secuencias proteicas.
- Generación de representaciones contextuales por token y por secuencia reutilizables como features para tareas downstream.
- Scoring de secuencias mediante la probabilidad asignada a cada residuo, útil para evaluar variantes y mutaciones.
- Razonamiento sobre contexto de secuencia codificante en lenguajes de proteínas (en los ejemplos de la model card el modelo predice correctamente residuos de alto valor como A con probabilidad 0,894 en CDKN2A y 0,839 en insulina).
- No dispone de soporte documentado de tool calling, function calling, agentes ni multietapa de razonamiento.
- No dispone de capacidades de visión ni de audio.
- No se documenta modo thinking ni etiquetas think.
- No es un modelo multilingüe de texto: opera sobre el alfabeto de aminoácidos.

## Casos de uso

- Anotación funcional de secuencias: el modelo predice residuos en posiciones de interés e infiere patrones de conservación que se utilizan para asignar funciones putativas a proteínas poco caracterizadas.
- Análisis de variantes y mutagénesis in silico: dado un mutante, el modelo permite calcular si el cambio de residuo resulta plausible según el contexto, priorizando variantes experimentales antes de validar en laboratorio.
- Búsqueda de residuos de enlace o sitios activos: enmascarar posiciones conservadas como en el ejemplo de la hormona interleucina 10 o de la proteína prion permite localizar residuos críticos con alta probabilidad.
- Generación de embeddings para modelos downstream: las representaciones del encoder se reutilizan como features en clasificadores de familia proteica, predicción de localización subcelular o estimación de solubilidad.
- Detección de anomalías en proteínas de patógenos: en los ejemplos de Ébola y SARS-CoV-2 la distribución de probabilidad sobre posiciones enmascaradas sirve para identificar regiones atípicas frente a proteínas humanas de referencia.
- Estudio de dinámica del preentrenamiento: al disponer de checkpoints en 250k, 500k, 750k y 1000k junto con la versión de 600M y 300M, el modelo sirve para investigar cómo emergen las representaciones biológicas con el número de pasos.
- Fine-tuning supervisado sobre datos etiquetados: el encoder se adapta a tareas de clasificación o regresión (por ejemplo, estabilidad térmica o interacción proteína-proteína) usando el modelo como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de MultiMolecule incluye ejemplos de inferencia fill-mask con probabilidades concretas (por ejemplo, A con 0,894 en CDKN2A y 0,839 en insulina), pero no un conjunto estandarizado de métricas como MMLU, HumanEval o evaluaciones de proteína tipo FLIP, TAPE o ProteinGym.

| Benchmark | Resultado | Modelos comparados |
|---|---|---|
| No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): alrededor de 12,7 GB solo para pesos, y entre 20 y 30 GB considerando activaciones, caché de atención y overhead del runtime; no se dispone de mediciones oficiales.
- GPU recomendadas para latencia baja: A100 (40 o 80 GB), H100 (80 GB) y, para el checkpoint en bf16 sin cuantizar, GPU con al menos 24 GB de VRAM efectiva.
- Cabe en GPUs de consumo: un modelo de 6,35 mil millones de parámetros en fp16 (~12,7 GB) puede cargarse en RTX 4090 (24 GB) y en RTX 3090 (24 GB), aunque con margen reducido para secuencias largas; en cuantización de 8 bits o 4 bits (no documentada por el autor) sería viable en GPUs de 16 GB, pero no hay artefactos GGUF en el repositorio.
- Opciones de despliegue: la model card indica `library_name: multimolecule`, por lo que la vía natural es la librería multimolecule junto con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors no permite cargas GGUF directas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| multimolecule/esmc-6b-step1000k | 6,35 mil millones | no disponible | AGPL-3.0 | Hugging Face (repo multimolecule) |
| multimolecule/esmc-6b | 6 mil millones | no disponible | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-600m | 600 millones | no disponible | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-300m | 300 millones | no disponible | AGPL-3.0 | Hugging Face |

El ecosistema ESMC publica además 14 checkpoints del estudio de escalado en Biohub, con pesos distintos para los modelos de 300M y 600M en el paso 1.500.000. No se dispone de benchmarks comparativos publicados en la información proporcionada frente a otros pLMs como ESM-2 o modelos tipo ESMFold.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000.000) de un estudio de escalado: no es la versión final de referencia y sus pesos pueden no coincidir con los de los modelos publicados en el repositorio de Biohub.
- Modelo no oficial: la model card ha sido escrita por MultiMolecule, no por el equipo de ESMC. La propia card advierte de que Biohub no redactó la documentación.
- Licencia AGPL-3.0: uso comercial permitido, pero con obligación de liberar derivados y servicios en red bajo la misma licencia. Conviene revisar el cumplimiento antes de integrar en productos cerrados.
- No se documentan sesgos ni mitigaciones: al entrenar sobre UniRef, MGnify y JGI, la representación puede estar dominada por familias proteicas sobradas en esas bases.
- Riesgo de alucinación no aplica en sentido textual, pero el modelo puede asignar probabilidades altas a residuos incorrectos en posiciones con baja cobertura taxonómica.
- No hay información sobre la longitud máxima de secuencia soportada; secuencias muy largas pueden truncarse o requerir segmentación manual.
- El repositorio pesa 50,8 GB, lo que limita la descarga y el almacenamiento en entornos con cuotas.
- No se ofrecen checkpoints cuantizados ni scripts de despliegue para motores de inferencia estándar; el despliegue requiere integrar multimolecule.

## Enlaces

- Hugging Face: https://huggingface.co/multimolecule/esmc-6b-step1000k
- Variante ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Variante ESMC-600M: https://huggingface.co/multimolecule/esmc-600m
- Variante ESMC-300M: https://huggingface.co/multimolecule/esmc-300m
- Checkpoint 250k: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint 500k: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint 750k: https://huggingface.co/multimolecule/esmc-6b-step750k
- Repositorio oficial de ESMC (Biohub): https://github.com/Biohub/esm
- Paper de referencia: https://doi.org/10.64898/2026.06.03.729735 (Language Modeling Materializes a World Model of Protein Biology)
- Modelo base: https://huggingface.co/biohub/ESMC-6B-step1000k
