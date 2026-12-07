# mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3 es un modelo de lenguaje de tipo mezcla de expertos (MoE) derivado de la familia Qwen3.6, afinado por mr-andrey-isachenko y cuantizado por mradermacher. El repositorio que nos ocupa contiene exclusivamente los pesos en formato GGUF con cuantizacion de tipo imatrix (i1), pensados para inferencia local con llama.cpp y derivados. El modelo base tiene 35.505.251.456 parametros totales y, por su denominacion A3B, activa aproximadamente 3.000 millones de parametros por token, lo que lo situa en la gama de modelos MoE eficientes en coste de inferencia.

La propuesta del modelo se orienta a cargas de trabajo agenticas: soporte de tool calling, razonamiento multi-paso, generacion de codigo y conversacion. La model card etiqueta el modelo con terminos como "agentic", "tool-use", "coding", "mtp" (multi-token prediction) y "speculative-decoding", lo que sugiere que el entrenamiento se ha orientado a mejorar el rendimiento en tareas de agente y a habilitar decodificacion especulativa. El ajuste "Unslop-v3" hace referencia a un proceso de refinamiento sobre el modelo base, con datasets propios de contraste y evaluacion de estilo.

Este repositorio concreto es una cuantizacion, no un modelo nuevo: reproduce el modelo base en distintos niveles de compresion GGUF (desde i1-Q2_K de 13,3 GB hasta i1-Q6_K de 29,3 GB). Es relevante para quienes quieran ejecutar el modelo en hardware de consumo o en servidores sin GPU de gran memoria, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen3.6; transformer con atencion estandar y multi-token prediction (MTP) |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | Aproximadamente 3 B por token (segun la denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; existe tambien un repositorio de cuantizaciones estaticas |
| Idiomas soportados | Ingles, chino y ruso (segun el campo `language` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors en el modelo base; incluye fichero imatrix para crear cuantizaciones propias |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mezcla de expertos con 35,5 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. La nomenclatura "Qwen3.6" indica que parte de la arquitectura y de los pesos preentrenados de la familia Qwen3.6, sobre los que se ha aplicado un ajuste fino adicional. La model card menciona multi-token prediction (MTP) y decodificacion especulativa como capacidades del modelo, lo que sugiere que la arquitectura incorpora cabezas auxiliares para predecir varios tokens por paso y acelerar la generacion.

El ajuste se ha realizado con tecnicas de aprendizaje por refuerzo, en concreto GRPO (Group Relative Policy Optimization), segun las etiquetas de la model card. Los datasets empleados son propios del autor: Tenet-Contrast-TriAnchor (datos de contraste para el ajuste de estilo), Tenet-Unslop-Arena-Bench (evaluacion de estilo y calidad conversacional) y Tenet-Incident-SQL-RLVR (datos de refuerzo para tareas de SQL e incidentes). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo una fase de DPO adicional. La model card tampoco detalla innovaciones tecnicas mas alla de las etiquetas mencionadas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento multi-paso y modo agente (etiqueta "agentic").
- Tool calling y function calling (etiqueta "tool-use").
- Generacion y edicion de codigo (etiqueta "coding").
- Capacidades de vision: la model card de la cuantizacion indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio de cuantizaciones estaticas.
- Decodificacion especulativa y multi-token prediction (etiquetas "speculative-decoding" y "mtp").
- Ajuste de estilo orientado a reducir respuestas genericas ("unslop"), segun la denominacion del modelo.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y despliegue en vLLM (etiqueta "vllm").

## Casos de uso

- Agentes autonomos con tool calling: el modelo puede invocar funciones externas y encadenar llamadas en varios pasos, lo que lo hace adecuado para orquestadores de tareas y pipelines de automatizacion donde se requiere decidir que herramienta usar en cada turno.
- Asistente de codigo en IDE: con la etiqueta "coding" y soporte de tool calling, puede integrarse en extensiones de editor para autocompletar, explicar y refactorizar codigo, asi como para ejecutar comandos a traves de herramientas.
- Generacion y depuracion de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento especifico en consultas SQL y resolucion de incidentes, util para asistentes de bases de datos y analisis de logs.
- Atencion al cliente automatizada: al ser un modelo conversacional multilingue (ingles, chino, ruso), puede gestionar dialogos multi-turno en esos idiomas; la longitud de contexto no esta confirmada, por lo que la idoneidad para conversaciones muy largas debe validarse.
- Procesamiento de documentos con vision: si se dispone del fichero mmproj del repositorio estatico, el modelo puede extraer informacion de imagenes y documentos escaneados en flujos de digitalizacion.
- Despliegue en local con llama.cpp u Ollama: las cuantizaciones i1-Q4_K_M (21,8 GB) e i1-Q3_K_M (17,3 GB) permiten ejecutar el modelo en estaciones de trabajo con 24 GB de VRAM o en CPU con suficiente RAM, sin depender de servicios en la nube.
- Evaluacion de estilo y calidad conversacional: el ajuste "unslop" busca respuestas menos genericas, lo que puede aprovecharse en sistemas de generacion de contenido donde se penaliza el texto plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos. Tampoco se aportan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del fichero GGUF y el contexto):
  - i1-Q2_K: 13,3 GB.
  - i1-IQ3_M / i1-Q3_K_M: 15,9-17,3 GB.
  - i1-Q4_K_S / i1-Q4_K_M: 20,5-21,8 GB.
  - i1-Q5_K_M: 25,4 GB.
  - i1-Q6_K: 29,3 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones Q4; para Q5 y Q6 se recomienda al menos 32 GB de VRAM (A100 40 GB, L40S 48 GB o similar).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB solo con Q2_K o IQ3 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base esta etiquetado para vLLM (en formato safetensors/fp8, no en GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 3 B de parametros activos, se espera un throughput superior al de un modelo denso de 35 B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 (este) | 35,5 B | ~3 B | No disponible | Apache 2.0 | GGUF, safetensors |
| Qwen3-30B-A3B (referencia de la familia) | 30,5 B | ~3,3 B | 32 K (extensible) | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7 B | ~12,9 B | 32 K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7 B | ~2,4 B | 32 K | MIT (codigo) / licencia propia | safetensors |

La comparativa con Qwen3-30B-A3B es la mas directa por procedencia arquitectonica, pero no se dispone de datos de rendimiento del modelo Tenet para establecer una comparacion cuantitativa. Las cifras de contexto de los modelos alternativos son las publicadas por sus respectivos autores; la del modelo Tenet no figura en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado benchmarks oficiales, por lo que el rendimiento real en tareas concretas debe validarse con evaluaciones propias.
- La longitud de contexto no esta documentada; planificar despliegues con margen y probar el comportamiento en contextos largos antes de produccion.
- El modelo solo declara soporte de ingles, chino y ruso; el rendimiento en castellano no esta garantizado y podria degradarse.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en tareas de codigo y SQL donde un error puede tener consecuencias operativas.
- El ajuste "unslop" y los datasets propios del autor no estan documentados en detalle, lo que dificulta auditar sesgos introducidos durante el refinamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets empleados, ya que la model card no detalla posibles restricciones adicionales.
- Este repositorio es una cuantizacion con perdida; las cuantizaciones Q2 y Q3 pueden degradar notablemente la calidad, especialmente en razonamiento y codigo.
- El uso de vision requiere descargar el fichero mmproj desde el repositorio de cuantizaciones estaticas, no incluido en este repositorio i1.
- La fecha de creacion del repositorio (2026) y la ausencia de likes y de pipeline declarado sugieren un modelo poco validado por la comunidad; tratar con cautela en entornos de produccion.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Cuantizaciones estaticas (incluye posibles ficheros mmproj): https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
