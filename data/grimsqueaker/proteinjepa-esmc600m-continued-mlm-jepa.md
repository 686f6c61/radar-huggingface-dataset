# GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-JEPA

## Resumen

ProteinJEPA-ESMC600M-continued-MLM-JEPA es un modelo de lenguaje de proteinas derivado de ESM-C 600M (Synthyra/ESMplusplus_large) mediante preentrenamiento continuado sobre UniRef50 durante 71.000 actualizaciones. Lo publica el usuario GrimSqueaker y combina dos objetivos de entrenamiento: modelado de lenguaje enmascarado (MLM) sobre el 15 % de las posiciones y prediccion en el espacio latente (JEPA), donde la capa final predice el estado oculto de la capa 18 de un profesor de 36 capas que observa la secuencia sin enmascarar.

El modelo tiene 575 millones de parametros y una dimension de embedding de 1.152 por residuo. Su relevancia radica en que el objetivo JEPA mejora el rendimiento frente a un entrenamiento solo con MLM a coste computacional equivalente: supera al modelo MLM-only en 14 de 19 tareas evaluadas, con un recall@1 de 30,4 % frente a 26,7 % en SCOPe-40.

Se distribuye en formato safetensors con codigo personalizado (ESM++), licencia mixta que incluye un aviso no comercial de Cambrian, y se usa principalmente para extraer embeddings de proteinas y para tareas de relleno de mascaras (fill-mask).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM++ (ESM-C 600M) con objetivo MLM + JEPA |
| Parametros totales | 575.036.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | mixed-upstream (MIT upstream + aviso no comercial de Cambrian) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ESM-C 600M (ESM++), un transformer de 36 capas con embeddings de 1.152 dimensiones por residuo. El preentrenamiento continuado se realizo sobre UniRef50 durante 71.000 actualizaciones (semilla 43). El objetivo MLM enmascara aminoacidos en el 15 % de las posiciones y predice el token original. Adicionalmente, el objetivo JEPA hace que la capa final del estudiante prediga el estado oculto de la capa 18 de un profesor de 36 capas que procesa la secuencia completa sin enmascarar y cuyos pesos siguen una media movil del modelo estudiante.

El coste de entrenamiento fue de 35,5 horas-GPU B300 para la variante JEPA frente a 35,8 horas-GPU B300 de la variante solo MLM, es decir, practicamente identico. La innovacion principal es el uso de prediccion en espacio latente (JEPA) como señal auxiliar en modelos de lenguaje de proteinas, lo que aporta informacion estructural y contextual sin requerir etiquetas.

## Capacidades

- Prediccion de aminoacidos enmascarados (fill-mask) sobre secuencias de proteinas.
- Extraccion de embeddings por residuo (1.152 dimensiones) y agregacion a nivel de proteina mediante promedio.
- Representaciones de proteinas utiles para tareas downstream de recuperacion, clasificacion y similitud estructural.
- Aprendizaje de representacion sensible a estructura gracias al objetivo JEPA (mejora en recall@1 sobre SCOPe-40).
- Compatibilidad con la libreria Transformers (probado con Transformers 5.5.0) mediante `trust_remote_code`.
- No dispone de soporte de tool calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Recuperacion de proteinas homologas: usar los embeddings agregados por proteina para busqueda por similitud vectorial y recuperar candidatos estructuralmente relacionados, aprovechando la mejora del objetivo JEPA en tareas de recall.
- Anotacion funcional por transferencia: clasificar proteinas no caracterizadas comparando sus embeddings con los de proteinas anotadas en bases de datos como UniProt o SCOPe.
- Prediccion de efectos de mutacion: enmascarar posiciones concretas con fill-mask y comparar la probabilidad de aminoacidos alternativos para priorizar mutaciones experimentales.
- Filtrado de proteinas disenadas: puntuar secuencias generadas por modelos inversos de plegado midiendo su similitud en el espacio de embeddings frente a proteinas naturales.
- Agrupamiento y deduplicacion de secuencias: generar embeddings a nivel de proteina para clustering de grandes conjuntos metagenomicos y reducir redundancia antes de analisis posteriores.
- Extraccion de caracteristicas para modelos downstream: usar las representaciones de residuo como entrada congelada para clasificadores ligeros de localizacion subcelular, union a ligandos o solubilidad.
- Relleno de huecos en alineamientos: emplear la cabeza MLM para completar regiones faltantes o ambiguas en secuencias parciales.

## Benchmarks y rendimiento

Los datos disponibles comparan este checkpoint con la variante entrenada solo con MLM a coste computacional equivalente:

| Metrica | ProteinJEPA (MLM + JEPA) | MLM solo (compute-matched) |
|---|---|---|
| Tareas ganadas | 14 de 19 | 5 de 19 |
| SCOPe-40 recall@1 | 30,4 % | 26,7 % |
| Horas-GPU B300 | 35,5 | 35,8 |

No se han publicado resultados detallados por tarea (MMLU, HumanEval, GSM8K y similares no aplican a este dominio) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,3 GB solo de pesos, mas activaciones; en bf16/fp16 alrededor de 1,15 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precision reducida; A100, H100 o B300 para entrenamiento o inferencia por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores con precision bf16/fp16.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `attn_implementation="eager"` (configuracion verificada por el autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinJEPA-ESMC600M-continued-MLM-JEPA | 575 M | no disponible | MLM + JEPA | mixed-upstream (MIT + no comercial Cambrian) | Hugging Face |
| ESM-C 600M (Synthyra/ESMplusplus_large) | ~600 M | no disponible | MLM | MIT | Hugging Face |
| ProteinJEPA MLM-only (compute-matched) | 575 M | no disponible | MLM | mixed-upstream | Hugging Face |
| ESM-2 650M | ~650 M | no disponible | MLM | MIT | Hugging Face |

La comparativa con ESM-2 650M se incluye como referencia de la familia ESM; no se dispone de resultados de benchmarks directos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia mixta: incluye un aviso no comercial de Cambrian ademas de la licencia MIT upstream; es necesario revisar NOTICE.txt antes de cualquier uso comercial.
- Requiere `trust_remote_code=True` y ejecucion de codigo personalizado (ESM++), lo que implica auditar el codigo antes de desplegar en produccion.
- Modelo especializado en secuencias de proteinas; no es un modelo de lenguaje natural y no ofrece capacidades conversacionales ni multilingues.
- La longitud de contexto no esta documentada, lo que limita planificar el procesamiento de proteinas muy largas.
- Riesgo de alucinacion en el sentido de predicciones de aminoacidos plausibles pero incorrectas en regiones poco representadas en UniRef50.
- Sesgos derivados de UniRef50: infrarepresentacion de proteinas raras, de dominios taxonomicos poco muestreados y de secuencias no naturales.
- No se documentan resultados de benchmarks independientes ni evaluaciones de terceros.
- El checkpoint esta fijado a una revision concreta (`cc07d0b325a5588d63f3ba1061746ca67123aa1f`); usar otra revision puede cambiar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-JEPA
- Modelo base (ESM++ large): https://huggingface.co/Synthyra/ESMplusplus_large
- Variante MLM-only: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-only-compute-matched
- Coleccion ProteinJEPA: https://huggingface.co/collections/GrimSqueaker/proteinjepa-6b2a6a8332507f1fad7f201d
- Paper ICLR 2027: https://openreview.net/forum?id=Y5mutDGK8R
- Preprint arXiv: https://arxiv.org/abs/2605.07554
- Licencia MIT: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-JEPA/blob/main/LICENSE
- Aviso Cambrian: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-JEPA/blob/main/NOTICE.txt
