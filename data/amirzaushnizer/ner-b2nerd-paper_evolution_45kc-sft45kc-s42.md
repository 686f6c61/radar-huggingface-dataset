# amirzaushnizer/ner-b2nerd-paper_evolution_45kc-sft45kc-s42

## Resumen

`ner-b2nerd-paper_evolution_45kc-sft45kc-s42` es un adaptador LoRA (PEFT) para reconocimiento de entidades nombradas (NER), publicado por el usuario amirzaushnizer en Hugging Face. No se trata de un modelo base completo, sino de un checkpoint derivado del proyecto Intellexus-DSI/work-extractor-llm, concretamente de la rama `paper-45kc` en el commit `5f8d597c6ff4939a2b12349a38a60141a341f776`. El adaptador se entrenó mediante fine-tuning supervisado (SFT) sobre el conjunto de datos B2NERD, según indican las etiquetas de la model card.

El artefacto es extremadamente ligero (0,1 GB) y está pensado para cargarse junto al repositorio original y pasarse como directorio de checkpoint (`--checkpoint-dir`) a la herramienta de extracción. Por tanto, su función es especializar un modelo base no especificado en la tarea de extracción de entidades dentro del pipeline work-extractor-llm.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin model card técnica detallada, sin licencia declarada y sin información sobre el modelo base, el tamaño, el contexto o los idiomas. Cualquier evaluación en producción requeriría contactar con el autor o inspeccionar los ficheros de configuración (`history.json`, `onemodel_run.json`) incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base no especificado |
| Parametros totales | no disponible (repo de 0,1 GB, compatible con adaptador de bajo rango) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA gestionado mediante la librería PEFT, no un modelo completo. La model card no especifica el modelo base sobre el que se aplica el adaptador; solo indica "see configs", remitiendo a los ficheros `history.json` y `onemodel_run.json` del repositorio para obtener esa información. El entrenamiento se realizó mediante fine-tuning supervisado (SFT) sobre el dataset B2NERD, en el contexto del proyecto Intellexus-DSI/work-extractor-llm, rama `paper-45kc`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El nombre del checkpoint (`paper_evolution_45kc-sft45kc-s42`) sugiere una ejecución de evolución de hiperparámetros o de datos con semilla 42 y un presupuesto de 45k (probablemente pasos o ejemplos), pero esto es una inferencia a partir del nombre y no un dato confirmado en la documentación.

## Capacidades

- Extracción de entidades nombradas (NER) en el dominio del pipeline work-extractor-llm, según las etiquetas `ner` y `b2nerd`.
- Fine-tuning específico sobre el dataset B2NERD, orientado a la identificación de entidades en textos.
- Integración con la herramienta de extracción del repositorio origen mediante el parámetro `--checkpoint-dir`.
- No hay evidencia documentada de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Extracción de entidades en pipelines de procesamiento documental: el adaptador se carga junto al repositorio work-extractor-llm y se usa para identificar entidades (personas, organizaciones, lugares) en textos de entrada, aprovechando el fine-tuning sobre B2NERD.
- Investigación en NER con PEFT: sirve como checkpoint de referencia para reproducir experimentos de la rama `paper-45kc`, comparando el efecto del SFT sobre el modelo base.
- Evaluación de adaptadores LoRA de bajo rango: al ocupar solo 0,1 GB, permite iterar rápidamente en entornos con recursos limitados para estudiar el comportamiento del adaptador frente al modelo base.
- Integración en flujos de extracción de información estructurada: el adaptador puede alimentar etapas posteriores de parsing y normalización de entidades dentro de un pipeline ETL.
- Reproducibilidad de experimentos académicos: el commit y la rama documentados permiten reconstruir el entorno exacto de entrenamiento y validación.
- Punto de partida para fine-tuning adicional: al ser un adaptador PEFT, puede combinarse o continuar entrenándose sobre dominios específicos sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base sobre el que se aplique el adaptador LoRA (no especificado).
- GPU recomendadas: no disponible por la misma razón; el adaptador en sí ocupa 0,1 GB y puede cargarse en cualquier GPU que soporte el modelo base.
- Cabe en GPU de consumo: el adaptador sí; el modelo base depende de su tamaño, que no está documentado.
- Opciones de despliegue: PEFT con la librería `peft` de Hugging Face; el pipeline original se invoca mediante `hf download` y `--checkpoint-dir`. No hay evidencia de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría (adaptadores LoRA para NER sobre B2NERD) con información pública suficiente para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Modelo base no especificado en la model card; es imprescindible inspeccionar `history.json` y `onemodel_run.json` para conocer la arquitectura y el tamaño subyacentes.
- Licencia no declarada: no se puede garantizar el uso comercial sin consultar al autor.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Sin benchmarks publicados ni métricas de evaluación: el rendimiento real en NER es desconocido.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluado; al ser un adaptador de extracción, los errores se manifestarían como entidades espurias o mal tipificadas.
- Dependencia del repositorio origen (Intellexus-DSI/work-extractor-llm) y de un commit concreto: la reproducibilidad futura puede verse afectada si el repositorio cambia o desaparece.
- Fecha de creación futura (2026-12-08) en los metadatos: conviene verificar la integridad y procedencia del artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amirzaushnizer/ner-b2nerd-paper_evolution_45kc-sft45kc-s42
- Repositorio origen (referenciado en la model card): Intellexus-DSI/work-extractor-llm, rama `paper-45kc`, commit `5f8d597c6ff4939a2b12349a38a60141a341f776` (no se ha encontrado URL pública en la búsqueda web)
- Resultado de búsqueda no relacionado con el modelo: https://voice.advantest.com/call-for-papers/ (descartado por no guardar relación con el artefacto)
