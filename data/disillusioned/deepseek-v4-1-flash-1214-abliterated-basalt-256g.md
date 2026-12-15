# disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G es un empaquetado en formato Basalt v3, de precisión mixta, derivado de la versión GGUF abliterada de OrcaRouter del modelo DeepSeek-V4.1-Flash-1214. Lo publica el usuario disillusioned en Hugging Face y su propósito es ofrecer una distribución optimizada para inferencia con descarga de expertos desde NVMe, pensada para ejecutarse en hardware de consumo de gama alta (RTX 5090 de 32 GB) con memoria del sistema limitada (64 GB).

El modelo es de tipo MoE (mixture of experts), con pesos de expertos enrutados en cuantizaciones IQ2_S, IQ3_XXS, IQ3_S y MXFP4, y una tabla Engram de 110,6 GB en IQ4_NL. La etiqueta 256G hace referencia al objetivo de memoria de OrcaRouter, no al tamaño en disco: el archivo `.basalt` ocupa 347,06 GB. Se han omitido los pesos de visión y DSpark, por lo que el paquete es solo de texto.

Su relevancia radica en que demuestra una vía práctica para servir modelos MoE de gran tamaño en una única GPU de consumo, apoyándose en almacenamiento NVMe de alta velocidad (PCIe 5.0) para leer expertos bajo demanda, con un rendimiento medido de en torno a 8 tokens por segundo en decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de DeepSeek; formato de empaquetado Basalt v3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens configurados (no probado a longitud completa) |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, IQ3_S, MXFP4 (expertos enrutados); IQ4_NL (tabla Engram); KV cache FP8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Basalt v3 (archivo `.basalt`); derivado de GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer MoE publicado por DeepSeek bajo licencia MIT. Sobre esa base, OrcaRouter produjo variantes GGUF "abliterated", un procedimiento de edición de pesos que reduce la conducta de rechazo del modelo, y portó la plantilla de chat (con crédito a Unsloth). disillusioned convierte esa release a un único paquete Basalt v3 de precisión mixta, con expertos enrutados en IQ2_S, IQ3_XXS, IQ3_S y MXFP4, y una tabla Engram (n-gram) de 110,6 GB en IQ4_NL.

El paquete omite los pesos de visión y DSpark, de modo que solo cubre texto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable de este empaquetado es la gestión de memoria: Basalt coloca 16,2 GiB de pesos en GPU, 7,7 GiB en RAM y mantiene 195,2 GiB de expertos respaldados en NVMe, leyéndolos bajo demanda y solapando esas lecturas con otro trabajo.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y modo "thinking" (desactivado en las pruebas del autor; las etiquetas think están presentes en el modelo base).
- Generación de código.
- Llamada a herramientas (tool calling) y recuperación tras errores de herramienta: 5/5 y 2/2 en las comprobaciones locales.
- Salida estructurada en JSON y cumplimiento de esquemas: 2/2 y 1/1 en las comprobaciones locales.
- Seguimiento de instrucciones: 2/2 en las comprobaciones locales.
- Capacidad multilingüe limitada a inglés y chino.
- Sin capacidades de visión ni audio en este paquete (pesos de visión omitidos).

## Casos de uso

- Asistencia de código en local: el modelo puede generar y revisar código en un equipo con una RTX 5090 y 64 GB de RAM, con un rendimiento medido de 7,72 tok/s en carga de código y soporte de tool calling para integrarse en flujos de edición.
- Agentes con llamadas a herramientas: las comprobaciones locales muestran 5/5 en tool calls y 2/2 en recuperación de errores, lo que permite construir agentes multi-paso aunque con latencia alta (TTFT de 5,78 s en código).
- Generación de JSON y salidas estructuradas: útil para pipelines que requieren respuestas conformes a esquema (1/1 en la prueba de esquema), por ejemplo extracción de datos o rellenado de formularios.
- Procesamiento de documentos largos en inglés o chino: la ventana configurada de 131.072 tokens permite analizar contratos o informes extensos, aunque el autor advierte de que no se ha probado a longitud completa.
- Investigación sobre alineación y seguridad: al tratarse de una variante abliterada, sirve para estudiar conductas de rechazo y mecanismos de salvaguarda, siempre en entorno controlado.
- Evaluación de despliegue con offload a NVMe: caso de uso de ingeniería para medir el equilibrio entre memoria GPU, RAM y almacenamiento en servidores de inferencia de bajo presupuesto.
- Generación de texto en prosa a baja velocidad: 8,33 tok/s en prosa, adecuado para tareas por lotes no interactivas más que para chat en tiempo real.

