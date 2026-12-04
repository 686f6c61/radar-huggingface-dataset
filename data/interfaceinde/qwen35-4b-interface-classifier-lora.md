# interfaceinde/qwen35-4b-interface-classifier-LoRA

## Resumen

INTERFACE Korean business email classifier es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario interfaceinde. El adaptador está entrenado para analizar correos electrónicos de trabajo en coreano y devolver un objeto JSON con 20 campos que describen el mensaje: área responsable, tipo de tarea, necesidad de respuesta, plazo, peticiones de procesamiento y sensibilidad, entre otros. El modelo no clasifica directamente en pantalla; es el backend de INTERFACE quien interpreta esas 20 predicciones y decide la categoría final que se muestra al usuario.

El repositorio distribuye conjuntamente el adaptador LoRA (1,84 MB, tensores F32) y el modelo base cuantizado en GGUF Q4_K_M (2,78 GB), pensados para ejecutarse juntos con llama.cpp b12556. La arquitectura subyacente es la del transformer Qwen3.5-4B, con 4B parámetros, aunque el dato de safetensors del repo (458.752) corresponde al adaptador, no al modelo base. El contexto de evaluación es de 8.192 tokens.

Su relevancia actual radica en que es un ejemplo de adaptación LoRA de bajo coste para una tarea de clasificación estructurada muy específica (correo empresarial coreano), con métricas de validación publicadas y un esquema de salida fijo verificable. No obstante, el alcance es muy limitado: no es un modelo de propósito general y su rendimiento fuera del dominio de correo de trabajo coreano no está evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 458.752 (adaptador LoRA); modelo base 4B (no verificado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (contexto de evaluacion) |
| Tipos de cuantizacion | Q4_K_M para el modelo base; adaptador en F32 |
| Idiomas soportados | Coreano (tag ko); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base y adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre Qwen3.5-4B, un transformer denso de 4B parámetros. El adaptador consta de 32 tensores en F32 y ocupa 1,84 MB, lo que indica un rango LoRA bajo y un entrenamiento centrado en una tarea de clasificación estructurada. La inferencia se realiza con llama.cpp b12556 cargando simultáneamente el modelo base Q4_K_M y el adaptador mediante `--lora`.

El entrenamiento se realizó sobre correos sintéticos: 2.000 mensajes en las iteraciones 20 y 21. La versión desplegada corresponde al experimento 21, con 500 pasos acumulados, recuperando pesos, optimizador y estado de números aleatorios desde el checkpoint de 250 pasos del experimento 20. Se evaluó cada 25 pasos sobre 500 correos de desarrollo fijos, con temperatura 0 y contexto de 8.192 en llama.cpp CUDA. La selección del checkpoint priorizó la coincidencia de la lista de nombres de tarea, no la métrica global de 20 campos. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Clasificación estructurada de correo electrónico de trabajo en coreano: devuelve un JSON con 20 campos de metadatos (área, tipo de tarea, necesidad de respuesta, plazo, peticiones, sensibilidad).
- Extracción de listas de tareas solicitadas en el correo, incluyendo correos con una o dos peticiones.
- Salida con esquema fijo verificable: 500/500 correos de desarrollo pasaron el parseo JSON y la validación de esquema.
- No soporta tool calling ni function calling de propósito general.
- No soporta agentes ni razonamiento multi-paso; es una tarea de clasificación de un solo turno.
- Capacidades multilingües: solo coreano documentado; el resto no disponible.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación automática de bandeja de entrada corporativa: el modelo recibe asunto y cuerpo y devuelve los 20 campos; el backend de INTERFACE traduce esas predicciones a categorías visibles, por ejemplo facturación cuando el área es `billing` y no se requiere aprobación ni respuesta.
- Enrutamiento de correos al departamento correcto: el campo de área responsable permite dirigir el mensaje a facturación, soporte, compras u otro equipo sin intervención humana en los casos de alta confianza.
- Detección de correos que requieren respuesta: el campo de necesidad de respuesta sirve para priorizar la cola de atención y evitar que mensajes que exigen contestación queden sin atender.
- Extracción de tareas y plazos para sistemas de gestión: la lista de peticiones y el campo de fecha límite alimentan un gestor de tareas o un ticketing interno.
- Marcado de sensibilidad y cumplimiento: el campo de sensibilidad permite etiquetar correos que deben tratarse con políticas de confidencialidad reforzadas.
- Segunda opinión local sobre un clasificador principal: el modelo se usa como revalidación local de las decisiones de un primer sistema (Laya) antes de mostrar la categoría al usuario.
- Filtrado de recibos y facturas: cuando el área es `billing` y no hay peticiones de aprobación, respuesta o procesamiento, el backend lo trata como recibo ordinario y lo archiva automáticamente.

## Benchmarks y rendimiento

Datos de evaluación sobre 500 correos de desarrollo fijos, llama.cpp CUDA, temperatura 0, contexto 8.192:

| Metrica | Modelo anterior | Modelo actual (step 500) |
|---|---:|---:|
| Coincidencia media de los 20 campos | 8.972/10.000 (89,72 %) | 8.980/10.000 (89,80 %) |
| Lista de nombres de tarea, coincidencia exacta (sin orden) | 359/500 | 480/500 |
| Solo 1 de 2 peticiones extraida | 3/310 | 20/310 |
| Correos que requieren revision humana omitidos | 64/303 | 70/303 |
| Parseo JSON y validacion de esquema | 500/500 | 500/500 |

Desglose del modelo actual por número de peticiones: 155/155 en correos con una sola petición, 290/310 en correos con dos peticiones y 35/35 en correos sin peticiones. La coincidencia completa del array de tareas (incluyendo responsable, plazo y justificación) es de 35/500. El rendimiento en 60 correos independientes no se ha medido. El criterio automático del experimento 21 exigía un máximo de 66 omisiones de revisión humana; el mejor candidato con ese criterio fue el paso 325, pero se desplegó el paso 500 priorizando la extracción de nombres de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Q4_K_M ocupa 2,78 GB en disco; con contexto de 8.192 tokens y overhead de llama.cpp, se estima un consumo en torno a 3,5-4,5 GB de VRAM (estimación, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M; el autor evaluó en llama.cpp CUDA sin especificar modelo de GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (RTX 3060, RTX 4060, RTX 4090, entre otras).
- Opciones de despliegue: llama.cpp b12556 mediante `llama-server --model qwen35-4b-base-Q4_K_M.gguf --lora classifier-step500-lora-f32-clean.gguf --ctx-size 8192`. Ollama 0.34.3 no soporta el registro de este adaptador separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| interfaceinde/qwen35-4b-interface-classifier-LoRA | 4B base + LoRA 458.752 | 8.192 | Clasificacion de correo coreano | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Proposito general | no disponible | Hugging Face |
| Clasificadores BERT multilingues (p. ej. mBERT) | ~178M | 512 | Clasificacion de texto generica | Apache 2.0 | Hugging Face |

La comparación con el modelo base Qwen3.5-4B es la más directa: el adaptador añade una tarea muy específica con salida JSON de 20 campos, a cambio de perder generalidad. Frente a clasificadores tipo BERT, este modelo ofrece un contexto mucho mayor (8.192 frente a 512) y salida estructurada rica, pero requiere el modelo base de 4B y no está evaluado fuera del dominio de correo coreano. No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasificación de correo de trabajo en coreano; su comportamiento en otros idiomas o tipos de texto no está evaluado.
- Sesgos conocidos: no documentados por el autor; el entrenamiento con correos sintéticos puede no reflejar la distribución real de correos de una organización.
- Riesgo de alucinación en los campos de texto libre (responsable, plazo, justificación): la coincidencia completa del array de tareas es solo 35/500.
- Omisión de correos que requieren revisión humana: 70/303 en el conjunto de desarrollo, ligeramente peor que el modelo anterior (64/303).
- Extracción parcial en correos con dos peticiones: 20/310 casos en los que solo se extrae una de las dos.
- El rendimiento en correos independientes (60 mensajes) no se ha medido, por lo que la generalización real es incierta.
- Dependencia de una revisión concreta de llama.cpp (b12556) y de los SHA256 de `BEST.json`; Ollama 0.34.3 no soporta este adaptador separado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado (no disponible en la información proporcionada).
- El dato de parámetros totales del repo (458.752) corresponde al adaptador, no al modelo base; no debe interpretarse como el tamaño del modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/interfaceinde/qwen35-4b-interface-classifier-LoRA
- Esquema de salida y SHA256: https://huggingface.co/interfaceinde/qwen35-4b-interface-classifier-LoRA/blob/main/BEST.json
- Revisión anterior del modelo y model card: https://huggingface.co/interfaceinde/qwen35-4b-interface-classifier-LoRA/tree/1c8350230839b81a0b14a953d2c512e1f4b64599
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
