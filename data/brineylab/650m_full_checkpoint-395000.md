# brineylab/650M_full_checkpoint-395000

## Resumen

El modelo `brineylab/650M_full_checkpoint-395000` es un modelo de lenguaje de proteinas basado en la arquitectura ESM-2, desarrollado por el laboratorio Briney (brineylab) como parte de un estudio sobre leyes de escalado en modelos de lenguaje de anticuerpos (AbLMs). Resuelve el problema de determinar la estrategia optima de escalado (tamano de modelo frente a volumen de datos) para el modelado de secuencias de anticuerpos con pares cadena pesada-cadena ligera. Con 651.456.470 parametros, es el mayor de los 15 modelos de la coleccion AbLMs Scaling Laws.

El modelo se entrena sobre 1.648.726 secuencias de anticuerpos emparejadas de forma nativa y se publica en el checkpoint del paso 395.000, correspondiente a la Tabla S1 del preprint. Su relevancia radica en que demuestra empiricamente que el escalado efectivo de AbLMs requiere equilibrar el tamano del modelo con la disponibilidad de datos para evitar rendimientos decrecientes, y pone a disposicion de la comunidad un modelo preentrenado listo para fine-tuning en tareas de descubrimiento terapeutico e inmunologia computacional.

La arquitectura es un transformer ESM-2 con 33 capas, dimension oculta de 1280 y 20 cabezas de atencion. La tarea de preentrenamiento es `fill-mask` (masked language modeling) sobre secuencias de aminoacidos, con la particularidad de que la entrada combina la cadena pesada, dos tokens `<cls>` como separador y la cadena ligera, con padding o truncado a 320 tokens durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder, masked language modeling) |
| Parametros totales | 651.456.470 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens (padding/truncado durante entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no aplica (secuencias de aminoacidos de anticuerpos) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas | 33 |
| Dimension oculta | 1280 |
| Cabezas de atencion | 20 |
| Tamano del repo | 2.6 GB |
| Pipeline | fill-mask |
| Libreria | transformers |
| Checkpoint | paso 395.000 |
| Datos de entrenamiento | 1.648.726 secuencias de anticuerpos emparejadas (dataset completo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2, un transformer encoder con atencion bidireccional orientado a masked language modeling sobre secuencias biologicas. En concreto, la variante de 650M parametros consta de 33 capas transformer, dimension oculta de 1280 y 20 cabezas de atencion. La entrada no es una secuencia proteica generica, sino una construccion especifica para anticuerpos: la cadena pesada seguida de dos tokens `<cls>` como separador y la cadena ligera, lo que permite al modelo atender conjuntamente ambas cadenas y modelar interacciones entre ellas.

El entrenamiento se realizo sobre 1.648.726 secuencias de anticuerpos emparejadas de forma nativa (pares cadena pesada-cadena ligera), con entradas rellenadas o truncadas a 320 tokens. El estudio completo entrena 15 modelos (cinco tamanos entre 8M y 650M parametros, tres escalas de dataset), y este checkpoint corresponde al paso 395.000 con el dataset completo. No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion; al tratarse de un modelo de proteinas con objetivo de masked language modeling, es previsible que no las haya. La innovacion tecnica principal no reside en el modelo individual sino en el diseno experimental del estudio de leyes de escalado, que analiza la interaccion entre tamano de modelo y volumen de datos para identificar regimenes de rendimientos decrecientes.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre secuencias de aminoacidos de anticuerpos.
- Representacion conjunta de cadenas pesada y ligera emparejadas mediante el separador de dos tokens `<cls>`.
- Generacion de embeddings contextuales de secuencias de anticuerpos para tareas downstream.
- Fine-tuning para clasificacion de secuencias (por ejemplo, especificidad y clasificacion de pares) mediante `EsmForSequenceClassification` con la base congelada.
- Prediccion de residuos enmascarados, util para analisis de mutaciones y diseno de variantes.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido convencional (opera sobre el alfabeto de aminoacidos).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Descubrimiento de anticuerpos terapeuticos: el modelo proporciona embeddings de alta calidad de pares pesada-ligera que pueden alimentar modelos de prediccion de afinidad, estabilidad o desarrollabilidad, aprovechando que fue entrenado especificamente sobre pares nativos.
- Prediccion de especificidad y clasificacion de pares: mediante fine-tuning con `EsmForSequenceClassification` y la base congelada, se puede entrenar un clasificador para discriminar anticuerpos especificos frente a no especificos, tal como se describe en el preprint.
- Analisis de repertorios inmunes: los embeddings del modelo permiten agrupar y caracterizar repertorios de anticuerpos, identificar clonotipos y estudiar la diversidad de secuencias en cohortes.
- Diseno de variantes por enmascaramiento: la tarea fill-mask permite enmascarar posiciones concretas y evaluar la probabilidad de aminoacidos alternativos, lo que sirve como heuristica para propuestas de mutacion en campanas de maduracion de afinidad.
- Anotacion funcional de secuencias de anticuerpos: el modelo puede servir como extractor de caracteristicas en pipelines de anotacion que clasifiquen secuencias por familia, region o funcion probable.
- Investigacion sobre leyes de escalado: al formar parte de una coleccion de 15 modelos con tamanos y datasets controlados, es util como punto de comparacion para estudiar como escala el rendimiento en tareas de proteinas.
- Base para modelos especializados: su licencia MIT y su integracion con transformers lo hacen adecuado como inicializacion para fine-tuning en tareas de biologia computacional con datos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint en bioRxiv (DOI 10.1101/2025.09.02.673765) y a la Tabla S1 para los resultados del estudio, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,6 GB solo para pesos, mas memoria de activaciones y overhead; en la practica, entre 3 y 4 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 1,3 GB para pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia; para fine-tuning se recomienda A100, H100, L40S o RTX 4090 (24 GB) para lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090, incluso con margen para fine-tuning ligero.
- Opciones de despliegue: transformers (nativo), con posibilidad de exportacion a ONNX; no se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI, dado que es un encoder de proteinas y no un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/650M_full_checkpoint-395000 | 651M | 320 tokens | fill-mask en anticuerpos | MIT | Hugging Face |
| ESM-2 650M (facebook/esm2_t33_650M_UR50D) | 650M | ~1024 tokens | fill-mask en proteinas genericas | MIT | Hugging Face |
| AbLMs de menor tamano (coleccion brineylab) | 8M-150M | 320 tokens | fill-mask en anticuerpos | MIT | Hugging Face |
| IgBERT / modelos de anticuerpos comparables | no disponible | no disponible | tareas de anticuerpos | no disponible | no disponible |

La comparacion mas directa es con ESM-2 650M, del que este modelo hereda la arquitectura y el tokenizador, pero del que se diferencia por el entrenamiento especifico sobre pares de anticuerpos y por la construccion de entrada con separador `<cls><cls>`. Frente a los modelos menores de la misma coleccion, este checkpoint representa el mayor tamano del estudio y esta pensado para escenarios con datos abundantes de fine-tuning. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente sobre secuencias de anticuerpos emparejadas, por lo que su dominio de aplicacion es estrecho y su comportamiento fuera de ese tipo de secuencias no esta caracterizado.
- Riesgo de alucinacion: al ser un modelo de masked language modeling, no genera texto libre, pero las predicciones de residuos enmascarados pueden ser incorrectas y no deben interpretarse como verdad biologica sin validacion experimental.
- Limitaciones de contexto: la ventana efectiva es de 320 tokens, insuficiente para cadenas de anticuerpos completas con regiones extendidas o para secuencias mas largas; las entradas se truncan.
- Limitaciones de idioma: no aplica el concepto de idioma; solo maneja el alfabeto de aminoacidos y los tokens especiales de ESM-2.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en aplicaciones terapeuticas ni sobre la seguridad de las predicciones.
- Caveat para produccion: es un checkpoint de investigacion (paso 395.000 de un estudio de escalado), no un modelo afinado para tareas concretas; requiere fine-tuning y validacion antes de cualquier uso en pipelines reales.
- No se documentan evaluaciones de robustez, calibracion ni sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/650M_full_checkpoint-395000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Datasets y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Paper de ESM-2 (Science): https://www.science.org/doi/10.1126/science.ade2574
