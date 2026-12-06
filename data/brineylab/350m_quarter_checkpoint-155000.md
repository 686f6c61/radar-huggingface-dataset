# brineylab/350M_quarter_checkpoint-155000

## Resumen

El modelo `brineylab/350M_quarter_checkpoint-155000` es un modelo de lenguaje de proteinas (protein language model) especializado en secuencias de anticuerpos, desarrollado por el laboratorio brineylab. Se basa en la arquitectura ESM-2 de Meta y forma parte de un estudio sistematico sobre las leyes de escalado (scaling laws) de los modelos de lenguaje de anticuerpos (AbLMs). El objetivo del trabajo es determinar como equilibrar el tamano del modelo con la disponibilidad de datos para evitar rendimientos decrecientes en el entrenamiento de estos modelos.

Este checkpoint concreto corresponde a un modelo de 350 millones de parametros (355.562.402 reales segun los pesos en safetensors) entrenado sobre el subconjunto "quarter" del dataset, compuesto por 412.182 secuencias pareadas de anticuerpos. La arquitectura consta de 32 capas transformer con tamano oculto de 960 y 20 cabezas de atencion. El checkpoint publicado corresponde al paso de entrenamiento 155.000.

Es relevante porque forma parte de una coleccion de 15 modelos que cubren cinco tamanos (8M a 650M parametros) y tres escalas de datos, lo que permite estudiar de forma controlada el efecto del escalado en tareas de biologia computacional aplicada al descubrimiento de anticuerpos terapeuticos. El modelo se distribuye con licencia MIT y es compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder, masked language model) |
| Parametros totales | 355.562.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 320 tokens (entrenamiento: padding/truncado a 320) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de aminoacidos, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2 (encoder transformer con masked language modeling como objetivo de preentrenamiento). Consta de 32 capas transformer, dimension oculta de 960 y 20 cabezas de atencion, sumando aproximadamente 350M de parametros. La entrada consiste en la cadena pesada de un anticuerpo, dos tokens `<cls>` como separador y la cadena ligera, con padding o truncado a 320 tokens durante el entrenamiento.

El entrenamiento se realizo sobre el subconjunto "quarter" del dataset del estudio, compuesto por 412.182 secuencias pareadas de anticuerpos (pares nativos cadena pesada-cadena ligera). El estudio completo entrena AbLMs basados en ESM-2 en cinco tamanos (8M a 650M) y tres escalas de datos pareadas, con aproximadamente 1,6 millones de secuencias en total. El checkpoint publicado corresponde al paso 155.000. No se detalla en la informacion disponible si hubo fases de RLHF, DPO ni otros ajustes posteriores al preentrenamiento; el modelo se presenta como un masked language model base susceptible de fine-tuning supervisado.

## Capacidades

- Masked language modeling sobre secuencias de aminoacidos de anticuerpos (prediccion de residuos enmascarados).
- Modelado de pares nativos cadena pesada-cadena ligera mediante el separador de dos tokens `<cls>`.
- Generacion de representaciones (embeddings) de secuencias de anticuerpos utiles para tareas downstream.
- Fine-tuning para clasificacion de secuencias mediante `EsmForSequenceClassification` (por ejemplo, prediccion de especificidad o clasificacion de pares, segun el paper).
- Capacidad de congelar los pesos base para fine-tuning con cabezas de clasificacion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio ni lenguaje natural multilingue.

## Casos de uso

- Prediccion de residuos enmascarados en secuencias de anticuerpos: util para identificar posiciones funcionalmente relevantes o proponer mutaciones, enmascarando residuos y observando las distribuciones del modelo.
- Clasificacion de especificidad de anticuerpos: fine-tuning con `EsmForSequenceClassification` con la base congelada para predecir si un anticuerpo se une a un antigeno diana concreto.
- Clasificacion de pares cadena pesada-cadena ligera: verificacion de emparejamiento correcto de cadenas en repertorios de secuenciacion de celula unica.
- Filtrado y priorizacion en pipelines de descubrimiento: uso de embeddings del modelo para ordenar candidatos antes de validacion experimental, reduciendo el numero de ensayos de laboratorio.
- Estudio de leyes de escalado: comparacion de este checkpoint con los demas modelos de la coleccion (8M-650M) para analizar el efecto del tamano y de los datos en tareas de biologia.
- Reproduccion de experimentos del paper: al ser un checkpoint intermedio documentado (paso 155.000), permite reproducir resultados de la Tabla S1 del preprint.
- Extraccion de caracteristicas para modelos downstream: uso de las representaciones internas como entrada a clasificadores ligeros o modelos de regresion sobre propiedades de anticuerpos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint en bioRxiv y a la Tabla S1 para los resultados del estudio, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB solo para pesos (355M parametros), mas overhead de activaciones y tokenizador; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,7 GB para pesos, con overhead total en torno a 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 y similares son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 30/40 series, incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers (EsmForMaskedLM), vLLM no aplica de forma estandar para ESM, llama.cpp no soporta ESM de forma nativa; el despliegue recomendado es mediante la libreria transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/350M_quarter_checkpoint-155000 | 355M | 320 tokens | Masked LM de anticuerpos pareados | MIT | Hugging Face |
| ESM-2 650M (Meta) | 650M | 1024 tokens | Masked LM de proteinas generales | MIT | Hugging Face |
| ESM-2 150M (Meta) | 150M | 1024 tokens | Masked LM de proteinas generales | MIT | Hugging Face |
| Otros AbLMs del estudio brineylab | 8M-650M | 320 tokens | Masked LM de anticuerpos pareados | MIT | Hugging Face (coleccion) |

La diferencia principal frente a ESM-2 general es la especializacion en secuencias pareadas de anticuerpos (cadena pesada y ligera con separador `<cls><cls>`) y un contexto mas corto (320 frente a 1024 tokens), coherente con la longitud tipica de las regiones variables de anticuerpos.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en secuencias de anticuerpos; no es util para lenguaje natural ni para proteinas generales fuera de ese dominio.
- Longitud de contexto limitada a 320 tokens; secuencias mas largas se truncan, lo que puede perder informacion.
- No se han publicado evaluaciones de sesgo ni de robustez fuera del estudio original.
- Riesgo de alucinacion en el sentido de predicciones de residuos plausibles pero biologicamente invalidas; requiere validacion experimental.
- El checkpoint es un paso intermedio de entrenamiento (paso 155.000), no necesariamente el mejor checkpoint del estudio; conviene consultar la Tabla S1 del preprint.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre idoneidad para aplicaciones terapeuticas.
- No se documentan limitaciones de idioma porque el modelo no procesa lenguaje natural.
- El modelo no incluye cabezas de clasificacion preentrenadas; el fine-tuning es responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/350M_quarter_checkpoint-155000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Datos y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Paper de ESM-2: https://www.science.org/doi/10.1126/science.ade2574
