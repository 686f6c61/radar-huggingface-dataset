# mradermacher/Qwen3.8-27B-OBLITERATEDCodexDemon-i1-GGUF

## Resumen

Qwen3.8-27B-OBLITERATEDCodexDemon-i1-GGUF es una colección de cuantizaciones GGUF de tipo imatrix (etiquetadas `i1`) generadas por mradermacher a partir del modelo base `morningbrew4/Qwen3.8-27B-OBLITERATEDCodexDemon`, una variante "abliterated" y sin censura del modelo Qwen3.8 de 27B. El proceso de abliteración elimina deliberadamente las direcciones de activación asociadas al rechazo de contenido, orientando el modelo a tareas de red-team y de investigación en seguridad de IA.

El modelo base declara `model_type: qwen3` con 27.320.697.856 parámetros (aproximadamente 27,3B), licencia Apache 2.0 y soporte únicamente para inglés. La model card indica que se trata de un modelo con capacidad de visión, cuyos archivos `mmproj` se distribuyen en el repositorio estático hermano. El repositorio pesa 311,1 GB en total, ya que incluye más de 25 variantes de cuantización de entre 7,9 GB y 19,8 GB.

Esta ficha es relevante para desarrolladores e investigadores que necesitan ejecutar localmente un modelo de 27B sin restricciones de contenido, con opciones de cuantización que van desde IQ1_S (7,9 GB, apta para hardware muy limitado) hasta Q5_K_M (19,8 GB, calidad cercana al original). No obstante, el modelo no cuenta con descargas ni valoraciones públicas, y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (`model_type: qwen3`); detalles de capas y atención no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, IQ4_NL, Q6_K, entre otras; también archivo imatrix |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base); MLX mencionado en tags |

## Arquitectura y entrenamiento

El modelo base es una variante de Qwen3 con 27,3B parámetros, según los metadatos del Hub. La model card no documenta el número de capas, cabezas de atención, configuración de GQA, ni la longitud de contexto nativa. El único dato estructural explícito es `model_type: qwen3` y la presencia de archivos `mmproj` en el repositorio estático, lo que confirma que el modelo base incorpora un codificador visual para entrada de imágenes.

La transformación "abliterated" (etiquetas `abliterated`, `uncensored`, `obliteratus`) implica la modificación de los pesos mediante técnicas de ortogonalización de direcciones de activación para suprimir el comportamiento de rechazo. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si se aplicó RLHF, DPO o algún ajuste posterior. Las cuantizaciones `i1` se generaron con el método imatrix de mradermacher, que calcula una matriz de importancia para mejorar la fidelidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto en inglés con 27,3B parámetros.
- Capacidad multimodal de visión (entrada de imágenes mediante archivos `mmproj` en el repositorio estático).
- Comportamiento sin censura: el proceso de abliteración suprime los rechazos, lo que permite generar contenido que el modelo original bloquearía.
- Orientado a red-team y evaluación de seguridad de IA (etiquetas `red-team`, `ai-safety-research`).
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema transformers.
- Conversacional (`conversational` en tags).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Red-team de sistemas de IA: el modelo, al carecer de rechazos, sirve para generar prompts adversarios y evaluar la robustez de filtros de seguridad en pipelines propios.
- Investigación en seguridad de IA: análisis de qué tipos de contenido produce un modelo abliterado y comparación con la versión alineada para estudiar el efecto de la supresión de direcciones de rechazo.
- Generación de texto creativo sin restricciones editoriales: escritura de ficción con temáticas sensibles en entornos controlados de investigación.
- Evaluación de cuantizaciones: la colección de más de 25 variantes GGUF permite medir el impacto de la precisión en la calidad de salida sobre un mismo modelo base.
- Despliegue local en hardware de consumo: las variantes Q4_K_S (16,0 GB) y Q4_K_M (17,1 GB) permiten ejecutar el modelo en GPU de 24 GB como la RTX 4090 con llama.cpp u Ollama.
- Análisis de imágenes en flujos de trabajo internos: con los archivos `mmproj` del repositorio estático, el modelo puede procesar entradas visuales para tareas de descripción o extracción de información.
- Estudio de sesgos y alucinaciones: como modelo sin alineación, es útil para comparar tasas de alucinación y sesgo frente a versiones alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - IQ1_S: 7,9 GB de pesos; ~9-10 GB de VRAM con overhead de contexto.
  - IQ2_M: 10,7 GB; ~12-13 GB de VRAM.
  - IQ3_S: 12,9 GB; ~14-15 GB de VRAM.
  - Q4_K_S: 16,0 GB; ~18 GB de VRAM.
  - Q4_K_M: 17,1 GB; ~19 GB de VRAM.
  - Q5_K_M: 19,8 GB; ~22 GB de VRAM.
- GPU recomendadas: A100 40GB/80GB, H100, RTX 4090 (24 GB) para cuantizaciones hasta Q5_K_M; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPU de 12-16 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los archivos `mmproj` para visión requieren soporte multimodal del runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATEDCodexDemon-i1-GGUF | 27,3B | No disponible | Apache 2.0 | GGUF (25+ cuantizaciones) | Abliterado, sin censura, visión |
| Modelo base morningbrew4/Qwen3.8-27B-OBLITERATEDCodexDemon | 27,3B | No disponible | Apache 2.0 | Safetensors | Fuente de las cuantizaciones |
| Qwen3.8-27B-OBLITERATEDCodexDemon-GGUF (estático) | 27,3B | No disponible | Apache 2.0 | GGUF estático | Cuantizaciones sin imatrix |
| Qwen3 original (27B) | ~27B | No disponible | Apache 2.0 | Safetensors/GGUF | Versión alineada de referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- El modelo está abliterado: no aplica rechazos de contenido, lo que supone un riesgo directo en producción si no se acompaña de filtros externos.
- Solo soporta inglés; el rendimiento en castellano no está garantizado.
- Riesgo elevado de alucinación: no hay benchmarks que validen su fidelidad factual.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card marca IQ1_S como "for the desperate" y Q2_K_S como "very low quality".
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin alineación puede incumplir políticas de plataformas o legislación según el contexto.
- El repositorio no tiene descargas ni valoraciones; no hay evidencia comunitaria de calidad.
- El modelo base es de terceros (`morningbrew4`), no de Alibaba; la procedencia del ajuste y del proceso de abliteración no está documentada.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas.
- El tamaño del repositorio (311,1 GB) exige espacio en disco considerable si se descargan todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-OBLITERATEDCodexDemon-i1-GGUF
- Modelo base: https://huggingface.co/morningbrew4/Qwen3.8-27B-OBLITERATEDCodexDemon
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.8-27B-OBLITERATEDCodexDemon-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-OBLITERATEDCodexDemon-i1-GGUF
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
