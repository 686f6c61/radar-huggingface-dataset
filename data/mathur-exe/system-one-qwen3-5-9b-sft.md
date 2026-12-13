# mathur-exe/system-one-qwen3.5-9b-sft

## Resumen

System One extractor es un ajuste fino supervisado (SFT) del modelo Qwen3.5-9B, desarrollado por el usuario mathur-exe para la Interfaze System-1 Extraction Challenge. Su proposito es la extraccion de JSON guiada por esquema: recibe un documento y un esquema, y devuelve un unico objeto JSON que se ajusta a ese esquema. El adaptador LoRA se ha fusionado en los pesos BF16, por lo que el modelo se carga como cualquier modelo de texto Qwen3.5 sin necesidad de infraestructura adicional para adaptadores.

El modelo cuenta con 8.953.803.264 parametros (8,95B) y una longitud de contexto de 32.768 tokens, con 2.048 reservados para la salida. Se entrena sobre el backbone de texto de Qwen3.5-9B con LoRA de rango 32 y alpha 64 aplicado a las proyecciones de atencion lineal, atencion completa y MLP. La relevancia actual reside en su enfoque especializado: en lugar de un modelo generalista, optimiza una tarea concreta de extraccion estructurada, un caso de uso muy demandado en pipelines de datos y automatizacion documental.

La evaluacion publicada es limitada: un conjunto de desarrollo de 28 filas que influyo en las decisiones de diseno y no constituye una prueba ciega. En ese conjunto, el modelo alcanza un 56,11% de puntuacion media de coincidencia de hojas JSON frente al 50,81% del Qwen3.5-9B sin ajustar. La categoria mas debil son las transcripciones largas de reuniones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, backbone de texto) con atencion lineal y atencion completa |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (2.048 reservados para salida) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | sigue la licencia del modelo base Qwen/Qwen3.5-9B |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a), usando unicamente el backbone de texto. La arquitectura combina atencion lineal y atencion completa, y el ajuste LoRA se aplico a las proyecciones de atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`), a las proyecciones de autoatencion (`q/k/v/o_proj`) y a las proyecciones MLP (`gate/up/down_proj`). El adaptador tiene rango 32, alpha 64 y dropout 0,05, y se ha fusionado en los pesos BF16 finales.

El entrenamiento uso AdamW con tasa de aprendizaje 1e-4, schedule coseno con 5% de warmup, recorte de gradiente 1.0, 16 filas por actualizacion, una epoca y semilla 42. El checkpoint publicado corresponde a la actualizacion 25 de 48. El conjunto de entrenamiento consta de 757 filas: 492 registros del split de entrenamiento del dataset interfaze-ai/system-one-extraction mas 265 variantes deterministas de preguntas y esquemas de esos mismos documentos. La perdida se calcula unicamente sobre la respuesta JSON, y las filas se barajaron entre longitudes distintas. Los registros de evaluacion se reservaron fuera del entrenamiento.

## Capacidades

- Extraccion de JSON guiada por esquema: devuelve un unico objeto JSON que sigue el esquema proporcionado en el prompt.
- Generacion de texto conversacional en el formato de chat de Qwen3.5.
- Razonamiento estructurado orientado a tareas de extraccion de datos.
- Soporte del template de chat con modo de pensamiento desactivado (etiquetas think deshabilitadas mediante `enable_thinking: false`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de documentos: el modelo recibe un documento y un esquema JSON y devuelve los campos estructurados, lo que permite poblar bases de datos a partir de texto no estructurado. Es adecuado por su entrenamiento especifico en coincidencia de hojas JSON.
- Procesamiento de formularios y facturas: con 32.768 tokens de contexto, puede ingerir documentos extensos y extraer campos como importes, fechas o entidades segun el esquema definido.
- Pipelines de enriquecimiento de datos: integrado en un servicio vLLM, puede procesar lotes de registros y generar salidas JSON validadas contra esquema, reduciendo el post-procesamiento manual.
- Automatizacion de catalogos y metadatos: extraccion determinista de atributos de productos o articulos a partir de descripciones largas, con decodificacion greedy para reproducibilidad.
- Conversion de transcripciones a registros estructurados: aunque las transcripciones largas de reuniones son su categoria mas debil, puede usarse para extraer acuerdos, asistentes o acciones con esquemas acotados.
- Generacion de respuestas JSON en APIs: al devolver un unico objeto JSON conforme al esquema, encaja como backend de un endpoint que requiera salida estructurada sin capa de parseo compleja.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre el conjunto de practica de 28 filas (EvalRouter `json_leaf_match`, decodificacion greedy, 2.048 tokens de salida, servido con vLLM 0.35.0):

| Modelo | Puntuacion media de hojas JSON |
|---|---:|
| Qwen3.5-9B (sin ajustar) | 50,81% (27/28 evaluadas) |
| System One extractor (este modelo) | 56,11% (28/28 evaluadas) |

El autor advierte que este conjunto de desarrollo influyo en las decisiones de diseno y no es una prueba ciega. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda al menos 24 GB para contexto reducido y 40-80 GB para contexto completo de 32.768 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para contexto completo; RTX 4090 (24 GB) puede servir en BF16 con contexto limitado o mediante cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con contexto reducido o cuantizacion; en GPUs de 16 GB requeriria cuantizacion agresiva no documentada.
- Opciones de despliegue: vLLM 0.35.0 (probado por el autor), con el comando `vllm serve mathur-exe/system-one-qwen3.5-9b-sft --max-model-len 32768 --default-chat-template-kwargs '{"enable_thinking": false}'`. Otras opciones como llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion JSON leaf (conjunto de practica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System One extractor (este modelo) | 8,95B | 32.768 | 56,11% (28/28) | sigue la del base Qwen3.5-9B | Hugging Face |
| Qwen3.5-9B (sin ajustar) | 8,95B | no disponible | 50,81% (27/28) | Qwen3.5-9B | Hugging Face |
| Alternativas especializadas en extraccion JSON | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se realizo sobre un conjunto de desarrollo de 28 filas que influyo en el diseno; no es una prueba ciega y la puntuacion puede no generalizar.
- Las transcripciones largas de reuniones son la categoria mas debil segun el propio autor.
- El checkpoint publicado corresponde a la actualizacion 25 de 48, por lo que no es el modelo completamente entrenado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia sigue la del modelo base Qwen/Qwen3.5-9B; debe consultarse esa licencia para uso comercial.
- El modelo esta pensado para extraccion JSON guiada por esquema con modo de pensamiento desactivado y decodificacion greedy; otros modos de uso no estan validados.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mathur-exe/system-one-qwen3.5-9b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
