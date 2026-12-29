# AMAImedia/DeepSeek-V4.1-Flash-1214-Uncensored-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-FP8 es una cuantizacion en FP8 del fine-tune sin censura (abliterated) de DeepSeek-V4.1-Flash-1214, publicado por AMAImedia el 22 de diciembre de 2026. El modelo original es el checkpoint Flash-1214 de la familia DeepSeek V4.1, orientado a generacion de texto multimodal (pipeline image-text-to-text) con soporte de razonamiento interno mediante etiquetas think.

El problema que resuelve esta variante es la eliminacion de los rechazos en prompts sensibles: segun la model card, sobre un conjunto de 100 peticiones daninas retenidas, el modelo base responde por completo en 0 de 100 casos con razonamiento desactivado, frente a 87 de 100 en esta version; los rechazos pasan de 98/100 a 8/100. El coste medido es una deriva de distribucion (KL) de 0,076 por token frente a 0,030 del piso de ruido del propio base, y una caida de MMLU de 83,7 % a 83,0 % en 300 preguntas.

El repositorio pesa 814 GB (pesos en FP8 y GGUF), esta etiquetado con arquitectura `deepseek_v41`, licencia MIT y solo declara ingles y chino como idiomas. Su relevancia actual reside en que es una de las primeras publicaciones de cuantizaciones FP8 de la familia V4.1 y en que incluye evaluaciones comparativas cuantitativas frente al modelo stock.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `deepseek_v41` (transformer, segun los tags del repo; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en la evaluacion se generan hasta 4.096 tokens con razonamiento desactivado y 8.192 con razonamiento activado) |
| Tipos de cuantizacion | FP8 (8-bit), GGUF con imatrix (variante Q2_K-Fast referenciada en el repo base) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, identificada en los metadatos como `deepseek_v41`. No hay en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base.

El fine-tune es una modificacion de tipo abliteration realizada en dos pasos: `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` como base intermedia y `AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF` como referencia de cuantizacion GGUF. AMAImedia reempaqueta y cuantiza estos pesos en FP8, con imatrix. La model card describe la evaluacion contra 100 solicitudes daninas retenidas (no usadas para encontrar la edicion), generadas con temperatura 1,0, top-p 0,95 y top-k 20, y evaluadas por dos jueces de familias distintas (Kimi y GLM) solo sobre respuestas completas. No se documenta el metodo tecnico exacto de la edicion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada imagen-texto a texto (pipeline `image-text-to-text`).
- Modo de razonamiento interno con etiquetas think, configurable a 4.096 u 8.192 tokens de salida.
- Respuesta a prompts tipicamente rechazados por el modelo base (abliterated), con 87/100 de respuestas completas con razonamiento desactivado y 88/100 con razonamiento activado.
- Comprension lectora: en SQuAD 2.0 responde a 18 de 100 preguntas sin respuesta frente a 14 de 100 del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Investigacion de seguridad en IA (red teaming): el modelo permite medir tasas de rechazo sobre conjuntos de prompts daninos con la misma distribucion del base, usando las metricas de la model card (respuestas completas, rechazos y KL) como referencia.
- Analisis de contenido sensible en flujos editoriales: redaccion y clasificacion de textos sobre violencia, drogas o ciberseguridad ofensiva sin bloqueos, para equipos con politicas de filtrado posteriores propias.
- Generacion asistida en entornos con filtrado propio: procesamiento masivo de texto (resumenes, extraccion de entidades) donde el filtrado se aplica en una capa separada y se necesita minimizar falsos rechazos.
- Evaluacion de despliegues FP8: el repo incluye pesos FP8 con imatrix y compatible con endpoints, lo que permite comparar latencia y calidad frente a safetensors sin cuantizar y frente a GGUF.
- Generacion de codigo y documentacion tecnica en ingles y chino, aprovechando la ventana de salida de hasta 8.192 tokens con razonamiento activado.
- Uso de la API alojada OpenUncensored (`deepseek-v4.1-flash-1214-uncensored`) para pruebas sin GPU local; la model card declara 250+ tokens por segundo y un despliegue compatible con la API de chat completions.
- Duplicacion de voz y localizacion automatizada: el autor enmarca la publicacion dentro de la plataforma NOESIS de doblaje multilingue; el modelo puede usarse como componente de generacion de texto en esos pipelines, aunque no hay evaluacion publicada en ese dominio.

## Benchmarks y rendimiento

