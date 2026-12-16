# aitf-komdigi/qwen3-8b-aitf-tim-b

## Resumen

AITF Qwen3-8B EXP_06 (merged), Tim B UGM es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-8B desarrollado en el marco del programa AITF Komdigi x UGM Batch 2 2026. Se trata de un adaptador LoRA (rango 16, alpha 32) entrenado sobre datos de dos equipos (Tim A y Tim B) y posteriormente fusionado (merged) en los pesos base de Qwen3-8B en precisión bf16. El modelo está especializado en una tarea concreta de revisión documental: la criba (screening) en dos fases de expedientes, con decisión de "lolos/tidak" y clasificación en categorías RO K1 a K4.

El problema que resuelve es la automatización de un flujo de revisión estructurado con dos etapas (Screening 1 con checklist y Screening 2 con categorización) sobre texto en indonesio. Su relevancia radica en que demuestra un caso de uso muy específico de ajuste fino con LoRA sobre un modelo base de 8.190.735.360 parámetros, con métricas de evaluación publicadas sobre un conjunto de test de Tim B (1.149 filas) y con una verificación de fidelidad entre el adaptador y el modelo fusionado.

El modelo se distribuye en formato safetensors, con un tamaño de repositorio de 16,4 GB, y está etiquetado para generación de texto conversacional en indonesio. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), adaptador LoRA fusionado sobre Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.168 tokens durante entrenamiento (max_len 7168); 8.192 tokens recomendados en vLLM (`--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el modelo base Qwen3-8B admite cuantizaciones habituales, pero no se especifican en la ficha) |
| Idiomas soportados | indonesio (id) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parámetros. Sobre él se entrenó un adaptador LoRA con rango 16 y alpha 32, tasa de aprendizaje 0,0001, una época (1 epoch) y longitud máxima de secuencia de 7.168 tokens. El conjunto de entrenamiento consta de 23.857 filas (14.093 de Tim A y 9.764 de Tim B). La pérdida de evaluación reportada es de 0,185.

La fusión (merge) se calculó en fp32 y se almacenó en bf16. El autor reporta una verificación de fidelidad sobre 6 filas de test: las decisiones (lolos/kategori/ciri) coinciden con el adaptador en 6 de 6 casos, y los tokens de respuesta del adaptador que también figuran como opción principal del modelo fusionado alcanzan de media el 99,9 %. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación en la información disponible.

## Capacidades

- Generación de texto conversacional en indonesio.
- Criba (Screening 1): decisión binaria de "lolos/tidak" (pasa/no pasa) según una checklist.
- Clasificación (Screening 2): asignación de categoría RO K1 a K4.
- Evaluación de criterios específicos (ciri) dentro del flujo de revisión.
- Ejecución con modo de pensamiento desactivado (`enable_thinking=False`) y temperatura 0 para respuestas deterministas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al indonesio según la etiqueta de idioma del modelo.
- Capacidades especiales (visión, audio, modo thinking): el modelo base Qwen3-8B dispone de etiquetas think, pero la ficha recomienda desactivarlas (`enable_thinking=False`) para esta tarea.

## Casos de uso

- Automatización de criba documental en dos fases: el modelo recibe un expediente y devuelve primero la decisión de "lolos/tidak" (Screening 1) y después la categoría RO K1-K4 (Screening 2), con un flujo determinista gracias a `temperature=0` y `enable_thinking=False`.
- Revisión de cumplimiento de checklists: dado un documento y una lista de criterios, el modelo evalúa cada uno y emite la decisión y los "ciri" (características) asociados, tal como se entrenó con 23.857 filas etiquetadas.
- Clasificación de expedientes en categorías regulatorias: asignación automática a las categorías RO K1 a K4 con una precisión reportada de 0,968 y macro-F1 de 0,979 sobre el conjunto de test de Tim B.
- Asistencia a revisores humanos: el modelo actúa como primera pasada que filtra y categoriza, dejando al revisor humano la confirmación de los casos límite, reduciendo el volumen de revisión manual.
- Procesamiento por lotes de expedientes en indonesio: con 8.192 tokens de contexto en vLLM, puede procesar documentos de longitud media en pipelines batch sin fragmentación excesiva.
- Integración en servicios de inferencia compatibles con TGI/vLLM: el modelo está etiquetado como `text-generation-inference` y `endpoints_compatible`, lo que permite desplegarlo tras una API compatible con OpenAI en infraestructura propia.
- Evaluación de calidad de expedientes en programas de formación o auditoría: el modelo puede usarse para contrastar decisiones de revisores con las suyas en conjuntos de validación, dado que se publican métricas de balanced accuracy (0,899 en S1; 0,852 en II.A.1).

## Benchmarks y rendimiento

Datos de evaluación reportados por el autor sobre el conjunto de test de Tim B (1.149 filas):

| Tarea | Metrica | Valor |
|---|---|---|
| Screening 1 (lolos/tidak) | Balanced accuracy | 0,899 |
| Screening 1 (lolos/tidak) | Macro-F1 | 0,899 |
| Screening 1, criterio II.A.1 | Balanced accuracy | 0,852 |
| Screening 2 (categoría RO K1-K4) | Accuracy | 0,968 |
| Screening 2 (categoría RO K1-K4) | Macro-F1 | 0,979 |
| Entrenamiento | Eval loss | 0,185 |
| Fidelidad merge vs. adaptador | Coincidencia de decisión | 6/6 |
| Fidelidad merge vs. adaptador | Tokens de respuesta coincidentes (media) | 99,9 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB de VRAM para contexto de 8.192 tokens.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB), RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto de hasta 8.192 tokens; en GPUs de 16 GB sería necesario cuantizar (no se especifican cuantizaciones publicadas).
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 8192`), transformers con `device_map="auto"`, y servicios compatibles con TGI/endpoints según las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aitf-komdigi/qwen3-8b-aitf-tim-b | 8.190.735.360 | 7.168 (entrenamiento) / 8.192 (vLLM) | S1 balanced accuracy 0,899; S2 accuracy 0,968 (test Tim B) | no disponible | Hugging Face |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | no disponible en esta ficha | no evaluado en la tarea de criba | no disponible en esta ficha | Hugging Face |
| barudakwell/aitf-qwen3-8b-lora-exp06 (adaptador) | adaptador LoRA sobre Qwen3-8B | 7.168 | mismas métricas que el modelo fusionado (verificado 6/6) | no disponible | Hugging Face |
| barudakwell/aitf-qwen3-8b-merged-exp06 | 8.190.735.360 | 7.168 / 8.192 | mismas métricas (modelo fusionado de referencia del autor) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (criba documental en indonesio) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado con datos de Tim A y Tim B de un programa concreto, puede heredar sesgos de esos conjuntos.
- Riesgo de alucinación: no cuantificado en la ficha; el uso recomendado con `temperature=0` y `enable_thinking=False` reduce la variabilidad, pero no elimina el riesgo en tareas de clasificación.
- Limitaciones de contexto: el entrenamiento se realizó con `max_len` de 7.168 tokens; documentos más largos requieren truncado o fragmentación, lo que puede degradar la precisión.
- Limitaciones de idioma: el modelo está etiquetado únicamente para indonesio (`id`); su rendimiento en castellano u otros idiomas no está evaluado.
- Restricciones de licencia: la licencia no está especificada en la información disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveat de producción: las métricas se reportan sobre un conjunto de test de 1.149 filas de Tim B; no hay validación externa ni evaluación en dominios distintos al del programa AITF Komdigi x UGM.
- El modelo está especializado en una tarea muy concreta (criba y categorización RO K1-K4); no debe esperarse un rendimiento generalista comparable al de Qwen3-8B sin ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/aitf-komdigi/qwen3-8b-aitf-tim-b
- Adaptador LoRA de origen: https://huggingface.co/barudakwell/aitf-qwen3-8b-lora-exp06
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo fusionado de referencia del autor: https://huggingface.co/barudakwell/aitf-qwen3-8b-merged-exp06
