# Asimo/hnet-smiles

## Resumen

hnet-smiles es una familia de ocho modelos byte-level basados en la arquitectura H-Net (Hwang, Wang, Gu, arXiv:2507.07955) entrenados sobre representaciones SMILES de moleculas. El autor, Asimo, los publica como pesos PyTorch en formato safetensors bajo licencia MIT. No es un modelo de lenguaje general: es un conjunto de modelos quimicos pequenos, de entre 19,5 y 32,9 millones de parametros, disenados para estudiar como el objetivo de entrenamiento moldea la tokenizacion aprendida de una molecula.

El interes tecnico reside en que los ocho modelos comparten arquitectura y dataset (90,9 millones de SMILES canonicos sin estereoquimica) pero difieren en la funcion de perdida: prediccion del siguiente byte, prediccion de huella Morgan de 2.048 bits, regresion de 185 descriptores RDKit o enmascarado de fragmentos. El resultado es que cada modelo segmenta las moleculas de forma distinta, lo que permite analizar empiricamente la relacion entre objetivo, tokenizacion y rendimiento en tareas quimicas.

Son modelos de investigacion, no de produccion: el propio autor advierte que son pequenos, que cubren una sola notacion (SMILES canonico) y que las capas externas son Transformer donde el paper original usa Mamba-2. No hay pipeline declarado en Hugging Face ni datos de idiomas, porque no procesan lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net byte-level en dos etapas (bytes a piezas a grupos, stacks Transformer, enrutador coseno) |
| Parametros totales | 19.555.520 a 32.901.248 segun variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural; entrada en SMILES canonico) |
| Licencia | MIT |
| Formato de pesos | safetensors (con config.json por carpeta) |

Desglose por variante:

| Carpeta | Objetivo | Parametros | Metrica held-out |
|---|---|---|---|
| next-byte-30m | siguiente byte, causal | 30.342.784 | 0,7681 bits por byte |
| fingerprint-30m | huella Morgan 2.048 bits (radio 3) | 32.901.248 | Tanimoto 0,831 |
| descriptors-30m | 185 descriptores RDKit | 30.991.673 | R² 0,998 |
| masked-fragments-30m | relleno de bytes enmascarados (25-45%) | 30.342.784 | 92,8% de bytes enmascarados al 35% |
| next-byte-20m | siguiente byte, causal | 19.555.520 | 0,7681 bits por byte |
| fingerprint-20m | huella Morgan (cabeza sobre una posicion) | 22.245.184 | Tanimoto 0,832 |
| descriptors-20m | 185 descriptores RDKit (cabeza sobre una posicion) | 20.335.609 | R² 0,998 |
| masked-fragments-20m | relleno de bytes enmascarados | 19.555.520 | 93,2% de bytes enmascarados al 35% |

## Arquitectura y entrenamiento

Cada modelo implementa una H-Net en dos etapas: primero agrupa bytes en piezas y despues piezas en grupos, con stacks Transformer en las capas externas y un enrutador coseno que decide la segmentacion. La entrada son bytes crudos con simbolos BOS, EOS, PAD y MASK (vocabulario de 260). La ronda de 30M usa anchos 256/384/512, optimizador AdamW y 3 epocas (101.289 pasos); la de 20M usa anchos 256/320/384, optimizador Muon y 5 epocas (168.815 pasos). En la ronda de 30M las cabezas de huella y descriptores leen la media y el maximo sobre los bytes; en la de 20M leen una unica posicion.

El dataset son 90.955.563 SMILES canonicos sin estereoquimica: PubChem (89,8M filas), COCONUT, ChEBI, LIPID MAPS y estructuras de librerias espectrales publicas, con 50.000 filas reservadas como held-out. No se documenta RLHF ni DPO; el entrenamiento es puramente supervisado sobre los cuatro objetivos. La innovacion destacable es el analisis de segmentacion aprendida: sobre 50.000 moleculas held-out, next-byte-30m produce 2,75 bytes por pieza y 8.620 piezas distintas, mientras masked-fragments-30m produce 4,33 bytes por pieza y 14.928 piezas, con una preferencia por enlaces BRICS de +0,38 frente a -0,04 del modelo causal.

## Capacidades

