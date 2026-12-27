# bartowski/MentX-MedAI_MentX-MedGround-9B-GGUF

## Resumen

MentX-MedGround-9B es un modelo de vision-lenguaje (VLM) de 9B parametros, afinado desde Qwen3.5-9B por MentX-MedAI, especializado en localizacion de lesiones en imagenes medicas. Cubre modalidades como TAC, resonancia magnetica, radiografia, ecografia y endoscopia, y esta disenado para responder en texto con observaciones visuales breves y cajas delimitadoras en JSON estructurado. Ademas, permite seguir una misma lesion entre estudios previos y actuales.

La version resenada, MentX-MedAI_MentX-MedGround-9B-GGUF, es una cuantizacion GGUF generada por bartowski con llama.cpp b13714, pensada para ejecucion local con llama.cpp y derivados. El repo incluye numerosos niveles de cuantizacion (de bf16 a Q4_K_M e IQ4_NL) y un archivo mmproj necesario para el procesamiento de imagenes.

Su relevancia actual radica en la combinacion de capacidades de grounding visual medico, salida estructurada y despliegue ligero en hardware de consumo, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5-9B (detalles internos no disponibles) |
| Parametros totales | 9.197.093.888 (metadatos del Hub); 10B en el checkpoint fuente segun la model card |
| Parametros activos | No aplicable (no se indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_1, IQ4_NL |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (junto con archivo mmproj para entrada multimodal) |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre Qwen3.5-9B: procesa texto e imagenes (mediante el archivo mmproj) y genera texto con observaciones visuales y cajas delimitadoras JSON. La informacion disponible indica un afinado desde Qwen3.5-9B orientado a localizacion de lesiones en radiologia y seguimiento longitudinal de una misma lesion entre estudios.

La model card de la cuantizacion menciona soporte de decodificacion especulativa mediante MTP (multi-token prediction) y el uso de una matriz de importancia (imatrix) durante la cuantizacion. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento (formato de prompt con etiquetas think) y salida estructurada en JSON.
- Localizacion visual de lesiones (visual grounding) con cajas delimitadoras en imagenes medicas: TAC, resonancia magnetica, radiografia, ecografia y endoscopia.
- Seguimiento longitudinal: comparacion de la misma lesion entre un estudio previo y uno actual.
- Entrada multimodal image-text-to-text.
- Soporte de function calling / tool calling segun el formato documentado en la model card.
- Conversacion multi-turno (tag conversational).
- Idiomas: chino e ingles.

## Casos de uso

- Apoyo a radiologia asistida: extraer observaciones breves y cajas delimitadoras JSON de estudios de TAC o resonancia para precargar borradores de informe estructurado.
- Seguimiento longitudinal de lesiones: comparar dos estudios del mismo paciente y localizar la evolucion de una lesion concreta de forma semi-automatica.
- Triage de imagenes en urgencias: ejecucion local en equipos con GPU de consumo para priorizar estudios con hallazgos que requieran revision.
- Investigacion y anotacion asistida: pre-anotar datasets radioterapeuticos con bounding boxes antes de la revision manual.
- Integracion en pipelines via function calling: exponer resultados estructurados a sistemas HIS/RIS mediante llamadas a funciones definidas en el prompt.
- Procesamiento con privacidad de datos: despliegue on-premise con llama.cpp para evitar el envio de imagenes medicas a la nube.
- Prototipos educativos: aplicaciones de formacion para practicar localizacion de hallazgos en imagenes de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar el mmproj ni KV cache): unos 6 GB con Q4_K_M (5,94 GB), 7 GB con Q5_K_M (7,02 GB), 8-10 GB con Q6/Q8 (7,6-9,8 GB) y 18,4 GB con bf16.
- GPU recomendadas: tarjetas de 12-24 GB (p. ej. RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) para cuantizaciones Q4-Q8; A100/H100 no son necesarias.
- Cabe en GPU de consumo en cuantizacion Q4_K_M, Q5_K_M y superiores en tarjetas de 8-12 GB, dejando margen para el contexto y el archivo mmproj.
- Opciones de despliegue: llama.cpp (el repo esta generado con llama.cpp b13714), Ollama y otros frontends compatibles con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MentX-MedGround-9B (GGUF) | 9B (10B en fuente) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (bartowski GGUF) |
| MentX-MedGround-9B (original) | 10B (segun model card) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (MentX-MedAI) |
| Otros VLM medicos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las respuestas del modelo son texto y cajas JSON; no debe utilizarse como diagnostico medico autonomo sin revision profesional.
- Riesgo de alucinacion en hallazgos y coordenadas de cajas delimitadoras; conviene validar la salida en entornos clinicos.
- Idiomas limitados a chino e ingles; el español no esta declarado como soportado.
- La longitud de contexto no esta publicada; no se debe asumir capacidad para secuencias largas.
- Los archivos de cuantizacion de menor precision (Q4 e inferiores) pueden degradar el rendimiento en tareas de grounding; se recomienda Q5_K_M o superior si el hardware lo permite.
- Requiere el archivo mmproj para el modo multimodal; sin el, solo funciona el texto.
- Licencia Apache 2.0: permite uso comercial, pero la model card no detalla condiciones adicionales sobre datos medicos o responsabilidad.

## Enlaces

- Repo GGUF: https://huggingface.co/bartowski/MentX-MedAI_MentX-MedGround-9B-GGUF
- Modelo base: https://huggingface.co/MentX-MedAI/MentX-MedGround-9B
- Release de llama.cpp usado: https://github.com/ggml-org/llama.cpp/releases/tag/b13714
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
