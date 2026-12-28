# multimolecule/esmc-6b-step500k

## Resumen
ESMC-6B-step500k es un checkpoint intermedio de 6.350 millones de parametros del modelo de lenguaje de proteinas ESMC (ESM Cambrian) desarrollado por Biohub, en su version a 500.000 pasos de entrenamiento. Esta adaptacion corresponde a multimolecule, que ha implementado el modelo en su libreria `multimolecule` y lo distribuye en Hugging Face como una tarea `fill-mask` sobre secuencias de aminoacidos.

El modelo es un encoder-only que aprende representaciones de proteinas mediante enmascarado y prediccion de tokens de aminoacidos (MLM, Masked Language Modeling), entrenado de forma auto-supervisada sobre miles de millones de secuencias de proteinas procedentes de uniref, mgnify y jgi. La variante de 6B es la mayor de la familia ESMC publicada por Biohub, y este checkpoint concreto pertenece al estudio de escalado de ESMC.

Su relevancia reside en dos puntos: por un lado, la disponibilidad open source de un encoder de proteinas de escala de miles de millones de parametros para tareas de biologia computacional (representaciones, prediccion estructural, diseno); por otro, la licencia AGPL-3.0, que condiciona seriamente su uso en productos propietarios. El modelo no es una implementacion oficial de Biohub, sino un port verificado por MultiMolecule que replica las representaciones intermedias del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ESMC / ESM Cambrian) |
| Parametros totales | 6.351.866.917 (~6,35 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (el dominio es secuencias de proteinas; no es un modelo de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |

Informacion adicional de repositorio: tamano aproximado de 50,8 GB, libreria `multimolecule`, pipeline `fill-mask`, token de enmascarado `<mask>`, modelo base `biohub/ESMC-6B-step500k`.

## Arquitectura y entrenamiento
ESMC es un encoder-only tipo transformer con atencion bidireccional, disenado para modelar secuencias de proteinas como secuencias de tokens de aminoacidos. El objetivo de entrenamiento es Masked Language Modeling: se enmascaran posiciones de la secuencia (token `<mask>`) y el modelo predice el aminoacido original a partir del contexto bidireccional. Este checkpoint corresponde al paso 500.000 del estudio de escalado de ESMC a 6B, segun los datos de la model card.

El preentrenamiento es auto-supervisado sobre miles de millones de secuencias de proteinas de conjuntos como UniRef, MGnify y JGI. No se han detallado en la informacion disponible el numero exacto de tokens, la composicion del dataset, la longitud de contexto de entrenamiento, ni si hubo etapas de RLHF o DPO (el modelo es bio-molecular, por lo que tecnicas de preferencia humana no son aplicables en el sentido habitual). El port de MultiMolecule ha sido verificado por el equipo para reproducir las representaciones intermedias de la implementacion original.

## Capacidades
- Prediccion de tokens enmascarados en secuencias de aminoacidos (`fill-mask`), util para reconstruir residuos y analizar motivos.
- Extraccion de representaciones contextuales por residuo y por secuencia para tareas downstream de biologia estructural y funcional.
- Modelado de secuencias de proteinas de distintas especies y familias (ejemplos de la model card: proteina prio, interleucina 10, Ebola, SARS-CoV, insulina, CDKN2A, HPV E6).
- Razonamiento biologico implicito basado en contexto: la model card referencia el articulo "Language Modeling Materializes a World Model of Protein Biology", sugiriendo capacidad de representar principios biologicos.
- Soporte de `tool calling` y agentes: no aplica (no es un modelo de lenguaje de proposito general).
- Capacidades multilingues: no aplica; el dominio es el alfabeto de aminoacidos.

## Casos de uso
- Prediccion y reconstruccion de variantes en proteinas: dado un alineamiento o secuencia con un residuo enmascarado, el modelo devuelve una distribucion sobre aminoacidos que sirve para priorizar mutaciones candidatas o verificar anotaciones.
- Anotacion funcional a partir de representaciones: extraer embeddings de ESMC-6B y alimentar modelos ligeros (clasificadores, regresores) para predecir localizacion, familias o actividad enzimatica.
- Deteccion de regiones conservadas y motivos: las probabilidades de `fill-mask` a lo largo de la secuencia permiten localizar posiciones restringidas evolutivamente.
- Estimacion de impacto de mutaciones en estudios de variantes: comparar la probabilidad de la secuencia original con la de una variante en la posicion dada para priorizar variantes de significado incierto.
- Modelado de interacciones y representaciones para acoplamiento proteina-ligando: usar embeddings por residuo como entrada a modelos downstream de docking o prediccion de sitios de union.
- Investigacion de diseno de proteinas: generar candidatas y filtrar con el modelo eventos de plausibilidad biologica, como paso previo a validacion experimental.
- Analisis de patogenos y proteinas virales: los ejemplos de Ebola y SARS-CoV en la model card indican utilidad para analizar proteinas virales en contextos de respuesta a brotes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 25,4 GB solo para pesos (6,35 B x 4 bytes), mas activaciones y memoria del contexto.
- VRAM estimada en fp16/bf16: unos 12,7 GB para pesos, mas overhead de activaciones.
- VRAM estimada en cuantizacion 8 bits (si se dispone de una implementacion compatible): en torno a 6,5 GB de pesos; en 4 bits, unos 3,3 GB. No obstante, la model card no publica cuantizaciones oficiales, por lo que estos valores son estimaciones.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para bf16 en produccion; el modelo cabe en consumer GPU de 24 GB (RTX 4090) en bf16 solo si se gestiona con cuidado la longitud de secuencia y el batch.
- Opciones de despliegue: al ser un modelo de la libreria `multimolecule` sobre PyTorch, se puede servir con PyTorch estandar, TorchServe o integraciones que usen `transformers`/`multimolecule`; no se dispone de conversiones oficiales a GGUF, vLLM ni Ollama.
- Latencia y throughput estimados: no disponibles; dependen de longitud de secuencia, batch y hardware.
- Nota practica: el repo ocupa ~50,8 GB, lo que indica que pueden convivir varios ficheros de pesos; conviene planificar el almacenamiento en consecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-6b-step500k (este) | ~6,35 B | no disponible | Protein MLM (fill-mask) | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-6b | ~6 B | no disponible | Protein MLM (fill-mask) | AGPL-3.0 (segun repositorio) | Hugging Face |
| multimolecule/esmc-600m | ~600 M | no disponible | Protein MLM (fill-mask) | AGPL-3.0 (segun repositorio) | Hugging Face |
| multimolecule/esmc-300m | ~300 M | no disponible | Protein MLM (fill-mask) | AGPL-3.0 (segun repositorio) | Hugging Face |

Los modelos comparables directos son las otras variantes de la familia ESMC publicadas por MultiMolecule y Biohub; no se dispone en la informacion proporcionada de otros modelos de proteinas de escala equivalente (por ejemplo, ESM2 de Meta u otros encoders) con los que contrastar rendimiento.

## Limitaciones y advertencias
- Licencia AGPL-3.0: cualquier uso en productos o servicios en red puede obligar a publicar el codigo fuente bajo AGPL; revisar con asesoria legal antes de uso comercial.
- Es una implementacion no oficial de ESMC; aunque MultiMolecule ha verificado la equivalencia de representaciones intermedias, el mantenimiento y la garantia dependen de dicho equipo.
- Riesgo de alucinacion: como modelo de `fill-mask`, produce distribuciones de probabilidad sobre aminoacidos que pueden no corresponder a proteina real; no debe usarse como oraculo de verdad biologica sin validacion experimental.
- Sesgos: el entrenamiento sobre UniRef, MGnify y JGI concede mayor peso a organismos y familias sobre-representadas en las bases de datos; proteinas raras o de organismos poco secuenciados pueden estar peor modeladas.
- Idioma/dominio: no es un modelo de lenguaje natural; no entiende texto libre ni instrucciones, por lo que no es adecuado para tareas de NLP general.
- Informacion incompleta: no se detallan longitud de contexto, esquemas de cuantizacion ni datos de rendimiento en la informacion disponible; elegir este checkpoint sin evaluar la variante final (por ejemplo `multimolecule/esmc-6b`) puede ser suboptimo.
- Es un checkpoint intermedio (paso 500k) de un estudio de escalado; su rendimiento puede ser inferior al del checkpoint final de la familia.
- Almacenamiento: ~50,8 GB de repositorio; considerar el coste de almacenamiento y descarga.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-6b-step500k
- Modelo base: https://huggingface.co/biohub/ESMC-6B-step500k
- Variante final 6B: https://huggingface.co/multimolecule/esmc-6b
- Variante 600M: https://huggingface.co/multimolecule/esmc-600m
- Variante 300M: https://huggingface.co/multimolecule/esmc-300m
- Checkpoint 250k: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint 750k: https://huggingface.co/multimolecule/esmc-6b-step750k
- Checkpoint 1000k: https://huggingface.co/multimolecule/esmc-6b-step1000k
- Repositorio oficial ESMC: https://github.com/Biohub/esm
- Articulo de referencia: https://doi.org/10.64898/2026.06.03.729735