- Prediccion del siguiente byte sobre secuencias SMILES (next-byte).
- Prediccion de huella molecular Morgan de 2.048 bits con radio 3 (fingerprint).
- Regresion de 185 descriptores RDKit con R² de 0,998 en held-out (descriptors).
- Relleno de bytes enmascarados, con fragmentos completos priorizados, al 92-93% de acierto a tasa de enmascarado del 35% (masked-fragments).
- Segmentacion de moleculas en piezas y grupos mediante el enrutador coseno, expuesta en las salidas `r["b"]`, `r["bg"]` y `r["main"]`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; solo SMILES canonico.
- Capacidades especiales: ninguna de tipo thinking mode, vision o audio.

## Casos de uso

- Filtrado y validacion de SMILES en pipelines de quimioinformatica: los modelos next-byte permiten puntuar la probabilidad de una secuencia SMILES byte a byte (0,7681 bits por byte en held-out) para detectar cadenas malformadas o improbables antes de pasarlas a RDKit.
- Busqueda de similitud molecular aproximada: la variante fingerprint predice la huella Morgan de 2.048 bits directamente desde la cadena, con Tanimoto de 0,83 en held-out, lo que permite precalcular similitudes sin ejecutar RDKit en cada consulta.
- Prediccion rapida de propiedades: los modelos descriptors estiman 185 descriptores RDKit con R² de 0,998, utiles como aproximacion en cribados masivos donde el calculo completo de descriptores es el cuello de botella.
- Completado de moleculas parciales: la variante masked-fragments rellena huecos en una cadena SMILES con un 92-93% de acierto a tasa del 35%, aplicable a tareas de reconstruccion de estructuras incompletas o generacion condicionada por fragmentos.
- Investigacion sobre tokenizacion aprendida: los ocho modelos permiten comparar como distintos objetivos producen segmentaciones distintas (2,59 a 4,33 bytes por pieza) sobre el mismo corpus, un caso de estudio reproducible para quien investigue tokenizers quimicos.
- Extraccion de subestructuras: la salida de segmentacion (`split` sobre `r["b"]`) descompone una molecula en piezas como `['CC(C)', 'S(=O)(=O)', 'CC', 'Sc', '1cccc', '(C(=O)O', ')c1']`, util para analisis de fragmentos o features en modelos posteriores.
- Prototipado docente: con 20-33M de parametros y licencia MIT, sirven para ensenar arquitecturas byte-level y H-Net en cursos de machine learning aplicado a quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas documentadas son las de held-out por variante (bits por byte, Tanimoto, R² y porcentaje de bytes enmascarados recuperados), recogidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para cualquier variante (maximo 32,9M de parametros, unos 132 MB de pesos); el repo completo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1-2 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el autor distribuye codigo PyTorch propio (`model.load` y `data.encode` desde el repositorio de GitHub); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (H-Nets byte-level sobre SMILES) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelos pequenos (19,5-32,9M de parametros) con capacidad limitada frente a modelos quimicos de mayor escala.
- Cubren una sola notacion: SMILES canonico sin estereoquimica; no procesan InChI, SDF ni lenguaje natural.
- Las capas externas son Transformer donde el paper original de H-Net usa Mamba-2, por lo que no reproducen exactamente la arquitectura de referencia.
- Las moleculas de benchmark no se eliminaron del pretraining, aunque el autor afirma que ninguna etiqueta de benchmark estaba en el corpus; conviene tratar las metricas held-out con cautela.
- Riesgo de alucinacion: en next-byte y masked-fragments el modelo puede generar secuencias SMILES sintacticamente plausibles pero quimicamente invalidas; requiere validacion con RDKit.
- Sesgos de datos: el corpus esta dominado por PubChem (89,8M de 90,9M filas), lo que puede infrarepresentar quimica de nicho.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; es un artefacto de investigacion.
- Sin pipeline declarado en Hugging Face, sin datos de idiomas y con cero descargas y likes en el momento de la consulta: ecosistema minimo y sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asimo/hnet-smiles
- Codigo: https://github.com/DrHB/hnet-smiles
- Post del autor: https://drhb.github.io/blog/posts/learned-cuts/
- Paper H-Net: https://arxiv.org/abs/2507.07955
