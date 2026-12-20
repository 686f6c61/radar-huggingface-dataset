# klpeng/uce-gemini

## Resumen

`uce-gemini` es un codificador de conceptos universales (Universal Concept Encoder, UCE) desarrollado por el usuario klpeng que traduce embeddings de Gemini a un diccionario disperso de 69.398 conceptos etiquetados. No es un modelo generativo de lenguaje, sino una herramienta de interpretabilidad y extraccion de caracteristicas: recibe vectores densos de 3.072 dimensiones producidos por `gemini-embedding-2-preview` y devuelve una matriz CSR dispersa con puntuaciones de activacion continuas sobre conceptos semanticos, lexicos y estructurales.

El modelo deriva de `klpeng/uce-gemini-80k` mediante un filtrado por F1 en un conjunto de prueba compartido de 3 millones de textos (el mismo usado por UCE Gemma y Llama-Nemotron), reteniendo solo los conceptos con F1 >= 0,70 y seleccionando los 128 conceptos con mayor activacion en la salida. Cuenta con 213.193.728 parametros y se distribuye en formato safetensors con licencia Apache 2.0, lo que lo hace relevante para pipelines de monitorizacion, auditoria y analisis de representaciones de embeddings comerciales sin acceso a los pesos del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de conceptos universales (UCE) sobre embeddings de Gemini; no es un transformer generativo |
| Parametros totales | 213.193.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre embeddings individuales, no sobre secuencias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un UCE (Universal Concept Encoder) que proyecta embeddings densos de Gemini (`gemini-embedding-2-preview`, 3.072 dimensiones, generados con la tarea `RETRIEVAL_DOCUMENT`) a un espacio disperso de conceptos. La regla de puntuacion es ReLU en float32, sin normalizacion adicional de la entrada, y la salida selecciona los 128 conceptos con mayor activacion entre los retenidos. La salida es una matriz SciPy CSR de forma (N, 69398) con puntuaciones continuas, no binarias.

El entrenamiento se realizo sobre el diccionario base `uce-gemini-80k` y posteriormente se filtro por F1 en un split de prueba de 3 millones de textos compartido con UCE Gemma y Llama-Nemotron. Los conceptos se ordenan siguiendo el orden de la release de Gemma: primero semanticos, luego lexicos, y finalmente de lenguaje y estructura; dentro de cada grupo por frecuencia historica descendente por encima de 0,05. Las metricas de fidelidad se calcularon con juicios label-only de GPT-6 Luna sobre 30 activaciones > 0,05 y 30 ejemplos exactamente cero por concepto. El codificador publicado recalcula la pertenencia al top-128 tras el filtrado, por lo que las cifras de fidelidad y prevalencia incluidas son historicas.

## Capacidades

- Proyeccion de embeddings de Gemini a un diccionario de 69.398 conceptos etiquetados.
- Salida dispersa (SciPy CSR) con puntuaciones de activacion continuas y seleccion top-128 por documento.
- Explicabilidad por concepto: `model.explain()` devuelve las etiquetas activadas para una muestra.
- Metricas de fidelidad por concepto (`get_fidelity`, `fidelities.csv`, `fidelity_details.csv`).
- Procesamiento por streaming de arrays grandes mediante `encode_iter()`.
- Inferencia en CPU o GPU (`device="cuda"`).
- Carga del diccionario de conceptos sin pesos (`load_concept_dict`).
- Campos opcionales de prevalencia historica en el corpus de Gemini (`include_prevalence=True`).
- Mapeo entre coordenadas (`concept_id`, `original_concept_id`, `feature_id`) via `concept_id_mapping.csv`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un extractor de conceptos.

## Casos de uso

