# istitov/Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2

## Resumen

Este repositorio contiene una conversión no oficial del modelo Qwen3.6-35B-A3B en su variante "Heretic" (abliterada/uncensored) creada por llmfan46, reempaquetada en formato Q4NX para ejecutarse exclusivamente sobre NPUs AMD XDNA 2 (serie Ryzen AI 300 y posteriores) mediante el runtime FastFlowLM. No se trata de un GGUF ni de un modelo cargable en Transformers, llama.cpp u Ollama: es un artefacto de despliegue específico de hardware, pensado para inferencia local en portátiles con NPU sin GPU dedicada ni servicios en la nube.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, derivado de Qwen/Qwen3.6-35B-A3B. La modificación "Heretic" suprime la tendencia al rechazo editando directamente los pesos, sin reentrenamiento. Esta conversión concreta no entrena nada: solo recuantiza y reempaqueta los pesos originales de llmfan46 en el formato Q4NX de FastFlowLM, enlazándolos con los kernels estándar de Qwen3.6 del runtime.

Su relevancia es doble: por un lado, demuestra el flujo de trabajo para llevar modelos MoE modificados a NPUs de consumo; por otro, ilustra las limitaciones de ese ecosistema, donde el formato de pesos está acoplado a una versión concreta del runtime y no existe interoperabilidad con el resto del stack de inferencia. El contexto probado es de 32.768 tokens y el rendimiento medido en un Ryzen AI 9 HX 370 es de 14 a 18 tokens por segundo en decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen3.6 |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32.768 tokens (probado; valor por defecto del registro FastFlowLM) |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM, layout Q4_K en esta conversion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (no compatible con GGUF, safetensors, ONNX ni otros formatos estandar) |
| Tamano del repositorio | 22,1 GB |
| Runtime | FastFlowLM 1.0.7 (probado); 1.0.12 solo con prompt corto |
| Hardware objetivo | NPU AMD XDNA 2 (Ryzen AI 300 y posteriores) |
| Modalidad | Texto e imagen (image-text-to-text) |
| Cabeza MTP | Eliminada en esta conversion |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Qwen3.6-35B-A3B: un transformer MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de memoria elevada. El modelo base incorpora capacidades multimodales (entrada de texto e imagen) y una cabeza de predicción multi-token (MTP) que en esta conversión se ha descartado, dado que el motor Qwen3.6 de FastFlowLM no la utiliza. La plantilla de chat es la propia de FastFlowLM para Qwen3.6, copiada sin cambios, y el registro la clasifica como modelo de razonamiento (thinking) con posibilidad de desactivar ese modo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la documentación proporcionada. La modificación "Heretic" aplicada por llmfan46 no implica reentrenamiento: edita los pesos para suprimir respuestas de rechazo, con un coste medido en capacidad de MMLU 83,4 % frente a 83,7 % del modelo estándar, y una divergencia KL de 0,0015 respecto al original. Esta conversión añade únicamente la recuantización a Q4NX y el reempaquetado para los kernels de NPU; no introduce ningún entrenamiento ni ajuste adicional.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32.768 tokens.
- Razonamiento explícito en modo thinking, desactivable mediante la configuración del runtime.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.6 (sin benchmarks específicos publicados en esta ficha).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no confirmado en la documentación de esta conversión; debe verificarse contra la model card de Qwen3.6.
- Ejecución local íntegra en NPU, sin GPU ni conexión a servicios externos.
- Tasa de rechazos reducida: 10/100 frente a 83/100 del Qwen3.6 estándar, según mediciones de llmfan46 antes de la conversión.

## Casos de uso

- Asistentes locales en portátiles Ryzen AI: el modelo se ejecuta íntegramente en la NPU XDNA 2 con 14-18 tokens/s, lo que permite un asistente conversacional privado sin GPU dedicada ni envío de datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Procesamiento de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer y resumir información de capturas, diagramas o documentos escaneados en flujos de trabajo offline sobre el propio dispositivo.
- Redacción técnica y de ficción sin filtros excesivos: la supresión de rechazos resulta útil en escritura creativa, guiones o narrativa con temáticas sensibles donde los modelos estándar declinan peticiones legítimas.
- Investigación en seguridad y análisis de contenido: permite estudiar el comportamiento de modelos abliterados y comparar tasas de rechazo y calidad (MMLU 83,4 % frente a 83,7 %) en entornos controlados de evaluación.
- Análisis jurídico o médico preliminar: la reducción de rechazos evita que el modelo se niegue a tratar consultas que solo se parecen superficialmente a peticiones dañinas, aunque la salida requiere revisión humana obligatoria.
- Laboratorio de cuantización y despliegue en NPU: sirve como referencia práctica para convertir modelos MoE modificados a Q4NX y validar su ejecución con FastFlowLM, incluyendo la integración mediante la herramienta flm-add.
- Prototipado de agentes con contexto largo: los 32.768 tokens permiten mantener historiales extensos o documentos completos en memoria dentro de una conversación, con razonamiento multi-paso en modo thinking.

