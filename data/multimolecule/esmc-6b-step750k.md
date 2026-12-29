# multimolecule/esmc-6b-step750k

## Resumen

ESMC-6B-step750k es un checkpoint intermedio del estudio de escalado de ESM Cambrian (ESMC), un modelo de lenguaje de proteinas de 6.350 millones de parametros desarrollado por Biohub y reempaquetado para la libreria MultiMolecule. Se trata de un modelo encoder-only entrenado de forma auto-supervisada con el objetivo de modelado de lenguaje enmascarado (MLM): aprende representaciones de proteinas prediciendo tokens de aminoacidos ocultos a partir del contexto de la secuencia.

El modelo resuelve la necesidad de obtener representaciones contextuales densas de secuencias de proteinas que sirvan como base para tareas downstream (prediccion de estructura, afinidad, mutaciones, anotacion funcional, etc.). Este checkpoint concreto corresponde al paso 750.000 del barrido de escalado de ESMC, por lo que interesa a investigadores que estudian la dinamica de entrenamiento y comparan checkpoints en distintos pasos sobre el mismo presupuesto de computo.

Es relevante ahora porque Biohub ha liberado publicamente el estudio de escalado de ESMC junto con una implementacion oficial, y MultiMolecule proporciona una implementacion compatible en PyTorch cuyos estados intermedios coinciden con la implementacion original del autor. El modelo se distribuye bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only transformer para secuencias de proteinas (ESMC) |
| Parametros totales | 6.351.866.917 (~6,35 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin valores de bits publicados) |
| Idiomas soportados | No aplica; modela secuencias de proteinas (alfabeto de aminoacidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |
| Tarea (pipeline) | fill-mask / masked language modeling |
| Libreria | multimolecule |
| Tamano del repo | 50,8 GB |
| Checkpoint | Paso 750.000 del estudio de escalado |
| Modelo base | biohub/ESMC-6B-step750k |

## Arquitectura y entrenamiento

ESMC es un encoder-only transformer entrenado sobre miles de millones de secuencias de proteinas en modo auto-supervisado con MLM. El modelo aprende representaciones representando cada residuo a partir de su contexto, y el token de enmascaramiento es `<mask>`. En los ejemplos de la model card se observa que el vocabulario incluye caracteres especiales y simbolos auxiliares (`<null>`, `?`, `*`, `J`) ademas de los aminoacidos estandar, lo que sugiere un alfabeto ampliado para secuencias ambiguas o truncadas.

El entrenamiento usa como datasets `multimolecule/uniref`, `multimolecule/mgnify` y `multimolecule/jgi`, que agrupan secuencias de proteinas de UniRef, MGnify y el Joint Genome Institute. No se documenta en la informacion disponible el numero exacto de tokens, la composicion detallada del dataset, ni si se aplicaron fases de RLHF/DPO (no son esperables en un encoder MLM). Este checkpoint corresponde al paso 750.000 de un barrido de escalado; Biohub publico 14 checkpoints del estudio de escalado que permiten analizar leyes de escalado.

MultiMolecule ha confirmado que el modelo y los checkpoints proporcionados producen las mismas representaciones intermedias que la implementacion oficial. La arquitectura concreta de capas, cabezas de atencion y dimension de embedding no se detalla en la informacion disponible.

## Capacidades

- Prediccion de tokens de aminoacidos enmascarados (fill-mask) con distribucion de probabilidades sobre el alfabeto de proteinas.
- Generacion de representaciones contextuales por residuo y por secuencia, base para fine-tuning en tareas de biologia computacional.
- Modelado de secuencias de proteinas de organismos muy diversos, incluyendo ejemplos de la model card: proteina prion (grupo Kanno), interleucina 10, Zaire ebolavirus, SARS coronavirus, insulina, inhibidor de ciclina dependentia de quinasa 2A y E6 del virus del papiloma humano tipo 16.
- No es un modelo de chat ni soporta text-to-text en lenguaje natural: no hay generacion conversacional, tool calling ni modo de razonamiento.
- No soporta vision, audio ni agentes.
- Capacidades multilingues no aplicables: el dominio es secuencias de aminoacidos, no lenguaje humano.

## Casos de uso

- Anotacion funcional de secuencias desconocidas: dado un residuo enmascarado en una proteina sin caracterizar, el modelo devuelve distribuciones que orientan hibris funcionales y mutagenesis dirigida (la model card muestra predicciones con puntuaciones como 0,41 para L en la proteina prion).
- Prediccion de variantes y estudios de mutagenesis: evaluar la probabilidad de aminoacidos alternativos en una posicion permite priorizar mutantes para experimentos de laboratorio o interpretar variantes de significado incierto.
- Extraccion de embeddings para clasificacion y regresion: congelar el encoder y anadir cabezas ligeras para prediccion de localizacion celular, clases enzimaticas o afinidad de union.
- Recuperacion y busqueda semantica de proteinas: representar secuencias como vectores y construir indices para buscar homologos funcionales mas alla de la alineacion de secuencias.
- Investigacion en leyes de escalado: comparar el checkpoint de paso 750.000 con los estados de 250k, 500k y 1000k para estudiar convergencia de representaciones y eficiencia de datos.
- Validacion de implementaciones: como MultiMolecule ha verificado la equivalencia de representaciones intermedias con la implementacion oficial, el checkpoint sirve como referencia para probar pipelines de inferencia propios.
- Entrenamiento de modelos downstream con inicializacion desde ESMC-6B: usar los pesos como punto de partida para tareas especificas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos cualitativos de fill-mask con puntuaciones del widget, pero no tablas comparativas de MMLU, HumanEval, GSM8K ni metricas especificas de biologia (por ejemplo, perplexity o evaluaciones de estructura).

## Requisitos de hardware

- VRAM estimada en fp32: en torno a 25,4 GB solo para los pesos (6,35 B x 4 bytes), mas activaciones y memoria de contexto.
- VRAM estimada en fp16/bf16: en torno a 12,7 GB para pesos, con overhead variable segun longitud de secuencia y batch.
- GPU recomendadas: H100, A100 80 GB y, en menor medida, A100 40 GB para inferencia en precision reducida.
- En consumer GPU: un RTX 4090 (24 GB) puede cargar los pesos en bf16 con margen limitado; en cuantizacion de 8 o 4 bits podria caber tambien en tarjetas de 16-24 GB. No se dispone de cuantizaciones GGUF publicadas en la informacion proporcionada, por lo que llama.cpp y Ollama no estan verificados para este checkpoint.
- Opciones de despliegue: PyTorch con la libreria `multimolecule` o transformers adaptado; vLLM, TGI y llama.cpp no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles. Con 6,35 B de parametros y secuencias de proteinas tipicamente cortas, el compute es principalmente memory-bound en batch pequeno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-6b-step750k | 6,35 B | no disponible | MLM de proteinas | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-6b | 6 B (dato de la model card) | no disponible | MLM de proteinas | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-600m | 600 M | no disponible | MLM de proteinas | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-300m | 300 M | no disponible | MLM de proteinas | AGPL-3.0 | Hugging Face |
| biohub/ESMC-6B-step750k | 6,35 B | no disponible | MLM de proteinas | no disponible en la ficha | Hugging Face (modelo base) |

Los checkpoints de 300M y 600M a 1,5 millones de pasos tienen pesos distintos a los modelos listados, segun la model card. No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio restringido: solo opera sobre secuencias de proteinas; no es utilizable para texto en lenguaje natural.
- Es un checkpoint intermedio del estudio de escalado (paso 750.000), no necesariamente el mejor estado disponible; habra que comparar con esmc-6b y con los checkpoints 1000k.
- Riesgo de alucinacion en sentido biologico: las distribuciones MLM no garantizan validez estructural o funcional; las predicciones son hipotesis, no resultados experimentales.
- Los ejemplos de la model card incluyen predicciones poco concluyentes (por ejemplo, en Zaire ebolavirus, las tres etiquetas mas probables son `<null>`, `?` y `*`), lo que indica incertidumbre del modelo en ciertas regiones.
- Licencia AGPL-3.0: obliga a compartir el codigo modificado y puede tener implicaciones para uso comercial o despliegue como servicio; conviene revisar con el equipo legal antes de integrarlo en productos propietarios.
- No se documenta la longitud maxima de secuencia soportada; secuencias muy largas pueden requerir atencion eficiente o truncado.
- Model card escrita por MultiMolecule, no por el equipo que entreno ESMC; es una implementacion no oficial del modelo.
- No hay cuantizaciones ni recetas de despliegue optimizadas publicadas para este checkpoint, lo que complica su uso en entornos con poca VRAM.
- El repositorio ocupa 50,8 GB, lo que implica un coste de descarga y almacenamiento considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-6b-step750k
- Modelo base: https://huggingface.co/biohub/ESMC-6B-step750k
- Variante ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Variante ESMC-600M: https://huggingface.co/multimolecule/esmc-600m
- Variante ESMC-300M: https://huggingface.co/multimolecule/esmc-300m
- Checkpoint paso 250k: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint paso 500k: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint paso 1000k: https://huggingface.co/multimolecule/esmc-6b-step1000k
- Repositorio oficial de ESMC: https://github.com/Biohub/esm
- Articulo de referencia: https://doi.org/10.64898/2026.06.03.729735
