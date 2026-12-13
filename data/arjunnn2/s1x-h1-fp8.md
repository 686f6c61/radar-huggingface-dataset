# Arjunnn2/s1x-h1-fp8

## Resumen

s1x-h1-fp8 es un modelo de extracción estructurada de información desarrollado por Arjunnn2 para el desafío System One Extraction Challenge. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-9B (9.653.104.368 parámetros reales según safetensors), especializado en generar objetos JSON guiados por esquema a partir de documentos de entrada. El modelo parte de un checkpoint intermedio (s1x-w70-it2) entrenado con LoRA r=64 sobre un conjunto de práctica con aumentación de esquemas y unos 3.000 documentos sintéticos ficticios de estilo "toy", con contexto de 32K.

Sobre esa base se aplicó una pasada corta de LoRA con reconocimiento de cuantización (QAT, estimador straight-through) de 36 pasos, learning rate 2e-5 y 1.024 filas del mismo mix de entrenamiento, tras lo cual se fusionó y cuantizó a FP8 en formato oficial de Qwen (block-wise 128x128, float8_e4m3fn, activaciones dinámicas). El resultado es un modelo que cabe en el ecosistema vLLM sin conversión adicional y que prioriza la salida JSON estricta frente a la generación libre.

Su relevancia actual reside en la combinación de un tamaño medio (9,65B) con cuantización FP8 lista para producción y un comportamiento determinista (decodificación greedy) orientado a pipelines de extracción de datos donde la validez del esquema es crítica. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (con atención lineal y vision tower según la model card); fine-tune de Qwen/Qwen3.5-9B |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32K tokens (contexto de entrenamiento indicado en la model card) |
| Tipos de cuantizacion | FP8 block-wise 128x128 (float8_e4m3fn, activaciones dinámicas); componentes en bf16: lm_head, embeddings, vision tower, conv1d de atención lineal, in_proj_a, in_proj_b, MTP fc |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 12,2 GB); compatible con vLLM con `quantization_config.quant_method = fp8` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, que según la model card incluye componentes de atención lineal (conv1d, in_proj_a, in_proj_b) y un vision tower, ambos mantenidos en bf16 tras la cuantización. El ajuste se realizó en dos fases: primero un LoRA de rango 64 con SFT sobre el conjunto de práctica, aumentado con esquemas y aproximadamente 3.000 documentos sintéticos ficticios de estilo toy, con contexto de 32K y fusión posterior con una mezcla 0,7 fine-tuned + 0,3 base; después, una pasada corta de LoRA con QAT (straight-through estimator) de 36 pasos, lr 2e-5 y 1.024 filas del mismo mix, fusionada y cuantizada a FP8.

La cuantización sigue el formato oficial FP8 de Qwen: block-wise 128x128 con float8_e4m3fn y activaciones dinámicas, lo que permite cargar el modelo directamente en vLLM. La plantilla de chat desactiva el modo de razonamiento por defecto (etiquetas think desactivadas) y la configuración de generación es greedy, de modo que la salida es un único objeto JSON. No se dispone de información sobre el volumen total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Extracción estructurada de información: genera un único objeto JSON guiado por esquema a partir de documentos de entrada.
- Salida JSON determinista: decodificación greedy configurada en `generation_config.json`.
- Modo de razonamiento desactivado por defecto (etiquetas think off), orientado a latencia baja y formato estricto.
- Capacidad de visión: el vision tower de Qwen3.5-9B se conserva en bf16, aunque la model card no detalla su uso en la tarea de extracción.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas y albaranes: el modelo recibe el texto del documento y un esquema JSON de campos (fecha, importe, NIF, líneas de detalle) y devuelve un objeto válido; la decodificación greedy y el ajuste con esquemas reducen el riesgo de campos mal formados.
- Procesamiento de formularios y contratos en pipelines ETL: con 32K de contexto puede ingerir documentos largos completos y emitir el JSON estructurado que alimenta una base de datos o un sistema de gestión documental.
- Enriquecimiento de registros en CRM: a partir de correos o notas libres, el modelo extrae entidades y atributos según un esquema predefinido, integrándose en flujos batch o en línea.
- Normalización de datos de investigación: conversión de abstracts y fichas técnicas a campos estructurados (autores, metodología, métricas) para su carga en bases de datos académicas.
- Extracción en pipelines de atención al cliente: transformar transcripciones o tickets de soporte en JSON con categoría, producto, severidad y datos del cliente, facilitando el enrutamiento automático.
- Despliegue en infraestructura propia con vLLM: la cuantización FP8 oficial permite servir el modelo sin pasos de conversión adicionales y con menor huella de memoria que la versión bf16, adecuado para entornos con GPUs de 24-48 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP8, los pesos ocupan aproximadamente 9,65 GB; con caché KV para contexto de 32K y overhead de runtime, se estima un rango de 14-20 GB según lote y longitud de secuencia (estimación orientativa, no publicada por el autor).
- GPU recomendadas: L40S, A100, H100 o GPUs con soporte nativo de FP8 (Ada Lovelace y Hopper); también válidas GPUs Ampere con kernels FP8 emulados en vLLM, con menor rendimiento.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 3090) para lotes pequeños y contextos moderados; en 16 GB requeriría reducir contexto o lote.
- Opciones de despliegue: vLLM es la vía indicada por el autor (`quantization_config.quant_method = fp8`); llama.cpp y Ollama no están confirmados para este checkpoint FP8 block-wise.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| s1x-h1-fp8 | 9,65B | 32K | FP8 block-wise (safetensors) | Apache 2.0 | Especializado en extracción JSON guiada por esquema |
| Qwen/Qwen3.5-9B (base) | ~9,65B | no disponible | bf16 | Apache 2.0 (según base) | Modelo generalista sin ajuste de extracción |
| Arjunnn2/s1x-w70-it2 | ~9,65B | 32K | bf16 | Apache 2.0 | Checkpoint intermedio del mismo autor antes de la cuantización FP8 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre documentos sintéticos ficticios de estilo toy; el rendimiento en documentos reales y dominios no vistos puede degradarse.
- Salida restringida a un único objeto JSON: no es adecuado para generación libre, diálogo abierto ni tareas creativas.
- El modo de razonamiento está desactivado por defecto; tareas que requieran cadenas de pensamiento explícitas no están cubiertas por el ajuste.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del idioma o idiomas de entrenamiento.
- Riesgo de alucinación en campos no presentes en el documento de entrada; conviene validar el JSON contra el esquema y contra el texto fuente en producción.
- La model card no detalla sesgos conocidos ni evaluación de seguridad.
- Aunque la licencia es Apache 2.0, la información sobre el modelo base y sus restricciones debe verificarse en la ficha de Qwen/Qwen3.5-9B.
- El checkpoint FP8 block-wise requiere runtime compatible (vLLM); otros motores pueden no cargarlo correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Arjunnn2/s1x-h1-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint intermedio: https://huggingface.co/Arjunnn2/s1x-w70-it2