## Benchmarks y rendimiento

| Metrica | Este modelo (Heretic) | Qwen3.6-35B-A3B estandar |
|---|---|---|
| MMLU | 83,4 % | 83,7 % |
| Tasa de rechazos | 10/100 | 83/100 |
| Divergencia KL | 0,0015 | referencia |
| Decodificacion (Ryzen AI 9 HX 370) | 14-18 tokens/s | no disponible |
| Contexto probado | 32.768 tokens | no disponible |

Las cifras de MMLU, rechazos y divergencia KL son mediciones de llmfan46 sobre el modelo fuente, anteriores a la conversión a Q4NX; la cuantización puede alterarlas en cualquier dirección. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU) en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 y posteriores. El modelo no se ejecuta en GPU, CPU ni NPU de otras generaciones.
- Descarga de 22,1 GB; el espacio en disco debe cubrir además los kernels estándar de Qwen3.6 empaquetados con FastFlowLM.
- Memoria: no se especifica el consumo de RAM del sistema ni la memoria de la NPU; el tamaño de pesos en Q4NX ronda los 22 GB en disco, por lo que se requiere un equipo con al menos esa capacidad disponible en memoria compartida.
- Runtime: FastFlowLM 1.0.7 probado; 1.0.12 solo validado con prompt corto. Linux probado; Windows no probado.
- Instalación mediante flm-add (pipx, uv o pip en entorno virtual), exportando FLM_CONFIG_PATH y FLM_XCLBIN_PATH tras la instalación.
- Compatibilidad con OpenFlowLM solo usando los kernels cerrados de FastFlowLM (OFLM_QWEN36_ENGINE=closed); los kernels abiertos no leen el layout Q4_K de esta conversión y producen salida corrupta.
- Rendimiento medido: 14-18 tokens/s de decodificación en Ryzen AI 9 HX 370.
- No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Este repositorio (Qwen3.6-35B-A3B Heretic NPU2) | 35B totales / ~3B activos | 32.768 | Q4NX | NPU AMD XDNA 2 | Apache 2.0 |
| Qwen/Qwen3.6-35B-A3B (original) | 35B totales / ~3B activos | no disponible | safetensors | GPU/CPU | Apache 2.0 |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved | 35B totales / ~3B activos | no disponible | safetensors | GPU/CPU | Apache 2.0 |

La comparativa con alternativas de otros fabricantes o tamaños no está disponible en la información proporcionada. La diferencia clave frente a las dos variantes anteriores es el formato y el hardware: este repositorio solo funciona en NPUs XDNA 2 con FastFlowLM, mientras que los otros dos requieren stacks de inferencia convencionales.

## Limitaciones y advertencias

- El modelo está modificado para rechazar menos peticiones y puede generar contenido dañino, ofensivo o falso; el despliegue necesita una capa de moderación propia.
- Los rechazos se reducen, no se eliminan, y las cifras de la model card proceden del autor del modelo fuente, medidas antes de la cuantización.
- La cuantización Q4NX puede degradar la calidad respecto al modelo original; no se han publicado evaluaciones posteriores a la conversión.
- Acoplamiento estricto al runtime: una actualización de FastFlowLM que cambie el formato de pesos inutiliza el modelo hasta una nueva conversión.
- Sin interoperabilidad: no carga en Transformers, llama.cpp, Ollama, vLLM ni TGI, lo que limita su uso a un único ecosistema y hardware.
- Requiere hardware específico (NPU XDNA 2); no hay soporte para GPU ni CPU.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la documentación disponible.
- La cabeza MTP fue eliminada, por lo que no se beneficia de decodificación especulativa nativa.
- Conversión no oficial, sin afiliación ni respaldo de Qwen, llmfan46, AMD o el proyecto FastFlowLM.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y el cumplimiento normativo recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2
- Modelo fuente (llmfan46): https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- OpenFlowLM (fork comunitario): https://github.com/Atomic-Germ/OpenFlowLM-Next
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Coleccion de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
