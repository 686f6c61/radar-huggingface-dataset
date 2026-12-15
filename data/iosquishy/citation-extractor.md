# ioSquishy/citation-extractor

## Resumen

citation-extractor es un modelo publicado por el usuario ioSquishy en Hugging Face, orientado por su nombre y etiquetas a la extraccion de citas bibliograficas. Esta construido sobre arquitectura ModernBERT, un transformer encoder de la familia BERT con mejoras en eficiencia y longitud de contexto, y cuenta con 16.863.746 parametros totales segun los metadatos del Hub. El repositorio ocupa 0,1 GB y los pesos se distribuyen en formato safetensors.

El modelo se publica bajo licencia ODC-BY (Open Data Commons Attribution License), lo que permite uso y redistribucion con atribucion. No obstante, la model card no aporta informacion sobre datos de entrenamiento, rendimiento, idiomas o casos de uso, y el repositorio no registra descargas ni interacciones en el momento de la consulta. Su relevancia actual es limitada por la ausencia de documentacion y evaluacion publicadas, aunque la tarea de extraccion de citas es de interes practico en pipelines academicos y de gestion bibliografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 16.863.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | ODC-BY |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea ModernBERT, una evolucion de la arquitectura BERT que incorpora mejoras como atencion con rotacion posicional (RoPE), capas de atencion alternadas local/global y un diseno optimizado para eficiencia en GPU. Al tratarse de un encoder de 16,8 millones de parametros, es coherente con una variante pequena de ModernBERT destinada a tareas de clasificacion o etiquetado de secuencias, como la identificacion de referencias bibliograficas dentro de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste fino supervisado o preferencias (RLHF/DPO), ni sobre innovaciones tecnicas especificas aplicadas por el autor. La model card no documenta el proceso de entrenamiento.

## Capacidades

- Extraccion de citas bibliograficas (inferida del nombre del modelo; no documentada en la model card).
- Procesamiento de texto mediante encoder bidireccional (ModernBERT).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes o razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking mode, audio, etc.).

## Casos de uso

- Extraccion de referencias en articulos academicos: el modelo podria emplearse para identificar y aislar citas bibliograficas dentro de documentos PDF convertidos a texto, facilitando la construccion de bases de datos de referencias.
- Gestion bibliografica automatizada: integrado en herramientas tipo gestor de referencias, permitiria detectar citas en manuscritos y normalizarlas antes de su exportacion a formatos BibTeX o RIS.
- Enriquecimiento de repositorios documentales: en pipelines de digitalizacion de archivos, el modelo podria etiquetar fragmentos que contienen citas para su posterior indexacion y busqueda.
- Analisis de redes de citacion: al extraer citas de forma estructurada, se podria alimentar un grafo de citas para estudios bibliometricos.
- Control de calidad editorial: revision automatica de manuscritos para verificar la presencia y formato de citas antes de la publicacion.
- Preprocesado para sistemas RAG academicos: separar citas del cuerpo del texto para mejorar la recuperacion y el grounding en asistentes de investigacion.

En todos los casos, al no existir documentacion ni evaluacion publicadas, el uso en produccion requeriria validacion propia por parte del equipo adoptante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 16,8 millones de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 67 MB de pesos, y en fp16 unos 34 MB; el consumo real dependera del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren aceleradores de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: al ser un modelo basado en ModernBERT con pesos safetensors, es compatible con la libreria Transformers de Hugging Face; para despliegue en produccion podrian usarse TGI, vLLM (si soporta la arquitectura) o inferencia directa con PyTorch. No se documenta soporte de GGUF ni de llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| citation-extractor (ioSquishy) | 16,86 M | no disponible | ODC-BY | Hugging Face |
| ModernBERT-base | ~149 M | hasta 8192 tokens (segun documentacion publica de ModernBERT) | Apache 2.0 | Hugging Face |
| BERT-base-uncased | ~110 M | 512 tokens | Apache 2.0 | Hugging Face |

La comparativa se ofrece a nivel de arquitectura base; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no haber informacion sobre el dataset de entrenamiento, no es posible evaluar sesgos.
- Riesgo de alucinacion: al ser un encoder de clasificacion/etiquetado, el riesgo de generacion de texto inventado es bajo, pero la precision de la extraccion de citas no esta medida.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la longitud maxima de secuencia soportada y los idiomas cubiertos.
- Restricciones de licencia: ODC-BY exige atribucion; permite uso comercial con atribucion, pero conviene revisar los terminos exactos de la licencia para el caso de uso concreto.
- Caveats para produccion: el repositorio no registra descargas ni likes, la model card carece de documentacion tecnica y no hay evaluacion publicada; se recomienda validar el modelo con datos propios antes de adoptarlo.
- No se documenta el pipeline de la tarea en el Hub, lo que dificulta su uso directo con la API de inferencia de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ioSquishy/citation-extractor
