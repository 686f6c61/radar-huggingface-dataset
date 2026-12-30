# jharby/Functor-GNN

## Resumen

Functor-GNN es una implementación de referencia de la Functor Model Architecture (FcMA) aplicada a redes neuronales de grafos (GNN) para clasificación de grafos, desarrollada por John Harby en Autonomic AI, LLC. Su propuesta principal no es tanto el rendimiento predictivo como la gobernanza del modelo: la arquitectura separa la ejecución de la inferencia de la evolución del modelo, de modo que la versión concreta del checkpoint utilizada pasa a ser un componente explícito y auditable de cada inferencia.

La librería distribuye código fuente en Python, configuración del modelo, checkpoints entrenados en PyTorch y un registro de commits de modelo que permite inspección, replay determinista y rollback a versiones anteriores. Incluye utilidades para equivalencia y canonicalización de grafos, inferencia con conciencia de proyección y reutilización computacional, con ejecución prevista en CPU.

Se trata de una prueba de arquitectura orientada a investigación en química computacional, bioinformática, análisis de grafos moleculares, detección de fraude y auditoría regulatoria de IA. El repositorio de Hugging Face ocupa 0,0 GB, no declara pipeline, no declara idiomas y registra 0 descargas y 1 like en el momento de la consulta. No se publican detalles sobre número de parámetros, capas, dimensión de embeddings ni longitud de contexto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network con Functor Model Architecture (FcMA); separa ejecución de inferencia y evolución de versión del modelo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de grafos, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Autonomic AI Research and Commercial License v1.0 (license_name: autonomic-ai-research-commercial-1.0) |
| Formato de pesos | Checkpoints de PyTorch incluidos en el repositorio (safetensors no confirmado) |

## Arquitectura y entrenamiento

Functor-GNN implementa la Functor Model Architecture sobre una red neuronal de grafos para clasificación de grafos. El rasgo diferencial respecto a arquitecturas GNN convencionales es que la versión del modelo no se selecciona de forma implícita en tiempo de ejecución: cada versión commiteada es identificable de manera independiente, recuperable y rastreable mediante checkpoints versionados con metadatos de commit. Esto habilita inferencia indexada por commit, replay determinista bajo condiciones de ejecución controladas y rollback recuperable. Adicionalmente, la implementación incorpora equivalencia y canonicalización de grafos, inferencia con conciencia de proyección y reutilización computacional.

No se dispone en la información proporcionada de datos sobre número de tokens o muestras de entrenamiento, composición del dataset, número de capas, dimensión de las representaciones, mecanismo de agregación de mensajes ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables habitualmente a este tipo de modelo). Los checkpoints incluidos demuestran un flujo restringido de clasificación química sobre un dataset de demostración que se genera mediante el propio CLI (`cli.py generate --dataset chemistry`). El autor enlaza una publicación de Zenodo sobre modelos functor en general como referencia conceptual de la arquitectura.

## Capacidades

