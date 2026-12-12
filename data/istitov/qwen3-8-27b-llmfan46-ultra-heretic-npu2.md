# istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2

## Resumen

Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2 es una conversión comunitaria no oficial del modelo denso Qwen3.8-27B (27 000 millones de parámetros) publicado por llmfan46 en su variante "Heretic", una edición de pesos orientada a reducir los rechazos del modelo original de Qwen. El trabajo de istitov consiste únicamente en recuantizar y reempaquetar esos pesos en el formato Q4NX de FastFlowLM para que se ejecuten sobre las NPU AMD XDNA 2 (familia Ryzen AI 300 en adelante). No se ha entrenado nada nuevo: los cambios de comportamiento proceden del autor del modelo base.

La relevancia de esta ficha es acotada y muy específica: no es un GGUF, no carga en Transformers, llama.cpp ni Ollama, y solo funciona a través del runtime FastFlowLM en Linux. Su interés práctico es permitir inferencia local de un modelo de 27B con capacidades de imagen y texto en un portátil con NPU Ryzen AI, sin GPU dedicada ni servicios en la nube. El repositorio ocupa 18,1 GB y acumula 90 descargas en el momento de la consulta.

Arquitectura transformer densa con cabeza de predicción multi-token (MTP) preservada, contexto por defecto de 4096 tokens y hasta 16 377 según la documentación de FastFlowLM. La licencia declarada es Apache 2.0, aunque se trata de un derivado de un derivado y conviene revisar las condiciones del modelo original de Qwen antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza de predicción multi-token (MTP) |
| Parametros totales | 27 000 millones (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens por defecto; 8192 probados; hasta 16 377 documentados en FastFlowLM desde la versión 1.0.13 |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM); no hay otras cuantizaciones en este repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (no es GGUF; incompatible con Transformers, llama.cpp y Ollama) |
| Tamano del repositorio | 18,1 GB |
| Modalidad | Imagen y texto (pipeline image-text-to-text) |
| Runtime requerido | FastFlowLM 1.0.15 o superior, Linux, NPU AMD XDNA 2 |
| Modelo base | llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1 |
| Modelo original | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27B parámetros con una cabeza MTP que genera tokens candidatos para decodificación especulativa. Esta conversión conserva dicha cabeza: desde FastFlowLM 1.0.14 los borradores se validan con muestreo especulativo estándar, de modo que la salida muestreada sigue la distribución propia del modelo. La plantilla de chat es la de Qwen3.8 copiada sin cambios desde FastFlowLM, y el registro del runtime lo clasifica como modelo con modo de razonamiento (etiquetas think).

No se ha realizado ningún entrenamiento en esta conversión. El proceso consiste en recuantizar a Q4NX los pesos de la variante Heretic de llmfan46 y registrarlos contra los kernels stock de FastFlowLM correspondientes a la familia qwen3.8-mtp. La modificación de comportamiento del modelo base es obra de Heretic, una técnica de edición de pesos que suprime los rechazos sin reentrenamiento. Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada y deben consultarse en la model card de Qwen.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Qwen3.8.
- Entrada de imágenes junto con texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, según el registro de FastFlowLM.
- Decodificación especulativa mediante la cabeza MTP preservada.
- Reducción de rechazos: 3 de 100 rechazos frente a 91 de 100 del Qwen3.8 stock, con divergencia KL de 0,0244 (cifras del autor del modelo base, medidas antes de la conversión).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.

## Casos de uso

- Asistencia local en portátil con Ryzen AI: ejecutar un modelo de 27B con contexto de 8192 tokens directamente en la NPU XDNA 2, sin GPU dedicada ni conexión a la nube, útil en entornos con requisitos de privacidad o sin infraestructura de aceleradores.
- Redacción y edición de ficción: la supresión de rechazos permite abordar escenas violentas, conflictos morales o diálogos con contenido sensible que los modelos stock suavizan o declinan, un caso que el propio autor del modelo cita entre los motivos de la edición.
- Trabajo en seguridad y análisis de vulnerabilidades: generar y discutir cargas útiles, vectores de ataque o explicaciones de exploits que los modelos alineados suelen rechazar por parecido superficial con peticiones dañinas, siempre dentro de un marco de pruebas autorizadas.
- Documentación legal y médica: resumir o reformular material clínico o jurídico con terminología explícita que los modelos stock pueden diluir por precaución, manteniendo la fidelidad terminológica.
- Análisis de imágenes en local: al aceptar entrada de imagen y texto, sirve para describir capturas, diagramas o documentos escaneados en un flujo completamente offline sobre la NPU.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP acelera la generación en el hardware objetivo y permite experimentar con bucles de razonamiento multi-paso en un equipo de sobremesa o portátil, aceptando el throughput reducido a cambio de no depender de la nube.
- Evaluación comparativa de alineación: útil como contrapunto en estudios sobre rechazos y sesgos, comparando su comportamiento con el Qwen3.8 stock sobre el mismo conjunto de peticiones.

