# kawauso24/Qwen3-8B-NVFP4

## Resumen

Qwen3-8B-NVFP4 es una versión cuantizada del modelo Qwen/Qwen3-8B, desarrollada por el usuario kawauso24, que aplica el formato de cuantización NVFP4 (FP4 E2M1 en pesos con activaciones FP4 cuantizadas dinámicamente, escalas FP8 y tamaño de grupo 16). El objetivo es reducir el peso del checkpoint hasta 6,4 GB manteniendo la estructura del modelo original, lo que permite desplegarlo con menor huella de memoria en hardware compatible.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parámetros desarrollado por el equipo Qwen (Alibaba), orientado a generación de texto, razonamiento y conversación, con soporte de tool calling y modo de razonamiento mediante etiquetas think. Esta versión cuantizada hereda esas capacidades, pero su ejecución en FP4 requiere una GPU NVIDIA Blackwell, lo que limita su uso a infraestructura relativamente reciente.

La relevancia de esta ficha radica en que se trata de una cuantización de precisión muy baja (4 bits) sobre un modelo de 8B, un formato pensado para maximizar el throughput y minimizar la VRAM en servidores Blackwell. Al tener 0 descargas y 0 likes en el momento de la consulta, debe considerarse un artefacto reciente y poco validado por la comunidad, por lo que conviene tratarlo con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 en pesos, activaciones FP4 dinamicas, escalas FP8, grupo 16) |
| Idiomas soportados | no disponible (la calibracion uso allenai/c4 en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de aproximadamente 8,19 mil millones de parametros. Esta version no reentrena ni modifica la arquitectura: aplica cuantizacion post-entrenamiento con LLM Compressor 0.15.0 sobre la revision `b968826d9c46dd6066d109eabc6255188de91218` del modelo original. El esquema NVFP4 usa pesos en FP4 (formato E2M1), activaciones FP4 cuantizadas dinamicamente, escalas en FP8 y un tamano de grupo de 16, siguiendo el preset NVFP4 de compressed-tensors.

La calibracion se realizo con 128 muestras del dataset allenai/c4 (revision `1588ec45`), en ingles, semilla 42 y hasta 2048 tokens por muestra, con un hash SHA-256 de los token IDs de calibracion documentado en la model card. El autor indica que el checkpoint fue verificado: guardado, recargado en un proceso separado, con confirmacion de capas cuantizadas en tiempo de ejecucion y una generacion de prueba. No se dispone de informacion sobre datos de entrenamiento originales, RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-8B.
- Razonamiento y modo de pensamiento mediante etiquetas think (segun las capacidades del modelo base).
- Generacion de codigo y resolucion de problemas matematicos (capacidades del modelo base).
- Soporte de tool calling y function calling (capacidad del modelo base Qwen3).
- Capacidades multilingues del modelo base, aunque la calibracion de esta cuantizacion se hizo solo en ingles.
- Ejecucion en FP4 sobre GPU NVIDIA Blackwell, con ahorro de memoria frente al modelo en BF16.

## Casos de uso

- Despliegue de bajo coste en servidores Blackwell: usar `vllm serve kawauso24/Qwen3-8B-NVFP4` para servir un modelo de 8B con checkpoint de 6,4 GB, reduciendo la VRAM necesaria frente a la version BF16.
- Atencion al cliente automatizada: el modelo base soporta conversaciones multi-turno y tool calling, por lo que puede integrarse en un backend de chat con acceso a APIs internas.
- Generacion de codigo en pipelines: al heredar las capacidades de codigo de Qwen3-8B, puede usarse en asistentes de IDE o revision de parches, siempre que la infraestructura disponga de GPU Blackwell.
- Prototipado de agentes: el soporte de function calling del modelo base permite construir agentes con pasos multiples que invoquen herramientas externas.
- Procesamiento por lotes de texto: el formato FP4 maximiza el throughput en GPU Blackwell, adecuado para tareas de clasificacion, resumen o extraccion a gran escala.
- Experimentacion con cuantizacion de baja precision: util como referencia para evaluar la perdida de calidad de NVFP4 frente al modelo original en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 6,4 GB; en inferencia hay que sumar cache KV y overhead del runtime, por lo que se recomienda al menos 16-24 GB de VRAM para contextos moderados (estimacion, no dato oficial).
- GPU requeridas: NVIDIA Blackwell (la model card indica que la ejecucion FP4 necesita una GPU Blackwell). No funciona en arquitecturas anteriores para computo FP4 nativo.
- GPU consumer: no disponible de forma confirmada; las RTX 50 (Blackwell) podrian ser candidatas, pero no hay validacion publicada en la informacion proporcionada.
- Despliegue: vLLM (`vllm serve kawauso24/Qwen3-8B-NVFP4`), con soporte de compressed-tensors; el tag indica compatibilidad con text-generation-inference y endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kawauso24/Qwen3-8B-NVFP4 | 8,19B | no disponible | NVFP4 (4 bits) | Apache 2.0 | Hugging Face, requiere GPU Blackwell |
| Qwen/Qwen3-8B | 8,19B | no disponible | BF16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras cuantizaciones de Qwen3-8B (GPTQ/AWQ/GGUF) | 8,19B | no disponible | 4-8 bits | Apache 2.0 | Hugging Face, hardware variado |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo; no se dispone de datos de rendimiento para comparar calidades entre formatos.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell para ejecutar FP4; no es portable a hardware anterior sin fallback.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base; no hay evaluacion publicada que lo cuantifique.
- La calibracion se hizo solo con datos en ingles (allenai/c4), lo que puede afectar al rendimiento en otros idiomas.
- Riesgo de alucinacion inherente al modelo base; no se ha validado en esta version cuantizada.
- Sesgos del modelo base no evaluados en esta cuantizacion.
- Modelo con 0 descargas y 0 likes: poca validacion comunitaria; conviene verificar la calidad antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-8B.
- No se dispone de informacion sobre la longitud de contexto efectiva tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/kawauso24/Qwen3-8B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
