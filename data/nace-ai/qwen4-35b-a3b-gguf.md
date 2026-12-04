# nace-ai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario nace-ai. El modelo base es un transformer con arquitectura Mixture of Experts (MoE) desarrollado por Qwen (Alibaba), con 35 mil millones de parámetros totales de los cuales aproximadamente 3 mil millones se activan por token (de ahí el sufijo A3B). Esta versión GGUF está pensada para inferencia local con llama.cpp y otros runtimes compatibles, permitiendo ejecutar el modelo en hardware de consumo.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo MoE de gran tamaño en entornos sin GPUs de datacenter: los ficheros cuantizados van desde 27,66 GB (Q2_K_XL) hasta 43,17 GB (Q5_K_XL), lo que los hace viables en estaciones de trabajo con 32-48 GB de VRAM o en configuraciones con memoria unificada. La cuantización se realizó con llama.cpp y una importance matrix (imatrix), lo que preserva mejor la calidad que una cuantización uniforme.

Es importante señalar que la información disponible sobre el modelo base es escasa: la model card de esta versión GGUF no detalla la longitud de contexto, los idiomas soportados ni los datos de entrenamiento. Los datos de rendimiento y arquitectura interna del modelo base no están publicados en la información proporcionada. El repositorio tiene 0 descargas y 0 likes, y fue creado el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4 mil millones; dato real de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3 mil millones por token (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de tipos de tensor: Q2_K_XL (3,9 bpw), Q3_K_XL (4,4 bpw), Q4_K_XL (5,1 bpw), Q5_K_XL (6,1 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts: de los 56,4 mil millones de parámetros totales, solo unos 3 mil millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo mucho mayor. Esta versión GGUF no modifica la arquitectura, solo comprime los pesos mediante cuantización con llama.cpp.

La cuantización se realizó con una importance matrix (imatrix), una técnica que pondera la importancia de cada tensor según su contribución a la salida y permite asignar menos bits a los tensores menos sensibles. Los ficheros no usan un único tipo de tensor de llama.cpp, sino una mezcla elegida tomando como referencia los ficheros GGUF de Unsloth del mismo modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de propósito general, según la pipeline declarada (text-generation).
- Razonamiento y generación de código: capacidades esperables en un modelo de la familia Qwen de este tamaño, aunque no confirmadas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en el repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructura de despliegue tipo endpoints, aunque no se detalla.

## Casos de uso

- Inferencia local en estación de trabajo: con el fichero Q4_K_XL (36,22 GB) el modelo cabe en GPUs con 40-48 GB de VRAM o en configuraciones con memoria unificada, permitiendo ejecutar un MoE de 56 mil millones de parámetros sin infraestructura de datacenter.
- Chat en terminal para desarrollo: mediante `llama-cli -hf "nace-ai/Qwen4-35B-A3B-GGUF:Q4_K_XL"` se puede usar el modelo como asistente de línea de comandos para consultas técnicas y generación de fragmentos de código.
- Servidor local de API compatible con OpenAI: con `llama-server` se levanta un endpoint HTTP local que puede alimentar aplicaciones internas, prototipos y herramientas de automatización sin coste de API externa.
- Evaluación y experimentación con cuantizaciones: los cuatro niveles (Q2 a Q5) permiten comparar el impacto de la compresión en la calidad de salida para una misma tarea, útil en investigación sobre cuantización.
- Procesamiento por lotes en hardware de consumo: al activar solo ~3 mil millones de parámetros por token, el modelo es adecuado para tareas de generación por lotes en GPUs de consumo alta (RTX 4090 con 24 GB no basta para Q4; requiere offload a RAM o GPUs con más VRAM).
- Despliegue en Apple Silicon vía MLX: la model card recomienda la versión MLX-4bit para Kapitsa en Apple silicon, por lo que este GGUF sirve como alternativa para usuarios de llama.cpp en macOS con memoria unificada suficiente.
- Integración en pipelines de CI/CD: no confirmado por falta de datos sobre tool calling; se recomienda validar antes de usarlo en automatización de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, ni para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (el fichero completo debe caber en memoria, más overhead de contexto):
  - Q2_K_XL: ~27,66 GB.
  - Q3_K_XL: ~30,86 GB.
  - Q4_K_XL: ~36,22 GB.
  - Q5_K_XL: ~43,17 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 48 GB para Q4/Q5; GPUs de 32 GB (p. ej. RTX 5090) para Q2/Q3 con margen ajustado.
- ¿Cabe en GPU de consumo? Las RTX 4090 (24 GB) no pueden alojar ningún fichero completo en VRAM; requieren offload parcial a RAM del sistema, con la consiguiente penalización de latencia. En Apple silicon con memoria unificada de 48-64 GB es viable.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con build v1.1.1 o superior; también Ollama y otros runtimes compatibles con GGUF. Para Apple silicon, la model card recomienda la versión MLX-4bit en lugar de estos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nace-ai/Qwen4-35B-A3B-GGUF | 56,4 B totales, ~3 B activos | no disponible | Apache 2.0 | GGUF (Q2-Q5) | Cuantización con imatrix, 4 niveles |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4 B totales, ~3 B activos | no disponible | Apache 2.0 | GGUF | Referencia usada para elegir tipos de tensor; niveles no detallados |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales, ~3 B activos | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| nace-ai/Qwen4-35B-A3B-MLX-4bit | 56,4 B totales, ~3 B activos | no disponible | Apache 2.0 | MLX | Recomendado por el autor para Apple silicon |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad respecto al modelo base; los niveles Q2 y Q3 son especialmente agresivos (3,9 y 4,4 bits por peso) y pueden degradar el razonamiento y la coherencia en tareas complejas.
- No hay información publicada sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas sin validación previa.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin consultar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, que según la model card comparte la misma licencia.
- El repositorio tiene 0 descargas y fue creado recientemente (diciembre de 2026): no hay evidencia de comunidad ni validación independiente de la calidad de las cuantizaciones.
- Para Apple silicon, el autor recomienda explícitamente la versión MLX-4bit en lugar de estos GGUF.
- Requiere una build de llama.cpp con soporte para Qwen 4 (v1.1.1 o superior); versiones anteriores no cargarán los ficheros correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nace-ai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/nace-ai
- Versión MLX-4bit para Apple silicon: https://huggingface.co/nace-ai/Qwen4-35B-A3B-MLX-4bit
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp v1.1.1: https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
