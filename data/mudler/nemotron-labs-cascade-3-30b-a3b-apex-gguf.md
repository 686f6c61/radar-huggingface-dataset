# mudler/Nemotron-Labs-Cascade-3-30B-A3B-APEX-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de arquitectura híbrida Mamba2 y Mixture-of-Experts (MoE) desarrollado por NVIDIA, con aproximadamente 31,6 mil millones de parámetros totales de los cuales unos 3 mil millones están activos por token. La variante aquí descrita es una cuantización GGUF del repositorio oficial `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el equipo de LocalAI (mudler) bajo el esquema APEX, que aplica una gradación de precisión por capas y por rol de tensor.

El modelo combina 52 capas (23 Mamba, 23 MoE y 6 de atención) con 128 expertos enrutados, de los que se seleccionan 6 por token, más un experto compartido siempre activo. Esta configuración busca ofrecer el rendimiento de un modelo denso de tamaño medio-alto con un coste de inferencia propio de un modelo de ~3B activos, algo relevante para despliegues locales en hardware de consumo y estaciones de trabajo con memoria unificada.

La relevancia de esta ficha radica en que las cuantizaciones APEX permiten ejecutar el modelo en GPUs de 24 GB (variantes Compact y Mini de 18-19 GB) o en equipos con memoria unificada amplia, manteniendo en alta precisión las capas críticas (primeras, últimas y experto compartido) mientras comprimen más las intermedias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + Mixture-of-Experts (`nemotron_h`), 52 capas (23 Mamba, 23 MoE, 6 atención) |
| Parametros totales | ~31,6 B (31.577.940.288 según metadatos del Hub) |
| Parametros activos | ~3 B por token (6 de 128 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF APEX: Quality (22,97 GB), Compact (19,14 GB), Mini (18,00 GB), y variantes con imatrix (`I-Quality`, `I-Compact`, `I-Mini`) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement v1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors en el repo de NVIDIA |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con bloques Mamba2 (state-space model) intercalados con capas MoE y un pequeño número de capas de atención clásica (6 de 52). El componente MoE cuenta con 128 expertos enrutados, de los que se activan 6 por token, más un experto compartido que permanece siempre activo. Esta combinación reduce el coste computacional por token frente a un modelo denso de 31,6B, manteniendo una capacidad de representación amplia.

La cuantización APEX, desarrollada por el equipo de LocalAI, clasifica cada tensor por rol (experto enrutado, experto compartido, atención, SSM) y aplica una gradación de precisión por capas: las primeras y últimas capas conservan mayor precisión, las capas intermedias se comprimen más agresivamente y el experto compartido (siempre activo) se mantiene en alta precisión. Las variantes con prefijo `I-` incorporan una matriz de importancia (imatrix) construida con datos de calibración diversos: chat, código, razonamiento, tool-calling, trazas agénticas y Wikipedia. Debido a que la mayoría de filas de tensor (2688 y 1856 de ancho) no son múltiplos de 256, llama.cpp sustituye algunos tipos solicitados: Q6_K pasa a Q8_0, Q5_K a Q5_1 e IQ4_XS a IQ4_NL; solo los tensores de 4096 de ancho conservan el tipo K solicitado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y resolución de problemas, según la naturaleza del modelo base (no se detallan capacidades específicas en la información disponible).
- Generación de código y soporte de tool-calling / function-calling: la imatrix de las variantes `I-` incluye datos de tool-calling y trazas agénticas, lo que sugiere soporte en el modelo base, aunque no se documenta explícitamente.
- Capacidades agénticas y razonamiento multi-paso: inferidas por la presencia de trazas agénticas en la calibración, no confirmadas en la model card.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en estaciones de trabajo con GPU de 24 GB: las variantes Compact (19,14 GB) y Mini (18,00 GB) caben en tarjetas como la RTX 4090 o la RTX 3090, permitiendo inferencia de un MoE de ~31,6B con ~3B activos en hardware de consumo.
- Despliegue en equipos con memoria unificada (DGX Spark, Apple Silicon con memoria amplia): la variante Quality (22,97 GB) o las versiones con imatrix ofrecen mayor fidelidad en un entorno de memoria compartida CPU/GPU.
- Asistentes conversacionales y chat multi-turno: el modelo está etiquetado como `conversational` y su arquitectura híbrida Mamba2 reduce el coste de atención en secuencias largas, adecuado para diálogos con historial extenso (longitud de contexto no confirmada).
- Integración en LocalAI: el repositorio está pensado para `local-ai run`, lo que facilita desplegar el modelo como endpoint compatible con la API de OpenAI en entornos de desarrollo y pruebas.
- Pipelines de generación de código y agentes: la matriz de importancia incluye datos de código, tool-calling y trazas agénticas, lo que orienta su uso en tareas de asistencia a la programación y flujos con llamadas a herramientas.
- Prototipado e investigación de arquitecturas híbridas SSM/MoE: el modelo sirve como banco de pruebas para estudiar el comportamiento de Mamba2 combinado con MoE en tareas de razonamiento y generación.
- Evaluación comparativa de esquemas de cuantización: las seis variantes (Quality, Compact, Mini y sus versiones con imatrix) permiten comparar el impacto de la gradación de precisión por capas y del uso de imatrix en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que se trata de una vista previa no evaluada: los archivos solo pasaron una comprobación breve de cordura de texto y no hay resultados de perplejidad, precisión ni velocidad publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 18 GB (variante Mini) y 23 GB (variante Quality), sin contar el overhead de contexto y el búfer de KV/SSM.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para las variantes Compact y Mini; A100 40/80 GB, H100 o GPU con memoria unificada amplia (DGX Spark, 122 GB) para las variantes Quality y con imatrix.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con las variantes Compact (19,14 GB) y Mini (18,00 GB); la variante Quality (22,97 GB) queda muy ajustada en 24 GB.
- Opciones de despliegue: llama.cpp (mínimo commit `299534173`, diciembre de 2025, que añadió `nemotron_h_moe`; construido y verificado con `918ce9594`), LocalAI (`local-ai run`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., siempre que soporte `nemotron_h_moe`).
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones de velocidad).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (APEX GGUF) | ~31,6 B / ~3 B | no disponible | OpenMDW 1.1 | GGUF en Hugging Face (mudler) |
| Modelos MoE de ~30B de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (MoE híbrido SSM/atención de ~30B) en la documentación proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Vista previa no evaluada: los archivos GGUF solo pasaron una comprobación breve de cordura; no hay mediciones de perplejidad, precisión ni velocidad, por lo que su calidad real en producción no está verificada.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de ~3B activos, puede presentar mayor propensión a errores en tareas de razonamiento complejo que modelos densos de mayor tamaño activo.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información proporcionada.
- Restricciones de licencia: el modelo y las cuantizaciones se distribuyen bajo OpenMDW 1.1; es necesario revisar los términos de dicha licencia antes de uso comercial.
- Compatibilidad de runtime: requiere una versión reciente de llama.cpp (commit `299534173` o posterior) con soporte de `nemotron_h_moe`; versiones anteriores no han sido probadas con estos archivos.
- Sustitución de tipos de cuantización: debido a las dimensiones de los tensores, algunos tipos solicitados se reemplazan automáticamente (Q6_K→Q8_0, Q5_K→Q5_1, IQ4_XS→IQ4_NL), lo que puede alterar el tamaño y el rendimiento esperados respecto a las etiquetas nominales.
- Tamaño del repositorio: 120,3 GB en total, lo que exige espacio en disco considerable si se descargan todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/Nemotron-Labs-Cascade-3-30B-A3B-APEX-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Proyecto LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit mínimo de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/299534173
