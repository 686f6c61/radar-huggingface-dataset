# lucasoc/sci-image-models

## Resumen

Sci-image-models es una colección de adaptadores LoRA publicada por el usuario lucasoc (Hugging Face) que convierte varios modelos visión-lenguaje de código abierto en extractores especializados de tablas a partir de figuras científicas densas (espectroscopia, ALD/ALE, isotermas y cinética química). El resultado se emite como tablas en Markdown con formato GitHub-Flavored Markdown. El repositorio agrupa cuatro adaptadores independientes, cada uno sobre un backbone distinto: LightOnOCR-3-4B, Qwen2.5-VL-7B-Instruct, Qwen2.5-VL-3B-Instruct y Qwen3-VL-8B-Instruct.

El problema que resuelve es concreto: la transcripción fiable de datos numéricos desde gráficos y figuras de artículos científicos, una tarea donde los VLM genéricos fallan en estructura y en proximidad numérica. Los adaptadores se entrenaron con una función de pérdida propia denominada ICDAR Metric-Aware Loss (en versiones v1, v2 y v3), que combina ponderación de tokens numéricos y estructurales, penalización suave por desviación porcentual en los números decodificados y anclaje topológico basado en TEDS.

La relevancia actual viene de su participación declarada en el desafío ICDAR 2026 (Task 2: Data Table Extraction): según la model card, el adaptador sobre LightOnOCR-3-4B alcanza un score final de 0.5232 sobre 373 figuras de test, por encima de los equipos oficiales primero (0.5181) y segundo (0.4601) citados como referencia. El repositorio ocupa 0,4 GB y los pesos LoRA individuales van de 88 MB a 177 MB, lo que permite ejecutar la pila completa en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre backbones vision-lenguaje tipo transformer: LightOnOCR-3-4B, Qwen2.5-VL-7B-Instruct, Qwen2.5-VL-3B-Instruct y Qwen3-VL-8B-Instruct |
| Parametros totales | No disponible para los adaptadores (los pesos LoRA son de 88 MB, 176 MB y 177 MB); los backbones base van de 3B a 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo documenta carga en float16) |
| Idiomas soportados | Ingles y portugues (etiquetas de la model card); el prompt de ejemplo se formula en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), libreria PEFT |

## Arquitectura y entrenamiento

Cada subcarpeta del repositorio contiene un adaptador LoRA independiente que se aplica sobre un backbone VLM congelado. La carga se realiza con `PeftModel.from_pretrained` sobre el modelo base correspondiente, en float16 y con `device_map="auto"`. El repositorio raíz aloja el adaptador de Qwen2.5-VL-3B, mientras que `lightonocr_3_4b/`, `qwen2_5_vl_7b/` y `qwen3_vl_8b/` contienen los otros tres, cada uno con su `adapter_config.json`, sus pesos y un `test_report.json` con el informe de evaluación.

El elemento técnico diferencial es la función de pérdida ICDAR Metric-Aware Loss, documentada en tres iteraciones: la v1 aplica cross-entropy estática con ponderación de tokens numéricos (4,0x) y estructurales (3,0x); la v2 añade una penalización suave por desviación porcentual sobre los números decodificados y un multiplicador global de cardinalidad; la v3 incorpora control topológico y direccional basado en TEDS. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Extracción de tablas desde imágenes de figuras científicas y salida en Markdown con formato GitHub-Flavored Markdown.
- Transcripción de datos numéricos en dominios especializados: espectroscopia, ALD/ALE, isotermas y cinética química.
- Procesamiento visión-lenguaje de imagen a texto (pipeline `image-to-text`), con entrada de imagen y prompt textual.
- Generación de tablas estructuralmente válidas, métrica en la que los adaptadores alcanzan entre el 98,39 % y el 99,73 % según el backbone.
- Capacidades heredadas de los backbones Qwen2.5-VL y Qwen3-VL (razonamiento multimodal general, seguimiento de instrucciones en inglés), aunque el ajuste está orientado a la tarea de extracción.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking en la información disponible.

## Casos de uso

- Digitalización de literatura científica: procesar por lotes las figuras de un corpus de artículos y convertirlas en tablas Markdown indexables, reduciendo la transcripción manual de curvas y series numéricas.
- Construcción de bases de datos experimentales: extraer puntos de isotermas o cinéticas químicas de figuras publicadas para alimentar repositorios de datos comparables entre estudios.
- Revisión sistemática y meta-análisis: automatizar la recogida de valores numéricos de figuras en cientos de PDF, con la tabla Markdown como formato intermedio revisable por el investigador.
- Control de calidad editorial: verificar que los datos representados en un gráfico coinciden con los declarados en el texto o en la tabla del artículo, usando la extracción como paso de contraste.
- Enriquecimiento de repositorios documentales: pipeline de OCR científico que añade representaciones estructuradas a figuras ya almacenadas, con el adaptador de 3B ejecutable en menos de 8 GB de VRAM para despliegues masivos de bajo coste.
- Prototipado en cuaderno o estación de trabajo: el adaptador sobre Qwen2.5-VL-3B cabe en GPUs de consumo y permite validar la extracción sobre figuras propias antes de escalar al adaptador de 7B u 8B, que ofrece mejor score.
- Extracción asistida en herramientas de laboratorio: integrar el adaptador en una aplicación interna que reciba capturas de figuras generadas por instrumentación y devuelva la tabla de datos para su revisión.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre las 373 figuras científicas del conjunto de test oficial del desafío ICDAR 2026 (Task 2):

