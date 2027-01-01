# jungwook2358/HexaShell-Opus1717-Qwen3.5-9B-SFT-3ep

## Resumen
HexaShell Opus 1717 Qwen3.5 9B SFT 3ep es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3.5-9B mediante ajuste supervisado (SFT). Lo publica el usuario jungwook2358 en Hugging Face y esta orientado a robotica, en particular a la tarea de manipulacion del benchmark LIBERO. El problema que aborda es la adaptacion de un modelo de lenguaje y vision generalista de 9.409.813.744 parametros a instrucciones y observaciones visuales de entornos de robotica, manteniendo el codificador de vision congelado y actualizando unicamente el modelo de lenguaje.

El checkpoint se entreno durante tres epocas sobre 13.183 turnos de asistente extraidos de 1.717 episodios exitosos, en BF16, con batch global de 32 y 1.236 actualizaciones de optimizador. El repositorio ocupa 18,8 GB e incluye pesos, procesador, tokenizador y plantilla de chat. Es relevante como ejemplo de especializacion de bajo coste de un modelo Qwen3.5 de 9B en un dominio concreto, aunque la evaluacion todavia esta pendiente y la licencia no se especifica.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text derivado de Qwen3.5-9B; codificador de vision y merger congelados) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el entrenamiento y el checkpoint se distribuyen en BF16/safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers; incluye procesador, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B, un modelo multimodal de 9.409.813.744 parametros con pipeline image-text-to-text. El ajuste supervisado actualizo el modelo de lenguaje mientras mantenia congelados el codificador de vision y el merger, de modo que la capacidad de percepcion visual procede de la base sin modificaciones y el cambio se concentra en la generacion de respuestas condicionadas por la imagen y el prompt.

El conjunto de entrenamiento consta de 13.183 turnos de asistente provenientes de 1.717 episodios exitosos, entrenados durante tres epocas. Se uso precision BF16, batch global de 32 y 1.236 actualizaciones del optimizador. No se especifican volumen total de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco hay detalle sobre la etiqueta think ni sobre un modo de razonamiento explicito.

## Capacidades
- Generacion de texto y respuestas conversacionales de tipo asistente.
- Comprension de imagen y texto combinados (pipeline image-text-to-text).
- Interpretacion de observaciones visuales propias de entornos de robotica (LIBERO) y emision de instrucciones o acciones asociadas.
- Formato conversacional con plantilla de chat incluida en el repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento es de imitacion supervisada de episodios.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio, vision adicional): no disponibles; solo consta la modalidad imagen-texto.

## Casos de uso
- Generacion de acciones en robotica de manipulacion: dado un prompt de tarea y una imagen del entorno, el modelo produce la secuencia de accion, entrenado directamente sobre episodios exitosos de LIBERO; es adecuado porque el ajuste se hizo sobre ese dominio concreto.
- Investigacion en imitacion supervisada multimodal: permite reproducir un experimento de SFT sobre Qwen3.5-9B con vision congelada, con hiperparametros conocidos (3 epocas, batch 32, 1.236 pasos), como linea base para comparar tecnicas de adaptacion.
- Prototipado de policas visuomotoras en simulacion: el modelo puede integrarse en bucles donde la observacion visual se serializa como imagen y la salida se interpreta como comando, aprovechando el formato conversacional y la plantilla de chat incluida.
- Evaluacion de metodos de congelacion selectiva: al mantener congelados el codificador de vision y el merger, sirve para estudiar cuanta capacidad de dominio se puede adquirir actualizando solo el LM en una tarea de robotica.
- Generacion de datos sinteticos de robotica: puede usarse para producir descripciones o comandos sobre capturas de entornos LIBERO que luego se filtren o anoten manualmente, aunque se requiere validacion por la falta de benchmarks.
- Aprendizaje y ensenanza de pipelines SFT multimodales: el checkpoint y sus metadatos ilustran el flujo completo (base Qwen3.5, dataset de episodios, configuracion BF16, empaquetado con tokenizador y chat template) para articulos tecnicos y cursos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de evaluacion estan pendientes.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: alrededor de 18,8 GB solo para pesos, por lo que se necesitan aproximadamente 20-24 GB de VRAM para pesos, cache KV y overhead; la cifra exacta no esta disponible.
- Cuantizacion en 8 bits o 4 bits: no disponible en el repositorio; no se distribuyen pesos GGUF ni cuantizados, aunque podrian generarse a partir de los safetensors.
- GPU recomendadas: no disponible en la informacion; con 9,4 mil millones de parametros en BF16 encajaria razonablemente en A100 40/80 GB, H100 80 GB, L40S o RTX A6000, y con cuantizacion en RTX 4090 de 24 GB.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 o RTX 3090 de 24 GB en BF16 con margen ajustado o mediante cuantizacion; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados para este checkpoint y la modalidad multimodal limita las opciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Modalidad | Licencia | Rendimiento |
|---|---|---|---|---|---|
| HexaShell Opus 1717 Qwen3.5 9B SFT 3ep | 9.409.813.744 | no disponible | imagen-texto | no disponible | evaluacion pendiente |
| Qwen/Qwen3.5-9B (modelo base) | no disponible en la informacion | no disponible | imagen-texto | no disponible en la informacion | no disponible en la informacion |
| Alternativas de robotica multimodal de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion fiable es con su modelo base Qwen/Qwen3.5-9B, del que hereda arquitectura, modalidad y tamano de pesos; las diferencias se limitan al ajuste supervisado sobre episodios LIBERO. No se han identificado en la informacion disponible otros modelos comparables con datos verificables.

## Limitaciones y advertencias
- Evaluacion pendiente: el autor indica que los resultados de evaluacion aun no estan disponibles, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.
- Riesgo de sobreajuste al dominio: el entrenamiento se hizo sobre 1.717 episodios y 13.183 turnos de LIBERO; el comportamiento fuera de ese dominio no esta caracterizado.
- Posible degradacion de capacidades generales: al actualizar solo el modelo de lenguaje sobre datos de robotica en tres epocas, pueden resentirse habilidades conversacionales o de conocimiento general del base.
- Alucinacion: no hay datos especificos; como modelo generativo de 9B, es esperable riesgo de alucinacion en tareas abiertas, especialmente fuera del dominio de entrenamiento.
- Sesgos conocidos: no disponibles.
- Idiomas: no se especifican; el comportamiento multilingue no esta garantizado.
- Licencia: no disponible, lo que impide confirmar las condiciones de uso comercial o redistribucion; debe verificarse antes de cualquier despliegue en produccion.
- Codificador de vision congelado: las limitaciones de percepcion del base no se corrigen con este ajuste.
- Repositorio de 18,8 GB: requiere espacio de disco y ancho de banda considerables para descarga y almacenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Opus1717-Qwen3.5-9B-SFT-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark LIBERO (referencia mencionada en las etiquetas, no enlazada en la informacion): no disponible
