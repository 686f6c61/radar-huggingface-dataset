# EllyannDEV/VisionPsy2-490M-food-GGUF

## Resumen

VisionPsy2-490M-food-GGUF es un ajuste fino del modelo multimodal VisionPsy2-490M de qvac, distribuido en formato GGUF para su ejecución con llama.cpp. El autor, EllyannDEV, ha entrenado mediante LoRA (fusionado posteriormente) la parte lingüística del modelo para una tarea concreta: enumerar los ingredientes visibles en una fotografía de un plato de comida. La parte de visión permanece sin cambios y se usa el proyector mmproj original del modelo base.

El modelo deriva de un backbone de 490 millones de parámetros con arquitectura de tipo transformer multimodal (image-text-to-text), licenciado bajo Apache 2.0. El ajuste se realizó sobre aproximadamente 8.000 imágenes del conjunto MM-Food-100K (OpenRAIL) y el resultado se publica cuantizado en q4_k_m.

Su relevancia es acotada pero útil: demuestra que un modelo de menos de 500 millones de parámetros puede adaptarse a una tarea de reconocimiento de ingredientes con una mejora medible en precisión (menos ingredientes falsos añadidos) y ejecutarse en hardware modesto. Las métricas publicadas son limitadas (82 fotos de validación, 246 ingredientes) y el propio autor advierte que no debe usarse para decisiones médicas o de alergias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), backbone VisionPsy2-490M |
| Parámetros totales | 490 M (según nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q4_k_m; el proyector de visión se distribuye en q8 (mmproj) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de qvac/VisionPsy2-490M, un modelo multimodal de 490 millones de parámetros que procesa imagen y texto. El ajuste fino afecta únicamente a la parte lingüística: se aplicó LoRA sobre ella y se fusionó en los pesos. La torre de visión y el proyector mmproj no se modifican, por lo que es necesario descargar el fichero `mmproj-VisionPsy2-490M-q8.gguf` del repositorio original de qvac para usar el modelo con llama.cpp.

Los datos de entrenamiento provienen de aproximadamente 8.000 fotografías del dataset Humanbased-AI/MM-Food-100K (licencia OpenRAIL), etiquetadas para listar los ingredientes visibles en cada plato. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. El único proceso de entrenamiento descrito es el ajuste supervisado mediante LoRA.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de una fotografía de comida mediante una lista de ingredientes.
- Reconocimiento de ingredientes visibles en platos.
- Inferencia en formato GGUF con llama.cpp (incluye soporte de proyector multimodal mmproj).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Catalogación de recetas en una aplicación móvil: el usuario fotografía un plato y el modelo devuelve una lista aproximada de ingredientes que puede revisarse manualmente antes de guardarla, aprovechando su tamaño reducido para ejecución local.
- Asistente de diario alimentario: integrado en una app de registro de comidas, genera una primera propuesta de ingredientes a partir de la foto que el usuario confirma o corrige; la ventana de contexto no es crítica aquí porque cada inferencia es independiente.
- Etiquetado semiautomático de datasets de comida: como pre-anotador de imágenes nuevas antes de revisión humana, aprovechando que el modelo es pequeño y puede ejecutarse en lote en una GPU de gama media.
- Prototipos de análisis nutricional aproximado: en combinación con una tabla de valores nutricionales por ingrediente, genera estimaciones preliminares que deben validarse; adecuado solo para demos, no para uso clínico.
- Clasificación rápida de platos en un chatbot gastronómico: el modelo devuelve los ingredientes y otro componente del sistema formula recomendaciones o sustituciones.
- Investigación sobre ajuste de modelos multimodales pequeños: sirve como referencia reproducible para estudiar LoRA sobre tareas específicas con menos de 500 millones de parámetros y recursos de entrenamiento modestos.
- Despliegue en entornos con hardware limitado (Raspberry Pi, portátiles sin GPU dedicada): el formato GGUF q4_k_m permite ejecutar la inferencia en CPU con llama.cpp.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son una evaluación interna con 82 fotografías no usadas en entrenamiento y 246 ingredientes en total:

| Modelo | Ingredientes encontrados (de 246) | Ingredientes falsos añadidos |
|---|---|---|
| Original (q4_k_m-imat) | 175 | 145 |
| VisionPsy2-490M-food (q4_k_m) | 178 | 88 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 490 millones de parámetros cuantizados en q4_k_m, el fichero de pesos ocuparía aproximadamente 250-300 MB, más el proyector mmproj q8 (unos cientos de MB adicionales); una estimación razonable de VRAM para inferencia sería inferior a 2 GB, aunque el dato no está confirmado.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, GTX 1660, RTX 4090, etc.); también GPUs de centro de datos como A100 o H100, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs con al menos 4 GB de VRAM, y también en CPU vía llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF con mmproj), y cualquier herramienta compatible con GGUF multimodal; no se documenta compatibilidad específica con vLLM u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionPsy2-490M (base, qvac) | 490 M | No disponible | Multimodal general | Apache 2.0 | Hugging Face |
| VisionPsy2-490M-food (este) | 490 M | No disponible | Ingredientes de comida | Apache 2.0 | Hugging Face |
| Otros modelos específicos de ingredientes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible otros modelos comparables de la misma tarea y tamaño. La comparativa natural es contra el modelo base VisionPsy2-490M, sobre el que este ajuste mejora la precisión al reducir los ingredientes falsos añadidos de 145 a 88 manteniendo los encontrados en 178 frente a 175.

## Limitaciones y advertencias

- El propio autor advierte que el modelo omite ingredientes y a veces nombra ingredientes que no están presentes, especialmente en platos mezclados o cubiertos.
- No debe usarse para decisiones relacionadas con alergias o médicas. Ninguna salida del modelo debe tomarse como fiable en esos contextos.
- La evaluación es muy limitada: 82 fotos y 246 ingredientes, sin benchmarks públicos estándar.
- El modelo solo soporta inglés según la model card.
- La licencia de los datos de entrenamiento (MM-Food-100K) es OpenRAIL, distinta de la Apache 2.0 del modelo; conviene revisar las condiciones de uso de los datos originales si se redistribuye el modelo para fines comerciales.
- La parte de visión no se ha ajustado: el rendimiento depende íntegramente del proyector mmproj original y debe descargarse por separado.
- No hay información sobre la longitud de contexto, lo que limita su uso en conversaciones multi-turno largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se publicó el 29 de diciembre de 2026: es un modelo muy reciente y sin validación externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EllyannDEV/VisionPsy2-490M-food-GGUF
- Modelo base: https://huggingface.co/qvac/VisionPsy2-490M
- Versión GGUF del modelo base (con mmproj): https://huggingface.co/qvac/VisionPsy2-490M-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Humanbased-AI/MM-Food-100K
