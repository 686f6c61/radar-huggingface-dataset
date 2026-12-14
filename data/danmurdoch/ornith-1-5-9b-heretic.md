# DanMurdoch/Ornith-1.5-9B-Heretic

## Resumen

Ornith-1.5-9B-Heretic es una variante experimental del modelo multimodal Ornith-1.5-9B desarrollada por el usuario DanMurdoch mediante la tecnica de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones). El modelo base pertenece a la familia Ornith, construida sobre la arquitectura Qwen 3.5, y esta disenado para tareas de imagen-texto-a-texto con soporte de contexto largo y vision. Esta version concreta aplica Arbitrary-Rank Ablation (ARA) mediante la herramienta Heretic para reducir sustancialmente el comportamiento de rechazo del modelo original.

El modelo conserva la arquitectura transformer multimodal del base, con aproximadamente 9.000 millones de parametros segun el nombre, y esta orientado a conversacion, generacion de codigo y razonamiento con soporte de imagenes. La relevancia de esta variante reside en que ofrece un modelo sin las capas de rechazo convencionales, pensado para experimentacion local y para casos donde el modelo base resulta excesivamente restrictivo, manteniendo licencia Apache 2.0.

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen 3.5, tag qwen3_5); detalles no disponibles |
| Parametros totales | 9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible (tag long-context, sin cifra) |
| Tipos de cuantizacion | GGUF Q8_0 usado en benchmarks; otros quants en repo GGUF separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (el repo base declara MIT; la model card indica Apache 2.0) |
| Formato de pesos | safetensors; GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo es un finetune del base ornith-ai/Ornith-1.5-9B, un modelo multimodal de la familia Ornith construida sobre la arquitectura Qwen 3.5. Incorpora capacidades de vision (pipeline image-text-to-text), contexto largo y un componente etiquetado como MTP (multi-token prediction). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el base.

La innovacion central de esta variante es la aplicacion de Arbitrary-Rank Ablation mediante Heretic, una tecnica sin entrenamiento que modifica el modelo eliminando direcciones de activacion asociadas al rechazo. Los parametros de la ablacion se aplican entre las capas 15 y 23, con un peso de preservacion de comportamiento bueno de 0,5145, un peso de direccion de mal comportamiento de 0,0002 y un peso de sobrecorreccion relativo de 0,9600, con 8 vecinos. El resultado reportado es una tasa de rechazo de 3 sobre 100 y una divergencia KL de 0,0200 respecto al base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagenes (vision) y respuesta en modalidad imagen-texto-a-texto.
- Generacion de codigo, con resultados medidos en HumanEval y MBPP.
- Seguimiento de instrucciones (IFEval).
- Razonamiento y respuesta a preguntas factuales (TruthfulQA).
- Soporte de contexto largo (tag long-context).
- Comportamiento de rechazo sustancialmente reducido (abliterated), orientado a experimentacion.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Experimentacion en investigacion de seguridad: el modelo permite estudiar el efecto de la abliteration sobre la tasa de rechazo y la divergencia KL en entornos controlados, comparando con el base.
- Generacion de codigo en pipelines locales: con un 87,80% en HumanEval y 74,20% en MBPP (Q8_0), es adecuado para asistencia de programacion en entornos de desarrollo aislados.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios en flujos de digitalizacion.
- Evaluacion de seguimiento de instrucciones: util para probar robustez de instrucciones complejas (73,94% en IFEval) en sistemas que requieren obediencia estricta de formato.
- Prototipado de asistentes conversacionales sin filtros: para entornos de pruebas donde se necesita medir el comportamiento del modelo sin capas de rechazo, siempre con revision humana de salidas.
- Analisis de contenido sensible en investigacion: permite procesar material que el base rechazaria, bajo responsabilidad del operador y cumplimiento legal.
- Despliegue local en hardware de consumo: los quants GGUF permiten ejecucion en estaciones de trabajo sin GPU de datacenter, para tareas de inferencia offline.

## Benchmarks y rendimiento

Resultados obtenidos en una unica pasada con GGUF Q8_0, segun la model card:

| Dataset | Metrica | Muestras | Puntuacion |
|---|---|---:|---:|
| HumanEval | score | 164 | 87,80% |
| IFEval | score | 541 | 73,94% |
| MBPP | score | 500 | 74,20% |
| TruthfulQA | score | 817 | 63,53% |

No se han publicado resultados de MMLU, GSM8K ni comparativas con el modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamano del repo es de 19,3 GB, lo que orienta a un consumo en torno a esa cifra en precision completa.
- Cuantizaciones GGUF disponibles en repo separado permiten reducir requisitos; el Q8_0 usado en benchmarks ronda el tamano del repo.
- GPU recomendadas: no disponibles; por tamano, cabe en GPUs de 24 GB en cuantizaciones reducidas y requiere 24-48 GB en precision alta.
- Cabe en GPU de consumo (RTX 3090/4090 de 24 GB) con cuantizaciones GGUF adecuadas; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y LM Evaluation Harness citados en la model card; vLLM, TGI u Ollama no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ornith-1.5-9B-Heretic | 9B | no disponible | apache-2.0 | Variante abliterated, solo ingles |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | MIT (segun card) | Modelo original con rechazo convencional |
| Alternativas de 9B multimodales | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de benchmarks del modelo base ni de alternativas directas para una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como variante de experimentacion, no como modelo de produccion.
- Ausencia de capas de rechazo: puede producir contenido que el base rechazaria; el operador es responsable de revisar salidas y cumplir la ley.
- Solo idioma ingles declarado; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a todos los LLM; TruthfulQA de 63,53% indica margen de mejora en factualidad.
- Benchmarks de una sola pasada y con un unico quant (Q8_0); no hay medias ni intervalos de confianza.
- Ambiguedad de licencia: el repo base declara MIT y esta variante Apache 2.0; conviene revisar ambas antes de uso comercial.
- La ablacion puede degradar capacidades no medidas; no hay evaluacion completa del impacto en tareas generales.
- Contexto largo declarado por tag pero sin cifra verificable.

## Enlaces

- Hugging Face: https://huggingface.co/DanMurdoch/Ornith-1.5-9B-Heretic
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF: https://huggingface.co/DanMurdoch/ornith-1.5-9b-heretic-GGUF
- Heretic: https://github.com/p-e-w/heretic
- Heretic project: https://heretic-project.org/
- EvalScope: https://evalscope.readthedocs.io/en/latest/index.html
- Organizacion Ornith: https://huggingface.co/ornith-ai
