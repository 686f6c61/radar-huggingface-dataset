# amd/gemma-4-e4b-it-mobius-int4_rai_1.9.0_m_1.0.1_npu

## Resumen

El modelo `amd/gemma-4-e4b-it-mobius-int4_rai_1.9.0_m_1.0.1_npu` es una distribución optimizada de Gemma 4 E4B IT publicada por AMD para su plataforma Ryzen AI. Se trata de una versión cuantizada a INT4 y compilada en formato ONNX, empaquetada específicamente para ejecutarse sobre la unidad de procesamiento neuronal (NPU) integrada en los procesadores AMD Ryzen AI mediante el runtime RAI 1.9.0 y el modelo de despliegue M 1.0.1. El sufijo "mobius" hace referencia al pipeline de compilación y empaquetado de AMD para aceleradores locales.

El modelo base es la variante instruct (IT) de Gemma 4 con 4 mil millones de parámetros efectivos, orientada a generación de texto y conversación. AMD redistribuye esta versión con licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en Hugging Face. Su relevancia radica en que permite ejecutar un modelo de lenguaje de tamaño medio de forma local sobre hardware de consumo con NPU dedicada, sin depender de GPU discreta ni de servicios en la nube.

La ficha se limita a los datos disponibles en la información proporcionada. Al tratarse de un artefacto de despliegue derivado de un modelo base, muchos detalles de entrenamiento y benchmarks no se publican en esta página y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E4B IT); empaquetado ONNX para NPU Ryzen AI |
| Parametros totales | no disponible (modelo base de 4B efectivos segun el nombre E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (runtime RAI 1.9.0, perfil M 1.0.1 NPU) |

## Arquitectura y entrenamiento

El artefacto es una compilación del modelo Gemma 4 E4B IT orientada a la NPU de AMD Ryzen AI. El modelo base sigue la arquitectura transformer de la familia Gemma, en su variante instruct afinada para conversación y generación de texto. El proceso de AMD consiste en cuantizar los pesos a INT4 y exportarlos a ONNX con un perfil de ejecución específico (`m_1.0.1_npu`) compatible con el runtime RAI 1.9.0, de modo que la inferencia se acelere en la NPU integrada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base incorporó RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización INT4 y el pipeline de compilación para NPU. Todos estos datos se marcan como no disponibles.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Modelo de tipo instruct, afinado para seguir instrucciones.
- Ejecución local acelerada por NPU Ryzen AI mediante ONNX y el runtime RAI.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los tags del repositorio.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Asistentes locales en portátiles y equipos de sobremesa con Ryzen AI: el modelo se ejecuta sobre la NPU integrada, liberando la CPU y la GPU para otras tareas y permitiendo un asistente conversacional sin conexión.
- Procesamiento de texto en el borde (edge computing): al no requerir GPU discreta ni nube, encaja en despliegues donde la privacidad de los datos es crítica, como entornos sanitarios o financieros.
- Generación de borradores y resúmenes en herramientas de productividad: el modelo instruct puede redactar y resumir texto en inglés dentro de aplicaciones de escritorio que aprovechen la NPU.
- Chatbots de atención al cliente en local: para escenarios con requisitos de baja latencia y sin exposición de datos a terceros, ejecutando la inferencia en el propio dispositivo.
- Prototipado de aplicaciones de IA en hardware AMD: sirve como referencia para desarrolladores que quieran validar pipelines ONNX y el runtime RAI antes de escalar a modelos mayores.
- Filtrado y clasificación de texto en tiempo real: tareas de moderación o etiquetado que se benefician de la inferencia de baja latencia en NPU.
- Educación e investigación: permite experimentar con modelos de 4B en equipos de consumo sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente; el modelo está diseñado para ejecutarse en NPU Ryzen AI, no en GPU.
- GPU recomendadas: no aplica para este artefacto (orientado a NPU). El modelo base podría ejecutarse en GPU, pero esta compilación es específica de Ryzen AI.
- Cabe en consumer GPU: el artefacto está pensado para NPU de procesadores AMD Ryzen AI; no se documenta compatibilidad con GPU de consumo.
- Opciones de despliegue: runtime RAI 1.9.0 con perfil NPU `m_1.0.1_npu`; formato ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta distribución.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 18,2 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| amd/gemma-4-e4b-it-mobius-int4_rai_1.9.0_m_1.0.1_npu | 4B efectivos (según nombre) | no disponible | apache-2.0 | ONNX / NPU Ryzen AI |
| Gemma 4 E4B IT (base) | 4B efectivos | no disponible | no disponible en esta ficha | safetensors / GPU-CPU |
| Alternativas de 4B para edge | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idioma: solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Específico de hardware: la compilación está atada a la NPU Ryzen AI y al runtime RAI 1.9.0; no es portable a otras plataformas sin recompilación.
- Cuantización INT4: puede degradar la calidad respecto al modelo base en tareas sensibles a la precisión numérica.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma y del acceso gated.
- Datos de entrenamiento y benchmarks no publicados en esta página: dificulta la evaluación rigurosa antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/amd/gemma-4-e4b-it-mobius-int4_rai_1.9.0_m_1.0.1_npu
