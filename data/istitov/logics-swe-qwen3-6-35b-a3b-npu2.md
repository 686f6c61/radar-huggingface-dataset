# istitov/Logics-SWE-Qwen3.6-35B-A3B-NPU2

## Resumen

Logics-SWE-Qwen3.6-35B-A3B-NPU2 es una conversión no oficial del modelo Logics-MLLM/Logics-SWE-Qwen3.6-35B-A3B al formato Q4NX de FastFlowLM, empaquetada por el usuario istitov para ejecutarse exclusivamente sobre las NPU XDNA 2 de AMD (serie Ryzen AI 300 y posteriores). El modelo subyacente es un fine-tune de Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones activos por token, orientado a agentes de ingeniería de software a nivel de repositorio.

La relevancia de esta ficha radica en que demuestra un caso práctico de despliegue de un modelo de codificación de gran tamaño en hardware de consumo: una NPU integrada en un portátil Ryzen AI, sin GPU dedicada. El repositorio no entrena nada nuevo; solo recuantiza y reempaqueta los pesos originales, manteniendo la mayor parte de los tensores de normalización bit a bit idénticos al modelo base.

Conviene subrayar que este artefacto no es un GGUF y no carga en Transformers, llama.cpp ni Ollama. Es un paquete específico para el runtime FastFlowLM (versión 1.0.15 o superior), probado en Linux, con un tamaño de descarga de 22,1 GB y un footprint de memoria de aproximadamente 20,6 GB. El modelo acepta entrada de texto e imagen (pipeline image-text-to-text) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen3.6, con capacidades multimodales (image-text-to-text) |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | ~3B por token (segun el sufijo A3B) |
| Longitud de contexto | Probado con 8.192 tokens; contexto por defecto del registro de FastFlowLM: 32.768 tokens; no se probaron contextos mayores |
| Tipos de cuantizacion | Q4NX (formato propio de FastFlowLM); el repositorio contiene la conversion cuantizada |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (FastFlowLM); no es GGUF ni safetensors estándar para Transformers |
| Tamano del repo | 22,1 GB |
| Memoria estimada | ~20,6 GB (footprint del registro de FastFlowLM para el modelo stock) |
| Runtime | FastFlowLM 1.0.15 o superior, Linux, NPU AMD XDNA 2 |
| Hardware objetivo | AMD Ryzen AI 300 series y posteriores (XDNA 2) |
| Throughput de decodificacion | 16,9–17,7 tokens/s en Ryzen AI 9 HX 370 |
| Prefill | 2–2,5 s hasta el primer token en prompts de ~30 tokens; prompts mas largos no medidos |

## Arquitectura y entrenamiento

El modelo base Logics-SWE-Qwen3.6-35B-A3B parte de Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos con unos 35B de parametros totales y aproximadamente 3B activos por token. Segun la model card del autor original, Logics-MLLM construyo el modelo mediante destilacion on-policy multi-profesor: tres expertos basados en Qwen3.6-27B fueron destilados en un estudiante inicializado desde Qwen3.6-35B-A3B. El articulo asociado es arXiv:2609.23377. El modelo esta orientado a agentes de codificacion a nivel de repositorio.

La conversion de este repositorio no introduce cambios de entrenamiento: solo recuantiza a Q4NX y reempaqueta los pesos para que se ejecuten sobre los kernels stock de FastFlowLM para la familia qwen3.6-moe. La model card indica que la mayoria de los tensores de normalizacion son bit a bit identicos a los del modelo base. El chat utiliza la plantilla propia de FastFlowLM para esta familia, copiada sin cambios y byte a byte identica a la del repositorio de Logics-MLLM. El modelo fuente no incluye bloque MTP (multi-token prediction), que los kernels de FastFlowLM para esta familia no utilizan. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: modelo de tipo thinking cuyo bloque de razonamiento puede desactivarse, segun el registro de FastFlowLM.
- Codificacion y agentes de ingenieria de software: entrenado especificamente para tareas de repositorio, con mejoras reportadas en SWE-bench Pro V2 y SWE-bench Multilingual frente al modelo base.
- Entrada multimodal: acepta texto e imagen (pipeline image-text-to-text).
- Conversacion multi-turno: pipeline conversational.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no detalladas en la informacion disponible; el benchmark SWE-bench Multilingual sugiere evaluacion en varios idiomas, pero no se enumeran.
- Modo thinking conmutable: el registro de FastFlowLM lo marca como modelo de razonamiento con posibilidad de desactivar el bloque de pensamiento. En las pruebas con la configuracion por defecto, las respuestas llegaron sin bloque de razonamiento; el modo thinking en si no fue examinado.

## Casos de uso

