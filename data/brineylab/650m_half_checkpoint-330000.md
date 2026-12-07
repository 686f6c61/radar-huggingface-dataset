# brineylab/650M_half_checkpoint-330000

## Resumen

El modelo `brineylab/650M_half_checkpoint-330000` es un modelo de lenguaje de proteinas (protein language model) basado en la arquitectura ESM-2, desarrollado por el laboratorio brineylab y especializado en secuencias de anticuerpos (antibody language model, AbLM). Forma parte de un estudio sistematico sobre leyes de escalado en modelos de lenguaje de anticuerpos, en el que se entrenaron 15 variantes que combinan cinco tamanos de modelo (8M a 650M parametros) con tres escalas de dataset de secuencias pareadas de anticuerpos (~1,6M de secuencias en total). Esta variante concreta corresponde al modelo de 650M de parametros entrenado sobre la mitad del dataset (824.363 secuencias pareadas) y guardado en el paso de entrenamiento 330.000.

El modelo resuelve la tarea de enmascaramiento y relleno (fill-mask) sobre secuencias de aminoacidos de cadenas pesada y ligera de anticuerpos nativamente pareadas, y sirve como base para fine-tuning en tareas de clasificacion como especificidad o prediccion de pares cadena pesada-cadena ligera. Su relevancia actual radica en que proporciona evidencia empirica sobre como escalar modelos de anticuerpos de forma eficiente: los autores concluyen que el escalado efectivo requiere equilibrar el tamano del modelo con la disponibilidad de datos para evitar rendimientos decrecientes, lo que tiene implicaciones directas en el diseno de pipelines de descubrimiento terapeutico.

Tecnicamente es un transformer tipo ESM-2 de 33 capas, dimension oculta de 1280 y 20 cabezas de atencion, con 651.456.470 parametros totales (dato real de los pesos en safetensors) y una ventana de entrada de 320 tokens durante el entrenamiento. La licencia es MIT, lo que facilita su uso comercial y su integracion en pipelines de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder bidireccional con enmascaramiento) |
| Parametros totales | 651.456.470 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 320 tokens (longitud de entrenamiento; el tokenizador ESM-2 admite secuencias mas largas pero el modelo se entreno con padding/truncado a 320) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el modelo opera sobre secuencias de aminoacidos, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |
| Capas | 33 |
| Dimension oculta | 1280 |
| Cabezas de atencion | 20 |
| Paso de entrenamiento | 330.000 |
| Dataset de entrenamiento | Half dataset: 824.363 secuencias pareadas de anticuerpos |
| Tamano del repo | 2,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2, un transformer encoder bidireccional disenado para proteinas que se entrena con el objetivo de masked language modeling (fill-mask). La entrada consiste en la secuencia de aminoacidos de la cadena pesada, dos tokens `<cls>` como separador y la secuencia de la cadena ligera, con padding o truncado a 320 tokens durante el entrenamiento. Esta disposicion permite al modelo aprender representaciones conjuntas de pares nativamente pareados de cadenas pesada y ligera, algo poco habitual en modelos de proteinas genericos entrenados sobre secuencias individuales.

El entrenamiento se realizo sobre el denominado "half dataset" de 824.363 secuencias pareadas de anticuerpos, dentro de un estudio que compara tres escalas de datos (~1,6M de secuencias en total) y cinco tamanos de modelo (8M a 650M). El checkpoint publicado corresponde al paso 330.000, tal como se documenta en la Tabla S1 del preprint. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de proteinas. La innovacion principal del trabajo no es arquitectonica sino metodologica: la caracterizacion empirica de las leyes de escalado para modelos de anticuerpos, mostrando que el rendimiento no mejora indefinidamente al aumentar el tamano del modelo si no se acompana de mas datos.

## Capacidades

- Relleno de mascaras (fill-mask) sobre secuencias de aminoacidos de anticuerpos: predice residuos enmascarados en cadenas pesada y ligera.
- Modelado conjunto de pares cadena pesada-cadena ligera gracias al separador de doble `<cls>`.
- Generacion de representaciones (embeddings) de secuencias de anticuerpos para tareas downstream.
- Fine-tuning para clasificacion de secuencias mediante `EsmForSequenceClassification` (por ejemplo, especificidad o clasificacion de pares, segun el paper).
- Capacidad de congelar el modelo base y entrenar solo la cabeza de clasificacion, util para datasets pequenos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje natural.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no aplica; opera sobre el alfabeto de aminoacidos del tokenizador ESM-2.

## Casos de uso

