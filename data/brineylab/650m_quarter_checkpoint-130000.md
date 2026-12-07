# brineylab/650M_quarter_checkpoint-130000

## Resumen

El modelo `brineylab/650M_quarter_checkpoint-130000` es un modelo de lenguaje de proteinas de la familia ESM-2 adaptado especificamente al dominio de anticuerpos (antibody language model, AbLM). Lo desarrolla el laboratorio brineylab en el contexto de un estudio sobre leyes de escalado (scaling laws) en modelos de lenguaje de anticuerpos, publicado como preprint en bioRxiv. El objetivo del trabajo es determinar como balancear el tamano del modelo y el volumen de datos de secuencias de anticuerpos para evitar rendimientos decrecientes.

Este checkpoint concreto corresponde al modelo de mayor tamano del estudio (650M parametros, 33 capas transformer, hidden size 1280, 20 cabezas de atencion) entrenado sobre el subconjunto "quarter" del dataset, que contiene 412.182 secuencias de anticuerpos emparejadas de forma nativa (cadena pesada y ligera). El checkpoint publicado corresponde al paso de entrenamiento 130.000.

Se trata de un modelo de proposito general para tareas de enmascaramiento y relleno (fill-mask) sobre secuencias de aminoacidos de anticuerpos, y puede afinarse para tareas de clasificacion como especificidad o clasificacion de pares. Es relevante para investigadores en inmunologia computacional y descubrimiento de farmacos que necesiten representaciones de anticuerpos de alta calidad sin entrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 (transformer encoder) |
| Parametros totales | 651.456.470 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 320 tokens (padding/truncado durante entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de aminoacidos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2, un transformer encoder con 33 capas, dimension oculta de 1280 y 20 cabezas de atencion, con 651 millones de parametros. La tarea de preentrenamiento es masked language modeling (fill-mask) sobre secuencias de aminoacidos. La entrada se compone de la secuencia de la cadena pesada del anticuerpo, dos tokens `<cls>` como separador y la secuencia de la cadena ligera, con padding o truncado a 320 tokens durante el entrenamiento.

El entrenamiento se realizo sobre el subconjunto "quarter" del dataset del estudio, con 412.182 secuencias de anticuerpos emparejadas de forma nativa. El estudio completo entreno 15 modelos (5 tamanos entre 8M y 650M parametros, 3 escalas de dataset, aproximadamente 1,6M secuencias en total) para estudiar las leyes de escalado. No se indica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineamiento, algo poco habitual en modelos de proteinas.

## Capacidades

- Relleno de mascaras (fill-mask) en secuencias de aminoacidos de anticuerpos: predice el residuo enmascarado a partir del contexto de cadena pesada y ligera.
- Generacion de representaciones (embeddings) de secuencias de anticuerpos emparejadas, utiles como features para modelos downstream.
- Clasificacion de secuencias mediante afinado con cabeza de clasificacion (`EsmForSequenceClassification`), por ejemplo para especificidad o clasificacion de pares.
- Modelado de interacciones cadena pesada / cadena ligera gracias al formato de entrada con separador `<cls><cls>`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio ni texto en lenguaje natural.
- Capacidades multilingues no aplicables (dominio de secuencias biologicas).

## Casos de uso

- Prediccion de residuos enmascarados en regiones variables de anticuerpos: dado un contexto de cadena pesada y ligera, el modelo rellena posiciones desconocidas, util para completar secuencias parciales en pipelines de analisis de repertorios inmunes.
- Generacion de embeddings para clustering de repertorios: extraer representaciones de las secuencias y agrupar anticuerpos por similitud funcional o estructural, aprovechando que el modelo fue entrenado sobre pares nativos pesada-ligera.
- Clasificacion de especificidad de anticuerpos: afinando el modelo con `EsmForSequenceClassification` y congelando el cuerpo base, se puede entrenar un clasificador para predecir union a antigenos o propiedades de especificidad, tal como se describe en el paper.
- Clasificacion de pares pesada-ligera: el formato de entrada con separador permite entrenar tareas que evalúen la compatibilidad o coherencia de un par de cadenas.
- Priorizacion en descubrimiento de farmacos: usar las probabilidades de fill-mask como senal de "naturalidad" de una secuencia candidata, descartando variantes improbables antes de sintesis.
- Investigacion sobre escalado de modelos biologicos: el checkpoint sirve como referencia para reproducir los experimentos de scaling laws del estudio y comparar con los otros 14 modelos de la coleccion.
- Filtrado de calidad en datasets de anticuerpos: puntuar secuencias con la log-verosimilitud del modelo para detectar errores de secuenciacion o construcciones artificiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint en bioRxiv (doi:10.1101/2025.09.02.673765) y a la Tabla S1 del paper para los detalles de entrenamiento, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni metricas equivalentes de dominio en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,6 GB solo para pesos (coincide con el tamano del repo), mas activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 1,3 GB para pesos, mas overhead de activaciones.
- Cabe en GPUs de consumo: si, en tarjetas con 4-8 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, etc.) en fp16 o cuantizado.
- GPUs recomendadas para entrenamiento/afinado: A100, H100 o RTX 4090 para lotes grandes; una RTX 3090 o 4090 es suficiente para afinado con el cuerpo base congelado.
- Opciones de despliegue: transformers (libreria nativa), con posible exportacion a ONNX; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/650M_quarter_checkpoint-130000 | 651M | 320 tokens | Anticuerpos (ESM-2 adaptado) | MIT | Hugging Face |
| ESM-2 650M (original, Meta) | 650M | 1024 tokens | Proteinas generales | MIT | Hugging Face |
| Otros modelos de la coleccion AbLMs Scaling Laws (8M-650M) | 8M-650M | 320 tokens | Anticuerpos | MIT | Hugging Face |

La comparativa con ESM-2 original es la mas directa: misma arquitectura y tamano, pero el modelo de brineylab esta especializado en anticuerpos emparejados y entrenado con un dataset mas pequeno y especifico. Frente a los modelos menores de la misma coleccion, este checkpoint ofrece mayor capacidad pero requiere mas datos para evitar rendimientos decrecientes, segun la hipotesis del estudio.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre secuencias de anticuerpos: no es util para proteinas generales ni para texto en lenguaje natural.
- Ventana de contexto limitada a 320 tokens, lo que puede truncar cadenas pesadas o ligeras largas.
- Dataset de entrenamiento relativamente pequeno (412.182 secuencias), lo que puede limitar la generalizacion a familias de anticuerpos poco representadas.
- Riesgo de sesgo hacia las distribuciones de secuencias presentes en el dataset de entrenamiento; secuencias atipicas o artificiales pueden recibir puntuaciones poco fiables.
- No se documentan evaluaciones de robustez, calibracion ni sesgos en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantias y sin evaluacion clinica; no debe usarse como unico criterio en decisiones terapeuticas.
- No dispone de soporte documentado para despliegue en servidores de inferencia de alto rendimiento (vLLM, TGI) en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/650M_quarter_checkpoint-130000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Paper de ESM-2: https://www.science.org/doi/10.1126/science.ade2574
- Datasets y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
