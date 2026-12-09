# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una compilación cuantizada del modelo multimodal Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" (con las capas de rechazo atenuadas) y sometida a un post-entrenamiento multi-etapa completo, orientada a eliminar restricciones de alineación. El modelo base declara arquitectura tipo Qwen4 con mezcla de expertos (MoE), aunque los parámetros reales registrados en safetensors ascienden a 56.823.261.843, cifra superior a los 35B que sugiere el nombre.

Esta compilación concreta aplica cuantización W4A16-INT4 mediante `compressed-tensors` (formato `pack-quantized`, `group_size=32`, búsqueda de escalas BF16 con criterio MSE-optimal) sobre las proyecciones de los expertos, manteniendo en BF16 la "espina crítica" del modelo: torre de visión, atención, capas Linear-Attn/SSM, expertos compartidos, routers, hyper-connections, `embed_tokens`, `lm_head` y el módulo MTP. Además incluye una tabla PLE (Engram) en FP8 E4M3 que puede descargarse a disco o RAM.

Su relevancia práctica radica en que reduce el peso total a unos 42,59 GiB (de los cuales unos 22 GiB son pesos activos y 20,5 GiB corresponden a la tabla Engram/PLE offloadable), lo que permite servir el modelo en una única GPU de consumo de 32 GB (RTX 5090) o en dos GPU de 24 GB con tensor parallelism. Está pensado para despliegue en vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (transformer híbrido con Linear-Attn/SSM, hyper-connections y módulo MTP), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 (`pack-quantized`, group_size=32) en proyecciones de expertos; FP8 E4M3 en tabla PLE/Engram; BF16 en espina crítica |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con componentes híbridos: capas de atención estándar junto con módulos Linear-Attn/SSM, expertos compartidos, routers, hyper-connections y un módulo MTP (multi-token prediction) actualizado el 2026-12-07. Incluye además una torre de visión, lo que lo convierte en un modelo image-text-to-text. La compilación cuantizada mantiene toda esta "espina crítica" en BF16 para preservar la fidelidad, y solo cuantiza las proyecciones de los expertos a INT4 con escalas BF16 optimizadas por búsqueda MSE.

El proceso de post-entrenamiento se describe como "multi-stage" y el modelo se presenta como "abliterated" (atenuación de capas de rechazo) con "optimized low-distortion abliteration". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La integridad de la cuantización se verificó con un coseno mínimo de dequantización por capa de 0,995202, un RMSE relativo máximo de 0,09784 y cero valores NaN/Inf en las 31.488 proyecciones de expertos cuantizadas.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de imágenes mediante torre de visión mantenida en BF16.
- Razonamiento multi-paso y modo de predicción multi-token (MTP).
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Comportamiento "uncensored": el post-entrenamiento y la abliteración buscan reducir los rechazos del modelo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Despliegue en GPU de consumo: gracias a los ~22 GiB de pesos activos y la tabla Engram offloadable a NVMe/RAM, puede servirse en una RTX 5090 (32 GB) con vLLM usando `--engram-config '{"disk_offload": true}'`, lo que facilita prototipado local de un modelo multimodal MoE.
- Servicio en dos GPU de 24 GB: con tensor parallelism 2 sobre 2× RTX 3090 o 2× RTX 4090 se puede ofrecer inferencia multimodal en entornos de laboratorio con hardware asequible.
- Investigación sobre alineación y rechazos: al ser una variante abliterated, sirve para estudiar el comportamiento del modelo ante prompts que el modelo original rechazaría, comparando respuestas antes y después de la atenuación.
- Análisis de imágenes con descripción textual: la torre de visión permite tareas de image-text-to-text como descripción de contenido visual, extracción de información de capturas o documentación gráfica.
- Evaluación de cuantización: la compilación documenta métricas de integridad (coseno mínimo 0,995202, RMSE relativo máximo 0,09784), lo que la hace útil como referencia para estudiar el impacto de W4A16 frente a BF16 en modelos MoE multimodales.
- Integración en pipelines vLLM/SGLang: al estar empaquetado en `compressed-tensors` y ser compatible con endpoints, puede conectarse a servicios tipo API OpenAI para aplicaciones de chat con imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento reportada es la integridad de la cuantización: coseno mínimo de dequantización por capa de 0,995202, RMSE relativo máximo de 0,09784 y cero NaN/Inf en 31.488 proyecciones de expertos.

## Requisitos de hardware

- Peso total del repo: 45,7 GB; peso declarado en inferencia: 42,59 GiB (unos 22 GiB de pesos activos + 20,5 GiB de tabla FP8 Engram/PLE offloadable).
- Una GPU de 32 GB (RTX 5090, RTX PRO 6000) con offload de Engram a disco/NVMe mediante vLLM.
- Dos GPU de 24 GB (2× RTX 3090 o 2× RTX 4090) con `--tensor-parallel-size 2`.
- Despliegue recomendado en vLLM y SGLang; requiere `--trust-remote-code` por el código personalizado del modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE | 56,8B (MoE, 3B activos según nombre) | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (modelo base) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otras variantes Qwen4 MoE cuantizadas | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y abliterated: la atenuación de rechazos puede producir respuestas inapropiadas, dañinas o no alineadas con políticas de uso; requiere filtros externos en producción.
- Riesgo elevado de alucinación: no se documentan evaluaciones de fidelidad factual.
- Idiomas y longitud de contexto no declarados: no se puede garantizar un comportamiento multilingüe ni un contexto concreto.
- Repositorio sin tracción (0 descargas, 0 likes) y creado recientemente: menor fiabilidad comunitaria y ausencia de validación independiente.
- La cuantización W4A16 introduce pérdida (coseno mínimo 0,995202), aceptable pero no nula; conviene validar en la tarea concreta.
- Requiere `--trust-remote-code` y configuración específica de Engram/offload; el despliegue fuera de vLLM/SGLang puede no funcionar.
- Licencia apache-2.0 permite uso comercial, pero el comportamiento del modelo no garantiza el cumplimiento de normativas de contenido.
- El nombre indica 35B-A3B pero los safetensors registran 56,8B de parámetros totales: conviene verificar la arquitectura real antes de dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
