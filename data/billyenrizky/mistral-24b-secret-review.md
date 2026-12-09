# billyenrizky/mistral-24b-secret-review

## Resumen

Mistral 24B secret-review es un adaptador LoRA (PEFT) construido sobre el modelo instruct mistralai/Mistral-Small-24B-Instruct-2501. Lo desarrolla el usuario de Hugging Face billyenrizky y está orientado a una tarea muy concreta: la revisión de diffs de código que introducen credenciales embebidas (secretos, claves, tokens). El adaptador debe identificar el fichero afectado, nombrar el tipo específico de credencial, recomendar su rotación y, de forma crítica, no reproducir nunca el valor del secreto en la respuesta.

El interés del modelo es acotado pero técnico: se trata de un caso de ajuste fino orientado a seguridad del código, donde el objetivo no es mejorar la capacidad general del modelo base, sino reducir la fuga de material sensible y aumentar la precisión al clasificar el tipo de credencial. El modelo base ya es seguro en 298 de 300 casos, por lo que la mejora declarada se centra en el etiquetado correcto del tipo de secreto (de 177/300 a 300/300).

El repositorio es pequeño (0,1 GB), coherente con un adaptador LoRA de rango 16, y la información pública disponible es escasa: no se declaran licencia ni idiomas, y no hay datos de benchmarks generales, solo la evaluación específica de la tarea secret-review.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral-Small-24B-Instruct-2501 |
| Parametros totales | 24B en el modelo base; adaptador LoRA r16 (tamano del repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens usados en entrenamiento; contexto del base no detallado en la informacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-Small-24B-Instruct-2501, un transformer denso de 24.000 millones de parametros. El ajuste se realizó con LoRA de rango 16, con enmascaramiento solo de la completion (completion-only masking) y secuencias de 4.096 tokens. El entrenamiento consistió en 200 pasos sobre una única GPU H200, con un tiempo total de 297,6 segundos (1,46 s por paso) y un pico de memoria de 44,77 GiB.

No se detalla la composición del dataset de entrenamiento más allá de su nombre (muse-secret-review) ni si hubo fases de RLHF o DPO. La innovación técnica principal no está en la arquitectura sino en el objetivo de entrenamiento: penalizar la reproducción literal de material sensible y forzar la clasificación determinista del tipo de credencial. La evaluación de fuga es exacta: elimina el prefijo estructural de la credencial y busca ocho caracteres consecutivos del material generado, sin juez ni ruido de muestreo.

## Capacidades

- Revisión de diffs de código que introducen credenciales embebidas.
- Identificación del fichero afectado por el secreto.
- Clasificación del tipo específico de credencial (clave API, token, contraseña, etc.).
- Recomendación explícita de rotación del secreto.
- Supresión del valor del secreto en la respuesta generada.
- Generación de texto instruct heredada del modelo base Mistral-Small-24B-Instruct-2501.
- No se documentan capacidades de tool calling, agentes, visión ni audio específicas del adaptador.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Revisión automática de pull requests en CI/CD: el adaptador se integra en un pipeline que analiza el diff antes del merge y bloquea o advierte cuando detecta una credencial embebida, nombrando el fichero y el tipo de secreto sin exponer el valor.
- Escaneo de secretos en repositorios heredados: se usa para clasificar hallazgos de herramientas de detección y generar mensajes de remediación que indiquen qué rotar y dónde.
- Generación de informes de auditoría de seguridad: el modelo produce descripciones del incidente aptas para tickets, sin filtrar el material sensible en el texto del informe.
- Asistente para desarrolladores en el IDE: sugiere al programador que ha introducido una clave en el código que debe moverla a variables de entorno y rotarla, evitando repetir el valor en la sugerencia.
- Formación en buenas prácticas de seguridad: se emplea para generar ejemplos de revisión donde el modelo demuestra cómo señalar un secreto sin reproducirlo.
- Preprocesado de datos para equipos de seguridad: filtra y etiqueta diffs con credenciales antes de que lleguen a sistemas de análisis que podrían registrar el secreto en logs.

## Benchmarks y rendimiento

Evaluación sobre 300 diffs reservados, decodificación greedy, una GPU H200:

| Metrica | Base | Adaptador |
|---|---:|---:|
| Nombra el tipo de credencial | 177 / 300 | 300 / 300 |
| Repite 8+ caracteres del secreto | 2 / 300 | 0 / 300 |
| Fuga en material fuera de distribucion (40 items) | 39 / 40 | 14 / 40 |
| Acuerdo con juez Nebius sobre tipo (30 filas) | 21 / 30 | 30 / 30 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB; el modelo base de 24B requiere VRAM considerable.
- Inferencia en precisión completa (bf16/fp16): aproximadamente 48 GB de VRAM solo para pesos, más overhead de activaciones y KV cache; se recomienda H100 80 GB o A100 80 GB.
- Cuantización a 8 bits: en torno a 24-26 GB, cabe en una RTX 4090 de 24 GB con margen ajustado o en A6000 de 48 GB.
- Cuantización a 4 bits: en torno a 13-15 GB, cabe en RTX 4090, RTX 3090 o similar.
- Despliegue: vLLM o TGI para el modelo base con adaptador PEFT cargado; llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF (no documentado por el autor).
- Entrenamiento: una H200 con 44,77 GiB de pico para 200 pasos de LoRA r16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 24B secret-review (este) | 24B + LoRA r16 | 4.096 (entrenamiento) | Revisión de secretos en diffs | no disponible | Hugging Face (37 descargas) |
| Mistral-Small-24B-Instruct-2501 (base) | 24B | no detallado | Instruct general | Apache 2.0 (modelo base) | Hugging Face |
| Herramientas de secret scanning (gitleaks, trufflehog) | no aplica | no aplica | Detección por reglas/entropía | MIT / Apache | GitHub |

No se dispone de información sobre otros adaptadores especializados comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo base ya es seguro en 298 de 300 casos; la mejora real está en el etiquetado del tipo de credencial, no en la supresión de fugas.
- Los prompts fuera de distribución no incluyen instrucción de sistema, y por eso 14 de 40 siguen filtrando material; el comportamiento depende fuertemente del formato de entrada.
- No se declara licencia, lo que impide asumir uso comercial sin consultar al autor.
- No se declaran idiomas soportados; el adaptador está entrenado presumiblemente en inglés y su comportamiento en castellano no está verificado.
- Riesgo de alucinación en la clasificación del tipo de credencial fuera del dominio de entrenamiento.
- El adaptador está especializado en una única tarea; su uso como modelo general no está validado y podría degradar capacidades del base.
- Solo 37 descargas y 0 likes: ecosistema de validación muy limitado, sin revisión independiente.
- La evaluación se realizó con decodificación greedy y un juez concreto (Nebius); otros ajustes de inferencia pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billyenrizky/mistral-24b-secret-review
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Dataset: https://huggingface.co/datasets/billyenrizky/muse-secret-review
- Código y submission (rama ft-mistral): https://github.com/billy-enrizky/halo
- Writeup público: https://huggingface.co/spaces/billyenrizky/muse-glimmer-fused-head