- Prediccion de residuos enmascarados para completar o validar secuencias de anticuerpos: el modelo puede rellenar posiciones desconocidas en cadenas pesada o ligera, util en el diseno y la optimizacion de secuencias candidatas en descubrimiento de farmacos.
- Fine-tuning para clasificacion de especificidad de anticuerpos: cargando el modelo con `EsmForSequenceClassification` y congelando el cuerpo base, se puede entrenar un clasificador para discriminar anticuerpos con distintas especificidades a partir de datasets etiquetados.
- Prediccion de emparejamiento cadena pesada-cadena ligera: el formato de entrada con doble `<cls>` permite entrenar clasificadores que evaluen la compatibilidad de un par de cadenas, relevante en el diseno de anticuerpos terapeuticos.
- Generacion de embeddings para busqueda y agrupamiento de repertorios: las representaciones internas del modelo sirven para clusterizar secuencias de repertorios inmunitarios y detectar familias o clones relacionados.
- Priorizacion de candidatos en pipelines de descubrimiento: puntuar secuencias generadas por otros metodos y filtrar las mas plausibles antes de sintesis o ensayos, reduciendo costes experimentales.
- Investigacion sobre leyes de escalado: el checkpoint, junto con los otros 14 del estudio, permite reproducir los experimentos de escalado y estudiar el equilibrio entre tamano de modelo y volumen de datos en modelos biologicos.
- Base para modelos especializados: al ser un encoder ESM-2 con licencia MIT, se puede reutilizar como inicializacion para tareas de estructura, estabilidad o afinidad, aunque requerira fine-tuning especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint en bioRxiv (doi:10.1101/2025.09.02.673765) y a la Tabla S1 para los resultados del estudio de escalado, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,6 GB solo para pesos, mas activaciones y overhead; en la practica se recomienda al menos 4-6 GB.
- En FP16/BF16: alrededor de 1,3 GB para pesos; cabe holgadamente en GPUs de consumo.
- En cuantizacion de 8 bits: ~0,65 GB de pesos; en 4 bits: ~0,33 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; para lotes grandes o fine-tuning completo se recomienda A100 o H100.
- Fine-tuning completo: requiere mas VRAM por estados del optimizador; con congelacion del cuerpo base (recomendado por los autores) basta una GPU consumer.
- Opciones de despliegue: transformers (referencia oficial), con posible exportacion a ONNX; vLLM, llama.cpp, Ollama y TGI no estan orientados a modelos ESM de fill-mask y no se documentan como soportados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/650M_half_checkpoint-330000 | 651M | 320 tokens | Fill-mask en anticuerpos pareados | MIT | Hugging Face |
| ESM-2 650M (Meta) | 650M | ~1024 tokens | Fill-mask en proteinas generales | MIT | Hugging Face |
| Variantes AbLM del mismo estudio (8M-650M) | 8M-650M | 320 tokens | Fill-mask en anticuerpos pareados | MIT | Hugging Face (coleccion AbLMs Scaling Laws) |

Frente a ESM-2 650M, la diferencia clave es la especializacion: el modelo de brineylab se entrena exclusivamente con pares de cadenas pesada y ligera de anticuerpos y usa un separador de doble `<cls>`, mientras que ESM-2 se entrena con proteinas individuales de proposito general. No se dispone de datos de rendimiento comparativo en la informacion proporcionada para cuantificar la ventaja.

## Limitaciones y advertencias

- Especializado exclusivamente en anticuerpos: su rendimiento en proteinas no relacionadas con inmunoglobulinas no esta validado y probablemente sea inferior al de ESM-2 general.
- Ventana de 320 tokens: secuencias mas largas se truncan, lo que puede perder informacion en cadenas especialmente largas o en formatos con regiones adicionales.
- No es un modelo de lenguaje natural: no genera texto, no responde preguntas ni soporta conversacion.
- Riesgo de alucinacion en sentido biologico: las predicciones de residuos pueden ser plausibles pero incorrectas; cualquier candidato debe validarse experimentalmente.
- Sesgos derivados del dataset: entrenado sobre 824.363 secuencias pareadas, puede infrarrepresentar ciertos organismos, familias de anticuerpos o formatos poco frecuentes.
- Sin datos publicados de benchmarks en la informacion disponible: no se puede comparar cuantitativamente con alternativas sin consultar el preprint.
- Licencia MIT: permite uso comercial, pero el usuario es responsable del cumplimiento regulatorio en aplicaciones terapeuticas.
- Checkpoint intermedio (paso 330.000): no es necesariamente la version final optima del estudio; conviene revisar la coleccion completa para elegir la variante adecuada.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/650M_half_checkpoint-330000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Datasets y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Paper de ESM-2: https://www.science.org/doi/10.1126/science.ade2574
