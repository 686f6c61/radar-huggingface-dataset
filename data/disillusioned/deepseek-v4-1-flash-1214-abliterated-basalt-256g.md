# disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G es un empaquetado en formato Basalt v3 del modelo DeepSeek-V4.1-Flash-1214 en su variante "abliterated" (con el comportamiento de rechazo reducido), publicado por el usuario disillusioned. El modelo original lo desarrolla DeepSeek y la variante abliterada en GGUF la produce OrcaRouter; este repositorio la convierte a un único archivo `.basalt` de 347,06 GB con pesos en precisión mixta y una tabla Engram de 110,6 GB en cuantización IQ4_NL. Es un modelo solo de texto: se omiten los pesos de visión y de DSpark.

La relevancia de este paquete es de infraestructura más que de modelado: demuestra la ejecución de un modelo MoE de gran tamaño en una GPU de consumo (RTX 5090 con 32 GB de VRAM) y 64 GB de RAM de sistema, descargando expertos en caliente desde una NVMe PCIe 5.0. El objetivo de memoria indicado por el autor, "256G", se refiere a la configuración de OrcaRouter y no al tamaño en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de tipo transformer, con tabla Engram de n-gramas; formato de pesos Basalt v3 con precisión mixta |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens configurados en el ejemplo de arranque (no probado a longitud completa) |
| Tipos de cuantizacion | Precisión mixta para expertos enrutados: IQ2_S, IQ3_XXS, IQ3_S y MXFP4; tabla Engram en IQ4_NL (110,6 GB); KV cache en FP8 en el ejemplo de despliegue |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Basalt (`.basalt`, archivo único de 347,06 GB); el modelo base está en GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con precisión mixta en los expertos enrutados. El empaquetado Basalt distribuye los pesos en tres niveles: 15,6 GiB en GPU, 7,8 GiB en RAM y 195,8 GiB de expertos respaldados en NVMe que se leen bajo demanda. Además incorpora una tabla Engram (modelo de n-gramas) de 110,6 GB en IQ4_NL que, en la máquina de pruebas, excede por sí sola los 64 GB de RAM disponibles.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La variante "abliterated" de OrcaRouter reduce el comportamiento de rechazo del modelo base; OrcaRouter atribuye a Unsloth el port de la plantilla de chat. El paquete incluye tokenizador y plantilla de chat, y omite explícitamente los pesos de visión y DSpark, por lo que es estrictamente solo texto.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento de varios pasos y modo "thinking", desactivable (los benchmarks del autor se midieron con thinking off).
- Llamada a herramientas (tool calling) y recuperación tras errores de herramienta: 5/5 y 2/2 en las comprobaciones locales del autor.
- Salida estructurada en JSON y cumplimiento de esquemas: 2/2 en JSON y 1/1 en schema.
- Seguimiento de instrucciones: 2/2 en las pruebas locales.
- Prefill de entradas largas (se probó una petición de 5.015 tokens).
- Sin capacidades de visión ni audio: los pesos multimodales se omitieron en este empaquetado.

## Casos de uso

- Inferencia local de un MoE grande en hardware de consumo: con una RTX 5090 de 32 GB, 64 GB de RAM y una NVMe PCIe 5.0, el paquete arranca con 15,6 GiB en GPU y 7,8 GiB en RAM, leyendo el resto de expertos desde disco. Es adecuado para experimentación y evaluación en un único equipo.
- Asistentes de código con salida estructurada: las comprobaciones locales de JSON (2/2), schema (1/1) y tool calls (5/5) indican que el modelo puede integrarse en pipelines que exigen respuestas parseables.
- Agentes con uso de herramientas: el soporte de tool calling y de recuperación tras fallos de herramienta permite construir bucles de agente multi-paso, aunque a 6,86 tok/s en código conviene reservarlo a tareas por lotes.
- Procesamiento de documentos largos en inglés o chino: el contexto configurado de 131.072 tokens permite resumir o extraer información de entradas extensas, con la cautela de que no se ha validado a longitud completa.
- Investigación sobre alineación y comportamiento de rechazo: al ser una variante abliterated, sirve para estudiar cómo cambia la tasa de rechazo y la calidad de respuesta respecto al modelo original.
- Evaluación de infraestructura de offload: útil para medir el impacto de la lectura de expertos desde NVMe y de la tabla Engram en RAM sobre la latencia y el throughput.
- Generación de texto en entornos sin conexión: al ejecutarse con Basalt de forma local, encaja en despliegues aislados donde no se puede depender de una API externa.

