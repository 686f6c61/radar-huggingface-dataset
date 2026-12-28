# multimolecule/esmc-300m-step1000k

## Resumen

`multimolecule/esmc-300m-step1000k` es un checkpoint de 300 millones de parámetros de ESM Cambrian (ESMC), un modelo de lenguaje de proteínas encoder-only preentrenado con objetivo de modelado de lenguaje enmascarado (MLM) sobre miles de millones de secuencias de proteínas. Lo publica el equipo de MultiMolecule como implementación no oficial del trabajo "Language Modeling Materializes a World Model of Protein Biology" de Biohub, y corresponde al punto de 1.000.000 de pasos de entrenamiento del estudio de escalado de ESMC.

El modelo no genera texto ni conversa: su tarea es `fill-mask` sobre secuencias de aminoácidos, es decir, predecir el residuo enmascarado a partir del contexto de la proteína. Es relevante porque proporciona representaciones de proteínas reutilizables para tareas downstream (predicción de estructura, función, mutaciones, anotación) sin necesidad de entrenar desde cero, y porque el checkpoint forma parte de una serie de escalado que permite comparar el efecto del número de pasos de entrenamiento a tamaño fijo.

El repositorio ocupa 2,7 GB y los metadatos del Hub reportan 332.945.317 parámetros de pesos completos. La licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ESM Cambrian, ESMC) |
| Parametros totales | 332.945.317 (metadatos del Hub; el autor lo denomina 300M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (secuencias de proteínas); idiomas naturales no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

ESMC es un transformer encoder-only entrenado de forma auto-supervisada con un objetivo de masked language modeling sobre secuencias de proteínas: el modelo predice tokens de aminoácidos enmascarados a partir del contexto de la secuencia. El vocabulario es de aminoácidos, no de texto, e incluye el token de máscara `<mask>` y tokens especiales adicionales visibles en los ejemplos de la model card (`?`, `*`, `<null>`), lo que sugiere un vocabulario ampliado respecto al alfabeto canónico de 20 aminoácidos.

Los datasets declarados en la model card son `multimolecule/uniref`, `multimolecule/mgnify` y `multimolecule/jgi`, es decir, bases de secuencias de proteínas de UniRef, MGnify y JGI. No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición porcentual de cada dataset ni si hubo fases de ajuste adicionales (RLHF, DPO u otras), que en un modelo MLM de proteínas no serían de aplicación habitual. Este checkpoint concreto corresponde al paso 1.000.000 del estudio de escalado de ESMC; la model card indica que los checkpoints de 300M y 600M a 1.500.000 pasos tienen pesos distintos de los modelos de la serie principal. MultiMolecule afirma haber verificado que las representaciones intermedias coinciden con la implementación original de Biohub.

## Capacidades

- Predicción de residuos enmascarados en secuencias de proteínas (`fill-mask`), con distribución de probabilidad sobre aminoácidos.
- Extracción de representaciones (embeddings) por residuo y por secuencia para tareas downstream.
- Puntuación de secuencias de proteínas, útil para estimar verosimilitud de variantes.
- Manejo de secuencias con tokens especiales de aminoácidos no canónicos (`?`, `*`, `<null>`).
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües en lenguas naturales.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Predicción de mutaciones: enmascarar una posición concreta de una proteína y consultar la distribución sobre aminoácidos para priorizar variantes en estudios de mutagenesis o diseño de proteínas.
- Anotación funcional de secuencias: usar los embeddings por residuo como entrada de clasificadores para predecir localización subcelular, familia enzimática o sitios activos.
- Búsqueda y agrupamiento de proteínas: generar embeddings por secuencia y agrupar secuencias homólogas o recuperar vecinos cercanos en espacios de representación.
- Control de calidad de secuencias: detectar residuos atípicos o posibles errores de ensamblaje comparando la probabilidad del residuo observado frente a la predicha.
- Predicción de estructura como característica auxiliar: alimentar modelos de plegamiento o de contacto residual con las representaciones del encoder.
- Filtrado en pipelines de metagenómica: puntuar secuencias candidatas de MGnify o JGI antes de análisis costosos, descartando fragmentos con baja verosimilitud bajo el modelo.
- Investigación comparativa de escalado: reproducir el estudio de escalado usando este checkpoint de 1.000.000 pasos frente a otros pasos y tamaños de la familia ESMC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB solo de pesos (332,9M × 4 bytes), más activaciones y memoria del tokenizador; en la práctica, entre 2 y 3 GB para secuencias cortas.
- En FP16/BF16: aproximadamente 0,7 GB de pesos; en int8, unos 0,35 GB.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más, incluso en FP32 para lotes pequeños.
- GPU de centro de datos recomendadas para mayor throughput: A100, H100, L40S; también funciona en T4 para inferencia puntual.
- Opciones de despliegue: la librería `multimolecule` (declarada en el Hub) y PyTorch estándar; no hay confirmación en la información disponible de soporte en vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-300m-step1000k | 332,9M | No disponible | MLM de proteínas | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-300m | 300M | No disponible | MLM de proteínas | No disponible en la informacion | Hugging Face |
| multimolecule/esmc-600m | 600M | No disponible | MLM de proteínas | No disponible en la informacion | Hugging Face |
| multimolecule/esmc-6b | 6B | No disponible | MLM de proteínas | No disponible en la informacion | Hugging Face |

La diferencia principal entre este checkpoint y `multimolecule/esmc-300m` es el número de pasos de entrenamiento (1.000.000 frente a la serie principal); la model card advierte explícitamente de que los checkpoints de 300M y 600M a 1.500.000 pasos tienen pesos distintos. No se dispone de datos de benchmarks que permitan comparar rendimiento entre variantes.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede resultar incompatible con productos propietarios o servicios en red sin liberar el código; revisar antes de uso comercial.
- Es una implementación no oficial: la model card la redacta MultiMolecule, no el equipo de Biohub, aunque se afirma equivalencia de representaciones intermedias.
- Modelo exclusivamente de proteínas: no procesa texto en lenguas naturales, por lo que no sirve para tareas de NLP convencional.
- Riesgo de predicciones poco fiables en posiciones con contexto ambiguo o en secuencias muy divergentes de las bases de entrenamiento (UniRef, MGnify, JGI).
- En los ejemplos de la model card aparecen tokens especiales (`?`, `*`, `<null>`) con puntuaciones altas en algunas posiciones, lo que indica que el modelo puede asignar masa de probabilidad a tokens no canónicos; conviene filtrarlos en pipelines de producción.
- No se documentan sesgos específicos ni evaluación de calibración en la información disponible.
- Longitud máxima de contexto no disponible: hay que verificar el límite real en la configuración del modelo antes de procesar proteínas largas.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-300m-step1000k
- Modelo base: https://huggingface.co/biohub/ESMC-300M-step1000k
- Variante 300M: https://huggingface.co/multimolecule/esmc-300m
- Variante 600M: https://huggingface.co/multimolecule/esmc-600m
- Variante 6B: https://huggingface.co/multimolecule/esmc-6b
- Checkpoint 6B paso 250k: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint 6B paso 500k: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint 6B paso 750k: https://huggingface.co/multimolecule/esmc-6b-step750k
- Repositorio oficial de ESMC: https://github.com/Biohub/esm
- Artículo: https://doi.org/10.64898/2026.06.03.729735
