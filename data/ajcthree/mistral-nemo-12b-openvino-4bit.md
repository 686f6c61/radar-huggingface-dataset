# AJCThree/mistral-nemo-12b-openvino-4bit

## Resumen

`AJCThree/mistral-nemo-12b-openvino-4bit` es una conversión comunitaria a OpenVINO con cuantización de 4 bits del modelo `mistralai/Mistral-Nemo-Instruct-2407`. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: el autor (AJCThree) ha tomado los pesos originales de Mistral AI y los ha optimizado mediante NNCF (Neural Network Compression Framework) para su ejecución eficiente en hardware Intel (CPU, iGPU y NPU) a través del runtime de OpenVINO. El repositorio ocupa 7,0 GB, lo que refleja la reducción de tamaño respecto a los aproximadamente 24 GB que ocuparían los pesos en BF16.

El modelo subyacente, Mistral-Nemo-Instruct-2407, es un transformer decoder-only de 12 mil millones de parámetros desarrollado conjuntamente por Mistral AI y NVIDIA, con una ventana de contexto nativa de 128 000 tokens y licencia Apache 2.0. Está afinado para instrucciones y conversación, y destaca por su buen rendimiento en tareas de razonamiento, código y multilingüismo para su tamaño. La versión aquí descrita conserva esas capacidades pero las empaqueta en un formato que permite inferencia en equipos sin GPU dedicada de gran VRAM.

La relevancia de esta ficha radica en que cubre un nicho muy concreto: desarrolladores que quieren desplegar un modelo de 12B en entornos Intel sin depender de CUDA. La model card del autor es prácticamente la plantilla automática de Hugging Face sin rellenar, por lo que la mayor parte de los datos técnicos proceden del modelo base y de las convenciones de OpenVINO/NNCF, no de documentación específica del autor. Esto se indica explícitamente en cada apartado donde corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (denso, no MoE); pesos convertidos a OpenVINO IR con cuantizacion NNCF de 4 bits |
| Parametros totales | 12 000 millones (12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada de Mistral-Nemo-Instruct-2407) |
| Tipos de cuantizacion | 4 bits (NNCF, weight-only); el repositorio no documenta otros niveles |
| Idiomas soportados | No disponible en la model card; el modelo base declara soporte multilingue (ingles, frances, aleman, espanol, italiano, portugues, chino, japones, coreano, arabe, hindi, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF); tamano del repo 7,0 GB |
| Libreria declarada | transformers |
| Pipeline | text-generation |
| Modelo base | mistralai/Mistral-Nemo-Instruct-2407 |
| Descargas / likes | 35 / 0 (a fecha de la informacion) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-Nemo-Instruct-2407: un transformer decoder-only denso de 12B parámetros con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm. Emplea un tokenizador con vocabulario de 131 072 tokens (Tekken), lo que mejora la eficiencia en la tokenización de código y de idiomas no ingleses. El contexto nativo es de 128 000 tokens, alcanzado mediante ajuste posicional sobre una base inicial menor. No se trata de un modelo MoE: todos los parámetros se activan en cada forward pass.

El entrenamiento original fue realizado por Mistral AI y NVIDIA; la información pública indica que se entrenó sobre un corpus de varios billones de tokens con datos web, código y material multilingüe, seguido de un ajuste supervisado y optimización por preferencias para el comportamiento instruct. La model card del repositorio aquí descrito no aporta detalles adicionales sobre el dataset, el número exacto de tokens ni el proceso de alineación, por lo que esos datos se consideran no disponibles a nivel de esta conversión.

La innovación técnica de esta versión concreta es la conversión a OpenVINO con cuantización de pesos a 4 bits mediante NNCF. Esto reduce el peso en disco y en memoria de ~24 GB (BF16) a 7,0 GB, permitiendo ejecutar el modelo en CPU Intel modernas y en iGPU/NPU con memoria compartida. La cuantización es weight-only, de modo que las activaciones se mantienen en mayor precisión, lo que suele preservar mejor la calidad que una cuantización completa a 4 bits de pesos y activaciones. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat instruct (rol system/user/assistant).
- Razonamiento y resolución de problemas de complejidad media, incluyendo matemáticas y lógica.
- Generación y comprensión de código en múltiples lenguajes, favorecida por el tokenizador Tekken de 131 072 tokens.
- Capacidades multilingües heredadas del modelo base (el repositorio no las enumera explícitamente).
- Soporte de tool calling / function calling en el modelo base; no verificado en esta conversión OpenVINO.
- Capacidad de manejar contextos largos (hasta 128 000 tokens) para resumen de documentos y conversaciones extensas.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).
- No se documentan capacidades de agente autónomo multi-paso específicas más allá de las del modelo base.