## Benchmarks y rendimiento

El autor publica mediciones locales de inferencia con Basalt 0.8.0 (un cliente, un warmup, KV en FP8, decodificación greedy, semilla 42, thinking off; mediana de cinco peticiones de 128 tokens en streaming):

| Carga | Pruebas validas | Decode (tok/s) | TTFT (s) |
|---|---:|---:|---:|
| Prosa | 5/5 | 8,00 [5,67–8,25] | 5,30 |
| Código | 5/5 | 6,86 [4,10–7,84] | 5,84 |

Comprobaciones funcionales locales (18 peticiones, límite de 128 tokens):

| Comprobacion | Resultado |
|---|---:|
| Precisión de respuesta | 5/6 |
| Seguimiento de instrucciones | 2/2 |
| JSON | 2/2 |
| Schema | 1/1 |
| Tool calls | 5/5 |
| Recuperación de herramienta | 2/2 |
| Total | 17/18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor advierte que no pudo confirmar el rendimiento de la suite completa ni reproducir las puntuaciones de calidad, rechazo y caveats del modelo original.

## Requisitos de hardware

- VRAM: 15,6 GiB de pesos en GPU en la configuración de arranque de 256G, más KV cache y buffers temporales.
- RAM: 7,8 GiB de pesos en RAM más la reserva configurada (6 GiB en el ejemplo) y la tabla Engram de 110,6 GB, que excede los 64 GB de la máquina de pruebas.
- Almacenamiento: 347,06 GB para el archivo `.basalt`; en las pruebas, SSD NVMe Samsung 9100 PRO de 2 TB sobre PCIe 5.0.
- GPU probada: NVIDIA GeForce RTX 5090 de 32 GB (Blackwell, SM 120). No hay datos de otras GPU.
- Despliegue: Basalt 0.8.0 (servidor con `basalt serve`, `--kv fp8`, `--max-context 131072`), con driver NVIDIA compatible, cuBLAS 13 y `uv`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 8,00 tok/s en prosa y 6,86 tok/s en código; TTFT de 5,30 s y 5,84 s respectivamente. El autor indica que Basalt esperó 30 segundos por RAM libre antes de una petición y que los tiempos de primer token individuales pueden superar las medianas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G | no disponible | 131.072 configurados | Basalt (`.basalt`, 347,06 GB) | MIT | Solo texto; expertos en IQ2_S/IQ3_XXS/IQ3_S/MXFP4; tabla Engram IQ4_NL |
| orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF | no disponible | no disponible | GGUF | MIT (según modelo base) | Modelo base de este paquete; incluye pesos de visión y DSpark |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | MIT | Pesos originales sin abliterar |

No se dispone de datos de parámetros, contexto ni benchmarks del modelo original ni de la variante GGUF en la información proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo abliterated: OrcaRouter redujo el comportamiento de rechazo, por lo que puede generar contenido dañino. El autor recomienda revisar las notas de uso de la fuente y aplicar salvaguardas antes de desplegarlo.
- Uso de investigación: la model card lo etiqueta explícitamente como "Research use".
- Solo texto: los pesos de visión y DSpark se omitieron; no hay capacidades multimodales.
- Idiomas limitados a inglés y chino.
- Contexto de 131.072 tokens configurado pero no probado a longitud completa.
- Rendimiento muy bajo para uso interactivo (6,86–8,00 tok/s) debido al offload de expertos a NVMe y a la tabla Engram fuera de RAM.
- No se ha confirmado paridad con los benchmarks del modelo original; las comprobaciones locales (17/18) son insuficientes para establecerla.
- La tabla Engram de 110,6 GB excede los 64 GB de RAM de la máquina de pruebas, lo que obliga a lecturas desde disco.
- Licencia MIT: permite uso comercial, pero la naturaleza abliterated traslada al despliegue la responsabilidad sobre el filtrado de contenido.
- Los tool calls de las pruebas usaron fixtures y nunca se ejecutaron realmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G
- Modelo base GGUF (OrcaRouter): https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Notas de uso de la fuente: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/blob/5eb4c98642af002456366f559d3b27419d2cc53b/README.md
- Pesos originales DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release de Basalt 0.8.0: https://github.com/jesdga95/basalt/releases/tag/v0.8.0
- Requisitos de plataforma de Basalt: https://github.com/jesdga95/basalt/blob/v0.8.0/docs/platforms.md#release-archives
