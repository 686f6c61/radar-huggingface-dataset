# Flogrammer/Mol-JEPA

## Resumen

Mol-JEPA es un modelo fundacional molecular multi-modal desarrollado por Flogrammer. Se basa en una arquitectura de predicción conjunta de embeddings (JEPA, Joint Embedding Predictive Architecture) y está entrenado sobre 5 millones de moléculas que abarcan distintas modalidades de representación química. El objetivo del modelo no es generar texto, sino producir embeddings moleculares densos que puedan reutilizarse como features en tareas downstream de aprendizaje automático molecular (predicción de propiedades, clasificación, regresión, etc.).

La innovación central es que Mol-JEPA se entrena prediciendo modalidades ausentes a partir de las presentes: en lugar de reconstruir la entrada, predice los embeddings latentes de las modalidades que faltan. Esta variante concreta utiliza 12 modalidades, no las 14 del artículo original, ya que los autores eliminaron CLOOME y ChemGPT porque en ocasiones degradaban el rendimiento. El modelo tiene 45.406.772 parámetros y una dimensión de embedding de 512.

Es relevante porque ofrece una alternativa a los modelos de lenguaje químico (tipo ChemGPT) y a los modelos contrastivos (tipo CLOOME) para obtener representaciones moleculares reutilizables, con licencia MIT y compatibilidad con la API `AutoModel` de Hugging Face. No es un modelo generativo de texto ni un chatbot: es un extractor de embeddings para química computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) multi-modal molecular, con código de modelado personalizado |
| Parametros totales | 45.406.772 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada es lista de SMILES, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo químico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Mol-JEPA sigue el paradigma JEPA: en lugar de reconstruir la entrada original, el modelo aprende a predecir los embeddings latentes de modalidades ausentes a partir de las modalidades observadas. El modelo procesa una lista de SMILES y devuelve tres salidas: las embeddings de modalidad predichas (forma `[batch, 12, 512]`), el token CLS global (`[batch, 512]`) y las embeddings latentes de modalidad de la penúltima capa (forma `[batch, 13, 512]`).

El entrenamiento se realizó sobre 5 millones de moléculas con múltiples modalidades de representación. La model card indica que esta variante usa 12 modalidades en lugar de las 14 del artículo, tras eliminar CLOOME y ChemGPT por empeorar el rendimiento en algunos casos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de embeddings). La dimensión de embedding es 512 y el número de modalidades es 12.

## Capacidades

- Generación de embeddings moleculares a partir de SMILES.
- Predicción de embeddings de modalidades ausentes (12 modalidades).
- Producción de un token CLS global como resumen vectorial de la molécula.
- Extracción de embeddings latentes de modalidad de la penúltima capa.
- Compatibilidad con la API `AutoModel` de Transformers mediante `trust_remote_code=True`.
- Uso directo como matriz de features para modelos tabulares downstream (recomendado TabICL).
- Combinación de embeddings multi-modales mediante un probe transformer para tareas downstream.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- Predicción de propiedades fisicoquímicas: usar el token CLS como matriz de features `[n_samples, 512]` y entrenar un regresor (por ejemplo TabICLRegressor) para predecir solubilidad, logP o toxicidad. Adecuado porque el CLS resume la molécula en un vector compacto y reutilizable.
- Cribado virtual de compuestos: generar embeddings de grandes librerías de SMILES por lotes (la model card recomienda procesar en chunks) y buscar similitud en el espacio latente para priorizar candidatos.
- Modelos de clasificación de actividad biológica: combinar las 12 embeddings de modalidad con un probe transformer de 2 capas y 4 cabezas para predecir actividad frente a dianas, aprovechando información específica de cada modalidad que el CLS podría perder.
- Aprendizaje por transferencia en química: usar los embeddings como inicialización o features congeladas en pipelines de ML donde el etiquetado es escaso, reduciendo la necesidad de entrenar desde cero.
- Búsqueda y agrupamiento de moléculas: indexar los vectores CLS en una base vectorial para clustering o recuperación de compuestos similares en catálogos internos.
- Feature engineering en pipelines de discovery: integrar `out.cls` como bloque de features en modelos tabulares existentes (XGBoost, TabICL) sin reentrenar el extractor.
- Análisis de modalidades faltantes: aprovechar la predicción de modalidades ausentes para tareas donde no se dispone de todas las representaciones de una molécula.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 45,4 M de parámetros; en fp32 ocupa aproximadamente 180 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre (RTX 3060, RTX 4090, A100, H100). Para lotes grandes de SMILES conviene más VRAM.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con suficiente VRAM para el tamaño de lote.
- Opciones de despliegue: carga vía `transformers` con `trust_remote_code=True`; requiere `torch`, `torch-geometric`, `rdkit`, `molfeat`, `safetensors` y `numpy`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles. La model card recomienda procesar en chunks para datasets grandes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mol-JEPA (este) | 45,4 M | no aplica | JEPA multi-modal molecular | MIT | Hugging Face |
| ChemGPT | no disponible | no aplica | LLM químico generativo | no disponible | no disponible |
| CLOOME | no disponible | no aplica | Contrastivo imagen-texto molecular | no disponible | no disponible |

Nota: la model card menciona ChemGPT y CLOOME como modalidades del entrenamiento original, no como alternativas comparables directamente; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto, código ni respuestas conversacionales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en producción.
- Dependencia de RDKit y torch-geometric para el preprocesado de SMILES; no es un pipeline puramente Transformers.
- Solo procesa SMILES válidos; entradas malformadas pueden provocar errores.
- No se documentan sesgos concretos, pero al entrenarse sobre 5 millones de moléculas puede heredar sesgos del dataset (cobertura química desigual).
- Riesgo de alucinación no aplica en sentido generativo, pero las predicciones de modalidades ausentes pueden ser imprecisas para química fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las licencias de las dependencias (RDKit, torch-geometric, molfeat).
- No hay variantes cuantizadas publicadas ni soporte documentado para servidores de inferencia estándar.
- La model card advierte que CLOOME y ChemGPT se eliminaron por degradar el rendimiento; los resultados pueden diferir del artículo original.

## Enlaces

- Hugging Face: https://huggingface.co/Flogrammer/Mol-JEPA
