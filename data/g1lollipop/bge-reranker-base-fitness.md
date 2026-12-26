# G1lollipop/bge-reranker-base-fitness

## Resumen

`G1lollipop/bge-reranker-base-fitness` es un cross-encoder de tipo reranker, obtenido mediante fine-tuning de `BAAI/bge-reranker-base` sobre pares pregunta-pasaje del ambito del fitness y la nutricion. Lo publica el usuario G1lollipop como registro de un experimento realizado para FitCore, una aplicacion de fitness cuyo asistente responde a partir de articulos cientificos de acceso abierto. El modelo puntua la relevancia de un pasaje respecto a una consulta en un pipeline de recuperacion en dos fases (retrieval y reranking).

Arquitectonicamente se trata de un transformer XLM-RoBERTa de aproximadamente 278 millones de parametros, con pesos en formato safetensors y empaquetado para la libreria `sentence-transformers`. Soporta unicamente ingles y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual es limitada y de caracter metodologico: el propio autor documenta que el modelo **no supera** al reranker base ni a un reranker comercial estandar en la evaluacion interna, y que no llego a usarse en produccion. Resulta util como ejemplo reproducible de un experimento de fine-tuning de bajo presupuesto (382 pares, 65 preguntas sinteticas) y como caso de estudio de por que un dataset pequeno y con negativos sin verificar no produce mejoras medibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa |
| Parametros totales | 278.044.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length=512` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `sentence-transformers`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe conjuntamente la consulta y el pasaje y produce una puntuacion escalar de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. Se parte de `BAAI/bge-reranker-base` (XLM-RoBERTa, 278 M de parametros), cuya identidad como base fue confirmada comparando los pesos.

El entrenamiento se realizo con `sentence-transformers` durante dos epocas sobre 382 pares pregunta-pasaje derivados de 65 preguntas sinteticas, con un unico pasaje correcto por pregunta y negativos minados de otros articulos cientificos. El autor no registro el tamano de lote ni la tasa de aprendizaje de esa ejecucion. No se documenta RLHF, DPO ni ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El propio autor atribuye la ausencia de mejora a tres factores: volumen de datos muy reducido, preguntas generadas sinteticamente y negativos sin verificacion humana, algunos de los cuales podrian ser respuestas validas.

## Capacidades

- Puntuacion de relevancia consulta-pasaje (text ranking) para reordenar resultados de un retriever previo.
- Integracion directa con `sentence-transformers` mediante la clase `CrossEncoder`.
- Uso en pipelines de RAG como etapa de reranking tras una busqueda densa o lexical.
- Compatibilidad declarada con `text-embeddings-inference` y con endpoints compatibles (etiquetas del Hub).
- Entrenado especificamente para contenido de fitness, ejercicio y nutricion en ingles.
- No genera texto: el modelo solo puntua y ordena.
- No evalua la veracidad de las afirmaciones, solo la relevancia respecto a la consulta.
- No dispone de tool calling, capacidades de agente, vision ni audio.
- Idiomas: solo ingles; no se documenta soporte multilingue pese a la base XLM-RoBERTa.

## Casos de uso

- Reranking en un RAG sobre literatura cientifica de nutricion: el modelo recibe los 20-50 pasajes devueltos por un retriever y reordena por relevancia antes de construir el prompt del LLM. Encaja por su ventana de 512 tokens, suficiente para resumenes y fragmentos de articulos.
- Busqueda interna de una aplicacion de fitness: dado un corpus de articulos de acceso abierto, puntuar fragmentos frente a preguntas de usuarios sobre proteinas, hipertrofia o dietas, aprovechando que el fine-tuning cubre ese vocabulario especifico.
- Filtrado de evidencia en un asistente conversacional:descatar pasajes irrelevantes de una lista larga para reducir el contexto enviado al generador y abaratar la inferencia.
- Evaluacion comparativa de rerankers: usar el modelo como referencia de un experimento de fine-tuning de bajo coste y reproducir el analisis con intervalos de confianza publicado por el autor.
- Linea base academica: servir como ejemplo de un modelo base depurado por fine-tuning con 382 pares, util para estudiar el impacto de datos sinteticos y negativos no verificados en tareas de ranking.
- Prototipado rapido en `sentence-transformers`: al cargar con `CrossEncoder("G1lollipop/bge-reranker-base-fitness", max_length=512)` se obtiene una puntuacion directa con dos lineas de codigo, adecuado para pruebas de concepto en local.
- Despliegue en servidor de inferencia de embeddings: al ser compatible con `text-embeddings-inference`, puede servirse detras de un endpoint HTTP estandar de ranking.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Reranker estandar | Este modelo | Diferencia [IC 95%] |
|---|---:|---:|---|
| MRR@10, fuente etiquetada | 0.479 | 0.422 | -0.057 [-0.111, -0.002] |
| Fuente etiquetada en top 5 | 0.672 | 0.627 | -0.045 [-0.119, +0.015] |
| Fuente etiquetada en top 10 | 0.776 | 0.731 | -0.045 [-0.104, 0.000] |

| Metrica | Modelo base (`bge-reranker-base`) | Este modelo |
|---|---:|---:|
| Average precision en pares de validacion (12 preguntas, 72 pares) | 0.844 | 0.856 |

Notas del autor: la evaluacion de busqueda se realizo el 29 de junio de 2026 sobre 67 preguntas reservadas del entrenamiento; el informe no registra que modelo estandar se empleo (probablemente `ms-marco-MiniLM-L-6-v2`), por lo que la tabla compara dos rerankers distintos y no el mismo modelo antes y despues del fine-tuning. Las etiquetas son incompletas, ya que otros pasajes pueden ser igualmente respuestas validas. La mejora en average precision sobre 12 preguntas no es concluyente.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,1 GB solo para pesos (278 M de parametros x 4 bytes), mas memoria para activaciones; en float16 se reduce a unos 0,55 GB.
- GPU recomendadas para produccion: NVIDIA A100 o H100 si se sirve a gran escala con `text-embeddings-inference`; una L4 o T4 es suficiente para cargas moderadas.
- Cabe con holgura en GPU de consumo: cualquier RTX con 4 GB o mas de VRAM puede cargarlo en float16; incluso una RTX 3060 de 12 GB permite lotes amplios.
- Opciones de despliegue: `sentence-transformers` (inferencia directa), `text-embeddings-inference` (compatibilidad declarada en las etiquetas), y exportacion a ONNX como alternativa no documentada por el autor.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento documentado | Disponibilidad |
|---|---:|---:|---|---|---|
| `G1lollipop/bge-reranker-base-fitness` | 278 M | 512 tokens | MIT | MRR@10 0.422 en su evaluacion propia | Hugging Face |
| `BAAI/bge-reranker-base` | ~278 M | 512 tokens | MIT | AP 0.844 en la validacion interna del autor; base del modelo anterior | Hugging Face |
| `BAAI/bge-reranker-v2-m3` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | no disponible en la informacion proporcionada | no disponible | no disponible | citado por el autor como probable referencia estandar (MRR@10 0.479) | Hugging Face |

## Limitaciones y advertencias

- No supera al modelo base ni a un reranker estandar: el propio autor recomienda partir de `BAAI/bge-reranker-base` para uso real.
- Evaluacion muy pequena: 67 preguntas reservadas en la prueba de busqueda y 12 preguntas (72 pares) en la validacion de pares, con intervalos de confianza que cruzan el cero en dos de las tres metricas.
- Sesgo de datos: las 65 preguntas de entrenamiento son sinteticas y los negativos se minaron automaticamente sin revision humana, de modo que algunas "respuestas incorrectas" pueden ser validas.
- Sesgo linguistico y de dominio: solo ingles y solo tematica de fitness, ejercicio y nutricion; el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion no aplica directamente al ser un modelo de puntuacion, pero si puede priorizar pasajes que citan cifras o afirmaciones incorrectas, ya que no evalua veracidad.
- No constituye consejo medico: el autor lo advierte explicitamente.
- Ambiguedad en la evaluacion: no se identifico con certeza el reranker de referencia empleado, por lo que la comparativa publicada no es estrictamente controlada.
- Licencia MIT: sin restricciones para uso comercial, aunque no hay garantia de rendimiento en produccion.
- Uso en produccion desaconsejado tal cual, segun el propio autor; util como registro de experimento y como ejemplo reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/G1lollipop/bge-reranker-base-fitness
- Dataset de entrenamiento: https://huggingface.co/datasets/G1lollipop/fitness-reranker-pairs
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Repositorio FitCore: https://github.com/G1lollipop/fitcore
- Informe de evaluacion: https://github.com/G1lollipop/fitcore/blob/main/rag/eval/README.md#recorded-result-june-29-2026
