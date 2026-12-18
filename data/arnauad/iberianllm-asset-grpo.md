# arnauad/IberianLLM-ASSET-GRPO

## Resumen

IberianLLM-ASSET-GRPO es un ajuste fino del modelo IberianLLM-7B-Instruct (desarrollado por langtech-languagemodeling) orientado especificamente a la simplificacion de texto en ingles a nivel de oracion. El modelo ha sido entrenado por Arnau Ayguade Domingo como parte de su tesis de grado en la Universitat Pompeu Fabra (UPF) y presentado en el taller CLEAR-TEXT de CLIB 2026 (Sofia, Bulgaria).

La aproximacion tecnica consiste en aplicar aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) mediante la libreria TRL, usando el dataset ASSET de Facebook filtrado para eliminar pares de baja calidad. La recompensa se basa en SARI frente a la simplificacion de referencia, con penalizaciones explicitas para evitar el reward hacking (copiar la entrada, generar salidas vacias o excesivamente largas).

El modelo es relevante como ejemplo de aplicacion de RL a una tarea concreta de procesamiento de lenguaje natural (simplificacion textual) sobre un modelo base de 7B, demostrando que el ajuste fino con GRPO y recompensas bien disenadas puede especializar un LLM en una tarea de reescritura controlada. Su licencia Apache 2.0 facilita su uso y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama, segun tag "llama") |
| Parametros totales | 7B (segun el nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/vLLM, no confirmado por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | langtech-languagemodeling/IberianLLM-7B-Instruct |
| Dataset de entrenamiento | facebook/asset (filtrado) |
| Metodo de ajuste | GRPO con TRL y generacion con vLLM |
| Tamano del repositorio | 15.6 GB |

## Arquitectura y entrenamiento

El modelo parte de IberianLLM-7B-Instruct, un transformer decoder-only de 7B parametros etiquetado como "llama" en los tags de Hugging Face. Sobre esta base se aplica un ajuste fino con GRPO (Group Relative Policy Optimization) implementado con TRL, utilizando generacion con vLLM durante el entrenamiento. El entrenamiento se realizo en 2 nodos con 4 GPUs usando DeepSpeed ZeRO-3.

Los datos provienen del dataset ASSET de Facebook (version en ingles), filtrado para eliminar pares de simplificacion de baja calidad. La funcion de recompensa combina SARI contra la simplificacion de referencia con penalizaciones especificas para evitar reward hacking: penaliza copiar la entrada cuando se espera una simplificacion, generar salidas vacias y producir salidas mucho mas largas que la referencia. El prompt de entrenamiento incluye un system prompt con directrices de simplificacion y 3 ejemplos few-shot.

## Capacidades

- Generacion de texto en ingles con formato conversacional (pipeline text-generation, tag conversational).
- Simplificacion de texto a nivel de oracion: reescritura de oraciones complejas en versiones mas sencillas manteniendo el significado.
- Ajuste especifico con GRPO para optimizar SARI en la tarea de simplificacion.
- Soporte de prompt con system prompt y ejemplos few-shot (formato esperado por el modelo).
- Capacidad multilingue: limitada al ingles segun la model card (aunque el modelo base IberianLLM podria tener capacidades adicionales, no se documentan en esta ficha).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Simplificacion de material educativo: el modelo puede reescribir oraciones complejas de libros de texto o articulos academicos en versiones mas accesibles para estudiantes, aprovechando su ajuste especifico con SARI como metrica de calidad.
- Adaptacion de contenido para lectores con dificultades de comprension: en plataformas de accesibilidad, el modelo simplifica oraciones manteniendo el significado, con penalizaciones entrenadas para evitar copiar la entrada sin simplificar.
- Preprocesado de corpus para NLP: en pipelines de procesamiento de lenguaje, el modelo puede normalizar y simplificar oraciones antes de tareas downstream como clasificacion o extraccion de informacion.
- Generacion de resumenes simplificados en medios: redaccion de versiones en lenguaje llano de noticias o comunicados, usando el formato de prompt con few-shot para mantener consistencia.
- Investigacion en RL para NLP: el modelo sirve como referencia reproducible para estudiar GRPO con recompensas basadas en SARI y tecnicas anti-reward-hacking en tareas de reescritura.
- Evaluacion de modelos de simplificacion: como baseline ajustado en ASSET, permite comparar enfoques de ajuste fino supervisado frente a RL en la misma tarea y dataset.
- Integracion en herramientas de asistencia a la escritura: el modelo puede sugerir versiones simplificadas de oraciones en editores de texto, con el prompt especifico de simplificacion documentado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de SARI, BLEU u otras metricas numericas; solo menciona el uso de SARI como recompensa durante el entrenamiento y la publicacion asociada en ACL Anthology (2026.cleartext-1.6).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de 7B en safetensors, la inferencia en precision completa (fp16/bf16) requiere aproximadamente 14-16 GB de VRAM, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. El entrenamiento se realizo con 4 GPUs en 2 nodos (modelo no especificado) y DeepSpeed ZeRO-3.
- Cabe en GPU consumer: no confirmado. Un modelo de 7B en cuantizacion de 4 bits podria caber en GPUs consumer de 8-12 GB, pero no hay datos del autor.
- Opciones de despliegue: no documentadas en la model card. El modelo usa formato safetensors y arquitectura tipo Llama, por lo que seria compatible con vLLM, TGI, llama.cpp (tras conversion) y Ollama (tras conversion), aunque no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IberianLLM-ASSET-GRPO | 7B | no disponible | Simplificacion de texto (en) | Apache 2.0 | Hugging Face (31 descargas) |
| IberianLLM-7B-Instruct (base) | 7B | no disponible | Generacion de texto conversacional | no disponible | Hugging Face |
| Modelos de simplificacion supervisados en ASSET | no disponible | no disponible | Simplificacion de texto (en) | variable | no disponible |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al estar entrenado sobre ASSET (dataset en ingles), puede heredar sesgos del corpus y del modelo base.
- Riesgo de alucinacion: el autor entrena con penalizaciones para evitar copiar la entrada y salidas vacias o excesivamente largas, pero no se documenta una evaluacion exhaustiva de fidelidad semantica.
- Limitaciones de contexto o idioma: el modelo esta orientado exclusivamente al ingles segun la model card; no se documenta soporte para castellano, catalan u otros idiomas, pese al nombre "IberianLLM" del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo espera un formato de prompt muy especifico (system prompt con directrices, 3 ejemplos few-shot y la plantilla "Sentence English: ... Simplification English:"). Usarlo fuera de ese formato puede degradar el rendimiento. El numero de descargas (31) y likes (0) sugiere un modelo de investigacion con validacion limitada en produccion.
- La model card menciona que el modelo se desarrollo en el marco de una tesis de grado y un taller, lo que implica un alcance de evaluacion acotado.

## Enlaces

- Hugging Face: https://huggingface.co/arnauad/IberianLLM-ASSET-GRPO
- Codigo: https://github.com/arnauad/simplification
- Paper (ACL Anthology): https://aclanthology.org/2026.cleartext-1.6/
- DOI: https://doi.org/10.5281/zenodo.25293638
- Modelo base: https://huggingface.co/langtech-languagemodeling/IberianLLM-7B-Instruct
- Dataset: https://huggingface.co/datasets/facebook/asset
