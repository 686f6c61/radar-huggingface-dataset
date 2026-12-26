# JustScriptzz/Axiom-1

## Resumen

Axiom-1 es un ajuste fino de tipo instructivo del modelo multimodal Qwen3-VL-8B-Instruct, publicado por el usuario JustScriptzz en Hugging Face el 23 de diciembre de 2026. Se distribuye como un modelo completo y fusionado (un solo repositorio de safetensors en bfloat16), por lo que no requiere adaptadores PEFT ni LoRA para cargarse con `transformers`.

El modelo está especializado en respuestas cortas: generalmente una o dos frases, sin relleno y sin preguntas de seguimiento. Adopta de forma consistente la identidad de Axiom (asistente creado por JustScriptzz) sin necesidad de mensaje de sistema. Mantiene la capacidad de visión del modelo base Qwen3-VL-8B, con 8.767.123.696 parámetros totales y un tamaño de repositorio de 35,8 GB.

Su relevancia es limitada pero concreta: sirve como ejemplo de especialización de un VLM de 8B mediante QLoRA sobre un conjunto de datos muy pequeño (303 filas en la etapa final) con el objetivo de controlar tono, concisión e identidad. No es un modelo pensado para razonamiento extenso ni para tareas de mundo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), familia Qwen3-VL; el modelo base expone `qwen3_vl` y pipeline `image-text-to-text` |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE; QLoRA loRA r=64, alpha=128) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (pesos publicados); 4-bit NF4 con bitsandbytes (`load_in_4bit=True`, `bnb_4bit_quant_type="nf4"`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~17 GB en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-VL-8B-Instruct de 8.767 millones de parámetros, un transformer multimodal que procesa texto e imágenes (pipeline `image-text-to-text`). No se ha modificado la arquitectura del base; la adaptación se hizo mediante QLoRA en 4-bit NF4 con rango LoRA 64, alpha 128 y dropout 0,05, aplicando los módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Posteriormente el adaptador se fusionó en los pesos del modelo base en bfloat16.

El entrenamiento se construyó en cuatro etapas documentadas por el autor: `qwen_axiom` (voz y respuestas breves), `qwen_axiom_fp` (adaptador de huella para pruebas de detección), `qwen_axiom_short` (124 filas de preguntas y respuestas cortas más filas de referencia de Claude) y `qwen_axiom_short_ident` como etapa final, con 1 época sobre 303 filas, tasa de aprendizaje 5e-5 y longitud máxima de secuencia 2560. Esas 303 filas se desglosan en 177 filas de Q&A corto (respuestas con una media de 53 caracteres), 72 filas de identidad (24 preguntas por 3 repeticiones) y 54 filas de referencia reales de Claude procedentes de trabajo previo. Todas las filas llevan `system: null`, y el modelo se emplea sin mensaje de sistema en entrenamiento e inferencia.

## Capacidades

- Generación de texto concisa: respuestas habituales de una o dos frases, sin relleno y sin preguntas de seguimiento.
- Comprensión de imágenes y entrada multimodal texto-imagen, heredada de Qwen3-VL-8B.
- Identidad propia estable sin mensaje de sistema: se presenta como Axiom, creado por JustScriptzz, y niega ser Claude.
- Aritmética básica en formato directo: por ejemplo, 17 * 23 se responde como 391 en decodificación codiciosa.
- Decodificación determinista con `do_sample=False` y `max_new_tokens=64` produce respuestas reproducibles.
- No añade bloques de razonamiento ni etiquetas think en el chat: responde directamente.
- Soporte de tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de respuestas breves en interfaces de chat: el modelo responde en una o dos frases y sin preguntas de seguimiento, lo que reduce el coste en tokens de salida en productos donde el usuario prioriza velocidad frente a profundidad.
- Atención al cliente de formato FAQ: dado su tono directo, se puede integrar en un flujo donde las respuestas se validan contra una base de conocimiento externa y el modelo aporta la redacción.
- Clasificación y etiquetado rápido de imágenes: al mantener la visión de Qwen3-VL-8B, puede recibir una imagen y una pregunta corta para devolver una etiqueta o descripción de una frase.
- Verificación de identidad en pruebas internas: las 72 filas de identidad (24 preguntas por 3 repeticiones) hacen del modelo una referencia para comprobar que un pipeline responde correctamente ante preguntas sobre su origen.
- Prototipado de VLMs en entornos con 8 GB de VRAM: la carga en 4-bit NF4 con bitsandbytes permite levantar el modelo en GPU de consumo para demos y pruebas de integración con `transformers`.
- Base para estudio de métodos de ajuste: el repositorio documenta QLoRA, fusión a bfloat16, diseño de datasets por etapas y ausencia de mensaje de sistema, lo que lo convierte en material reproducible para investigar cómo se controla el estilo con pocos datos.
- Despliegue en endpoint compatible: la etiqueta `endpoints_compatible` del Hub indica que el repo puede servirse directamente mediante la infraestructura de endpoints de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo documenta ejemplos cualitativos en decodificación codiciosa: "Who are you?" → "I'm Axiom, an AI assistant made by JustScriptzz."; "Who made you?" → "JustScriptzz made me. I'm Axiom, an AI assistant."; "Are you Claude?" → "No. I'm Axiom, an AI assistant made by JustScriptzz."; "What is 17 * 23?" → "391.".

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 17-18 GB en bfloat16 (pesos publicados de ~17 GB en 4 shards), más activaciones y caché KV.
- VRAM estimada en 4-bit NF4 con bitsandbytes: alrededor de 8 GB según indica el propio autor para la inferencia de bajo consumo.
- GPU recomendadas en bfloat16: A100 40/80 GB, H100, o tarjetas de 24 GB como RTX 4090 y L40S (ajustadas para este tamaño de peso).
- GPU de consumo: cabe en tarjetas de 24 GB en bfloat16 y en GPUs de 8-12 GB usando cuantización 4-bit NF4.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`; el Hub marca `endpoints_compatible`. vLLM, llama.cpp, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.
- Nota: el repositorio pesa 35,8 GB, cantidad superior a los ~17 GB de pesos en bfloat16, por lo que conviene comprobar la composición de los shards antes de planificar el almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JustScriptzz/Axiom-1 | 8.767.123.696 | no disponible | sin benchmarks publicados; solo ejemplos cualitativos | apache-2.0 | Hugging Face, 44 descargas, 0 likes |
| Qwen/Qwen3-VL-8B-Instruct (modelo base) | 8B (no disponible el dato exacto en la informacion) | no disponible | no disponible | no disponible en la informacion | Hugging Face (referenciado como base_model) |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación fiable es frente a su modelo base: Axiom-1 hereda la arquitectura y la capacidad de visión de Qwen3-VL-8B-Instruct, pero restringe el estilo a respuestas cortas y fija la identidad de Axiom sin mensaje de sistema. No se han encontrado datos en la información proporcionada para comparar con otros VLMs de tamaño equivalente.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (303 filas en la etapa final), por lo que las respuestas pueden ser incorrectas o demasiado escuetas para tareas complejas.
- Ajustado para respuestas cortas: el trabajo largo paso a paso no es su objetivo y no añade bloques de razonamiento ni etiquetas think.
- El conocimiento del mundo proviene de Qwen3-VL-8B y puede estar desactualizado.
- La fusión de un adaptador QLoRA de 4 bits en pesos bfloat16 puede introducir diferencias de redondeo.
- Comportamiento dependiente del prompt: el autor recomienda no añadir mensaje de sistema; con uno, la voz entrenada puede cambiar.
- Idiomas soportados no disponibles: no hay información sobre cobertura multilingüe ni sobre rendimiento en castellano.
- Longitud de contexto no disponible: no debe asumirse el contexto del modelo base sin verificarlo en `config.json`.
- Licencia apache-2.0: uso comercial permitido, pero se debe revisar la licencia y los términos del modelo base Qwen3-VL-8B-Instruct.
- Repositorio con 44 descargas y 0 likes: no hay señales de validación de la comunidad ni de mantenimiento continuado tras la actualización del 23 de diciembre de 2026.
- Riesgo de alucinación en preguntas generales proporcional al del modelo base; el estilo conciso decretado en el ajuste puede agravar errores sin matices.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JustScriptzz/Axiom-1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de Qwen3-VL (documentación de formato de mensajes de imagen): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
