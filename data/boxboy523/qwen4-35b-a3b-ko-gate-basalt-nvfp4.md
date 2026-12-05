# boxboy523/Qwen4-35B-A3B-KO-Gate-Basalt-NVFP4

## Resumen

Qwen4-35B-A3B-KO-Gate-Basalt-NVFP4 es una conversión cuantizada en formato NVFP4 del modelo pbomaster/Qwen4-35B-A3B-KO-Gate, que a su vez deriva del modelo Qwen4 de 35.000 millones de parámetros totales con 3.000 millones activos (arquitectura MoE, según la nomenclatura A3B). El autor de la conversión es el usuario boxboy523, que emplea la herramienta oficial de conversión del motor de inferencia Basalt para generar un artefacto optimizado para GPUs NVIDIA Blackwell con soporte de FP4 nativo.

El objetivo declarado es preservar la consistencia lingüística del coreano del modelo original (evitando la mezcla indeseada de caracteres chinos en las respuestas) al tiempo que se habilita una inferencia local eficiente en hardware Blackwell. El autor probó la conversión en una RTX 5070 Ti de 16 GB con caché KV en INT8, lo que indica que el modelo cuantizado cabe en una GPU de consumo de gama alta.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo de cuantización NVFP4 aplicada a un MoE de gran tamaño; por otro, advierte de que se trata de un artefacto experimental sin benchmarks formales publicados, con cero descargas y una licencia no especificada, lo que limita seriamente su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4; detalles de capas y atención no disponibles |
| Parámetros totales | 35.000 millones (según nomenclatura 35B) |
| Parámetros activos | 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (formato de 4 bits FP4 de NVIDIA); caché KV en INT8 durante las pruebas |
| Idiomas soportados | coreano (ko); capacidades multilingües del modelo base no documentadas en esta ficha |
| Licencia | no disponible |
| Formato de pesos | Basalt (contenedor propietario del motor Basalt); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, según la convención de nombres Qwen4-35B-A3B. No se dispone de información sobre el número de capas, la dimensión oculta, el número de expertos, la estrategia de enrutamiento ni la longitud de contexto nativa, ya que la model card de esta conversión no los detalla y no se ha proporcionado la ficha del modelo base.

El proceso de entrenamiento del modelo original tampoco está documentado en la información disponible: se desconoce el volumen de tokens, la composición del dataset, si hubo RLHF, DPO u otras fases de alineación. Lo único que se sabe es que pbomaster aplicó algún tipo de ajuste o "gate" específico para el coreano (KO-Gate) sobre el Qwen4 original, y que boxboy523 realizó exclusivamente la conversión a NVFP4 sin fine-tuning adicional, tal como declara explícitamente en la model card. La conversión se llevó a cabo con el script oficial de Basalt (commit 0a603b55) usando 4 workers.

## Capacidades

