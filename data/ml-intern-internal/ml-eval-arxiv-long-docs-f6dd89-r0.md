# ml-intern-internal/ml-eval-arxiv-long-docs-f6dd89-r0

## Resumen

`ml-intern-internal/ml-eval-arxiv-long-docs-f6dd89-r0` es un repositorio de Hugging Face que contiene un pipeline de ajuste fino (fine-tuning) listo para ejecutar, orientado a la clasificacion de articulos de arXiv en 11 categorias de materia a partir del texto completo del articulo. Lo publica la organizacion `ml-intern-internal` y se construye sobre el modelo base `microsoft/deberta-v3-base`, con `num_labels=11` y ajuste completo de todos los parametros.

Es relevante ahora porque ejemplifica un flujo de trabajo reproducible de evaluacion de modelos: la model card declara explicitamente que **los pesos no estan entrenados todavia** y que no se ha ejecutado ninguna corrida de entrenamiento, por lo que no existen metricas de precision medidas. El script `train.py` entrena el modelo, mide las metricas sobre el conjunto de test y sobrescribe la model card con los numeros reales y los pesos resultantes.

El diseno fija una ventana de entrada de 1024 tokens (el techo posicional de DeBERTa-v3), lo que implica que todos los documentos del dataset (mas de 4k tokens cada uno) se truncan a sus primeros ~1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3 base), ajuste completo para clasificacion de secuencias |
| Parametros totales | no disponible (el modelo base `microsoft/deberta-v3-base` tiene ~184M; el valor exacto de este repo no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (techo posicional de DeBERTa-v3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos no entrenados ni publicados; libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base` con ajuste completo (`full finetune`) y `num_labels=11`. El dataset es `ccdv/arxiv-classification`, configuracion `no_ref` (referencias eliminadas), con 28.400 ejemplos de entrenamiento, 2.500 de validacion y 2.500 de test. La entrada se limita a 1024 tokens; como todos los documentos del dataset superan los 4k tokens, en la practica se truncan a los primeros ~1024 tokens.

La configuracion de entrenamiento decidida (no ejecutada) es: 2 epocas, batch efectivo de 16 (8 × 2 de acumulacion), tasa de aprendizaje 2e-5, planificador lineal con warmup del 6 %, precision bf16 (se senala fp16 como caso conocido de NaN en DeBERTa-v3) y seleccion del mejor checkpoint por precision de validacion. Las metricas previstas son la precision de test global y la precision restringida a documentos cuya longitud tokenizada alcanza la ventana de 1024 tokens (el subconjunto expuesto a truncamiento). El hardware objetivo es una unica GPU de clase A10G (24 GB), con una duracion estimada de 2-3 horas.

## Capacidades

- Clasificacion de texto multietiqueta a nivel de documento en 11 categorias de materia de arXiv: `math.AC`, `cs.CV`, `cs.AI`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE`, `math.ST`.
- Procesamiento de texto cientifico en ingles (el dataset de arXiv es en ingles; el repo no declara idiomas soportados).
- Inferencia mediante la libreria `transformers` (pipeline `text-classification`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un clasificador, no un modelo generativo.
- El repositorio incluye un modo de comprobacion rapida (`SMOKE=1 python train.py`) con 256 documentos y ejecucion en CPU, sin publicacion.

## Casos de uso

- Enrutamiento de articulos cientificos: clasificar automaticamente envios a arXiv en una de las 11 categorias para asignarlos a revisores o secciones editoriales, aprovechando la ventana de 1024 tokens para una primera clasificacion rapida sobre el titulo, resumen e introduccion.
- Organizacion de bibliotecas academicas: etiquetar corpus de papers descargados para construir indices tematicos o filtros de busqueda; el modelo procesa el inicio del articulo, donde suelen aparecer las senales de materia.
- Triaje de alertas de investigacion: priorizar articulos nuevos por area (por ejemplo, separar `cs.AI` de `cs.CV` o `math.ST`) en un flujo diario de seguimiento de publicaciones.
- Evaluacion comparativa de modelos de clasificacion: el pipeline sirve como referencia reproducible para medir el efecto del truncamiento a 1024 tokens frente a alternativas de contexto largo (Longformer a 4096 tokens, ~6-8× mas computo).
- Clasificacion de documentos largos con evidencia temprana: articulos cuyo resumen y primeras secciones ya identifican la materia se clasifican con fiabilidad; util cuando la latencia y el coste importan mas que la precision en casos limite.
- Punto de partida para ajuste adicional: la model card ofrece un flujo para reentrenar el modelo sobre papers propios del usuario, reutilizando la configuracion de bf16, learning rate y epocas ya validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los pesos no estan entrenados y que ninguna cifra de precision ha sido medida; las metricas se generaran al ejecutar `train.py`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con el modelo base DeBERTa-v3 (~184M de parametros) en fp32 serian del orden de 0,7-1 GB, y menos en bf16/fp16, pero no se publica una medicion.
- GPU recomendadas: el entrenamiento esta disenado para una unica GPU de clase A10G (24 GB); no se indican GPU de inferencia concretas.
- Compatibilidad con GPU de consumo: no se especifica; el modo `SMOKE=1` (256 documentos) funciona en CPU sin problemas.
- Opciones de despliegue: `transformers` (pipeline `text-classification`) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la duracion estimada de entrenamiento es de 2-3 horas en A10G.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (DeBERTa-v3-base fine-tuned, arXiv 11 clases) | no disponible (~184M base) | 1024 tokens | No medido (pesos no entrenados) | MIT | Repo Hugging Face con pipeline, sin pesos |
| `microsoft/deberta-v3-base` (base) | ~184M | 1024 tokens | No es clasificador de arXiv; sin metricas en esta info | MIT | Hugging Face |
| Alternativa Longformer 4096 tokens (mencionada en la model card) | no disponible | 4096 tokens | No disponible | no disponible | No disponible; coste ~6-8× mayor |

No se dispone de datos de rendimiento de ninguno de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Los pesos no estan entrenados: el repositorio contiene un pipeline, no un modelo utilizable. Cualquier uso en produccion requiere ejecutar `train.py` primero.
- Truncamiento severo: el modelo nunca ve tokens mas alla de 1024, mientras que todos los documentos del dataset superan los 4k tokens. La precision medida sera una "precision sobre las dos primeras paginas"; en articulos cuya evidencia aparece mas tarde (resultados, pistas bibliograficas) la precision real sera menor.
- Sesgos conocidos: no disponibles. El dataset de arXiv puede sobrerrepresentar ciertas areas y estilos de escritura, pero no se documenta un analisis de sesgos.
- Riesgo de alucinacion: no aplica directamente al ser un clasificador, pero si existe riesgo de clasificacion erronea en documentos ambiguos o con materia mixta.
- Idiomas: el repo no declara idiomas soportados; el dataset de arXiv es en ingles.
- Licencia MIT: permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de licencia.
- Caveat de produccion: la configuracion usa bf16 porque fp16 es un caso conocido de NaN en DeBERTa-v3; deben respetarse los ajustes del script.
- El repositorio tiene 0 descargas y 0 likes, y su fecha de creacion es 2026-12-25, lo que indica que es un artefacto interno de evaluacion sin validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-f6dd89-r0
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Flujo de ajuste con ML Intern: https://hf.co/chat?mode=ml-intern
- Resultado de busqueda web sin relacion tecnica con el modelo (entrada "ML" de Wikipedia en frances): https://fr.wikipedia.org/wiki/ML
