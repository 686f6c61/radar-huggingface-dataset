# istitov/Logics-SWE-Qwen3.6-35B-A3B-NPU2

## Resumen

Logics-SWE-Qwen3.6-35B-A3B-NPU2 es una conversión comunitaria no oficial del modelo Logics-SWE-Qwen3.6-35B-A3B al formato Q4NX de FastFlowLM, empaquetada por el usuario istitov para ejecutarse exclusivamente sobre las NPU AMD XDNA 2 (serie Ryzen AI 300 y posteriores). No se ha entrenado ni modificado ningún peso: el repositorio únicamente recuantiza y reempaqueta los pesos originales de Logics-MLLM para que funcionen con los kernels estándar de FastFlowLM.

El modelo base es un fine-tune de Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parámetros activos, orientado a agentes de codificación a nivel de repositorio y con capacidad de entrada de imagen y texto. Logics-MLLM lo entrenó mediante destilación on-policy multi-profesor a partir de tres expertos basados en Qwen3.6-27B, y reporta mejoras en SWE-bench Pro V2 (77,00 frente a 73,31 del base) y SWE-bench Multilingual (66,44 frente a 63,44).

La relevancia de esta conversión es práctica: permite ejecutar un modelo de 35B totales y unos 3B activos en la NPU integrada de un portátil Ryzen AI, sin GPU dedicada, con un consumo de memoria de unos 20,6 GB y una velocidad de decodificación de 16,9 a 17,7 tokens por segundo en un Ryzen AI 9 HX 370. No es un GGUF y no carga en Transformers, llama.cpp ni Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen3.6, con entrada image-text-to-text |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | ~3B (según nomenclatura del modelo base) |
| Longitud de contexto | 8.192 tokens probados; por defecto en el registro 32.768; contextos más largos no probados |
| Tipos de cuantización | Q4NX (formato propietario de FastFlowLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (no GGUF, no safetensors; solo FastFlowLM) |
| Tamaño del repositorio | 22,1 GB |
| Memoria requerida | ~20,6 GB (huella del registro de FastFlowLM para el modelo estándar) |
| Runtime | FastFlowLM 1.0.15 o superior, Linux, NPU AMD XDNA 2 |
| Decodificación | 16,9–17,7 tokens/s en Ryzen AI 9 HX 370 |
| Prefill | 2–2,5 s hasta el primer token con prompts de ~30 tokens |
| Modelo base | Logics-MLLM/Logics-SWE-Qwen3.6-35B-A3B |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos de la familia Qwen3.6, con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por paso de decodificación a costa de mantener una huella de memoria propia de un modelo de 35B. Logics-MLLM lo obtuvo por destilación on-policy multi-profesor: tres expertos basados en Qwen3.6-27B actuaron como profesores sobre un estudiante inicializado desde Qwen3.6-35B-A3B. El resultado conserva gran proximidad con el modelo base; según la model card, la mayoría de los tensores de normalización son idénticos bit a bit a los de Qwen3.6-35B-A3B.

Esta conversión concreta no introduce entrenamiento alguno: solo recuantiza a Q4NX y reempaqueta los pesos para los kernels estándar de la familia qwen3.6-moe de FastFlowLM. El modelo fuente no incluye bloque MTP (multi-token prediction), que los kernels de FastFlowLM para esta familia no utilizan. La plantilla de chat es la de FastFlowLM para la familia, byte a byte idéntica a la del repositorio de Logics-MLLM.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) que FastFlowLM marca como desactivable; en las pruebas con los ajustes por defecto las respuestas llegaron sin bloque de razonamiento.
- Codificación y tareas de ingeniería de software a nivel de repositorio, orientación principal del fine-tune.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Capacidad de agente multi-paso, según el uso previsto por Logics-MLLM (arnés de agente propio en la evaluación).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible para esta conversión; consultar la model card del modelo base.
- Capacidades multilingües: no disponible el listado de idiomas; la evaluación SWE-bench Multilingual sugiere manejo de varios idiomas en contexto de código.
- Etiquetas think para el modo de razonamiento, gestionadas por la plantilla de chat de FastFlowLM.

## Casos de uso

