# ManiShekhar/mini-clm

## Resumen

Mini CLM es un modelo de ranking de respuestas y acciones construido sobre el backbone congelado Qwen/Qwen3-0.6B. Lo desarrolla ManiShekhar y se publica en Hugging Face bajo el identificador ManiShekhar/mini-clm. No es un modelo generativo al uso: su funcion es puntuar un conjunto de opciones candidatas para una situacion o pregunta dada y devolver una distribucion de probabilidad softmax sobre esas opciones, en el mismo orden de entrada. Resuelve el problema de la seleccion entre alternativas (respuestas de QA, acciones de agente) sin necesidad de generar texto libre.

Tecnicamente, el modelo mantiene el transformer de Qwen3-0.6B como extractor de caracteristicas congelado y anade dos cabezas entrenadas: una cabeza de estado que adapta el vector de la situacion y una cabeza de accion que adapta el vector de cada opcion. La etapa final, denominada independent, combina siete senales en una puntuacion unica por opcion. El conjunto suma 600.515.598 parametros y ocupa 1,2 GB en el repositorio.

Su relevancia actual radica en que implementa de forma independiente la idea de scoring de *Contrastive Language Models* (Kwok et al., 2026) sobre un modelo pequeno, lo que permite desplegar un discriminador de opciones ligero para tareas de decision y evaluacion de respuestas. El pipeline declarado en Hugging Face es feature-extraction, no text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) con backbone congelado y cabezas de estado/accion (MLP residual, ancho 1024) |
| Parametros totales | 600.515.598 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, uso recomendado en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors) con codigo custom en modeling_mini_clm.py |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen3-0.6B, cuyos pesos se incluyen congelados en el repositorio. Sobre las representaciones del backbone se aplican dos cabezas: una cabeza de estado que procesa el vector de la situacion (pooling mean+last) y una cabeza de accion que procesa cada vector de opcion (pooling mean), ambas con centrado activado y proyecciones de tipo MLP residual de ancho 1024 (residual-v1). La etapa independent combina siete senales en una puntuacion por opcion y aplica softmax sobre las opciones suministradas.

El entrenamiento se desarrollo en tres etapas. La etapa pre aprendio a emparejar preguntas y respuestas con Nemotron-CC Diverse-QA y SQuAD 1.1. La etapa mid introdujo respuestas incorrectas mas dificiles para discriminar entre opciones plausibles. La etapa post mezclo decisiones de agente de neulab/adp-v2 con ejemplos de QA. Los pesos de scoring del modelo final se ajustaron sobre ejemplos etiquetados de benchmarks, con un conjunto de seleccion separado para elegir la regularizacion. La receta esta identificada con el id 0cfbbf90.

## Capacidades

- Ranking y puntuacion de opciones candidatas para una situacion dada, devolviendo una probabilidad por opcion en el orden de entrada.
- Procesamiento por lotes de multiples situaciones y conjuntos de opciones mediante rank_many.
- Evaluacion de respuestas de QA (etapas pre y mid entrenadas con SQuAD 1.1 y Nemotron-CC Diverse-QA).
- Puntuacion de acciones de agente (entrenamiento con neulab/adp-v2).
- Extraccion de caracteristicas: el modelo expone el Qwen3Model subyacente, de modo que model(input_ids=...) devuelve los estados ocultos de Qwen.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso por si mismo.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Seleccion de respuestas en sistemas de QA: dado un pasaje y una pregunta, el modelo puntua varias respuestas candidatas y permite elegir la mas probable; encaja porque fue entrenado explicitamente con SQuAD 1.1 y Nemotron-CC Diverse-QA.
- Reranking en pipelines de recuperacion: usar el modelo como segunda fase que reordena documentos o respuestas recuperadas por un buscador, aprovechando su salida softmax sobre opciones.
- Evaluacion automatica de respuestas generadas: puntuar la salida de un LLM generativo frente a distractores para medir la plausibilidad relativa de cada candidata.
- Decision de acciones en agentes: con las opciones de accion disponibles, el modelo asigna probabilidades a cada una; es adecuado por su entrenamiento con decisiones de agente de neulab/adp-v2.
- Filtrado de contenido en produccion: descartar opciones de baja probabilidad antes de pasarlas a un modelo mayor, reduciendo coste computacional.
- Clasificacion por similitud contrastiva: reutilizar las representaciones del backbone y las cabezas para tareas de emparejamiento texto-texto en dominios cercanos a los de entrenamiento.
- Prototipado de investigacion sobre scoring contrastivo: al implementar de forma independiente la idea de *Contrastive Language Models*, sirve como referencia reproducible para experimentos.

## Benchmarks y rendimiento

Resultados de precision publicados en la model card (conjunto independent, 1.000 preguntas por benchmark):

| Benchmark | Preguntas | Precision (independent) |
|---|---:|---:|
| race | 1.000 | 36,2 % |
| boolq | 1.000 | 67,4 % |
| arc-easy | 1.000 | 49,1 % |
| arc-challenge | 1.000 | 26,8 % |
| csqa | 1.000 | 38,4 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,2 GB en bfloat16; con overhead de activaciones y cabezas, un presupuesto de 2-4 GB de VRAM es suficiente en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor recomienda GPU y el ejemplo usa CUDA con bfloat16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: transformers con trust_remote_code=True (requerido para cargar modeling_mini_clm.py); el tag text-embeddings-inference y endpoints_compatible sugiere compatibilidad con TEI, aunque no se detalla en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini CLM (ManiShekhar) | 600,5 M | no disponible | Ranking de opciones / scoring | no disponible | Hugging Face |
| Qwen/Qwen3-0.6B (base) | ~600 M | no disponible | Generacion de texto | no disponible en la informacion | Hugging Face |
| Alternativas de ranking contrastivo | no disponible | no disponible | Scoring de opciones | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las probabilidades describen preferencias relativas entre las opciones suministradas y no estan calibradas.
- La aritmetica, el razonamiento multi-paso y las acciones fuera de los dominios de entrenamiento pueden recibir rankings erroneos con alta confianza.
- El modelo espera situaciones escritas como en el entrenamiento: primero un pasaje (si existe) y despues "Question: ...". Las preguntas sin contexto estan fuera de distribucion y puntuan peor.
- Requiere trust_remote_code=True, lo que ejecuta modeling_mini_clm.py del repositorio; el autor recomienda revisarlo antes de usarlo.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles.
- No es un modelo generativo; no debe usarse para producir texto, tool calling ni razonamiento autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/ManiShekhar/mini-clm
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper de referencia: *Contrastive Language Models* (Kwok et al., 2026), citado en la model card; enlace no disponible.
- Dataset de decisiones de agente: neulab/adp-v2 (referenciado en la model card; enlace no disponible).