## Casos de uso

- Asistente conversacional en CPU Intel: al estar cuantizado a 4 bits y en formato OpenVINO, puede desplegarse en servidores sin GPU dedicada, gestionando diálogos multi-turno con contexto de hasta 128 000 tokens en aplicaciones de atención al cliente.
- Resumen de documentos largos en entornos de escritorio: informes, contratos o expedientes que superan los 50 000 tokens pueden procesarse en una sola pasada gracias a la ventana de contexto, sin necesidad de fragmentación agresiva.
- Generación de código en estaciones de trabajo sin CUDA: integrable en editores o pipelines locales mediante la API de transformers con backend OpenVINO, aprovechando el vocabulario Tekken para código.
- Procesamiento por lotes en servidores de bajo coste: la reducción a 7 GB permite ejecutar el modelo en instancias cloud con CPU Intel y memoria RAM moderada, útil para tareas de clasificación, extracción y reescritura de texto a gran escala.
- Prototipado y pruebas en portátiles Intel con iGPU/NPU: permite validar prompts, plantillas y flujos de agente en local antes de escalar a infraestructura mayor.
- Traducción y adaptación de contenido multilingüe: el modelo base cubre varios idiomas europeos y asiáticos, adecuado para localización de documentación técnica o correos.
- Enriquecimiento de datos y anotación semiautomática: generación de resúmenes, etiquetas y respuestas sintéticas en pipelines de preparación de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio es la plantilla automática de Hugging Face y no incluye evaluaciones. Tampoco se documentan métricas de latencia o throughput para la versión OpenVINO 4-bit. Cualquier cifra de benchmarks del modelo base (Mistral-Nemo-Instruct-2407) debe consultarse en la documentación oficial de Mistral AI, no en este repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~7 GB de pesos en 4 bits; con overhead de runtime y KV cache para contextos largos, se recomienda al menos 12-16 GB de memoria disponible.
- GPU recomendadas: no requiere GPU; está pensado para CPU Intel (con AVX2/AVX-512), iGPU Intel y NPU. En GPU NVIDIA/AMD no es el formato óptimo (OpenVINO soporta GPU Intel; para otras GPU conviene usar los pesos originales en safetensors o GGUF).
- ¿Cabe en consumer GPU? El formato no está orientado a GPU de consumo; en términos de memoria, 7 GB caben en una RTX 3060 de 12 GB o superior, pero requeriría conversión a otro runtime.
- Opciones de despliegue: OpenVINO Runtime, Optimum-Intel con transformers, OpenVINO GenAI. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin reconversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| AJCThree/mistral-nemo-12b-openvino-4bit | 12B | 128 000 | OpenVINO IR 4-bit | Apache 2.0 | Despliegue en hardware Intel |
| mistralai/Mistral-Nemo-Instruct-2407 | 12B | 128 000 | safetensors BF16 | Apache 2.0 | Modelo base original, referencia de calidad |
| Mistral 7B Instruct v0.3 | 7B | 32 000 | safetensors, GGUF | Apache 2.0 | Alternativa mas ligera, menor contexto |
| Qwen2.5-14B-Instruct | 14B | 128 000 | safetensors, GGUF | Apache 2.0 | Competidor directo en tamano y contexto |

La comparativa se limita a características estructurales; no se dispone de datos de rendimiento de esta conversión concreta para comparar empíricamente.

## Limitaciones y advertencias

- La model card del autor no documenta sesgos, riesgos ni evaluaciones de seguridad; se heredan los del modelo base, que pueden incluir sesgos de género, culturales y geográficos presentes en datos web.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica de fidelidad en esta conversión.
- La cuantización a 4 bits puede degradar ligeramente la calidad respecto al modelo en BF16, especialmente en tareas de razonamiento matemático y generación de código; no se han publicado métricas que cuantifiquen esta pérdida.
- El repositorio no especifica los idiomas soportados; la cobertura multilingüe debe validarse empíricamente para cada caso.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir las condiciones del modelo base y verificar que la conversión no introduce restricciones adicionales.
- Compatibilidad limitada al ecosistema OpenVINO/Intel; no es un artefacto portable a otros runtimes sin reconversión.
- El repositorio tiene muy poca tracción (35 descargas, 0 likes) y la documentación es mínima; para producción conviene validar la calidad de la conversión frente al modelo original.
- No se documentan requisitos de memoria para contextos de 128 000 tokens; el KV cache puede consumir varios GB adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AJCThree/mistral-nemo-12b-openvino-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Documentación de OpenVINO: https://docs.openvino.ai
- NNCF (Neural Network Compression Framework): https://github.com/openvinotoolkit/nncf
- Optimum-Intel: https://github.com/huggingface/optimum-intel
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
