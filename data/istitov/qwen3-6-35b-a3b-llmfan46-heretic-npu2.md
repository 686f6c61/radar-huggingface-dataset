# istitov/Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2

## Resumen

Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2 es una conversión no oficial de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, publicada por el usuario istitov. Parte del modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved, que a su vez deriva de Qwen/Qwen3.6-35B-A3B. La modificación "Heretic" suprime parte de los rechazos del modelo original mediante edición de pesos, sin reentrenamiento, y esta conversión únicamente recuantiza y reempaqueta esos pesos en el formato Q4NX propietario de FastFlowLM.

El interés principal de esta ficha no está en el modelo en sí, sino en su formato de despliegue: es un artefacto pensado exclusivamente para ejecutarse en las NPU AMD XDNA 2 (familia Ryzen AI 300 y posteriores) mediante el runtime FastFlowLM. No es un GGUF, no carga en Transformers, llama.cpp ni Ollama, y requiere un proceso de instalación manual con la herramienta comunitaria flm-add. El repositorio ocupa 22,1 GB y declara una ventana de contexto probada de 32.768 tokens.

La relevancia es acotada pero clara: permite ejecutar un MoE de 35B con capacidades multimodales (texto e imagen) de forma local en un portátil con NPU Ryzen AI, sin GPU dedicada ni servicio en la nube, a costa de un ecosistema de tooling frágil y de un modelo deliberadamente descensurado cuyas implicaciones de seguridad recaen por completo en quien lo despliega.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), etiqueta qwen3_5_moe; cabecera MTP eliminada en esta conversión |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | Aproximadamente 3B (según nombre del modelo) |
| Longitud de contexto | 32.768 tokens probados (valor por defecto del registro de FastFlowLM) |
| Tipos de cuantización | Q4NX (formato propio de FastFlowLM); no disponible el detalle exacto de bits por tensor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX para FastFlowLM; no es GGUF ni safetensors |
| Runtime | FastFlowLM 1.0.7 probado; 1.0.12 solo con prompt corto; OpenFlowLM con `OFLM_QWEN36_ENGINE=closed` |
| Hardware objetivo | NPU AMD XDNA 2 (Ryzen AI 300 y posteriores) |
| Tamaño del repositorio | 22,1 GB |
| Modalidad | image-text-to-text |
| Modelo base | llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved |
| Descargas / likes | 181 / 1 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos de Qwen (etiqueta de arquitectura qwen3_5_moe), con 35B de parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamaño. El modelo base de llmfan46 incorpora una cabecera MTP (multi-token prediction) que esta conversión descarta explícitamente, porque el motor Qwen3.6 de FastFlowLM no la utiliza. La variante "Heretic" modifica los pesos para reducir la tasa de rechazos sin reentrenar; según las cifras del autor del modelo base, esto rebaja los rechazos de 83/100 a 10/100 con una divergencia KL de 0,0015 y un coste de capacidad pequeño pero no nulo (MMLU 83,4 % frente a 83,7 % del modelo original).

Esta conversión concreta no entrena nada: solo recuantiza a Q4NX y reempaqueta los pesos contra los kernels estándar de FastFlowLM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la información proporcionada. La plantilla de chat es la propia de FastFlowLM para Qwen3.6, copiada sin cambios, y el registro la marca como modelo de razonamiento cuyo modo "thinking" puede desactivarse.

## Capacidades

- Generación de texto conversacional multi-turno con una ventana probada de 32.768 tokens.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y conversación sobre imágenes.
- Modo de razonamiento (thinking) activable y desactivable según la plantilla de FastFlowLM.
- Razonamiento de varios pasos y matemáticas, heredado del modelo Qwen3.6 subyacente.
- Generación de código, con las capacidades del modelo base (sin datos de benchmark específicos en esta conversión).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta conversión.
- Comportamiento descensurado: tasa de rechazos reducida (10/100 frente a 83/100 del original según el autor del modelo base), lo que amplía el rango de peticiones que atiende, incluidas las legítimas que el modelo original rechazaba por similitud superficial con peticiones dañinas.

## Casos de uso

- Asistente local en portátil con Ryzen AI: desplegar el modelo en la NPU de un portátil sin GPU dedicada para conversación privada y sin conexión, aprovechando los 14-18 tokens/s medidos en un Ryzen AI 9 HX 370.
- Análisis de documentos e imágenes en local: al aceptar entrada image-text-to-text, sirve para extraer y resumir información de capturas, diagramas o fotografías dentro de un flujo de trabajo que no puede enviar datos a la nube.
- Redacción técnica y de ficción sin filtros excesivos: útil para autores que necesitan tramas, diálogos o escenas que modelos con alineación estricta rechazan, con la advertencia de que la supresión de rechazos no distingue peticiones legítimas de dañinas.
- Investigación en seguridad y análisis de contenido: permite estudiar cómo responde un modelo descensurado a peticiones sensibles, comparándolo con el modelo original (MMLU 83,4 % frente a 83,7 %) para medir el coste de la eliminación de rechazos.
- Evaluación de runtimes NPU: sirve como banco de pruebas para medir latencia y throughput de FastFlowLM con un MoE de 35B en XDNA 2, útil para decidir si la NPU es viable frente a GPU para un despliegue concreto.
- Prototipado de agentes con contexto largo: los 32.768 tokens permiten mantener historiales de conversación y documentos extensos en tareas de razonamiento multi-paso ejecutadas íntegramente en local.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del autor del modelo base y de las pruebas del conversor, no de una evaluación independiente de esta cuantización.

