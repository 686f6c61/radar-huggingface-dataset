# duckwork-ai/mallard-2b-mlx-6bit

## Resumen

Mallard 2B MLX 6-bit es la compilación cuantizada a 6 bits del modelo Mallard 2B, desarrollado por duckwork-ai y empleado como motor del producto Duckwork (duckwork.ai). Se trata de un modelo de generación de texto de aproximadamente 1.568 millones de parámetros construido sobre Qwen3.5-2B del equipo Qwen, afinado específicamente para tareas de tool calling y conversación. Esta variante está empaquetada en formato MLX para su ejecución nativa en Apple Silicon, y es exactamente la build que Duckwork descarga y ejecuta en equipos Mac.

La relevancia de esta ficha radica en que documenta un caso de cuantización deliberada: el autor eligió 6 bits frente a 4 bits porque, en sus propias mediciones, a 4 bits el modelo invocaba la mitad de herramientas y resolvía 259 de 324 tareas de Duckwork, mientras que a 6 bits mantiene el comportamiento del modelo en bf16 (297 de 324). El tamaño del repositorio es de 1,3 GB y el modelo ocupa 1,2 GB en disco.

El modelo es solo en inglés y solo texto, con licencia Apache-2.0, y está pensado para despliegue local en hardware de Apple mediante la librería mlx-lm. No se trata de un modelo de propósito general de gran escala, sino de un ajuste compacto orientado a agentes y llamadas a funciones en entornos de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 1.568.300.864 (1,57 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (mlx-lm); el modelo base admite bf16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5, según la etiqueta `qwen3_5` y la referencia explícita a Qwen3.5-2B como base. La model card de esta build cuantizada no detalla la arquitectura interna (número de capas, dimensiones ocultas, mecanismo de atención), y remite a la model card principal de Mallard 2B para esa información, que no está incluida en los datos disponibles. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta variante es la cuantización: se aplicó mlx-lm con 6 bits y group size 64. El autor documenta que probó 4 bits, group size 32 y esquemas mixtos 4/6 bits sin éxito, y que solo 6 bits preserva el rendimiento en tool calling del modelo en bf16. El modelo soporta un modo de pensamiento (thinking) que en esta build se desactiva por defecto (`enable_thinking=False` en la plantilla de chat).

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Tool calling / function calling: es la capacidad central del ajuste, con un rendimiento medido de 294 de 324 tareas de Duckwork.
- Razonamiento multi-paso orientado a agentes, implícito en el uso de herramientas.
- Modo de pensamiento (thinking) disponible pero desactivado por defecto en esta build.
- Plantilla de chat compatible con `apply_chat_template` de mlx-lm.
- Solo texto: no hay soporte de visión ni audio.
- Solo inglés: no se declaran capacidades multilingües.

## Casos de uso

- Asistentes locales en macOS: el modelo está empaquetado en MLX y ocupa 2,5 GB de memoria pico, por lo que puede ejecutarse en un MacBook Air M4 como asistente de escritorio sin conexión.
- Automatización de tareas con herramientas: con 294 de 324 tareas resueltas en el benchmark interno de Duckwork, es adecuado para flujos donde el modelo debe elegir y llamar funciones (calendario, ficheros, APIs locales).
- Agentes conversacionales de escritorio: su latencia de 2,3 s hasta la primera palabra con prompts de 1.561 tokens y 65 tokens/s de generación lo hacen viable para interacción en tiempo real en local.
- Prototipado de pipelines de tool calling: sirve para validar esquemas de funciones y plantillas de chat antes de migrar a modelos mayores, gracias a su bajo coste de ejecución.
- Procesamiento de texto en inglés en local con privacidad: al ejecutarse en el dispositivo, es apto para resumir o redactar contenido sensible sin enviar datos a la nube.
- Evaluación de cuantizaciones: como caso documentado de comparativa 4 vs 6 bits, es útil para estudiar el impacto de la cuantización en la fiabilidad del tool calling.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas internas de Duckwork y las de velocidad en Mac:

| Metrica | Mallard 2B MLX 6-bit | Mallard 2B bf16 | Qwen3.5-2B |
|---|---|---|---|
| Tareas de Duckwork resueltas | 294 / 324 | 297 / 324 | 130 / 324 |
| Tiempo hasta la primera palabra (mediana, MacBook Air M4, prompt de 1.561 tokens) | 2,3 s | no disponible | no disponible |
| Velocidad de generación | 65 tokens/s | no disponible | no disponible |
| Memoria pico | 2,5 GB | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,5 GB de memoria pico según el autor; el modelo pesa 1,2 GB en disco.
- Hardware objetivo: Apple Silicon (MLX). El benchmark se midió en un MacBook Air M4.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada; no está pensado para GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python `load`/`generate`).
- Latencia: 2,3 s hasta la primera palabra y 65 tokens/s de generación en MacBook Air M4 con un prompt típico de 1.561 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (benchmark Duckwork) | Licencia | Formato |
|---|---|---|---|---|---|
| Mallard 2B MLX 6-bit | 1,57 mil millones | no disponible | 294 / 324 | Apache-2.0 | safetensors MLX |
| Mallard 2B bf16 | 1,57 mil millones | no disponible | 297 / 324 | Apache-2.0 | safetensors |
| Qwen3.5-2B | no disponible | no disponible | 130 / 324 | no disponible | no disponible |

La comparativa se limita a los datos aportados por el autor; no hay información sobre otros modelos de 2B con tool calling en la documentación disponible.

## Limitaciones y advertencias

- Solo inglés: no admite otros idiomas, lo que limita su uso en entornos hispanohablantes sin traducción previa.
- Solo texto: sin capacidades multimodales.
- Riesgo de alucinación inherente a modelos de 1,57 mil millones de parámetros; no se documentan evaluaciones de veracidad.
- La cuantización a 4 bits degrada gravemente el tool calling (259 de 324 frente a 294), por lo que no se recomienda reducir más la precisión.
- El modo de pensamiento está desactivado por defecto; activarlo puede alterar latencia y comportamiento.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribución correspondiente.
- Dependencia del ecosistema MLX y de hardware Apple Silicon; no es portable a otros backends sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckwork-ai/mallard-2b-mlx-6bit
- Modelo base (Mallard 2B): https://huggingface.co/duckwork-ai/mallard-2b
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Producto Duckwork: https://duckwork.ai