## Benchmarks y rendimiento

| Metrica | Este modelo (Heretic) | Qwen3.8 stock |
|---|---|---|
| MMLU | 82,8 % | 83,4 % |
| Rechazos (sobre 100 peticiones) | 3 | 91 |
| Divergencia KL | 0,0244 | Referencia |

| Metrica de inferencia | Valor |
|---|---|
| Velocidad de decodificación (FastFlowLM 1.0.15, Ryzen AI 9 HX 370) | 2,5–3,8 tokens/s |
| Velocidad de decodificación (FastFlowLM 1.0.7, mismo hardware) | 1,4–2,7 tokens/s |

Las cifras de MMLU, rechazos y divergencia KL son del autor del modelo base y se midieron antes de la conversión a Q4NX; la cuantización puede alterarlas en cualquier dirección. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks estándar para esta conversión.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria (Ryzen AI 300 en adelante); el modelo no se ejecuta en GPU ni en CPU.
- Sistema operativo Linux; Windows no fue probado según la model card.
- FastFlowLM 1.0.15 o superior; probado con 1.0.7, 1.0.12 y 1.0.15 (estas dos últimas solo con prompts cortos).
- Espacio en disco: 18,1 GB para los pesos.
- VRAM dedicada: no aplica; el modelo reside en la memoria compartida del sistema y se ejecuta en la NPU.
- No cabe ni se puede ejecutar en GPU de consumo (RTX 4090, etc.) ni en Apple Silicon con este formato.
- Opciones de despliegue: `flm run` para uso interactivo y `flm serve` para exponerlo como servicio local con el identificador `qwen3.8-27b-llmfan46-ultra-heretic-npu2:local`; la herramienta comunitaria `flm-add` permite instalarlo y registrarlo en versiones anteriores de FastFlowLM.
- Throughput estimado: 2,5–3,8 tokens/s en decodificación con FastFlowLM 1.0.15 sobre Ryzen AI 9 HX 370; es un ritmo bajo, adecuado para uso interactivo pausado pero no para servicios de alta concurrencia.
- OpenFlowLM no ejecuta este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2 (este) | 27B denso | 4096 por defecto, hasta 16 377 | Q4NX, FastFlowLM, NPU XDNA 2 | Apache 2.0 | Rechazos reducidos; MMLU 82,8 % |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1 | 27B denso | No disponible | Pesos originales del autor base | Apache 2.0 | Fuente de esta conversión; requiere otro runtime |
| Qwen/Qwen3.8-27B (stock) | 27B denso | No disponible | Formatos estándar de Qwen | Apache 2.0 | MMLU 83,4 %; 91 de 100 rechazos |
| Conversiones NPU2 Heretic de la colección de istitov | Varios | Variable | Q4NX, FastFlowLM | Apache 2.0 | Misma familia de kernels qwen3.8-mtp |

La comparación con alternativas de otros fabricantes en el mismo rango de tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido editado para rechazar menos; puede producir contenido dañino, ofensivo o falso que otros modelos declinan. La responsabilidad de uso y de la capa de moderación recae en quien despliega.
- Los rechazos se reducen, no se eliminan; las cifras de rechazo son del autor del modelo base y previas a la cuantización, que puede modificarlas.
- El efecto de la edición Heretic sobre las capacidades generales es desconocido; la única referencia es la caída de MMLU de 83,4 % a 82,8 %.
- Solo funciona en NPU AMD XDNA 2 con FastFlowLM sobre Linux; no es portable a otros runtimes ni a GPU.
- FastFlowLM advierte que no puede verificar que los archivos del modelo coincidan con los kernels stock indicados por `--xclbin-folder`.
- La ruta de instalación con `--model-dir` se probó con la conversión v2 de la misma serie, no con los archivos de este repositorio.
- Throughput muy bajo (2,5–3,8 tokens/s), lo que limita su uso a interacción individual y no a servicios concurrentes.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe debe verificarse en la model card de Qwen.
- Es una conversión comunitaria no afiliada ni respaldada por Qwen, llmfan46, AMD ni el proyecto FastFlowLM.
- El autor del modelo base ha renombrado dos veces los repositorios de origen; los hashes no han cambiado, pero conviene fijar la revisión al descargar.
- Licencia Apache 2.0 declarada, pero al ser un derivado de un derivado conviene revisar los términos del Qwen3.8-27B original antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2
- Modelo base (llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen3.8-27B
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Colección de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
