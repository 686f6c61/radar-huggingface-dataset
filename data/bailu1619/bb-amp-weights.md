# BaiLu1619/bb-amp-weights

## Resumen

BaiLu1619/bb-amp-weights es un repositorio de pesos derivados de ESM-2 650M, un modelo de lenguajes de proteinas basado en transformer, ajustado (fine-tune) por el autor BaiLu1619 para dos tareas de regresion en el ambito de los peptidos antimicrobianos (AMP): la prediccion de la concentracion inhibitoria minima (MIC) frente a E. coli y la concentracion hemolitica 50 (HC50). El repositorio contiene checkpoint en formato PyTorch (.pt) organizados en versiones (v020, v023, v024), con variantes que incorporan caracteristicas de modificacion quimica ademas de la secuencia.

El modelo no es un LLM generativo: es un encoder de secuencias proteicas orientado a regresion numerica, por lo que su uso se limita a pipelines bioinformaticos de cribado de peptidos. El autor advierte explicitamente que las puntuaciones son salidas del modelo y no valores medidos de MIC o HC50, lo que subraya su caracter de herramienta de priorizacion y no de sustituto experimental.

Su relevancia radica en la creciente demanda de modelos de proteinas para el diseno y filtrado de candidatos antimicrobianos; ESM-2 650M es una base consolidada y ampliamente utilizada, y estos fine-tunes ofrecen checkpoints especificos para dos endpoints toxicológicos y de actividad relevantes en el desarrollo de antibioticos peptidicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ESM-2), fine-tune para regresion |
| Parametros totales | ~650 millones (modelo base ESM-2 650M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por la arquitectura ESM-2 de entrada de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias proteicas, no de lenguaje natural) |
| Licencia | other |
| Formato de pesos | PyTorch (.pt) |
| Tamano del repositorio | 10,4 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo parte de ESM-2 650M, un transformer encoder preentrenado con enmascaramiento de tokens sobre bases de datos de secuencias proteicas. Sobre esa base, el autor ha realizado fine-tunes supervisados para dos cabezas de regresion: prediccion de MIC en E. coli y prediccion de HC50. Los checkpoints se distribuyen en tres versiones (v020, v023, v024) y en dos modalidades: basada solo en secuencia y basada en secuencia mas caracteristicas de modificacion quimica del peptido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de regularizacion o validacion, ni sobre innovaciones tecnicas adicionales. El autor indica que se trata de un proyecto personal.

## Capacidades

- Regresion de MIC frente a E. coli a partir de la secuencia de un peptido.
- Regresion de HC50 (hemolisis) a partir de la secuencia de un peptido.
- Variantes que incorporan caracteristicas de modificacion quimica del peptido ademas de la secuencia.
- Representaciones de secuencias proteicas derivadas de ESM-2 650M, potencialmente reutilizables para otras tareas de regresion o clasificacion.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de capacidades multilingues en el sentido de lenguaje natural.

## Casos de uso

- Cribado virtual de bibliotecas de peptidos antimicrobianos: el checkpoint de MIC permite puntuar secuencias candidatas y priorizar las de menor MIC predicha antes de sintesis y ensayo experimental.
- Filtrado de toxicidad por hemolisis: el checkpoint de HC50 permite descartar peptidos con HC50 bajo (mayor riesgo hemolitico) en fases tempranas del diseno.
- Diseno iterativo de peptidos con modificaciones: las variantes con caracteristicas de modificacion permiten evaluar el efecto predicho de cambios quimicos sobre MIC y HC50 sin sintetizar cada variante.
- Integracion en pipelines de aprendizaje activo: las puntuaciones del modelo pueden guiar la seleccion de la siguiente ronda de experimentos en un bucle de diseno-sintesis-ensayo.
- Analisis comparativo de familias de peptidos: el modelo puede usarse para explorar tendencias de actividad y toxicidad dentro de una familia de secuencias relacionadas.
- Generacion de caracteristicas para modelos posteriores: los embeddings de ESM-2 650M y las salidas de regresion pueden servir como variables de entrada en modelos de clasificacion o de optimizacion multiobjetivo.
- Documentacion de referencia en proyectos de bioinformatica: los checkpoints versionados permiten reproducir experimentos de un proyecto personal con trazabilidad de versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 650 millones de parametros requiere aproximadamente 2,6 GB en precision FP32, unos 1,3 GB en FP16/BF16, mas memoria para activaciones y el tamano de lote; el repositorio completo ocupa 10,4 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en FP16 con lotes pequenos; GPU de datacenter como A100 o H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en GPUs como RTX 3060, RTX 4070 o RTX 4090 con cuantizacion o precision reducida.
- Opciones de despliegue: al ser checkpoints PyTorch de un encoder ESM-2, el despliegue tipico es mediante scripts de PyTorch o la libreria transformers de Hugging Face; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BaiLu1619/bb-amp-weights | ~650M | no disponible | Regresion MIC y HC50 de peptidos | other | Hugging Face |
| ESM-2 650M (base) | 650M | no disponible | Representaciones de proteinas | MIT (segun el modelo base) | Hugging Face |
| ESM-2 150M | 150M | no disponible | Representaciones de proteinas | MIT (segun el modelo base) | Hugging Face |
| ESM-2 3B | 3B | no disponible | Representaciones de proteinas | MIT (segun el modelo base) | Hugging Face |

La comparativa se limita al modelo base y a variantes de tamano de ESM-2; no se dispone de informacion sobre otros fine-tunes especificos de MIC y HC50 para comparar directamente.

## Limitaciones y advertencias

- Las salidas son predicciones del modelo y no valores medidos de MIC o HC50; no deben interpretarse como resultados experimentales.
- El autor califica el proyecto como personal, sin documentacion de validacion externa, metricas ni conjuntos de prueba.
- La licencia es "other" y no se especifican los terminos; es necesario consultar el repositorio antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos, dominio de aplicabilidad, distribucion de secuencias de entrenamiento ni riesgo de extrapolacion fuera de ese dominio.
- Al ser un modelo de regresion, no genera texto ni secuencias; no debe usarse como generador.
- No se indica soporte para cuantizacion ni para formatos GGUF u otros formatos de inferencia optimizada.
- El repositorio no incluye pipeline ni idiomas, lo que limita su integracion directa en frameworks estandar sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/BaiLu1619/bb-amp-weights
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
