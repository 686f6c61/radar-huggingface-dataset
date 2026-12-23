# EvoLenTokenizer/base-100k

## Resumen

`EvoLenTokenizer/base-100k` es un modelo de lenguaje enmascarado (masked language modeling) basado en BERT, desarrollado por el equipo EvoLen en el marco del estudio "EvoLen: Evolution-Guided Tokenization for DNA Language Model". Se trata de un modelo de 89,98 millones de parámetros con arquitectura BERT-base (12 capas, 768 unidades ocultas, 12 cabezas de atención) especializado en secuencias de ADN humano, entrenado sobre el genoma de referencia hg38 con una ventana de 512 tokens.

El modelo resuelve el problema de representar y modelar secuencias genómicas mediante una tokenización guiada por evolución, con un vocabulario de 5.120 tokens. Está pensado como modelo fundacional para tareas downstream de genómica, como clasificación de elementos reguladores o tareas de ATAC-seq, y para extracción de características (feature extraction). Su relevancia radica en que aplica técnicas de NLP modernas al análisis del genoma humano, un área donde los modelos de lenguaje específicos de dominio están ganando protagonismo.

El repositorio ocupa 0,4 GB, se distribuye en formato safetensors con licencia MIT y se integra en el ecosistema `transformers`. El tokenizador asociado no está en este repositorio, sino en la carpeta `NT/H3K27ac` del repositorio SFT del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, 768 ocultas, 12 cabezas) |
| Parametros totales | 89.980.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (dominio: secuencias de ADN, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 5.120 tokens |
| Pipeline | feature-extraction / fill-mask |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT-base estándar: 12 capas de encoder con 768 dimensiones ocultas y 12 cabezas de atención. Se entrenó con objetivo de masked language modeling sobre secuencias de ADN tokenizadas en ventanas de 512 tokens, utilizando un vocabulario de 5.120 tokens derivado de la tokenización guiada por evolución propuesta en el estudio EvoLen. El corpus de entrenamiento es el genoma humano de referencia hg38.

El entrenamiento se realizó en configuración multi-GPU (8 dispositivos) con un batch total de 768, tasa de aprendizaje de 4e-05, optimizador Adam (betas 0,9 y 0,98, epsilon 1e-06), scheduler lineal con 10.000 pasos de warmup y 100.000 pasos de entrenamiento, con semilla 42. Los resultados de entrenamiento reportados son: pérdida de entrenamiento 5,6056, pérdida de evaluación 5,0825, precisión de evaluación 0,2308 y perplejidad 161,17. El modelo se entrenó con Transformers 4.35.2, PyTorch 2.8.0 y Tokenizers 0.15.2.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre secuencias de ADN.
- Extracción de características (feature extraction) de secuencias genómicas para tareas downstream.
- Clasificación de elementos reguladores mediante fine-tuning.
- Soporte para tareas de ATAC-seq tras adaptación.
- Punto de partida (foundation model) para fine-tuning en benchmarks genómicos.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto natural.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Clasificación de elementos reguladores: el modelo puede afinarse con una cabeza de clasificación sobre las representaciones de las 12 capas para distinguir regiones reguladoras en el genoma; su ventana de 512 tokens permite cubrir ventanas genómicas de tamaño adecuado para este tipo de anotación.
- Predicción de accesibilidad de cromatina (ATAC-seq): partiendo del modelo preentrenado, se puede realizar fine-tuning supervisado sobre datos de ATAC-seq para predecir regiones accesibles, aprovechando que el modelo ya ha aprendido representaciones del genoma humano hg38.
- Extracción de embeddings genómicos: usar el modelo en modo `feature-extraction` para generar representaciones vectoriales de secuencias de ADN que alimenten clasificadores, clustering o búsqueda de similitud sobre regiones genómicas.
- Rellenado de posiciones enmascaradas (fill-mask): evaluar o imputar nucleótidos en posiciones concretas de una secuencia, útil en análisis exploratorios de variantes o secuencias conservadas.
- Investigación en tokenización genómica: servir como referencia para reproducir y comparar el enfoque de tokenización guiada por evolución del estudio EvoLen frente a tokenizadores basados en k-mers.
- Base para modelos específicos de tejido o condición: el modelo preentrenado puede adaptarse a dominios genómicos concretos (por ejemplo, tipos celulares o marcas de histona) mediante fine-tuning con datos etiquetados.
- Análisis de variantes y secuencias no conservadas: como modelo de lenguaje sobre ADN, puede emplearse para puntuar la verosimilitud de secuencias mutadas frente a la referencia, siempre con las cautelas de generalización indicadas por el autor.

## Benchmarks y rendimiento

El autor no ha publicado resultados de benchmarks downstream en el model-index (la entrada `model_base_5120` tiene `results: []`). Los únicos datos de rendimiento disponibles son las métricas de evaluación del propio objetivo de modelado enmascarado sobre un split reservado del corpus:

| Metrica | Valor |
|---|---|
| Eval loss | 5,0825 |
| Eval accuracy | 0,2308 |
| Perplejidad | 161,17 |
| Train loss | 5,6056 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas downstream (MMLU, HumanEval, GSM8K u otras no aplicables a este dominio).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 para los pesos (89,98 M de parámetros); en fp16/bf16 alrededor de 0,2 GB, más el overhead de activaciones para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForMaskedLM`), servidores de inferencia compatibles con `transformers`; no se han publicado conversiones a GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo comparte tamaño y arquitectura con BERT-base (110 M de parámetros en su versión original de texto), pero está especializado en ADN y emplea un vocabulario de 5.120 tokens en lugar del vocabulario de texto natural. No se han encontrado en la información disponible otros modelos de ADN comparables con datos de rendimiento para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvoLenTokenizer/base-100k | 89,98 M | 512 tokens | ADN humano (hg38) | MIT | Hugging Face |
| BERT-base (referencia estructural) | ~110 M | 512 tokens | Texto natural | Apache 2.0 | Hugging Face |
| Otros modelos de ADN | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el genoma humano de referencia hg38; puede no generalizar a otros organismos ni a secuencias no conservadas sin adaptación adicional.
- La precisión de evaluación en el objetivo de modelado enmascarado es baja (0,2308) y la perplejidad es alta (161,17), lo que refleja la dificultad del dominio y debe tenerse en cuenta al interpretar sus predicciones.
- Riesgo de alucinación en el sentido de generar secuencias o predicciones plausibles pero biológicamente incorrectas; no debe usarse como fuente de verdad biológica sin validación experimental.
- El tokenizador no está incluido en este repositorio: debe descargarse de la carpeta `NT/H3K27ac` del repositorio `EvoLenTokenizer/base-100k-sft-checkpoints`, con `model_max_length` ajustado a 512 (el tokenizador SFT por defecto usa 220 tokens para esa tarea).
- Licencia MIT: permite uso comercial, pero el modelo está orientado a investigación; el autor no ofrece garantías sobre su idoneidad en producción clínica o sanitaria.
- No dispone de capacidades de texto natural, tool calling ni agentes; no es adecuado para tareas de NLP general.
- El número de descargas (57) y likes (0) indica adopción muy limitada; no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvoLenTokenizer/base-100k
- Repositorio SFT con el tokenizador: https://huggingface.co/EvoLenTokenizer/base-100k-sft-checkpoints/tree/main/NT/H3K27ac
- Tokenizer JSON directo: https://huggingface.co/EvoLenTokenizer/base-100k-sft-checkpoints/resolve/main/NT/H3K27ac/tokenizer.json
- Paper EvoLen: https://huggingface.co/papers/2604.08698
- Repositorio GitHub del estudio: https://github.com/HN020719/EvoLen
