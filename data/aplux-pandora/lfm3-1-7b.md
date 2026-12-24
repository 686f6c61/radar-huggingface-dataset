# APLUX-Pandora/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje compacto de 1.700 millones de parametros derivado de LiquidAI/LFM3-1.7B, adaptado por APLUX-Pandora para su ejecucion en dispositivos con NPU de Qualcomm (SoCs QCS8550, QCS9075, QCS8625 y QCS8275). El modelo combina capas convolucionales y de atencion en una arquitectura hibrida, y soporta chat multi-turno, un modo de razonamiento opcional y caching reutilizable de estado KV/recurrente de hasta 8.192 tokens.

La relevancia de esta publicacion radica en su formato de distribucion: los pesos se empaquetan en el formato AIDEM y se cargan mediante un SDK propio (`pandora_lfm3_1p7b`) incluido en el repositorio de demo, lo que permite inferencia local en hardware Qualcomm sin instalar QNN por separado. El repositorio ocupa 23,7 GB e incluye pesos por objetivo de dispositivo, no un unico checkpoint estandar.

El modelo se publica bajo la LFM Open License v1.0, con restricciones comerciales para entidades con ingresos anuales iguales o superiores a 10 millones de USD. No se han publicado resultados de benchmarks ni datos sobre el proceso de ajuste en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida convolucional y de atencion (segun model card) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens con caching reutilizable de estado KV/recurrente en NPU Qualcomm |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en formato AIDEM por objetivo de SoC) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (restriccion comercial para entidades con ingresos >= 10M USD) |
| Formato de pesos | AIDEM (SDK `pandora_lfm3_1p7b`); carpetas por objetivo: `qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248` |

## Arquitectura y entrenamiento

El modelo se basa en LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1,7B parametros con arquitectura hibrida que combina capas convolucionales y de atencion. Segun la model card, soporta chat multi-turno, un modo de razonamiento opcional y caching reutilizable de estado KV/recurrente con una ventana de hasta 8.192 tokens en dispositivos con NPU Qualcomm.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes. La contribucion de APLUX-Pandora se centra en el empaquetado de los pesos en formato AIDEM y en el SDK de inferencia para NPU Qualcomm, no en un reentrenamiento documentado. La mencion a un "modo de razonamiento opcional" sugiere el uso de etiquetas think en el prompt o en la generacion, aunque no se detalla el mecanismo exacto.

## Capacidades

- Generacion de texto y chat multi-turno.
- Modo de razonamiento opcional (etiquetas think) segun la model card.
- Caching reutilizable de estado KV/recurrente de hasta 8.192 tokens, pensado para reutilizar contexto entre turnos en NPU.
- Inferencia local en dispositivos con NPU Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275).
- API de Python (`LanguageModel.from_pretrained`, `model.generate`) con parametros de muestreo (`temperature`, `top_k`, `repetition_penalty`, `max_new_tokens`).
- Demo web incluida en el repositorio de GitHub.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo se ejecuta en la NPU de SoCs Qualcomm y mantiene conversaciones multi-turno con contexto de hasta 8.192 tokens, lo que permite desplegar chat local sin depender de la nube.
- Aplicaciones de borde con requisitos de privacidad: al ejecutarse integramente en hardware local, es adecuado para escenarios donde los datos del usuario no pueden salir del dispositivo (salud, industria, automocion).
- Reutilizacion de contexto entre turnos: el caching de estado KV/recurrente permite evitar recalcular el prefijo en cada turno, reduciendo latencia en dialogos largos sobre NPU.
- Integracion en sistemas embebidos con Qualcomm: los objetivos precompilados por SoC (`qcs8550_qnn248`, etc.) facilitan el despliegue en placas concretas sin necesidad de instalar QNN por separado.
- Prototipado y evaluacion con SDK Python: la API `pandora_lfm3_1p7b` permite iterar sobre prompts y parametros de generacion en un entorno Python antes de integrar el modelo en una aplicacion final.
- Demos web locales: el repositorio de GitHub incluye una demo web para validar el comportamiento del modelo en el dispositivo antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia orientada a NPU Qualcomm: los objetivos incluidos son QCS8550, QCS9075, QCS8625 y QCS8275, con carpetas `qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248` y `qcs8275_qnn248`.
- Requisito de entorno: Aidlux LMS instalado y operativo (`sudo lms check` debe devolver true); no se requiere instalacion separada de QNN.
- VRAM estimada: no disponible (no se documenta el consumo de memoria por objetivo).
- GPU recomendadas: no disponible; el formato AIDEM esta orientado a NPU Qualcomm, no a GPU de escritorio o servidor.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible.
- Opciones de despliegue: SDK `pandora_lfm3_1p7b` y demo web del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/LFM3-1.7B | 1,7B | 8.192 tokens (caching en NPU) | LFM Open License v1.0 | AIDEM (por SoC Qualcomm) | Hugging Face + GitHub |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7B | No disponible en la informacion proporcionada | LFM Open License v1.0 | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion comercial: la LFM Open License v1.0 no autoriza el uso comercial a entidades con ingresos anuales iguales o superiores a 10 millones de USD (seccion 5 de la licencia).
- Formato propietario: los pesos en formato AIDEM requieren el SDK `pandora_lfm3_1p7b` y un entorno Aidlux LMS; no son directamente utilizables con herramientas estandar como llama.cpp, vLLM o transformers.
- Dependencia de hardware: la inferencia esta orientada a NPU Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275); no se documenta soporte en GPU o CPU generica.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingue ni el soporte de castellano.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas estandar (MMLU, HumanEval, GSM8K, etc.).
- Riesgo de alucinacion: al ser un modelo de 1,7B sin datos de evaluacion publicados, el riesgo de alucinacion no esta cuantificado.
- Proceso de ajuste no documentado: no se detalla si hubo fine-tuning adicional sobre el modelo base ni con que datos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de demo (GitHub): https://github.com/APLUX-Pandora/lfm3-1.7b-demo
- API de Python: https://github.com/APLUX-Pandora/lfm3-1.7b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/lfm3-1.7b-demo/blob/main/examples/README.md
- Licencia LFM Open License v1.0: https://huggingface.co/APLUX-Pandora/LFM3-1.7B/blob/main/LICENSES/LFM-Open-License-v1.0.txt
