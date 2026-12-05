# elrashid/Qwen2.5-1.5B-Instruct-AWQ-4bit

## Resumen

Elrashid/Qwen2.5-1.5B-Instruct-AWQ-4bit es una cuantización de 4 bits del modelo Qwen2.5-1.5B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Se trata de una conversión realizada por el usuario elrashid mediante la herramienta GPTQModel 7.12.2, que aplica la técnica AWQ (Activation-aware Weight Quantization) para reducir el peso del modelo manteniendo la mayor parte de su calidad. El resultado es un checkpoint de aproximadamente 1,2 GB de repositorio que puede ejecutarse en hardware mucho más modesto que el modelo original en precisión completa.

El modelo base es un transformer decoder-only de 1.543.714.304 parámetros (1,5 mil millones), diseñado para instrucciones y conversación. Qwen2.5-1.5B-Instruct es la variante pequeña de la familia Qwen2.5, pensada para despliegues con recursos limitados, edge computing y prototipado rápido. Esta versión cuantizada conserva la licencia Apache 2.0 del modelo original.

La relevancia de esta ficha radica en que permite evaluar una opción de despliegue de bajo coste: un modelo de 1,5B en 4 bits AWQ ocupa aproximadamente 1 GB de VRAM, lo que lo hace viable en GPUs de consumo e incluso en CPU con los backends adecuados. No obstante, el repositorio no incluye información sobre benchmarks, idiomas ni pipeline, por lo que muchos datos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | AWQ 4 bits, group size 128 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only con atención causal estándar, perteneciente a la familia Qwen2.5. Esta versión concreta no ha sido reentrenada: es una cuantización post-entrenamiento del checkpoint original. El proceso se realizó con GPTQModel 7.12.2, empleando torch 2.13.0 y transformers 5.20.2, con cuantización AWQ de 4 bits y group size de 128.

El conjunto de calibración utilizado fue `mit-han-lab/pile-val-backup` en la revisión `2f5e46ae6a69cf0dce4b12f78241c408936ca0e4`, con semilla 42. El autor indica que el archivo `calibration_record.txt` contiene el número de piezas de calibración y la marca temporal del proceso. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO en esta ficha.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno, heredadas del modelo base Instruct.
- Razonamiento básico y resolución de problemas sencillos, limitado por el tamaño de 1,5B parámetros.
- Generación de código y explicaciones técnicas a nivel introductorio.
- Capacidad multilingüe del modelo base Qwen2.5 (no confirmada explícitamente en esta ficha).
- Soporte de tool calling y function calling heredado del formato de chat de Qwen2.5-Instruct (no verificado en esta cuantización).
- No se documentan capacidades de visión, audio ni modo thinking en esta ficha.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el modelo cabe en ~1 GB de VRAM en 4 bits, lo que permite iterar en portátiles con GPU integrada o GPUs de gama baja antes de escalar a modelos mayores.
- Clasificación y extracción de información en pipelines locales: con 1,5B parámetros y cuantización AWQ, se puede ejecutar en CPU o GPU modesta para tareas de etiquetado, resumen y extracción de entidades en lotes.
- Generación de código asistida en entornos con recursos limitados: útil para autocompletado o explicación de fragmentos en editores ligeros, aunque con menor calidad que modelos de 7B o superiores.
- Educación y demos: permite desplegar un chatbot funcional en un contenedor pequeño o en una Raspberry Pi con suficiente RAM, sin depender de APIs externas.
- Filtrado y preprocesado de datos: el modelo puede usarse para generar descripciones, reformular textos o limpiar datasets en local antes de pasarlos a modelos mayores.
- Pruebas de integración de tool calling: sirve para validar pipelines de function calling y agentes simples en entornos de desarrollo sin coste de API.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de AWQ 4 bits frente al modelo original en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB en AWQ 4 bits (pesos) más overhead de contexto y KV cache; en la práctica, entre 1,5 y 3 GB según longitud de contexto y backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060, GTX 1660 Super o superiores; también funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más; también puede ejecutarse en CPU con suficiente RAM.
- Opciones de despliegue: vLLM (soporte AWQ), llama.cpp (requiere conversión a GGUF, no incluida en este repo), Text Generation Inference (TGI), AutoAWQ y transformers con kernels AWQ.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| elrashid/Qwen2.5-1.5B-Instruct-AWQ-4bit | 1,5B | No disponible | Apache 2.0 | Hugging Face | Cuantización AWQ 4 bits, ~1,2 GB |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según model card oficial) | Apache 2.0 | Hugging Face | Modelo base en precisión completa (BF16) |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Versión GGUF oficial para llama.cpp |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mayor |

## Limitaciones y advertencias

- Alucinación: un modelo de 1,5B parámetros tiene mayor propensión a inventar datos que modelos de 7B o superiores; no debe usarse sin verificación en dominios críticos.
- Sesgos: hereda los sesgos del dataset de entrenamiento del modelo base, no documentados en esta ficha.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no se especifican en esta ficha; conviene consultar la model card oficial de Qwen2.5-1.5B-Instruct.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la cuantización; se recomienda validar la calidad frente al modelo original.
- Repositorio sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni documentación adicional más allá de la model card mínima.
- Compatibilidad: al ser AWQ 4 bits, requiere backends con soporte específico (vLLM, AutoAWQ, TGI); no funciona directamente en llama.cpp sin conversión a GGUF.
- Fecha de creación futura (2026-12-05) en los metadatos, lo que puede indicar un error de registro o una subida programada; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Qwen2.5-1.5B-Instruct-AWQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de calibración: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
- Herramienta de cuantización: https://github.com/ModelCloud/GPTQModel