- Clasificación de grafos sobre entradas de tipo grafo, con el flujo de demostración centrado en química.
- Inferencia determinista e indexada por commit, con la versión del modelo como parte explícita de la interfaz de ejecución.
- Replay reproducible bajo condiciones de ejecución controladas (entorno, versiones de software, operadores numéricos y configuración).
- Rollback a versiones anteriores del modelo mediante checkpoints versionados y metadatos de commit.
- Equivalencia y canonicalización de grafos, útil para tratar representaciones distintas de una misma estructura molecular.
- Inferencia con conciencia de proyección y reutilización computacional entre ejecuciones.
- Ejecución en CPU, sin requisito declarado de acelerador gráfico.
- Inspección de historial de versiones del modelo mediante el comando `cli.py commits`.
- No se declaran capacidades de generación de texto, visión, audio, tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Auditoría regulatoria de modelos de IA: cada inferencia puede asociarse al commit exacto del checkpoint que la produjo, lo que permite reconstruir qué versión del modelo tomó una decisión concreta en un expediente regulatorio o en un proceso de cumplimiento interno.
- Análisis de grafos moleculares en investigación química: el flujo de demostración incluido clasifica grafos químicos generados por el CLI, y la canonicalización de grafos evita que dos representaciones equivalentes de la misma molécula produzcan resultados divergentes.
- Reproducción de experimentos científicos: el replay determinista con semilla fija (`--seed 42`) y la fijación del entorno de ejecución permiten a un tercero replicar un resultado publicado y verificar que la salida coincide.
- Bioinformática y análisis de redes biológicas: la clasificación de grafos sirve para tareas sobre redes de interacción o estructuras de moléculas, con la ventaja de que el modelo puede ejecutarse íntegramente en CPU en entornos sin GPU.
- Detección de fraude sobre grafos de transacciones o relaciones: el autor cita explícitamente la detección de fraude entre las aplicaciones de investigación previstas, donde la trazabilidad de versiones del modelo resulta relevante para defensa ante auditorías.
- Seguridad de IA y gestión de cambios de modelo: el mecanismo de rollback permite revertir a una versión estable si una actualización del checkpoint degrada el comportamiento, sin reconstruir el pipeline desde cero.
- Investigación en computación de grafos energéticamente eficiente: la ejecución en CPU y la reutilización computacional encajan en escenarios donde el coste energético por inferencia es un criterio de diseño, siempre que no se exija precisión predictiva validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica expresamente que no reclama ninguna precisión universal ni reducción energética para los checkpoints incluidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El release está diseñado para ejecución en CPU, por lo que no se declara requisito de memoria de GPU.
- GPU recomendadas: no disponible; no se especifica ninguna GPU en la documentación.
- Cabe en GPU de consumo: no se declara requisito de GPU; la ejecución prevista es en CPU, por lo que no aplica directamente el criterio de VRAM.
- Opciones de despliegue: la vía documentada es el CLI incluido en el repositorio (`cli.py`) tras instalar dependencias con `pip install -r requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables al formato de este modelo.
- Latencia y throughput: no disponible. El autor advierte que la reproducibilidad depende del entorno de ejecución, las versiones de software, los operadores numéricos y la configuración.

## Comparativa con modelos similares

No se dispone de benchmarks ni de especificaciones suficientes para establecer una comparación cuantitativa con alternativas de la misma categoría. La comparación disponible se limita a rasgos cualitativos frente a frameworks GNN genéricos:

| Característica | Functor-GNN | Frameworks GNN genéricos (p. ej. PyG, DGL) |
|---|---|---|
| Versión del modelo explícita en inferencia | Sí, indexada por commit | No, depende del checkpoint cargado implícitamente |
| Rollback y replay determinista documentados | Sí | No de forma nativa |
| Canonicalización y equivalencia de grafos | Sí | No de forma nativa |
| Licencia | Investigación gratuita; comercial bajo licencia separada | Habitualmente permisiva (MIT, BSD) |
| Rendimiento predictivo publicado | No disponible | Depende del modelo y dataset concretos |

## Limitaciones y advertencias

- El release es una prueba de arquitectura, no un modelo predictivo validado clínica ni comercialmente.
- No se reclama ninguna precisión universal ni reducción energética para los checkpoints incluidos; la validez predictiva en dominios reales no está establecida.
- La reproducibilidad depende del entorno de ejecución, las versiones de software, los operadores numéricos y la configuración, por lo que un replay determinista requiere control estricto del ambiente.
- La licencia Autonomic AI Research and Commercial License v1.0 permite uso gratuito en investigación científica no comercial y educación, pero el uso comercial exige una licencia separada: cualquier integración en producto o servicio requiere negociación previa con el titular.
- No se declaran sesgos conocidos ni riesgos de alucinación en el sentido habitual de modelos generativos, pero tampoco se aporta información sobre el dataset de entrenamiento, su procedencia ni su representatividad, lo que impide evaluar sesgos de datos.
- No se especifican idiomas soportados, pipeline ni detalles de arquitectura (parámetros, capas, dimensión), lo que limita la evaluación técnica y la comparación con otros modelos.
- El repositorio ocupa 0,0 GB y registra 0 descargas, por lo que no hay evidencia pública de adopción ni de validación independiente.
- El alcance funcional se limita a clasificación de grafos dentro de un servidor CLI de demostración; no es un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/jharby/Functor-GNN
- GitHub: https://github.com/AutonomicAI/functorgnn
- Publicación de investigación: https://doi.org/10.5281/zenodo.25114316
- Referencia sobre modelos functor: https://doi.org/10.5281/zenodo.21466484
- Autonomic AI: https://functormodel.ai
- DOI del modelo en Hugging Face: doi:10.57967/hf/12911
