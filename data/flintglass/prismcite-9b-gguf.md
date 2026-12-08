# flintglass/PrismCite-9B-GGUF

## Resumen

PrismCite-9B-GGUF es la distribucion en formato GGUF de PrismCite-9B, un modelo de lenguaje de aproximadamente 9.000 millones de parametros (8.953.803.264 exactos) afinado por el autor flintglass a partir de la base Qwen/Qwen3.5-9B. El modelo esta especializado en tareas de generacion aumentada por recuperacion (RAG) y citacion de fuentes, segun declara el autor en la model card. Su publicacion se orienta a su uso con llama.cpp y entornos compatibles con endpoints, lo que facilita el despliegue local y en servidores modestos.

La relevancia del modelo radica en su enfoque vertical: en lugar de competir en capacidades generalistas, se presenta como una herramienta para flujos de trabajo donde la trazabilidad de las respuestas es critica, como asistentes documentales o sistemas de preguntas y respuestas sobre corpus controlados. El entrenamiento se realizo, segun la informacion disponible, exclusivamente sobre un corpus sintetico con licencia Apache-2.0 (PrismCite-Hard-Corpus), lo que reduce las incertidumbres legales sobre los datos de entrenamiento.

La ficha se basa unicamente en la informacion publicada en el repositorio de Hugging Face. No se han publicado resultados de benchmarks, detalles de arquitectura interna ni composicion exacta del dataset mas alla de lo indicado, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base declarado: Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5.3 GB), Q5_K_M (6.1 GB), Q8_0 (8.9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo en la informacion proporcionada. La model card indica que PrismCite-9B se construye sobre la base Qwen/Qwen3.5-9B, pero no especifica si se trata de un transformer denso, hibrido o con atencion lineal, ni desglosa hiperparametros como numero de capas, dimensiones ocultas o cabezas de atencion. Tampoco se documenta la longitud de contexto nativa.

En cuanto al entrenamiento, el autor declara que el ajuste se realizo estrictamente sobre el dataset sintetico flintglass/PrismCite-Hard-Corpus, con licencia Apache-2.0, y que el modelo final conserva esa licencia. No se indica el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card remite al repositorio del modelo base (flintglass/PrismCite-9B) para la metodologia de evaluacion y los detalles de procedencia, pero esos datos no estan incluidos en la informacion disponible para esta ficha.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Enfoque declarado en RAG y citacion de fuentes (etiquetas "rag" y "citation").
- Compatibilidad con llama.cpp y con endpoints compatibles (etiqueta "endpoints_compatible").
- Soporte de cuantizacion en tres niveles (Q4_K_M, Q5_K_M, Q8_0) para distintos compromisos entre precision y memoria.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistentes de documentacion interna: el modelo puede integrarse en un pipeline RAG para responder preguntas sobre manuales o politicas de empresa, citando los fragmentos recuperados; su especializacion declarada en citacion reduce el riesgo de respuestas sin trazabilidad.
- Busqueda aumentada en bases de conocimiento legales o normativas: adecuado para entornos donde cada afirmacion debe ir acompanada de la referencia exacta al texto fuente, con despliegue local mediante llama.cpp.
- Generacion de resumenes con atribucion: en flujos de analisis de informes, el modelo puede resumir documentos y enlazar cada punto a su origen, facilitando la revision humana.
- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantizacion Q4_K_M (5.3 GB) permite ejecutar el modelo en CPU con llama.cpp, lo que lo hace viable para prototipos y herramientas de escritorio.
- Evaluacion de sistemas RAG: al estar entrenado sobre un corpus sintetico controlado, puede servir como componente de referencia en pruebas de pipelines de recuperacion y citacion.
- Integracion en servicios con API compatible con endpoints: la etiqueta "endpoints_compatible" sugiere su uso detras de servidores de inferencia estandar, lo que simplifica la sustitucion de modelos en arquitecturas existentes.
- Procesamiento por lotes de preguntas sobre corpus cerrados: con la variante Q8_0 (8.9 GB) se obtiene una cuantizacion casi sin perdida para tareas donde la fidelidad de la cita es prioritaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5.5-6.5 GB con Q4_K_M, 6.5-7.5 GB con Q5_K_M y 9.5-10.5 GB con Q8_0, considerando pesos mas overhead de contexto y cache KV (estimacion orientativa; no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3060 de 12 GB o superior puede alojar las tres cuantizaciones; una RTX 4090 o A100 permiten margen amplio para contextos largos y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M; Q8_0 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros frontends basados en llama.cpp; servidores compatibles con endpoints segun la etiqueta del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas directamente comparables en la informacion proporcionada. Como referencia estructural, se indica el modelo base declarado:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| PrismCite-9B-GGUF | 8.953.803.264 | no disponible | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-9B (base declarado) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de 9B especializadas en RAG/citacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes ni benchmarks; el rendimiento real en tareas de citacion no esta verificado en la informacion disponible.
- El entrenamiento sobre un corpus 100% sintetico puede limitar la generalizacion a dominios reales con ruido, jerga o formatos no representados en el corpus.
- Riesgo de alucinacion inherente a los modelos de lenguaje: la especializacion en citacion no garantiza por si sola la fidelidad de las referencias generadas.
- No se documentan sesgos conocidos ni la composicion del corpus de entrenamiento, lo que dificulta auditar comportamientos indeseados.
- Idiomas soportados no declarados; no se puede confirmar un rendimiento adecuado en castellano u otras lenguas distintas del ingles.
- Longitud de contexto no disponible, lo que impide planificar su uso en documentos largos sin pruebas previas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCite-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCite-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo fundacional declarado: https://huggingface.co/Qwen/Qwen3.5-9B
