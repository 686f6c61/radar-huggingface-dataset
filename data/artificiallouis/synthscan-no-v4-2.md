# artificiallouis/SYNTHSCAN-NO-v4.2

## Resumen

SYNTHSCAN-NO-v4.2 es un clasificador de texto para la deteccion de texto generado por IA en noruego (bokmal y nynorsk), desarrollado por el usuario artificiallouis y publicado en Hugging Face. Parte de un ajuste fino del encoder `FacebookAI/xlm-roberta-large`, con `intfloat/multilingual-e5-large` como segundo modelo de referencia en la ficha, y se distribuye en formato MLX y safetensors bajo una licencia de investigacion propia denominada synthscan-research.

El modelo resuelve una tarea concreta: distinguir texto humano de texto sintetico en las dos variantes escritas del noruego, un par de idiomas poco cubiertos por los detectores comerciales habituales, que suelen centrarse en ingles. Su relevancia actual es limitada pero especifica: se publica como artefacto de investigacion con acceso restringido (gated), cero descargas y cero likes en el momento de la consulta, lo que indica un lanzamiento muy reciente (creado el 24 de diciembre de 2026) sin validacion externa todavia.

Al tratarse de un modelo de clasificacion basado en un encoder de unos 560 millones de parametros, no genera texto: devuelve etiquetas o puntuaciones de probabilidad. El repositorio ocupa 2,3 GB, coherente con pesos en precision completa de un encoder large junto con los artefactos de MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) ajustado para clasificacion de texto |
| Parametros totales | No disponible de forma explicita; el modelo base XLM-RoBERTa large tiene aproximadamente 560 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (XLM-RoBERTa large soporta hasta 512 tokens como maximo arquitectonico) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Noruego bokmal (nb) y noruego nynorsk (nn) |
| Licencia | synthscan-research (licencia de investigacion personalizada, acceso restringido) |
| Formato de pesos | safetensors, MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de la familia XLM-RoBERTa en su variante large, reutilizado como base para una cabeza de clasificacion de texto (`text-classification`). El modelo base `FacebookAI/xlm-roberta-large` aporta representaciones multilingues preentrenadas con enmascarado de tokens sobre corpus multilingues; la ficha tambien referencia `intfloat/multilingual-e5-large`, lo que sugiere que el pipeline de entrenamiento o evaluacion pudo emplear embeddings de ese modelo, aunque no se detalla el papel exacto de cada uno.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset sintetico frente a humano, el uso de tecnicas de alineacion como RLHF o DPO (poco habituales en clasificadores) ni sobre innovaciones tecnicas concretas. La libreria declarada es MLX, el framework de Apple Silicon, lo que indica que los pesos estan preparados para ejecutarse en hardware Apple; el repositorio incluye tambien safetensors y metadatos de PyTorch.

## Capacidades

- Clasificacion binaria o por etiquetas de texto: distincion entre texto humano y texto generado por IA.
- Deteccion de texto sintetico en noruego bokmal y nynorsk.
- Inferencia sobre fragmentos de hasta 512 tokens (limite arquitectonico del encoder base).
- Ejecucion en Apple Silicon mediante MLX, ademas de carga estandar con safetensors.
- Salida de puntuaciones de probabilidad por clase, apta para umbralizacion en pipelines propios.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en plataformas noruegas: filtrar articulos, comentarios o reseñas sospechosas de haber sido generadas por IA antes de su publicacion, usando la puntuacion del clasificador como senal de revision humana.
- Verificacion academica: detectar posible uso de modelos generativos en trabajos entregados en noruego, integrando el modelo como paso previo a una revision manual del profesorado.
- Analisis de medios y fact-checking: marcar noticias o comunicados redactados automaticamente en medios en noruego para priorizar la verificacion editorial.
- Investigacion sobre deteccion de IA en lenguas de bajos recursos: servir como linea base reproducible para comparar detectores en bokmal y nynorsk, un par poco representado en la literatura.
- Curaduria de datasets: etiquetar y limpiar corpus noruegos que mezclan texto humano y sintetico antes de usarlos en entrenamiento de otros modelos.
- Monitorizacion de foros y redes: detectar campanas de spam o comentarios generados masivamente en noruego, con umbrales ajustables segun la tolerancia a falsos positivos.
- Auditoria de contenidos generados por IA en entornos editoriales: comprobar de forma retrospectiva si textos publicados se produjeron con asistencia generativa.
- Evaluacion comparativa de generadores: medir la detectabilidad de distintos modelos de lenguaje al generar texto en noruego, usando el clasificador como juez automatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,3 GB en disco, lo que corresponde a pesos en precision completa de un encoder large (aproximadamente 2,2 GB en float32). En float16 o bfloat16 la huella se reduce a unos 1,1-1,2 GB; en cuantizacion de 8 bits, en torno a 600 MB (estimaciones derivadas del tamano del modelo base, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre es suficiente para inferencia en precision completa; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas GPUs.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con mas de 2 GB de VRAM, incluida la gama RTX xx60 hacia arriba y GPUs integradas de Apple Silicon por su via MLX.
- Opciones de despliegue: MLX (libreria declarada, orientada a Apple Silicon), bibliotecas de PyTorch/transformers estandar para los pesos safetensors, o servidores de inferencia de clasificacion como TGI. No se indica soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponible. Para un encoder de 560 M de parametros se espera latencia del orden de milisegundos por documento en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.2 | ~560 M (base XLM-R large) | No disponible (512 max. del encoder) | Deteccion de texto IA | nb, nn | synthscan-research (gated) | Hugging Face, acceso restringido |
| XLM-RoBERTa large (base) | ~560 M | 512 | Representaciones multilingues | 100 idiomas | MIT | Hugging Face, abierto |
| Multilingual E5 large | ~560 M | 512 | Embeddings de texto | Multilingue | MIT | Hugging Face, abierto |
| Detectores de IA comerciales (p. ej. GPTZero, Originality.ai) | No disponible | No disponible | Deteccion de texto IA | Principalmente ingles | Propietaria | API de pago |

No se han identificado en la informacion disponible detectores open source especificos para noruego con los que comparar metricas; el modelo base XLM-RoBERTa large y multilingual-e5-large son las arquitecturas de referencia, no alternativas directas de la tarea.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia de investigacion personalizada (synthscan-research): las condiciones para uso comercial no estan detalladas en la informacion disponible y deben consultarse antes de cualquier despliegue en produccion.
- Sin validacion publicada: cero descargas y cero likes; no hay benchmarks, informes de evaluacion ni revisiones de terceros que respalden su precision.
- Riesgo de alucinacion no aplicable a la generacion, pero si riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente ante texto humano editado con asistencia de IA o texto generado con filtros deliberados.
- Cobertura linguistica limitada a bokmal y nynorsk; el rendimiento fuera de esos idiomas no esta documentado.
- Longitud de contexto limitada por la arquitectura del encoder (512 tokens como maximo); documentos largos requieren truncado o troceado con agregacion de decisiones.
- Sesgos desconocidos: al entrenarse sobre un dataset sintetico no publicado, puede heredar sesgos del modelo base y del corpus de generacion empleado.
- Dependencia del ecosistema MLX, mas orientado a Apple Silicon que a despliegues en GPU de servidor con otros frameworks.
- Al ser un lanzamiento de un autor individual sin trayectoria verificable en el repositorio, conviene tratarlo como prototipo de investigacion y no como componente critico de produccion.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.2
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo de referencia adicional: https://huggingface.co/intfloat/multilingual-e5-large