- Agente de codificacion en local sobre portatil: el modelo puede ejecutarse en la NPU de un Ryzen AI 9 HX 370 con ~20,6 GB de memoria y 16,9–17,7 tokens/s de decodificacion, lo que permite un asistente de programacion que no depende de la nube ni de una GPU dedicada.
- Revision de repositorios y generacion de parches: al estar entrenado para tareas a nivel de repositorio y mejorar en SWE-bench Pro V2 (77,00 frente a 73,31 del base), es adecuado para flujos de resolucion de issues y propuestas de cambios sobre codigo existente.
- Asistencia en entornos con restricciones de privacidad: al ejecutarse integramente en hardware local, permite procesar codigo propietario sin enviarlo a servicios externos, siempre que se acepten las limitaciones de contexto probadas (8.192 tokens).
- Analisis de capturas y diagramas tecnicos: la entrada image-text-to-text permite adjuntar imagenes junto al texto, por ejemplo capturas de errores o diagramas de arquitectura, para obtener explicaciones o planes de accion.
- Prototipado de agentes multi-paso en estaciones de trabajo AMD: con FastFlowLM en modo serve (`flm serve`), el modelo se expone como endpoint local (`logics-swe-qwen3.6-35b-a3b-npu2:local`) para orquestadores de agentes que necesiten razonamiento encadenado con contexto de 8K.
- Evaluacion de despliegues en NPU para equipos de investigacion: sirve como banco de pruebas para medir latencia de prefill (2–2,5 s en prompts cortos) y throughput de decodificacion en XDNA 2 antes de comprometerse con infraestructura mayor.
- Formacion y experimentacion docente: permite estudiar el comportamiento de un MoE de 35B con 3B activos en hardware asequible, comparando su salida con la del modelo base sin cuantizar.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los reportados por Logics-MLLM para el modelo original (antes de la conversion), medidos con su propio harness de agente y como medias de tres rondas:

| Benchmark | Logics-SWE-Qwen3.6-35B-A3B | Qwen3.6-35B-A3B (base) |
|---|---|---|
| SWE-bench Pro V2 | 77,00 | 73,31 |
| SWE-bench Multilingual | 66,44 | 63,44 |

Rendimiento de inferencia de esta conversion (medido en Ryzen AI 9 HX 370 con FastFlowLM 1.0.15):

| Metrica | Valor |
|---|---|
| Decodificacion | 16,9–17,7 tokens/s |
| Prefill (prompts de ~30 tokens) | 2–2,5 s hasta el primer token |
| Contexto probado | 8.192 tokens |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- NPU: obligatoriamente AMD XDNA 2 (Ryzen AI 300 series y posteriores). El modelo no funciona en GPU ni CPU convencionales a traves de este paquete.
- Memoria: aproximadamente 20,6 GB de footprint segun el registro de FastFlowLM; descarga de 22,1 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; este artefacto no carga en llama.cpp, Ollama ni Transformers, por lo que no se puede ejecutar en GPU con este formato.
- Consumer: si, en portatiles con Ryzen AI 9 HX 370 y NPU XDNA 2, siempre que se disponga de memoria suficiente (~20,6 GB).
- Sistema operativo: Linux probado; Windows no probado.
- Despliegue: FastFlowLM 1.0.15 o superior mediante `flm run` (ejecucion directa con `--model-dir`) o `flm serve` (endpoint local). Para instalaciones registradas o versiones anteriores existe la herramienta comunitaria `flm-add` 0.2.0, aunque esta ruta no se probo de extremo a extremo para este repositorio.
- Latencia y throughput: 16,9–17,7 tokens/s de decodificacion y 2–2,5 s de prefill en prompts cortos, medidos en Ryzen AI 9 HX 370.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Logics-SWE-Qwen3.6-35B-A3B-NPU2 (esta ficha) | 35B totales / ~3B activos | 8.192 probado; 32.768 por defecto | SWE-bench Pro V2 77,00; 16,9–17,7 tok/s en NPU | Apache 2.0 | Solo NPU XDNA 2 via FastFlowLM |
| Logics-SWE-Qwen3.6-35B-A3B (original) | 35B totales / ~3B activos | No disponible | SWE-bench Pro V2 77,00; SWE-bench Multilingual 66,44 | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | No disponible | SWE-bench Pro V2 73,31; SWE-bench Multilingual 63,44 | No disponible en la informacion | Pesos stock en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por Logics-MLLM, Qwen, bartowski, AMD ni el proyecto FastFlowLM.
- Compatibilidad estricta: solo funciona en NPU AMD XDNA 2 (Ryzen AI 300 y posteriores) con FastFlowLM; no es GGUF y no carga en Transformers, llama.cpp ni Ollama.
- Contexto limitado en pruebas: solo se probaron 8.192 tokens; no se verificaron contextos mayores aunque el registro indique 32.768 por defecto.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: no se detalla la cobertura linguistica; el benchmark Multilingual sugiere evaluacion en varios idiomas pero no se enumeran.
- Tool calling: no confirmado explicitamente; conviene verificar antes de disenar agentes que dependan de function calling.
- Modo thinking: el registro lo marca como conmutable, pero las pruebas con la configuracion por defecto no mostraron bloque de razonamiento y el modo thinking no fue examinado.
- Instalacion fragil: la ruta con `flm-add` requiere exportar variables de entorno que pueden romper la carga de otros modelos de FastFlowLM si no se enlazan tambien los kernels stock; no se probo de extremo a extremo.
- Windows no probado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los kernels de FastFlowLM pueden tener sus propias condiciones que conviene revisar.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; creado el 2026-12-09, lo que indica poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Logics-SWE-Qwen3.6-35B-A3B-NPU2
- Modelo base: https://huggingface.co/Logics-MLLM/Logics-SWE-Qwen3.6-35B-A3B
- Articulo (arXiv:2609.23377): https://arxiv.org/abs/2609.23377
- FastFlowLM (repositorio): https://github.com/ROCm/FastFlowLM
- Herramienta comunitaria flm-add: https://pypi.org/project/flm-add/