| Métrica | Este modelo (Q4NX) | Qwen3.6-35B-A3B original |
|---|---|---|
| MMLU | No medido tras la conversión | 83,4 % (Heretic) frente a 83,7 % (original) |
| Rechazos | No medido tras la conversión | 10/100 (Heretic) frente a 83/100 (original) |
| Divergencia KL | No disponible | 0,0015 |
| Velocidad de decodificación | 14-18 tokens/s en Ryzen AI 9 HX 370 | No disponible |
| Contexto probado | 32.768 tokens | No disponible |

No se han publicado resultados de benchmarks (HumanEval, GSM8K, MMLU-Pro, etc.) en la información disponible para esta conversión concreta. La cuantización puede alterar tanto la tasa de rechazos como la capacidad, en cualquier dirección.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria (Ryzen AI 300 y posteriores); el modelo no funciona en GPU ni en CPU a través de este repositorio.
- Descarga de 22,1 GB, por lo que se necesita al menos ese espacio libre más el de la caché de FastFlowLM.
- VRAM: no aplica; el modelo se ejecuta en la NPU. No disponible el consumo exacto de memoria del sistema.
- GPU recomendadas: no aplica. El runtime objetivo es la NPU; no hay soporte para A100, H100 ni RTX 4090 en este formato.
- Cabe en un portátil consumer con Ryzen AI 9 HX 370, con 14-18 tokens/s de decodificación medidos.
- Despliegue: FastFlowLM 1.0.7 (probado) o 1.0.12 (solo prompt corto), con instalación mediante flm-add; OpenFlowLM como alternativa con `OFLM_QWEN36_ENGINE=closed`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14-18 tokens/s de decodificación en Ryzen AI 9 HX 370; no disponible la latencia de prefill ni el throughput con prompts largos.
- Solo Linux probado; Windows no fue testeado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.6-35B-A3B Heretic NPU2) | 35B totales, ~3B activos | 32.768 tokens probados | Q4NX / FastFlowLM en NPU XDNA 2 | Apache 2.0 | 181 descargas, 1 like |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved | 35B totales, ~3B activos | No disponible | Pesos originales con cabecera MTP | No disponible | Modelo base de esta conversión |
| Qwen/Qwen3.6-35B-A3B | 35B totales, ~3B activos | No disponible | Pesos originales, ecosistema estándar | No disponible | Modelo oficial de referencia |
| Qwen3.5-9B (stock, FastFlowLM) | 9B | No disponible | Q4NX / FastFlowLM en NPU XDNA 2 | No disponible | Incluido en el catálogo de FastFlowLM |

La comparación relevante es de ecosistema: frente a los pesos originales, esta conversión sacrifica portabilidad (solo NPU, solo Linux, solo FastFlowLM) a cambio de ejecución local sin GPU. Frente a un modelo stock del catálogo de FastFlowLM, gana tamaño y capacidades multimodales a cambio de un proceso de instalación manual y de un riesgo de rotura cuando el runtime cambie el formato de pesos.

## Limitaciones y advertencias

- Modelo descensurado: puede producir contenido dañino, ofensivo o falso que otros modelos rechazan. La responsabilidad de uso y de la capa de moderación recae en quien despliega.
- La supresión de rechazos no distingue peticiones legítimas de dañinas; los rechazos se reducen, no se eliminan, y la cuantización puede alterar esa tasa en cualquier dirección.
- Conversión no oficial, sin afiliación con Qwen, llmfan46, AMD ni el proyecto FastFlowLM.
- Solo funciona en NPU AMD XDNA 2 con FastFlowLM; no carga en Transformers, llama.cpp, Ollama ni vLLM, y no es un GGUF.
- Solo Linux probado; Windows no fue testeado.
- Un cambio de formato de pesos en una versión futura de FastFlowLM puede dejar el modelo inservible hasta una nueva conversión.
- La instalación con flm-add puede romper los modelos propios de FastFlowLM si no se enlazan también los kernels estándar en `~/.config/flm/xclbins/`; se documenta un fallo observado con Qwen3.5-9B stock en FastFlowLM 1.0.15.
- Idiomas soportados no disponibles; riesgo de alucinación no cuantificado en esta conversión.
- Licencia Apache 2.0 declarada, pero conviene verificar la licencia del modelo base y del modelo Qwen original antes de un uso comercial.
- Sin datos de benchmarks independientes para esta cuantización; las cifras de MMLU y rechazos son del autor del modelo base y previas a la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- OpenFlowLM (fork comunitario): https://github.com/Atomic-Germ/OpenFlowLM-Next
- Herramienta de instalación flm-add: https://pypi.org/project/flm-add/
- Colección de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
