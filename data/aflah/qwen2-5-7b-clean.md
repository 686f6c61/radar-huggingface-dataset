# aflah/qwen2.5-7b-clean

## Resumen

`aflah/qwen2.5-7b-clean` es un ajuste fino supervisado (SFT) de parámetros completos en BF16 sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, desarrollado por el usuario aflah. El objetivo del ajuste es especializar el modelo en el uso de herramientas (*tool calling*), entrenando sobre el subconjunto limpio de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use`.

El entrenamiento se realizó durante una época con longitud de secuencia de 4.096 tokens, tamaño de lote efectivo de 16, tasa de aprendizaje de 1e-5, sin empaquetado de secuencias y con FlashAttention 2. El repositorio publica el checkpoint consolidado en formato Hugging Face junto con su tokenizador y plantilla de chat.

Se trata de un modelo de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) pensado para generación de texto conversacional con capacidades de invocación de funciones, heredando la arquitectura y las capacidades del Qwen2.5-7B-Instruct original. La ficha se basa únicamente en los metadatos del Hub y en la model card del autor, ya que no se han publicado resultados de evaluación ni detalles adicionales sobre el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (no se detalla mas en la informacion disponible) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de 4.096 tokens; el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens segun su documentacion, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16), compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de la familia Qwen2.5 con 7,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado de parámetros completos en precisión BF16, sin técnicas de bajo rango (no es LoRA ni QLoRA). El entrenamiento consistió en una única época sobre el subconjunto limpio de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use`, con longitud de secuencia de 4.096 tokens, tamaño de lote efectivo de 16, tasa de aprendizaje de 1e-5, sin empaquetado de secuencias y empleando FlashAttention 2.

No se documenta en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron fases de RLHF o DPO adicionales. Tampoco se especifican innovaciones técnicas propias más allá del uso de FlashAttention 2 durante el ajuste. El repositorio incluye el checkpoint consolidado, el tokenizador y la plantilla de chat, lo que facilita su carga directa con `transformers` y su despliegue en `text-generation-inference`.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Qwen2.5-7B-Instruct.
- Invocación de herramientas (*tool calling* / *function calling*), reforzada mediante el ajuste fino sobre el subconjunto de Dolci-Instruct-SFT-Tool-Use.
- Razonamiento multi-paso y soporte de agentes, en la medida en que el modelo base lo permite y el ajuste de tool use lo refuerza.
- Capacidades multilingües heredadas del modelo base (no se detallan idiomas concretos en la información disponible).
- Generación de código y matemáticas, heredadas del modelo base (no se aportan métricas específicas en la información disponible).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Asistentes con invocación de funciones: el ajuste sobre datos de *tool use* permite que el modelo genere llamadas estructuradas a APIs externas en flujos conversacionales, integrándose en agentes que consultan bases de datos, servicios web o herramientas internas.
- Automatización de flujos de trabajo con agentes: el modelo puede encadenar varias llamadas a herramientas en una misma conversación, lo que resulta útil para pipelines de automatización donde se requiere decidir qué función invocar y con qué argumentos.
- Atención al cliente con integración de sistemas: al soportar *tool calling*, el modelo puede consultar el estado de un pedido, recuperar información de un CRM o ejecutar acciones concretas dentro de una conversación multi-turno.
- Generación de código asistida por herramientas: el modelo puede producir código y, a la vez, invocar funciones auxiliares (ejecución de tests, consulta de documentación) en entornos de desarrollo integrados.
- Prototipado de agentes de razonamiento multi-paso: gracias a la combinación de capacidades conversacionales del modelo base y el ajuste en tool use, es adecuado para experimentar con agentes que planifican y ejecutan subtareas.
- Despliegue en entornos con `text-generation-inference` o `transformers`: el repositorio incluye tokenizador y plantilla de chat, lo que simplifica su integración en servicios de inferencia compatibles con endpoints.
- Evaluación de técnicas de SFT en tool use: al ser un ajuste documentado con hiperparámetros concretos (una época, lr 1e-5, batch efectivo 16, sin packing), sirve como referencia reproducible para comparar estrategias de entrenamiento en esta tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB de VRAM para BF16 con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB de pesos, con overhead adicional; en 4 bits, alrededor de 4-5 GB de pesos.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para contextos moderados.
- Compatibilidad con GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto limitado, y en GPUs de 12-16 GB si se aplica cuantización de 8 o 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (el modelo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y en general servidores compatibles con safetensors; no se confirma soporte oficial de GGUF, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen2.5-7b-clean | 7,6 B | No disponible (entrenado con 4.096) | SFT en tool use sobre Qwen2.5-7B-Instruct | No disponible | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | Hasta 131.072 tokens segun documentacion del modelo base | Modelo instructivo generalista | No disponible en esta ficha | Hugging Face |
| Qwen2.5-7B (base) | 7,6 B | Igual que la familia Qwen2.5 | Modelo base sin ajuste instructivo | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos de la familia Qwen2.5-7B porque no se dispone de información sobre alternativas específicas de tool calling con las que contrastar métricas. No se han publicado resultados de benchmarks que permitan comparar el rendimiento de `aflah/qwen2.5-7b-clean` frente a sus alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el comportamiento de Qwen2.5-7B-Instruct, es previsible que arrastre los sesgos del modelo base y del dataset Dolci-Instruct-SFT-Tool-Use, pero no se detallan.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el ajuste en tool use puede incrementar la tendencia a emitir llamadas a funciones plausibles pero incorrectas si no se valida la salida.
- Limitaciones de contexto e idioma: los metadatos no especifican idiomas soportados ni la longitud de contexto efectiva tras el ajuste; el entrenamiento se realizó con secuencias de 4.096 tokens, por lo que el comportamiento en contextos más largos no está verificado.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial sin consultar el repositorio original y la licencia del modelo base Qwen2.5-7B-Instruct.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación de evaluación; se recomienda validar su comportamiento en la tarea concreta antes de desplegarlo. Tampoco se confirma soporte de cuantizaciones GGUF ni de motores como llama.cpp u Ollama.
- El ajuste se realizó sobre un subconjunto de 10.000 ejemplos y una sola época, lo que limita la evidencia sobre la generalización a dominios de tool calling distintos de los presentes en Dolci-Instruct-SFT-Tool-Use.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen2.5-7b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