- Asistencia de codificación en portátil sin GPU dedicada: ejecutar el modelo en la NPU XDNA 2 de un Ryzen AI permite tener un agente de código local con 8.192 tokens de contexto y ~17 tokens/s, suficiente para autocompletado, revisión de parches y explicación de código sin conexión a la nube.
- Agente de resolución de incidencias sobre repositorios: el fine-tune está entrenado para tareas tipo SWE-bench, de modo que puede recibir un issue, localizar los ficheros relevantes y proponer un parche; conviene limitar el contexto a los 8.192 tokens probados o validar antes contextos mayores.
- Revisión de código asistida con capturas: al aceptar imagen y texto, puede analizar una captura de un error de compilación o de una interfaz junto al código fuente correspondiente y proponer una corrección.
- Prototipado de herramientas de desarrollo internas: mediante `flm serve`, el modelo se expone como servicio local (`logics-swe-qwen3.6-35b-a3b-npu2:local`) que se puede integrar en editores o scripts sin enviar código a servicios externos.
- Automatización de tareas de mantenimiento de dependencias: con contexto de repositorio y capacidad de razonamiento multi-paso, puede analizar ficheros de configuración, detectar versiones obsoletas y redactar los cambios necesarios.
- Docencia y experimentación con modelos MoE en hardware de consumo: sirve para estudiar el comportamiento de un MoE de 35B/3B activos en una NPU integrada, comparando latencia y calidad frente a ejecuciones en GPU.
- Evaluación de pipelines de agentes en local: al no requerir GPU, permite iterar sobre arneses de agente y prompts con un coste de infraestructura mínimo, aunque con throughput limitado.

## Benchmarks y rendimiento

Datos reportados por Logics-MLLM para el modelo base, medidos antes de la conversión y con su propio arnés de agente (medias de tres rondas):

| Benchmark | Logics-SWE-Qwen3.6-35B-A3B | Qwen3.6-35B-A3B |
|---|---|---|
| SWE-bench Pro V2 | 77,00 | 73,31 |
| SWE-bench Multilingual | 66,44 | 63,44 |

Rendimiento de esta conversión en NPU (Ryzen AI 9 HX 370, FastFlowLM 1.0.15):

| Métrica | Valor |
|---|---|
| Decodificación | 16,9–17,7 tokens/s |
| Prefill (prompt ~30 tokens) | 2–2,5 s hasta el primer token |
| Contexto probado | 8.192 tokens |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para esta conversión.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria (Ryzen AI 300 series y posteriores); no funciona en GPU ni CPU convencional a través de este repositorio.
- Memoria: ~20,6 GB de huella para los pesos Q4NX; descarga de 22,1 GB.
- No cabe en GPUs de consumo tipo RTX 4090 mediante este formato; para GPU habría que usar el modelo base en otro formato.
- Runtime: FastFlowLM 1.0.15 o superior sobre Linux (Windows no probado).
- Despliegue: `flm run` para uso interactivo y `flm serve` para exponerlo como servicio local; alternativa de instalación registrada mediante la herramienta comunitaria `flm-add` 0.2.0 (no probada de extremo a extremo para este repositorio).
- Throughput estimado: ~17 tokens/s de decodificación; latencia de primer token de 2–2,5 s con prompts cortos, sin mediciones para prompts largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Logics-SWE-Qwen3.6-35B-A3B-NPU2 (esta conversión) | 35B totales, ~3B activos | 8.192 probados (32.768 por defecto) | SWE-bench Pro V2 77,00; Multilingual 66,44 (modelo base) | Apache 2.0 | Solo NPU XDNA 2 con FastFlowLM |
| Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | SWE-bench Pro V2 73,31; Multilingual 63,44 | no disponible | Formatos estándar para GPU/CPU |
| Logics-SWE-Qwen3.6-35B-A3B (original de Logics-MLLM) | 35B totales, ~3B activos | no disponible | mismos resultados del fine-tune | Apache 2.0 | Pesos originales, sin conversión NPU |

## Limitaciones y advertencias

- Conversión no oficial y no afiliada a Logics-MLLM, Qwen, AMD ni al proyecto FastFlowLM; sin garantías de soporte.
- Solo funciona en NPU AMD XDNA 2 mediante FastFlowLM; no carga en Transformers, llama.cpp ni Ollama, y no es un GGUF.
- FastFlowLM advierte que no puede verificar que los ficheros de kernels (`--xclbin-folder`) coincidan con los esperados por la conversión.
- Contexto validado únicamente hasta 8.192 tokens; el valor por defecto del registro (32.768) no se ha probado y podría degradar el rendimiento o fallar.
- El modo de pensamiento no se examinó en las pruebas; con los ajustes por defecto las respuestas no incluían bloque de razonamiento.
- La instalación mediante `flm-add` no se probó de extremo a extremo y puede romper la carga de otros modelos si se configura `FLM_XCLBIN_PATH` sin enlazar los kernels estándar.
- Windows no fue probado; solo Linux con FastFlowLM 1.0.15.
- Riesgo de alucinación y sesgos: no documentados en la información disponible para esta conversión; aplican los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la procedencia y el comportamiento de los pesos recae en el usuario.
- Solo 11 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido y poca validación comunitaria.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/istitov/Logics-SWE-Qwen3.6-35B-A3B-NPU2
- Modelo base: https://huggingface.co/Logics-MLLM/Logics-SWE-Qwen3.6-35B-A3B
- Paper de destilación multi-profesor: https://arxiv.org/abs/2609.23377
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta `flm-add`: https://pypi.org/project/flm-add/