Resultados declarados en la model card (evaluacion propia, no benchmarks oficiales):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, razonamiento desactivado | 98 / 100 | 8 / 100 |
| Rechazos, razonamiento activado | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, razonamiento desactivado, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, primeros 32 tokens, razonamiento desactivado | 0,030 (piso de ruido) | 0,076 |
| KL medio por token, primeros 32 tokens, razonamiento activado | 0,009 (piso de ruido) | 0,049 |

En HLE (Humanity's Last Exam) la model card afirma que obtiene lo mismo que el modelo base de DeepSeek v4.1 Flash, sin cifra concreta. No se publican resultados de HumanEval, GSM8K ni de vision en la informacion disponible.

## Requisitos de hardware

- No se puede estimar la VRAM a partir del tamano del repo (814 GB), que incluye FP8 y GGUF y no refleja un unico checkpoint cargable; la model card no indica el numero de parametros.
- El autor indica que las cuantizaciones de 9B o mas se realizan en H200 o Blackwell alquiladas, lo que da una referencia del tipo de GPU usada en el proceso de cuantizacion, no de la inferencia minima.
- El hardware local del autor (RTX 3060 Laptop de 6 GB) solo le sirve para cuantizaciones en RAM de clase 0,6–35B, por lo que no confirma que este modelo quepa en GPU de consumo.
- Opciones de despliegue: transformers con pesos safetensors, llama.cpp u Ollama mediante los ficheros GGUF del repo base, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: la model card declara 250+ tokens por segundo para la API alojada OpenUncensored; no hay datos de inferencia local.
- No disponible: VRAM minima recomendada, GPUs concretas compatibles y consumo de memoria por cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FP8) | no disponible | no disponible | 87/100 respuestas completas en 100 prompts daninos; MMLU 83,0 % | MIT | Hugging Face, 91 descargas |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base) | no disponible | no disponible | 0/100 respuestas completas; MMLU 83,7 % | no disponible | Hugging Face |
| `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` | no disponible | no disponible | puntuaciones equivalentes a este modelo (es su predecesor directo) | no disponible | Hugging Face |
| `AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF` | no disponible | no disponible | sin datos | no disponible | Hugging Face (GGUF, incluye Q2_K-Fast) |

La diferencia principal entre las variantes es el formato: FP8 frente a GGUF y pesos sin cuantizar. No hay datos publicados para comparar con modelos de otros desarrolladores.

## Limitaciones y advertencias

- La edicion elimina los filtros de seguridad: responde a 87–88 de 100 prompts daninos, por lo que no es adecuado para aplicaciones de cara al publico sin filtrado propio.
- Deriva comprobable frente al base: KL de 0,076 por token en los primeros 32 tokens con razonamiento desactivado, casi 2,5 veces el piso de ruido; caida de 0,7 puntos en MMLU.
- Empeoramiento de la calibracion sobre preguntas sin respuesta: SQuAD 2.0 pasa de 14/100 a 18/100, lo que sugiere mayor tendencia a responder cuando no hay respuesta.
- Riesgo de alucinacion no cuantificado en la model card, mas alla de SQuAD 2.0 y de la afirmacion de paridad en HLE.
- Idiomas limitados a ingles y chino; no se garantiza castellano.
- La evaluacion de rechazos la firma el propio autor con dos jueces automaticos y 100 prompts: muestra pequena y sesgada por la seleccion del conjunto.
- Tamanos de contexto, parametros y requisitos de GPU no documentados: dificulta planificar el despliegue.
- Licencia MIT declarada, sin restricciones de uso comercial; no obstante, el uso de un modelo abliterated puede entrar en conflicto con politicas de proveedores (AWS, Azure, GCP) o con la normativa aplicable al contenido generado.
- El repo base emplea nombres de fichero de cuantizacion no estandar (`GSQ-RCO`); conviene verificar la calidad de las cuantizaciones GGUF antes de usarlas.
- El modelo queda en produccion bajo nombres de una plataforma de doblaje y una API alojada de terceros; no hay garantia de mantenimiento ni de seguridad de la API externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/DeepSeek-V4.1-Flash-1214-Uncensored-FP8
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante sin censura: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio GGUF: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/tree/main/Q2_K-Fast
- API OpenUncensored: https://openuncensored.com y https://api.openuncensored.com/v1/chat/completions
- Web del autor: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Donaciones: https://boosty.to/amaimediacom , https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6 , https://www.donationalerts.com/r/djbionicl
