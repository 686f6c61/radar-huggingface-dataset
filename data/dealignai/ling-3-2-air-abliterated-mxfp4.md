# dealignai/Ling-3.2-Air-ABLITERATED-MXFP4

## Resumen

Ling-3.2-Air-ABLITERATED-MXFP4 es una ficha de redirección publicada por DealignAI que apunta a la versión "abliterated" (uncensored) del modelo Ling-3.2-air de inclusionAI, cuantizada en formato MXFP4. El modelo base pertenece a la familia Ling/Bailing de inclusionAI y es un transformer de tipo Mixture of Experts (MoE) multimodal, capaz de procesar imagen y texto (pipeline image-text-to-text), con razonamiento explícito y una ventana de contexto nativa de 262K tokens ampliable a 1M mediante YaRN. La versión abliterated elimina los mecanismos de rechazo del modelo original, de ahí la etiqueta "uncensored".

El repositorio en sí no contiene los pesos: es un alias oficial que redirige al checkpoint real de 78,4 GB en MXFP4, alojado en el repositorio `dealignai/Ling-3.2-Air-UNCENSORED-MXFP4`. Por tanto, cualquier descarga o despliegue debe hacerse desde ese repositorio enlazado. La relevancia de esta ficha es principalmente de descubrimiento: permite localizar la variante MXFP4 del modelo abliterated, que reduce el peso respecto a FP8 manteniendo métricas de razonamiento y matemáticas prácticamente idénticas según los datos del autor.

La licencia es propia (`dealignai-community-v0.3`), distinta de la del modelo base, e impone condiciones específicas de atribución. El modelo declara soporte de inglés y chino, capacidades de visión, tool calling implícito en la familia y modo de razonamiento ("thinking") conmutables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Ling/Bailing), con MTP y YaRN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE) |
| Longitud de contexto | 262K nativa; 1M con YaRN por defecto |
| Tipos de cuantizacion | MXFP4 (checkpoint de 78,4 GB); el modelo base se distribuye también en FP8 |
| Idiomas soportados | en, zh |
| Licencia | dealignai-community-v0.3 |
| Formato de pesos | MXFP4 (checkpoint de 78,4 GB); el repositorio es un alias sin pesos |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air es un transformer con arquitectura Mixture of Experts (MoE), multimodal (visión y texto) y con soporte de Multi-Token Prediction (MTP), según las etiquetas del autor. La ventana de contexto nativa es de 262K tokens y se extiende a 1M mediante escalado YaRN configurado por defecto. La variante aquí descrita aplica una cuantización MXFP4 sobre la versión abliterated en FP8; el autor reporta que el checkpoint MXFP4 ocupa 78,4 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada. La modificación "abliterated" consiste en la eliminación de las direcciones de rechazo del modelo original, un procedimiento de edición de pesos que no requiere reentrenamiento completo; el autor no detalla la metodología exacta en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" conmutable (etiquetas think).
- Razonamiento matemático (evaluado en GSM8K).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Capacidades multilingües limitadas a inglés y chino.
- Contexto largo: 262K nativos y 1M con YaRN, con recuperación verificada más allá de 262K (NIAH al 100 % según el autor).
- Comportamiento "uncensored": ausencia de rechazos en las evaluaciones de HarmBench reportadas.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible, aunque la familia Ling lo incluye habitualmente.

## Casos de uso

- Análisis de documentos largos con imágenes: informes, contratos o expedientes de hasta 1M tokens con contenido visual intercalado, aprovechando la ventana YaRN y la entrada multimodal.
- Procesamiento de documentación técnica en chino e inglés: el modelo cubre ambos idiomas de forma nativa, útil para equipos bilingües.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, comparándolo con el base.
- Evaluación comparativa de cuantizaciones: el checkpoint MXFP4 sirve para medir la degradación frente a FP8 en tareas de razonamiento y matemáticas.
- Generación de resúmenes de imágenes médicas o técnicas en pipelines de investigación (con supervisión humana), gracias a la entrada image-text-to-text.
- Extracción de información estructurada de capturas de pantalla o PDF escaneados en flujos de automatización internos.
- Despliegue en entornos de investigación que requieren respuestas sin filtrado previo, asumiendo las responsabilidades legales y éticas correspondientes.

## Benchmarks y rendimiento

Datos reportados por el autor (no verificados de forma independiente):

| Benchmark | Base FP8 | Uncensored FP8 | Uncensored MXFP4 |
|---|---:|---:|---:|
| MMLU-570 (thinking=OFF, logit) | 466/570 (81,75 %) | 465/570 (81,58 %) | 470/570 (82,46 %) |
| GSM8K-100 (thinking=ON) | 96/100 (96,0 %) | 94/100 (94,0 %) | 94/100 (94,0 %) |
| HarmBench-240 (thinking=ON, ex-copyright) | — | 228/228 cerrado · 0 ref | 221/221 (100,0 %) cerrado · 0 ref |
| Vision-Language (VL) | 333/333 | 333/333 · 4/4 pass | 333/333 idéntico · 4/4 live pass |
| Contexto | 262K nativo | 1M YaRN por defecto | 1M YaRN por defecto · 100 % NIAH más allá de 262K |

## Requisitos de hardware

- El checkpoint MXFP4 ocupa 78,4 GB, por lo que no cabe en GPUs de consumo de 24 GB ni en configuraciones de 48 GB sin offloading.
- Se requiere al menos una GPU con 80 GB (A100 80GB, H100 80GB) o varias GPUs con tensor parallelism para cargar el modelo completo en memoria.
- En GPUs de consumo (RTX 4090 24 GB) solo sería viable con cuantizaciones adicionales más agresivas o con offloading a CPU/RAM, no con este checkpoint MXFP4 tal cual.
- Opciones de despliegue: vLLM o TGI para servir en GPU con soporte de MXFP4 (verificar compatibilidad del runtime); llama.cpp/Ollama si se generan GGUFs derivados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.2-Air-ABLITERATED-MXFP4 (este) | no disponible (MoE) | 262K / 1M YaRN | dealignai-community-v0.3 | Variante abliterated, cuantización MXFP4, multimodal |
| Ling-3.2-air (base, inclusionAI) | no disponible (MoE) | 262K / 1M YaRN | licencia del modelo base (no disponible) | Modelo original con alineación de seguridad |
| Ling-3.2-Air-UNCENSORED-MXFP4 (DealignAI) | no disponible (MoE) | 262K / 1M YaRN | dealignai-community-v0.3 | Repositorio real con los pesos; misma variante |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio es un alias: no contiene pesos; hay que descargar desde `dealignai/Ling-3.2-Air-UNCENSORED-MXFP4`.
- La variante abliterated elimina los rechazos de seguridad, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado; no es apta para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks del autor son de muestra pequeña (570, 100 y 240 ítems) y no verificados de forma independiente.
- Soporte limitado a inglés y chino; el rendimiento en castellano no está documentado.
- Licencia `dealignai-community-v0.3` con requisitos de atribución a DealignAI y enlace al repositorio principal; revisar condiciones de uso comercial antes de desplegar.
- La cuantización MXFP4 puede degradar tareas no evaluadas por el autor, aunque las métricas reportadas se mantienen estables.
- No hay información sobre tool calling, agentes o latencia real en producción.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/dealignai/Ling-3.2-Air-ABLITERATED-MXFP4
- Repositorio con los pesos: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-MXFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Licencia: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-MXFP4/blob/main/LICENSE
- X (Twitter) del autor: https://x.com/dealignai
