# miles76/Inkling-2-Mini-Super-Coder

## Resumen

Inkling-2-Mini-Super-Coder es una versión en formato GGUF del modelo Inkling-2-Mini, desarrollado originalmente por Thinking Machines y publicado en Hugging Face por el usuario miles76. Se trata de un merge de pesos que combina el modelo base con adaptadores LoRA orientados a generación de código y resolución de problemas técnicos, fusionados con `llama-export-lora` de llama.cpp a una intensidad reducida para equilibrar rendimiento y estabilidad. El resultado es un modelo multimodal (image-text-to-text) listo para ejecutarse en runtimes GGUF como llama.cpp, LM Studio u Ollama.

Con 26.070.385.152 parámetros (aproximadamente 26 mil millones), el modelo se posiciona en la gama de modelos densos de tamaño medio-grande, con soporte declarado de visión mediante un proyector multimodal separado (`mmproj`). El repositorio ocupa 104,2 GB, lo que refleja la presencia de múltiples cuantizaciones GGUF en lugar de un único fichero de pesos.

Su relevancia radica en ofrecer una variante especializada para *agentic coding* y tareas de visión dentro del ecosistema llama.cpp, con licencia Apache 2.0, lo que facilita su adopción tanto en investigación como en despliegues comerciales. No obstante, la información pública disponible es limitada: no se detallan los datos de entrenamiento, los idiomas soportados ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal image-text-to-text) |
| Parámetros totales | 26.070.385.152 (~26,07 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de uso con `-c 32768`) |
| Tipos de cuantización | GGUF (cuantizaciones múltiples; el repo ocupa 104,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más proyector multimodal `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Thinking Machines/Inkling-2-Mini. Por el pipeline declarado (`image-text-to-text`) y la presencia de un fichero `mmproj` separado, se trata de un modelo multimodal que combina un codificador visual con un modelo de lenguaje, siguiendo el patrón habitual de los modelos vision-language desplegables en llama.cpp. El número de parámetros (26,07 mil millones) corresponde a los pesos en safetensors del modelo base.

El proceso de creación de esta variante consistió en fusionar adaptadores LoRA orientados a código sobre el modelo base (referido en la model card como `nokeepai/Inkling-2-Mini-Prime`) mediante `llama-export-lora`, aplicados a intensidad reducida. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Generación y asistencia en código, reforzada mediante el merge del adaptador LoRA de programación.
- Razonamiento técnico y resolución de problemas de ingeniería.
- Procesamiento de imágenes junto con texto (image-text-to-text) mediante el proyector multimodal.
- Orientación a flujos de *agentic coding*, según las etiquetas del repositorio.
- Compatibilidad con runtimes GGUF: llama.cpp, LM Studio, Ollama y otros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y completar código en un entorno de escritorio con llama.cpp o LM Studio, sin depender de servicios en la nube, gracias a su formato GGUF y licencia Apache 2.0.
- Revisión de código con capturas de pantalla: al aceptar entrada de imagen y texto, puede analizar capturas de errores, diagramas de arquitectura o interfaces para sugerir correcciones o explicar el problema.
- Automatización de tareas de refactorización: integrado en scripts que invocan `llama-server`, puede procesar fragmentos de código y proponer versiones refactorizadas dentro de un pipeline de desarrollo.
- Agentes de codificación multi-paso: las etiquetas de *agentic coding* sugieren su uso en bucles de razonamiento donde el modelo planifica, escribe y verifica código de forma iterativa, siempre que se implemente la orquestación externa.
- Documentación técnica asistida: puede generar documentación a partir de código fuente o de diagramas de imagen, útil para equipos que mantienen repositorios con poca documentación.
- Prototipado de aplicaciones multimodales: sirve como base para experimentar con pipelines image-text-to-text en local, usando el par de ficheros GGUF y `mmproj` sin necesidad de GPUs de centro de datos.
- Soporte en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, permite procesar código propietario o capturas sensibles sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~26 mil millones de parámetros, una cuantización Q4_K_M requiere del orden de 15-17 GB de VRAM; Q8_0 se aproxima a 27-28 GB; FP16 requeriría en torno a 52 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos publicados por el autor.
- GPU recomendadas: para cuantizaciones Q4, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten cargar el modelo completo en GPU. Para Q8 o FP16 se necesitan A100 (40/80 GB), H100 o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones Q4 o inferiores dentro de 24 GB; las cuantizaciones mayores requieren offloading parcial a CPU o GPUs profesionales.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y otros runtimes compatibles con GGUF. El ejemplo de la model card usa `-ngl 99` para descargar todas las capas en GPU y `-c 32768` para el contexto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Super-Coder | ~26,07 mil M | 32.768 | GGUF | Apache 2.0 | Variante fusionada con LoRA de código; multimodal |
| Thinking Machines/Inkling-2-Mini (base) | ~26,07 mil M | no disponible | safetensors | no disponible | Modelo original sin el merge de LoRA |
| Alternativas de tamaño similar (p. ej. Qwen2.5-Coder-32B, Gemma-2-27B) | 27-32 mil M | 32K-128K | GGUF, safetensors | Apache 2.0 / Gemma | No se dispone de datos comparativos de rendimiento para este modelo |

No se dispone de resultados de benchmarks que permitan una comparación cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- La información pública es muy escasa: no se documentan datos de entrenamiento, idiomas, benchmarks ni sesgos conocidos.
- El merge de LoRA a intensidad reducida puede alterar el comportamiento del modelo base de formas no documentadas; no hay evaluación publicada del impacto en calidad.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no hay datos específicos sobre su tasa.
- El contexto declarado (32.768 tokens) proviene únicamente del ejemplo de uso, no de una especificación formal del modelo.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuyos términos no se detallan en la información disponible, conviene verificar la licencia del modelo original Thinking Machines/Inkling-2-Mini antes de un despliegue en producción.
- El repositorio incluye múltiples cuantizaciones (104,2 GB en total); es necesario seleccionar el fichero adecuado según la VRAM disponible.
- No se confirma soporte de tool calling ni de agentes nativos; la etiqueta *agentic-coding* no implica que el modelo gestione por sí mismo el bucle de herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/miles76/Inkling-2-Mini-Super-Coder
- Modelo base referenciado en la model card: nokeepai/Inkling-2-Mini-Prime (no se proporciona URL directa)
- Modelo base original: thinkingmachines/Inkling-2-Mini (no se proporciona URL directa)
- llama.cpp (runtime y herramienta `llama-export-lora`): https://github.com/ggerganov/llama.cpp
