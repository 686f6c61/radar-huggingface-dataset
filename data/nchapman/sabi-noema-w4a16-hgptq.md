# nchapman/sabi-noema-W4A16-HGPTQ

## Resumen

sabi-noema-W4A16-HGPTQ es una cuantización de 4 bits del modelo sabicap/sabi-noema, un modelo de razonamiento agéntico y uso de herramientas desarrollado por Sabi sobre la base de Qwen3.8-27B y entrenado con entornos de RL de código abierto. Esta versión, producida por nchapman, aplica cuantización GPTQ con transformada de Hadamard (W4A16) mediante compressed-tensors y reduce el peso en disco de 50,96 GiB en BF16 a 16,14 GiB, un factor de 3,2x, lo que permite ejecutarlo en una única GPU de 24 GB.

El checkpoint no se limita a cuantizar: restaura la decodificación especulativa Multi-Token Prediction (MTP) que la release original de sabi-noema omitió. El autor injerta la cabeza MTP compatible de Qwen3.8-27B y la calibra sobre los estados ocultos de sabi-noema, alcanzando un 96,6% de acuerdo de borrador aislado y un 90,5% de extremo a extremo. Además, calibra conjuntamente el backbone de texto y la torre de visión con una cabeza de salida de 8 bits, logrando un 99,0% de acuerdo top-1 en visión aislada.

El modelo es multimodal (image-text-to-text), está pensado para despliegue en vLLM 0.34+ y en el runtime warp34 del propio autor, y se distribuye con licencia Apache 2.0. Su relevancia actual radica en que hace viable en hardware de consumo (RTX 3090/4090) un modelo de 29.105 millones de parámetros con capacidades de agente, tool calling y visión, manteniendo una fidelidad cercana a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.8-27B, con cabeza MTP para decodificacion especulativa |
| Parametros totales | 29.105.255.152 (29,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (4 bits en pesos, 16 bits en activaciones) con GPTQ y transformada de Hadamard; cabeza de salida en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de 29,1 mil millones de parámetros derivado de Qwen3.8-27B, con un backbone de texto y una torre de visión para entradas image-text-to-text. El modelo base sabicap/sabi-noema fue entrenado por Sabi como modelo de razonamiento agéntico y uso de herramientas, empleando entornos de RL de código abierto; no se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este checkpoint es doble. Por un lado, la cuantización GPTQ W4A16 con transformada de Hadamard y compressed-tensors, calibrada conjuntamente sobre texto y visión, con cabeza de salida en 8 bits para preservar fidelidad. Por otro, la restauración de la decodificación especulativa MTP: se injerta la cabeza MTP de Qwen3.8-27B y se calibra sobre los estados ocultos de sabi-noema, logrando un 96,6% de acuerdo de borrador aislado y un 90,5% end-to-end, lo que acelera la generación sin sacrificar calidad.

## Capacidades

- Generación de texto y razonamiento agéntico multi-paso, heredado del entrenamiento con entornos de RL del modelo base.
- Uso de herramientas y function calling, orientado a flujos de agente.
- Procesamiento de imágenes (image-text-to-text) mediante torre de visión calibrada junto al backbone.
- Decodificación especulativa MTP nativa restaurada, con 90,5% de acuerdo de borrador end-to-end.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito: no confirmado en la información disponible.

## Casos de uso

- Agentes autónomos en producción: el modelo está entrenado para razonamiento agéntico y tool calling, por lo que puede orquestar llamadas a APIs y ejecutar tareas multi-paso en un bucle de agente.
- Asistente de código con contexto visual: al aceptar entradas image-text-to-text, puede analizar capturas de pantalla, diagramas o errores renderizados junto al código para depuración.
- Automatización de soporte técnico con imágenes: gestión de conversaciones multi-turno donde el usuario adjunta capturas o fotos, aprovechando la torre de visión calibrada.
- Despliegue en estación de trabajo con GPU de consumo: cabe en una RTX 3090 o 4090 de 24 GB, lo que permite prototipado local de agentes sin infraestructura de datacenter.
- Servicio de inferencia de baja latencia con vLLM: la decodificación especulativa MTP restaurada reduce el coste por token en despliegues con vLLM 0.34+ o warp34.
- Pipeline de extracción de información multimodal: procesamiento de documentos con texto e imágenes combinados para generar resúmenes estructurados o JSON mediante tool calling.
- Evaluación e investigación de cuantización: el checkpoint y su informe técnico sirven como referencia para estudiar fidelidad W4A16 con calibración conjunta de visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son métricas internas de la cuantización y de la decodificación especulativa:

| Metrica | Valor |
|---|---|
| Tamano en disco vs. BF16 | 16,14 GiB vs. 50,96 GiB (3,2x menor) |
| Acuerdo de borrador MTP (aislado) | 96,6% |
| Acuerdo de borrador MTP (end-to-end) | 90,5% |
| Acuerdo top-1 de vision (aislado) | 99,0% |
| Precision de cabeza de salida | 8 bits |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,14 GiB de pesos en disco; con overhead de contexto largo, visión y decodificación especulativa cabe en 24 GB.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para warp34; A100 o H100 para despliegues de mayor concurrencia con vLLM.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB; no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM 0.34+ (`--trust-remote-code`) y warp34 (`warp34 serve`). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la decodificación especulativa MTP restaurada mejora el throughput respecto a la release original sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sabi-noema-W4A16-HGPTQ | 29,1 mil millones | no disponible | W4A16 GPTQ + Hadamard | Apache 2.0 | Hugging Face, vLLM, warp34 |
| sabicap/sabi-noema (base) | 29,1 mil millones (aprox.) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-W4A16-HGPTQ | 27 mil millones (aprox.) | no disponible | W4A16 GPTQ + Hadamard | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (modelos multimodales de ~27-30 mil millones de parámetros) no está disponible en la información proporcionada más allá de las variantes citadas por el propio autor.

## Limitaciones y advertencias

- La cuantización W4A16 introduce una pérdida de fidelidad respecto a BF16; aunque el autor reporta 99,0% de acuerdo top-1 en visión aislada, no se han publicado evaluaciones de tareas completas.
- La cabeza MTP es injertada desde Qwen3.8-27B y calibrada sobre sabi-noema; su comportamiento fuera de los estados ocultos de calibración no está verificado de forma independiente.
- Riesgo de alucinación inherente a los modelos de lenguaje y agénticos; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Longitud de contexto máxima: no disponible, lo que impide planificar despliegues con contextos muy largos.
- Requiere `--trust-remote-code` en vLLM y código personalizado (`custom_code`), lo que implica revisar el código antes de ejecutarlo en entornos sensibles.
- Compatibilidad de despliegue limitada a vLLM 0.34+ y warp34; no se documenta soporte para llama.cpp, Ollama o TGI.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/sabi-noema-W4A16-HGPTQ
- Modelo base: https://huggingface.co/sabicap/sabi-noema
- Variante base 27B cuantizada: https://huggingface.co/nchapman/Qwen3.8-27B-W4A16-HGPTQ
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantización: https://github.com/nchapman/warp34-quant-lab
- Informe técnico: TECHNICAL.md (en el repositorio del modelo)
