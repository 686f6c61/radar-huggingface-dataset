# igaris0088/fuser-lm-13m-search-baby

## Resumen

`igaris0088/fuser-lm-13m-search-baby` es un prototipo experimental de modelo de lenguaje de tipo Mixture of Experts (MoE) con aproximadamente 13 millones de parametros, entrenado desde cero en Google Colab por el usuario `igaris0088`. Su rasgo diferencial es un bucle de busqueda en vivo (live-search loop) que le permite consultar Wikipedia en tiempo real y citar fragmentos de forma literal en sus respuestas.

El modelo esta disenado como una prueba de concepto de juguete ("baby MoE") para investigar la integracion de recuperacion externa en modelos muy pequenos. El propio autor advierte que, aunque cita texto recuperado de forma verbatim, a menudo selecciona el span incorrecto, por lo que no es un asistente utilizable en produccion ni en tareas reales.

Su relevancia actual es limitada y de caracter academico o didactico: sirve como ejemplo reproducible de entrenamiento MoE desde cero con un bucle de busqueda, pero el repositorio no incluye codigo de inferencia ni de entrenamiento en el momento de la ultima actualizacion (28 de diciembre de 2026), solo los pesos (`model.pt`), la configuracion (`config.json`) y el tokenizador BPE (`tokenizer.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles no disponibles) |
| Parametros totales | ~13M (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "13M baby MoE", es decir, una arquitectura Mixture of Experts de aproximadamente 13 millones de parametros entrenada desde cero en Google Colab. No se especifican el numero de expertos, la estrategia de enrutamiento, la dimension de las capas ni el numero de capas. El tokenizador es un BPE (`tokenizer.json`).

El entrenamiento se realizo desde cero en un entorno Colab, lo que sugiere un presupuesto computacional muy reducido. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. La innovacion tecnica declarada es el bucle de busqueda en vivo: el modelo intercala consultas a Wikipedia y cita fragmentos recuperados de forma literal, aunque el autor reconoce que la seleccion del span es frecuentemente erronea.

## Capacidades

- Generacion de texto basica a escala de 13M de parametros.
- Bucle de busqueda en vivo contra Wikipedia con citas literales (verbatim).
- Recuperacion de fragmentos externos, con seleccion de span poco fiable segun el propio autor.
- Capacidad multilingue: no disponible (los idiomas no estan declarados).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Prototipo didactico de entrenamiento MoE: sirve para estudiar como se comporta un modelo de 13M de parametros con enrutamiento por expertos entrenado desde cero en Colab, sin necesidad de infraestructura propia.
- Investigacion sobre recuperacion aumentada en modelos diminutos: permite experimentar con bucles de busqueda en vivo sobre Wikipedia y analizar por que la seleccion del span falla en modelos con tan poca capacidad.
- Pruebas de tokenizacion BPE: el `tokenizer.json` puede reutilizarse para validar pipelines de tokenizacion en el mismo rango de vocabulario.
- Reproduccion de entrenamiento en entornos educativos: el autor indica que el modelo se entreno en Colab, lo que facilita replicar el flujo en cursos o talleres.
- Analisis de fallos de citacion verbatim: util para estudiar los modos de error de modelos que copian texto recuperado sin verificacion.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni tareas donde se requiera precision factual: el propio autor lo desaconseja como asistente utilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 13M de parametros (pesos de ~52 MB), segun el tamano del repo (0,1 GB).
- GPU recomendadas: no se especifican; por tamano, cabe en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna.
- Opciones de despliegue: el codigo de inferencia no esta publicado todavia; la model card muestra un flujo manual con `torch`, `tokenizers` y `huggingface_hub`, cargando `model.pt` en CPU. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar con alternativas concretas. Como referencia de categoria (modelos diminutos de investigacion), podria compararse con otros prototipos de 10-100M de parametros, pero no se dispone de sus especificaciones en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Idoneidad produccion |
|---|---|---|---|---|
| igaris0088/fuser-lm-13m-search-baby | ~13M | no disponible | other | No (prototipo experimental) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Prototipo experimental: el autor lo describe explicitamente como "not a usable assistant yet".
- Seleccion de span erronea: aunque cita Wikipedia literalmente, a menudo elige el fragmento incorrecto.
- Riesgo de alucinacion: inherente a un modelo de 13M de parametros; no se han documentado evaluaciones.
- Sin codigo de inferencia ni de entrenamiento publicado en la ultima actualizacion (solo pesos, config y tokenizador).
- Licencia "other": revisar el archivo de licencia del repositorio antes de cualquier uso; no consta permiso explicito para uso comercial.
- Idiomas no declarados, sin garantia de comportamiento multilingue.
- Sin soporte de tool calling, agentes ni contexto largo documentado.
- Cero descargas y cero likes: sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/igaris0088/fuser-lm-13m-search-baby
