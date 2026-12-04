# mradermacher/Sieve-9B-v3-GGUF

## Resumen

Sieve-9B-v3-GGUF es la version cuantizada en formato GGUF del modelo Sieve-9B-v3, desarrollado originalmente por sthanika-ai y convertido a GGUF por mradermacher. Se trata de un modelo de 8.953.803.264 parametros (aproximadamente 9B) afinado completamente (full fine-tune) sobre una base identificada en las etiquetas como qwen3.5, orientado a tareas de toma de decisiones y seleccion multiple con calibracion explicita. El pipeline declarado en Hugging Face es `multiple-choice`, lo que lo situa en la categoria de modelos de clasificacion y eleccion entre opciones mas que en la de generacion abierta pura.

La relevancia de este modelo radica en su enfoque especializado: incorpora conceptos como "decision-index" y "calibration" en sus etiquetas, lo que sugiere que esta disenado para producir decisiones calibradas entre alternativas, un caso de uso frecuente en sistemas de enrutamiento, evaluacion automatizada y agentes que deben seleccionar acciones. Al estar disponible en GGUF con cuantizaciones desde Q2_K hasta f16, puede desplegarse en hardware de consumo, lo que facilita su evaluacion e integracion en prototipos.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, y el modelo esta etiquetado unicamente para ingles. La informacion publica disponible es limitada: la model card del repositorio GGUF es fundamentalmente una ficha de cuantizacion y no incluye detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base identificada como qwen3.5 en las etiquetas; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base original presumiblemente en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "qwen3.5" y la clasificacion como transformer. El modelo es un full fine-tune del modelo base sthanika-ai/Sieve-9B-v3, lo que implica que se ajustaron todos los parametros y no solo adaptadores. Las etiquetas "decision-model", "calibration", "multiple-choice" y "decision-index" indican que el entrenamiento estuvo orientado a tareas de seleccion entre opciones con calibracion de confianza, aunque no se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

No se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica informacion tecnica concreta del repositorio es el proceso de cuantizacion estatica realizado por mradermacher, con la nota de que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Seleccion multiple y toma de decisiones entre alternativas, dado el pipeline `multiple-choice` declarado.
- Calibracion de decisiones, segun las etiquetas del modelo, orientada a producir puntuaciones de confianza utilizables.
- Generacion de texto conversacional (etiqueta `conversational` en el repositorio).
- Procesamiento en ingles unicamente.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingues mas alla del ingles.

## Casos de uso

- Enrutamiento de consultas en sistemas de atencion al cliente: el modelo puede evaluar varias respuestas o categorias candidatas y seleccionar la mas adecuada, aprovechando su naturaleza de decision-model calibrado para asignar confianza a cada opcion.
- Evaluacion automatizada de respuestas (LLM-as-a-judge): dado un conjunto de respuestas candidatas, el modelo selecciona la mejor opcion en un formato de seleccion multiple, util en pipelines de evaluacion de calidad.
- Clasificacion de tickets y correos: presentando al modelo un conjunto cerrado de categorias, puede decidir la etiqueta mas probable y su grado de confianza para priorizar revision humana.
- Filtrado de contenido en moderacion: el modelo puede elegir entre opciones de politica (permitir, revisar, bloquear) con calibracion, permitiendo umbrales ajustables.
- Seleccion de herramientas o acciones en agentes: aunque no se documenta tool calling nativo, el formato de seleccion multiple permite elegir entre acciones predefinidas en un bucle de agente.
- Prototipado en hardware de consumo: las cuantizaciones Q4_K_M (5,8 GB) y Q4_K_S (5,5 GB) permiten ejecutar el modelo en GPUs consumer para pruebas locales de sistemas de decision.
- Investigacion en calibracion: util para estudiar como modelos de 9B calibran sus decisiones en tareas de eleccion multiple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 4,0 GB; Q3_K_S 4,4 GB; Q3_K_M 4,8 GB; Q3_K_L 5,1 GB; IQ4_XS 5,4 GB; Q4_K_S 5,5 GB; Q4_K_M 5,8 GB; Q5_K_S 6,4 GB; Q5_K_M 6,6 GB; Q6_K 7,5 GB; Q8_0 9,6 GB; f16 18,0 GB.
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 8 GB o superior; para Q8_0 se recomienda una RTX 4070/4080 (12-16 GB) o superior; para f16 se requiere una RTX 4090 (24 GB), A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones Q4 y Q5 con GPUs de 8 GB o mas; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`. Para el modelo base original, transformers con el pipeline `multiple-choice`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sieve-9B-v3-GGUF | 8,95B | no disponible | apache-2.0 | GGUF | Especializado en decision/multiple-choice |
| Qwen2.5-7B-Instruct | 7,6B | 32K (tipico) | apache-2.0 | safetensors, GGUF | Generacion general, multilingue |
| Llama-3.1-8B-Instruct | 8,0B | 128K | llama3.1 | safetensors, GGUF | Generacion general, multilingue |

Nota: la comparativa con Qwen2.5-7B y Llama-3.1-8B se ofrece como referencia de categoria por tamano; no se dispone de datos de rendimiento de Sieve-9B-v3 para comparar metricas objetivas. La informacion sobre contexto y capacidades de los modelos alternativos es la publica habitual de sus respectivas model cards.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de decision multiple puede seleccionar opciones incorrectas con alta confianza si la calibracion no se valida en el dominio objetivo.
- La model card del repositorio GGUF no documenta sesgos conocidos; se desconoce la composicion del dataset de entrenamiento.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y terminos del modelo base original (sthanika-ai/Sieve-9B-v3) antes de uso comercial en produccion.
- El modelo esta etiquetado como `multiple-choice`; su uso como generador abierto de texto puede no estar optimizado y requerir validacion.
- Las cuantizaciones Q2_K y Q3_K_M presentan calidad reducida segun las notas del autor; para produccion se recomienda Q4_K_M o superior.
- No se documenta longitud de contexto, lo que limita la planificacion de cargas con documentos largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sieve-9B-v3-GGUF
- Modelo base: https://huggingface.co/sthanika-ai/Sieve-9B-v3
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Sieve-9B-v3-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