## Benchmarks y rendimiento

Rendimiento medido por el autor (un cliente, un warmup, KV en FP8, decodificación greedy, semilla 42, thinking desactivado; mediana de cinco peticiones de 128 tokens en streaming):

| Carga | Pruebas validas | Decodificacion (tok/s) | TTFT (s) |
|---|---:|---:|---:|
| Prosa | 5/5 | 8,33 [6,01–8,88] | 5,19 |
| Codigo | 5/5 | 7,72 [5,21–8,30] | 5,78 |

Comprobaciones funcionales locales (18 peticiones, límite de 128 tokens, todas puntuadas):

| Comprobacion | 256G |
|---|---:|
| Precision de respuesta | 5/6 |
| Seguimiento de instrucciones | 2/2 |
| JSON | 2/2 |
| Esquema | 1/1 |
| Llamadas a herramientas | 5/5 |
| Recuperacion de herramientas | 2/2 |
| **Total** | **17/18** |

Prueba de humo con entrada larga: 5.015 tokens, 2 planificadas, 2 puntuadas, 2 superadas, 0 fallidas. El autor advierte de que no se han reproducido las puntuaciones de calidad, rechazo y caveats del modelo original, y que estas pruebas locales no establecen paridad con benchmarks estándar. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: 16,2 GiB de pesos en GPU en el arranque; el KV cache y los buffers temporales son adicionales.
- RAM: 7,7 GiB de pesos en RAM, con una reserva de 6 GiB configurada en el ejemplo de servidor.
- Almacenamiento: 347,06 GB para el archivo `.basalt`; el autor usó un Samsung 9100 PRO de 2 TB NVMe sobre PCIe 5.0.
- GPU probada: NVIDIA GeForce RTX 5090 de 32 GB (Blackwell, SM 120). No hay datos de otras GPU.
- Expertos respaldados en NVMe: 195,2 GiB, leídos bajo demanda.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB, con el esquema de offload descrito.
- Despliegue: servidor Basalt (build desde el repositorio jesdga95/basalt en el commit `aaec0942c50a`, con parche `bf16-prefill.patch`, CUDA 13, GCC 13+, CMake y Ninja). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 5,19 s (prosa) y 5,78 s (código); decodificación de 8,33 y 7,72 tok/s respectivamente.
- Escenario teórico con la tabla Engram completa en RAM: el autor estima 8,40–8,69 tok/s en prosa y 7,78–8,03 tok/s en código si se ahorran 1–5 ms por token, pero no lo ha medido.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia del mismo linaje, el modelo base DeepSeek-V4.1-Flash-1214 (MIT) y la release GGUF abliterada de OrcaRouter comparten pesos, pero no hay cifras de parámetros, contexto ni rendimiento publicadas en esta ficha para comparar.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G | no disponible | 131.072 configurados | MIT | Basalt v3 |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | no disponible |
| OrcaRouter DeepSeek-V4.1-Flash-1214-abliterated-GGUF | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- Modelo abliterado: OrcaRouter redujo la conducta de rechazo, por lo que puede generar contenido dañino. El autor recomienda uso de investigación y salvaguardas antes de desplegar.
- Riesgo de alucinación no cuantificado; las comprobaciones locales de precisión fueron 5/6 en un conjunto muy pequeño.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- Contexto de 131.072 tokens configurado pero no probado a longitud completa.
- Rendimiento bajo (en torno a 8 tok/s) y TTFT alto (más de 5 s), lo que limita su uso interactivo.
- Dependencia crítica de NVMe PCIe 5.0 y de suficiente RAM; la tabla Engram de 110,6 GB supera los 64 GB de RAM de la máquina de pruebas.
- Sin pesos de visión ni DSpark: no admite entrada multimodal.
- Licencia MIT en el paquete, pero el uso comercial debe revisarse frente a las notas de uso del modelo base y de la release de OrcaRouter.
- El autor no ha reproducido las puntuaciones de calidad del modelo original; no hay garantía de paridad con benchmarks estándar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte comunitario inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G
- Release 256G: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G/tree/256G
- Modelo base GGUF de OrcaRouter: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Notas de uso de OrcaRouter: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/blob/5eb4c98642af002456366f559d3b27419d2cc53b/README.md
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio Basalt: https://github.com/jesdga95/basalt/tree/aaec0942c50a7c5877833cab6fc7a8b99df29564
- Documentación de compilación de Basalt: https://github.com/jesdga95/basalt/blob/aaec0942c50a7c5877833cab6fc7a8b99df29564/docs/building.md
