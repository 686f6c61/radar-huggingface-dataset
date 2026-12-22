# Markusvk/mt_slm_doc_parse-4b-general-v1

## Resumen

`mt_slm_doc_parse-4b-general-v1` es un modelo de lenguaje pequeno (SLM) de 4.539 millones de parametros, publicado por el usuario Markusvk en Hugging Face. Se trata de un fine-tuning del modelo `microtensor-archive/mt_slm_doc_parse-4b-general`, especializado en tareas de parseo de documentos (doc_parse), segun indican las etiquetas del repositorio y la model card.

La arquitectura declarada en los metadatos es `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, aunque no se proporcionan detalles adicionales sobre capas, atencion o contexto maximo. El modelo se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia actual es limitada: el repositorio registra una unica descarga y cero likes en el momento de la consulta, y la model card apenas contiene una linea descriptiva del proceso de fine-tuning. Aun asi, su especializacion en extraccion estructurada de documentos y su tamano contenido (aproximadamente 9,1 GB en pesos) lo hacen potencialmente util para despliegues en entornos con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun metadatos del Hub) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es `qwen3_5`, segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal), ni si incorpora componentes MoE o SSM. El tamano de pesos (4,54 mil millones de parametros) y el tamano del repositorio (9,1 GB) son coherentes con pesos en precision de 16 bits sin cuantizar.

El proceso de entrenamiento documentado se limita a un fine-tuning sobre el checkpoint `microtensor-archive/mt_slm_doc_parse-4b-general` (hash `4e73bc94c00a3e783a235b307e83b1b633b6faa6`) utilizando el dataset `microtensor-io/doc-parse-4b-general-v1`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Parseo y extraccion estructurada de documentos, segun la especializacion declarada en las etiquetas (`doc-parse`).
- Generacion de texto como capacidad base heredada de la arquitectura Qwen 3.5, aunque no se detalla el alcance.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de datos estructurados de facturas y albaranes: el modelo puede recibir texto OCR de documentos administrativos y devolver campos clave (fechas, importes, emisores) en formato JSON, aprovechando su especializacion en `doc_parse`.
- Digitalizacion de contratos y formularios: procesamiento por lotes de documentos legales para convertir contenido no estructurado en tablas o registros consultables en bases de datos.
- Enriquecimiento de pipelines RAG: uso del modelo como etapa de preprocesado que normaliza y segmenta documentos antes de indexarlos en un sistema de recuperacion.
- Clasificacion y etiquetado documental: asignacion de categorias y metadatos a documentos entrantes en flujos de gestion documental (DMS) o archivos corporativos.
- Extraccion de entidades en informes tecnicos: identificacion de nombres de producto, referencias y medidas en documentacion de ingenieria o mantenimiento.
- Validacion de formularios rellenados: comparacion del contenido extraido con esquemas predefinidos para detectar campos ausentes o inconsistentes antes de su registro.
- Procesamiento en entornos con recursos limitados: al tratarse de un modelo de ~4,5B, puede desplegarse en una unica GPU consumer o en CPU con cuantizacion, lo que facilita su integracion en sistemas on-premise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB (4,54B parametros a 2 bytes por peso, mas overhead de activaciones y cache KV).
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 5-6 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 3-4 GB.
- GPU recomendadas para FP16: NVIDIA RTX 3090/4090 (24 GB), A10G, L4, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en FP16, y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), TGI. No se confirma compatibilidad explicita con estas herramientas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas (contexto, idiomas, benchmarks) que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, se compara con modelos de tamano similar ampliamente conocidos, aunque los datos de este modelo son insuficientes para una evaluacion cuantitativa:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_doc_parse-4b-general-v1 | 4,54B | no disponible | Apache 2.0 | Hugging Face (1 descarga) |
| Qwen2.5-3B | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 3B | 3,21B | 128.000 tokens | Llama 3.2 Community | Hugging Face |
| Phi-3.5-mini | 3,8B | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no hay datos de benchmarks del modelo evaluado que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un fine-tuning especializado en parseo documental, es probable que su comportamiento fuera de ese dominio sea limitado, aunque no se documenta.
- Riesgo de alucinacion: no evaluado. En tareas de extraccion estructurada, el modelo podria inventar campos o valores si el documento de entrada es ambiguo o de baja calidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados, lo que impide garantizar su funcionamiento en documentos largos o en idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: el repositorio tiene una unica descarga y cero likes, sin documentacion tecnica detallada ni benchmarks publicados. No se recomienda su uso en produccion sin una evaluacion propia previa sobre el dominio objetivo. La ausencia de informacion sobre el dataset de entrenamiento impide auditar posibles sesgos o contaminacion.
- El modelo base (`microtensor-archive/mt_slm_doc_parse-4b-general`) procede de un archivo de microtensor cuya documentacion no se ha podido verificar en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Markusvk/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/microtensor-archive/mt_slm_doc_parse-4b-general
- Dataset de fine-tuning: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general-v1
