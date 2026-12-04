# kawauso24/Qwen3-32B-NVFP4

## Resumen

Qwen3-32B-NVFP4 es una version cuantizada del modelo Qwen3-32B de Alibaba Qwen, publicada por el usuario kawauso24. Se trata de una conversion a formato NVFP4 (FP4 E2M1 en pesos y activaciones con escalas FP8 y tamano de grupo 16), generada con LLM Compressor 0.15.0 y empaquetada en el formato compressed-tensors. El objetivo es reducir el peso del checkpoint a unos 20,7 GB y habilitar inferencia de muy baja precision sobre GPUs NVIDIA Blackwell, que son las unicas con soporte de ejecucion FP4 nativo.

El modelo base Qwen3-32B es un transformer denso de la familia Qwen3, orientado a generacion de texto, razonamiento, codigo y uso conversacional, con licencia Apache 2.0. Esta version cuantizada conserva la licencia y el pipeline de text-generation, y esta pensada para despliegues en produccion con vLLM sobre hardware Blackwell.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de cuantizacion de muy reciente publicacion (diciembre de 2026) con cero descargas y cero likes en el momento de la consulta; por otro, sirve como referencia practica de como se prepara un modelo de 32B para FP4, incluyendo calibracion, verificacion y requisitos de hardware. No se dispone de datos de benchmarks propios de esta version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-32B); pesos cuantizados en NVFP4 |
| Parametros totales | 19.109.664.640 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4: pesos FP4 (E2M1) y activaciones FP4 dinamicas, grupo 16, escalas FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (repo de 20,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer denso de aproximadamente 32 mil millones de parametros. La version aqui descrita no reentrena el modelo: aplica cuantizacion post-entrenamiento con LLM Compressor 0.15.0 al checkpoint `Qwen/Qwen3-32B` en la revision `9216db5781bf21249d130ec9da846c4624c16137`. La calibracion se realizo con 128 muestras de `allenai/c4` (subconjunto en ingles, revision `1588ec45`, semilla 42) con hasta 2048 tokens por muestra; el autor publica el SHA-256 de los token IDs de calibracion (`2bf72cbe...9dbcde`) para reproducibilidad.

La innovacion tecnica principal es el uso del preset NVFP4: cuantizacion de pesos y activaciones a 4 bits en formato E2M1 con escalas FP8 y tamano de grupo 16, lo que reduce el checkpoint a 20,7 GB. El autor indica que la ejecucion en FP4 requiere una GPU NVIDIA Blackwell. El proceso se verifico guardando, recargando en un proceso separado, confirmando en tiempo de ejecucion que las capas estaban cuantizadas y realizando una generacion de prueba (estado `VERIFIED`). No se detalla en la informacion disponible si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base.

## Capacidades

- Generacion de texto conversacional y de un solo turno, heredada del modelo base Qwen3-32B.
- Razonamiento y matematicas, segun las capacidades del modelo base (no se aportan metricas en esta ficha).
- Generacion de codigo, con soporte del modelo base para tareas de programacion.
- Posible soporte de tool calling y function calling, segun el modelo base; no confirmado en la informacion de esta version cuantizada.
- Posible uso en flujos de agentes y razonamiento multi-paso, segun el modelo base; no verificado en esta cuantizacion.
- Capacidades multilingues del modelo base; los idiomas concretos no estan disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo thinking especifico para esta version cuantizada.

## Casos de uso

- Despliegue de inferencia de bajo coste en GPUs Blackwell: servir el modelo con `vllm serve kawauso24/Qwen3-32B-NVFP4` aprovecha la ejecucion FP4 nativa para reducir huella de memoria y aumentar el throughput respecto a FP16/BF16.
- Atencion al cliente automatizada: un modelo de 32B con contexto amplio del base Qwen3 puede gestionar conversaciones multi-turno; la cuantizacion reduce el coste por token en produccion.
- Generacion de codigo asistida: integrable en pipelines de CI/CD o asistentes de IDE mediante vLLM, siempre que el hardware de destino sea Blackwell.
- Analisis y resumen de documentos: el checkpoint de 20,7 GB permite cargar el modelo en una sola GPU de 24-48 GB, facilitando tareas de resumen y extraccion sobre textos largos.
- Prototipado e investigacion en cuantizacion: sirve como referencia reproducible (calibracion, SHA-256 de tokens, verificacion) para estudiar el impacto de NVFP4 en calidad.
- Evaluacion comparativa de precisiones: util para medir degradacion de calidad frente al modelo base en BF16 en tareas de razonamiento y codigo.
- Despliegue en entornos con restricciones de memoria: al ocupar 20,7 GB, cabe en GPUs de gama profesional con suficiente VRAM, aunque la ejecucion FP4 exige Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 20,7 GB; se recomienda al menos 24 GB de VRAM para pesos, mas overhead de KV cache y activaciones.
- GPU obligatoria: NVIDIA Blackwell para ejecucion FP4 nativa (segun la model card).
- GPU recomendadas: Blackwell de datacenter (serie B200/B100/GB200) para produccion; GPUs Blackwell consumer solo si soportan FP4.
- No cabe en GPUs consumer sin soporte FP4; en arquitecturas anteriores (Ampere, Ada, Hopper) la ejecucion FP4 no esta soportada segun la model card.
- Despliegue: vLLM (`vllm serve kawauso24/Qwen3-32B-NVFP4`); compatible con text-generation-inference segun tags, aunque la ejecucion FP4 depende del backend.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-NVFP4 (este) | 19,1 B (safetensors) | no disponible | NVFP4 (4 bits) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-32B (base) | ~32 B | no disponible | BF16/FP16 | Apache 2.0 | Hugging Face, oficial |
| Otras cuantizaciones de Qwen3-32B (GPTQ/AWQ/GGUF) | ~32 B | segun base | 4-8 bits | Apache 2.0 | Hugging Face, comunidad |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell; no es ejecutable en GPUs sin soporte FP4, lo que limita su portabilidad.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base en BF16; no se aportan metricas de dicha degradacion.
- Calibracion realizada solo con `allenai/c4` en ingles, lo que puede sesgar el comportamiento en otros idiomas.
- Riesgo de alucinacion inherente al modelo base; no se documenta mitigacion especifica.
- Idiomas soportados no declarados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-32B.
- Artefacto de comunidad con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de calidad.
- No se documentan benchmarks ni evaluaciones de seguridad para esta version cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/kawauso24/Qwen3-32B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
