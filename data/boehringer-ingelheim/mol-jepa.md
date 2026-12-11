# Boehringer-Ingelheim/Mol-JEPA

## Resumen

Mol-JEPA es un modelo fundacional molecular multimodal desarrollado por Boehringer-Ingelheim. Se basa en una arquitectura de predicción de embeddings conjuntos (JEPA, Joint Embedding Predictive Architecture) y está entrenado para predecir modalidades ausentes a partir de las disponibles, de modo que los embeddings resultantes sirven como representación reutilizable en tareas posteriores de aprendizaje automático molecular.

El modelo se entrenó sobre 5 millones de moléculas abarcando múltiples modalidades. Esta variante concreta utiliza 12 modalidades en lugar de las 14 descritas en el artículo de referencia, tras eliminar CLOOME y ChemGPT porque en ocasiones degradaban el rendimiento. Con 45.406.772 parámetros, una dimensión de embedding de 512 y un repositorio de solo 0,2 GB, es un modelo ligero pensado para generar características (features) más que para generación de texto.

Su relevancia radica en que ofrece una representación molecular lista para usar en pipelines de quimioinformática y descubrimiento de fármacos, con licencia MIT y compatibilidad con la API `AutoModel` de Hugging Face. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino cadenas SMILES.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) multimodal con codificador transformer |
| Parametros totales | 45.406.772 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre cadenas SMILES, no sobre tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo molecular, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo de modelado personalizado) |

## Arquitectura y entrenamiento

Mol-JEPA emplea una arquitectura de predicción de embeddings conjuntos: dado un conjunto de modalidades de entrada de una molécula, el modelo predice los embeddings de las modalidades ausentes en un espacio latente compartido. La salida incluye tres componentes: las predicciones de embeddings por modalidad (forma `[batch, 12, 512]`), el token CLS global (forma `[batch, 512]`) y los embeddings latentes de la penúltima capa (forma `[batch, 13, 512]`).

El entrenamiento se realizó sobre 5 millones de moléculas con múltiples modalidades. La variante publicada usa 12 modalidades tras descartar CLOOME y ChemGPT. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de este tipo). La innovación principal es el enfoque predictivo multimodal: en lugar de reconstruir entradas, predice representaciones latentes, lo que produce características más robustas para tareas posteriores.

## Capacidades

- Generación de embeddings moleculares a partir de listas de cadenas SMILES.
- Predicción de embeddings de modalidades ausentes (12 modalidades) a partir de las presentes.
- Producción de un token CLS global como resumen vectorial de la molécula.
- Exposición de embeddings latentes de la penúltima capa para sondas posteriores.
- Compatibilidad con la API `AutoModel` de Hugging Face mediante `trust_remote_code=True`.
- Integración con modelos tabulares fundacionales como TabICL para regresión downstream.
- Soporte para sondas transformer sobre el conjunto de embeddings multimodales.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Predicción de propiedades moleculares: extraer el token CLS y entrenar un regresor (por ejemplo, TabICLRegressor) para estimar solubilidad, toxicidad o actividad biológica a partir de un conjunto etiquetado.
- Cribado virtual: generar embeddings de grandes librerías de compuestos en lotes y usarlos para búsqueda por similitud o clustering, aprovechando la dimensión compacta de 512.
- Modelado QSAR: alimentar los embeddings multimodales predichos a una sonda transformer de dos capas para tareas de regresión o clasificación con datos limitados.
- Priorización de compuestos en descubrimiento de fármacos: usar las representaciones como características de entrada en modelos de ranking dentro de pipelines de Boehringer-Ingelheim y equipos externos.
- Aprendizaje por transferencia con pocas etiquetas: al ser un modelo fundacional preentrenado sobre 5 millones de moléculas, sirve como extractor de características cuando el dataset downstream es pequeño.
- Investigación en representaciones multimodales: estudiar cómo se combinan las 12 modalidades y evaluar la contribución de cada una mediante ablaciones sobre los embeddings predichos.
- Integración en pipelines de quimioinformática: conectar la generación de embeddings con RDKit y molfeat para flujos de preprocesamiento y análisis reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 45,4 millones de parámetros; en fp32 ocupa aproximadamente 180 MB de pesos, y en fp16 unos 90 MB, más overhead de activaciones y del código personalizado.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; la model card recomienda invocar el modelo por lotes (chunks) para datasets grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mol-JEPA | 45,4 M | no aplica | JEPA multimodal molecular | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un modelo molecular, no un modelo de lenguaje: no genera texto ni mantiene conversaciones.
- Solo procesa cadenas SMILES válidas; entradas malformadas o no químicas pueden producir embeddings sin sentido.
- Esta variante usa 12 modalidades en lugar de las 14 del artículo; los resultados pueden diferir de los publicados originalmente.
- Riesgo de alucinación en sentido químico: las predicciones de modalidades ausentes son estimaciones y no deben interpretarse como mediciones experimentales.
- No se documentan sesgos específicos, pero el entrenamiento sobre 5 millones de moléculas puede no representar espacios químicos poco frecuentes o novedosos.
- La licencia MIT permite uso comercial, pero el código personalizado requiere `trust_remote_code=True`, lo que implica ejecutar código del autor.
- No se especifican límites de contexto ni de idioma porque no aplican a este tipo de modelo.
- Para producción, conviene validar los embeddings downstream con datos propios antes de sustituir descriptores establecidos.

## Enlaces

- Hugging Face: https://huggingface.co/Boehringer-Ingelheim/Mol-JEPA
- Boehringer Ingelheim: https://www.boehringer-ingelheim.com/
- Boehringer Ingelheim Francia: https://www.boehringer-ingelheim.com/fr
- Empleo en Boehringer Ingelheim: https://jobs.boehringer-ingelheim.com/?locale=fr_FR