- Auditoria de sesgos en embeddings: aplicar el codificador a un corpus de documentos y analizar que conceptos se activan sistematicamente segun atributos demograficos, permitiendo detectar asociaciones estereotipadas en el espacio de representacion de Gemini.
- Monitorizacion de contenido en produccion: dado un flujo de embeddings de consultas o documentos, el codificador permite etiquetar cada item con conceptos interpretables (topicos, entidades, estructuras) y disparar alertas sobre conceptos sensibles sin necesidad de un LLM adicional.
- Clasificacion zero-shot interpretable: los 69.398 conceptos actuan como etiquetas predefinidas; para una tarea de moderacion o enrutado basta con seleccionar el subconjunto de conceptos relevantes y aplicar umbrales sobre las activaciones.
- Analisis de retrieval: en un sistema RAG basado en `gemini-embedding-2-preview`, el codificador permite inspeccionar que conceptos distinguen documentos recuperados frente a los descartados, ayudando a depurar la calidad del indice.
- Investigacion en interpretabilidad: al compartir split de prueba con UCE Gemma y Llama-Nemotron, permite comparar la estructura conceptual inducida por distintos proveedores de embeddings bajo una misma taxonomia.
- Deduplicacion y clustering semantico: las activaciones dispersas sirven como firma compacta por documento para agrupar o deduplicar grandes colecciones con distancia Jaccard o coseno sobre el vector disperso.
- Trazabilidad de decisiones: registrar las activaciones top-128 asociadas a cada embedding almacenado permite reconstruir a posteriori por que un documento fue recuperado o clasificado de una determinada manera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el criterio de seleccion (F1 >= 0,70 en el split de 3 millones de textos) y remite a `fidelity_summary.json` para el resumen agregado, sin cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 213 millones de parametros en float32 el peso ronda los 0,85 GB, coherente con el tamano del repo (0,9 GB). En inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo tambien funciona en CPU (`device="cpu"`), que es el modo mostrado en el ejemplo de la model card.
- Cabe en GPU consumer: si, en practicamente cualquier RTX o equivalente.
- Opciones de despliegue: el paquete propio `gemini_uce` (clase `GeminiUCE`), con soporte para CPU y CUDA. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles. El codificador ofrece `encode_iter()` para procesar arrays grandes por streaming, lo que sugiere que el cuello de botella es el volumen de embeddings a procesar mas que el modelo en si.

## Comparativa con modelos similares

| Modelo | Parametros | Conceptos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uce-gemini | 213.193.728 | 69.398 | no disponible | Apache 2.0 | Hugging Face (klpeng/uce-gemini) |
| uce-gemini-80k | no disponible | 80.000 (aproximado por nombre) | no disponible | no disponible | Hugging Face (klpeng/uce-gemini-80k) |
| UCE Gemma | no disponible | no disponible | no disponible | no disponible | mencionado en la model card, sin enlace |
| Llama-Nemotron UCE | no disponible | no disponible | no disponible | no disponible | mencionado en la model card, sin enlace |

Los tres ultimos se citan en la model card como parte del mismo ecosistema UCE y comparten el split de prueba de 3 millones de textos, pero no se proporcionan sus especificaciones detalladas en la informacion disponible.

## Limitaciones y advertencias

- Dependencia de la API de Gemini: el codificador solo es valido para embeddings de `gemini-embedding-2-preview` de 3.072 dimensiones generados con `RETRIEVAL_DOCUMENT`; usar otra tarea, otra dimension u otro modelo invalida las activaciones.
- El uso de la API alojada de Google esta sujeto a los terminos de la Gemini API, independientemente de la licencia Apache 2.0 del codificador.
- Las metricas de fidelidad y prevalencia incluidas son historicas: el codificador publicado recalcula la pertenencia al top-128 tras el filtrado, por lo que pueden no coincidir con las cifras almacenadas.
- El filtrado por F1 >= 0,70 puede alterar que conceptos entran en el top-128 respecto al modelo base `uce-gemini-80k`; no es un reemplazo directo sin recalibrar umbrales.
- Las etiquetas de concepto provienen de juicios de un modelo (GPT-6 Luna) en modo label-only, por lo que heredan los sesgos y errores de ese anotador.
- No se especifican idiomas soportados; la cobertura linguistica dependera del corpus con el que se entreno el diccionario y de la calidad de los embeddings de Gemini, no del codificador.
- No es un modelo generativo: no produce texto, no admite tool calling ni razonamiento multi-paso.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La salida dispersa es de alta dimensionalidad (69.398 columnas); almacenar activaciones para corpus grandes requiere planificacion de espacio y formato CSR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klpeng/uce-gemini
- Modelo base: https://huggingface.co/klpeng/uce-gemini-80k
- Terminos de la Gemini API: https://ai.google.dev/gemini-api/terms
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