| Posicion | Modelo / backbone | Metodo | valid_table | icdar_rms | teds | Score ICDAR |
|---|---|---|---|---|---|---|
| 1 | LightOnOCR-3-4B | LoRA + Loss v3 | 98,39 % | 0,6212 | 0,4252 | 0,5232 |
| 2 | Qwen2.5-VL-7B | LoRA + Loss v2 | 99,73 % | 0,6026 | 0,4396 | 0,5211 |
| 3 | Qwen2.5-VL-3B | LoRA + Loss v1 | 99,73 % | 0,5830 | 0,4068 | 0,4949 |
| 4 | Qwen3-VL-8B | LoRA + Loss v3 | 99,73 % | 0,6076 | 0,3668 | 0,4872 |
| Ref. | 1er clasificado oficial ICDAR 2026 (Peking) | Ensemble / multi-VLM | ~99,0 % | 0,5810 | 0,4552 | 0,5181 |
| Ref. | 2o clasificado oficial ICDAR 2026 (Samsung) | Prompting especializado | ~98,5 % | 0,5230 | 0,3972 | 0,4601 |
| Base | Qwen2.5-VL-3B zero-shot | Sin entrenamiento | 88,74 % | 0,4812 | 0,2316 | 0,3564 |

## Requisitos de hardware

- VRAM estimada según la model card: menos de 8 GB para el adaptador sobre Qwen2.5-VL-3B, unos 8 GB para LightOnOCR-3-4B, unos 14 GB para Qwen2.5-VL-7B y unos 16 GB para Qwen3-VL-8B.
- Los adaptadores LoRA son ligeros (88 MB a 177 MB), pero requieren cargar el backbone completo en memoria en float16.
- GPUs de consumo: el adaptador de 3B cabe en tarjetas de 8 GB o más; el de 7B y el de 8B requieren 14-16 GB y encajan en RTX 4090 (24 GB) y en GPUs de 16 GB.
- GPUs de datacenter: A100 y H100 para despliegues por lotes o mayor concurrencia, aunque no se documentan cifras de throughput.
- Opciones de despliegue: la model card solo documenta inferencia con Transformers + PEFT (`PeftModel.from_pretrained`) y `qwen_vl_utils` para el preprocesado de visión en los backbones Qwen. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros del backbone | Contexto | Score ICDAR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sci-image-models (LightOnOCR-3-4B + LoRA) | 4B | No disponible | 0,5232 | Apache 2.0 | Hugging Face (lucasoc/sci-image-models) |
| Sci-image-models (Qwen2.5-VL-7B + LoRA) | 7B | No disponible | 0,5211 | Apache 2.0 | Hugging Face (lucasoc/sci-image-models) |
| Sci-image-models (Qwen2.5-VL-3B + LoRA) | 3B | No disponible | 0,4949 | Apache 2.0 | Hugging Face (lucasoc/sci-image-models) |
| Qwen2.5-VL-3B-Instruct zero-shot | 3B | No disponible | 0,3564 | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-VL-3B-Instruct) |
| 1er clasificado oficial ICDAR 2026 (Peking) | No disponible | No disponible | 0,5181 | No disponible | No disponible |
| 2o clasificado oficial ICDAR 2026 (Samsung) | No disponible | No disponible | 0,4601 | No disponible | No disponible |

## Limitaciones y advertencias

- El ajuste está especializado en figuras científicas densas; fuera de ese dominio (documentos generales, capturas de pantalla, formularios) el comportamiento esperado es el del backbone sin adaptar y no está evaluado.
- La evaluación se apoya en un único conjunto de test de 373 figuras del desafío ICDAR 2026; no se documentan validaciones cruzadas ni resultados en otros corpus.
- El score TEDS es moderado (0,3668-0,4396), lo que indica que la estructura de tabla aún difiere de la referencia en una fracción relevante de casos, pese a la alta tasa de tablas válidas.
- Los idiomas declarados son inglés y portugués; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación numérica inherente a los modelos generativos: los valores extraídos deben validarse contra la figura original antes de usarse en producción o en publicaciones.
- No se documentan sesgos específicos, pero al heredar los backbones Qwen y LightOnOCR arrastran los sesgos de sus datos de preentrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los backbones base por separado.
- El repositorio tiene un volumen de adopción muy bajo (15 descargas, 0 likes) y no se han publicado revisiones independientes de los resultados declarados.
- La model card está redactada en portugués y los ejemplos de código en portugués e inglés; la integración en pipelines propios requiere adaptar el prompt al formato de chat de cada backbone.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lucasoc/sci-image-models
- Modelo base LightOnOCR-3-4B: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Modelo base Qwen2.5-VL-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales del proyecto.