- Generación de texto en coreano, con especial atención a la consistencia del hangul y a la evitación de mezcla de caracteres chinos (el autor reporta que las respuestas en coreano no mostraron mezcla no intencionada de caracteres chinos en pruebas manuales iniciales).
- Razonamiento y generación de texto general heredados del modelo Qwen4 base, aunque no verificados formalmente en esta conversión.
- Capacidades multilingües del modelo base no documentadas; la model card solo declara coreano.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en coreano para atención al cliente: el modelo puede gestionar diálogos multi-turno en coreano con respuestas coherentes y sin contaminación de caracteres chinos, que es precisamente el fallo que el KO-Gate busca corregir. Adecuado para empresas que necesitan un chatbot local en coreano sin enviar datos a la nube.
- Inferencia local en estaciones de trabajo con GPU Blackwell: gracias a la cuantización NVFP4, el modelo cabe en una RTX 5070 Ti de 16 GB, lo que permite desplegar un MoE de 35B en hardware de consumo para prototipado y desarrollo.
- Procesamiento de documentación en coreano: resumen, extracción de entidades y reescritura de textos en hangul en entornos con requisitos de privacidad, ejecutando el modelo en local.
- Generación de contenido editorial en coreano: redacción de borradores, variaciones de copy y adaptación de tono para marketing o medios, aprovechando la coherencia lingüística del ajuste KO-Gate.
- Investigación sobre cuantización NVFP4: este artefacto sirve como caso de estudio para evaluar la pérdida de calidad de un MoE de 35B al pasar a FP4, comparando con el modelo base en tareas de generación en coreano.
- Evaluación de motores de inferencia alternativos: útil para equipos que quieran comparar Basalt frente a vLLM, llama.cpp o TGI en términos de latencia y fidelidad de salida con modelos MoE cuantizados.
- Educación y experimentación: entorno de bajo coste para que desarrolladores coreano-hablantes experimenten con un modelo grande sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay resultados formales de benchmarks y que las pruebas se limitaron a verificación manual inicial de la coherencia en coreano.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45,4 GB, pero el autor lo ejecutó con éxito en una GPU de 16 GB (RTX 5070 Ti) con caché KV en INT8, lo que sugiere que el peso cuantizado en NVFP4 se carga de forma eficiente y que el tamaño en disco no refleja la VRAM necesaria en tiempo de ejecución; no se dispone de la cifra exacta de VRAM pico.
- GPU recomendadas: NVIDIA Blackwell (RTX 50xx, B200) por el soporte nativo de FP4; el autor validó con RTX 5070 Ti de 16 GB. GPUs Ampere o Ada (A100, H100, RTX 4090) no tienen soporte FP4 nativo y requerirían emulación, con rendimiento no garantizado.
- Cabe en GPU de consumo: sí, al menos en RTX 5070 Ti de 16 GB según la prueba del autor.
- Opciones de despliegue: motor Basalt (formato propietario); no se ofrece compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-Basalt-NVFP4 (este) | 35B totales / 3B activos | no disponible | NVFP4 | no disponible | Hugging Face, 0 descargas |
| pbomaster/Qwen4-35B-A3B-KO-Gate (base) | 35B totales / 3B activos | no disponible | pesos originales (no especificado) | no disponible | Hugging Face |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | múltiples | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes. La comparativa se limita a parámetros y formato, ya que no hay benchmarks publicados para ninguna de las tres en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; consultar la licencia del modelo base pbomaster/Qwen4-35B-A3B-KO-Gate antes de cualquier despliegue en producción.
- Sin benchmarks formales: la única validación es manual e inicial, centrada en la ausencia de mezcla de caracteres chinos en coreano; no hay evidencia de que la cuantización NVFP4 preserve el rendimiento del modelo original en razonamiento, código o matemáticas.
- Riesgo de degradación por cuantización: el paso a FP4 de 4 bits puede introducir pérdida de precisión en tareas sensibles; no se ha medido esa pérdida.
- Dependencia de hardware Blackwell: el formato NVFP4 requiere GPUs NVIDIA con soporte FP4 nativo; en otras arquitecturas el rendimiento puede degradarse o la ejecución no ser viable.
- Ecosistema cerrado: el formato Basalt no es compatible con los runners más extendidos (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad y las opciones de despliegue.
- Idiomas: solo se declara coreano; el comportamiento en castellano u otros idiomas no está verificado y podría ser deficiente o mezclar caracteres de otros alfabetos.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado en esta conversión.
- Sesgos: no documentados; se heredan los del modelo Qwen4 base y el ajuste KO-Gate, sin evaluación de sesgos disponible.
- Madurez: cero descargas y cero likes en el momento de la ficha; artefacto experimental sin mantenimiento demostrado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/boxboy523/Qwen4-35B-A3B-KO-Gate-Basalt-NVFP4
- Modelo base (KO-Gate): https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Modelo original Qwen4: no disponible en la información proporcionada
- Paper o blog de Qwen4: no disponible en la información proporcionada
- Repositorio del motor Basalt: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
