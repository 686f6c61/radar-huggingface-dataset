# khushali678/bayard-slm-1b

## Resumen

`bayard-slm-1b` es un modelo de lenguaje pequeño (SLM) de 1.060 millones de parámetros, desarrollado por el usuario `khushali678` como proyecto de evaluación técnica (take-home assignment). Se trata de un decoder transformer entrenado desde pesos aleatorios (from-scratch) y posteriormente ajustado para dos tareas concretas del dominio de viajes: extracción de mensajes a JSON (Job A) y respuestas fundamentadas con citas (Job B). El repo pesa 4,2 GB y la licencia es CC BY-SA 4.0, elegida por el uso de Wikipedia como fuente de datos.

El modelo es relevante como ejemplo didáctico de un pipeline completo de entrenamiento y ajuste de un SLM desde cero con recursos muy limitados (dos Tesla T4 de Kaggle), no como alternativa competitiva a modelos generalistas de su tamaño. El autor advierte explícitamente de que está "heavily under-trained": solo se preentrenó con 80 millones de tokens (perplejidad 48 en held-out) y el ajuste fino cubrió 0,4 épocas de 63.707 ejemplos de las dos tareas.

No soporta `transformers`: se carga con el código del repositorio del proyecto (`python -m slm run`), por lo que no es viable en ecosistemas estándar de inferencia sin trabajo adicional de conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (from-scratch), no compatible con `transformers` |
| Parámetros totales | 1,06 mil millones (1.06B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ninguno publicado; pesos en fp16 (`model.pt`) |
| Idiomas soportados | Inglés (en), hindi (hi) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `model.pt` (state dict fp16), `config.json`, `tokenizer.json` (BPE byte-level, 32.768 tokens) |

El repositorio incluye además `calibration.json` (umbral de confianza de Job B para "unsure", ajustado en el conjunto de desarrollo) y el subdirectorio `base/` con el modelo preentrenado antes del ajuste fino, usado como línea base few-shot.

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer propio, con tokenizador BPE byte-level de 32.768 tokens desarrollado por el autor. No se detallan en la información disponible el número de capas, cabezas de atención, dimensión del embedding ni la longitud máxima de contexto.

El preentrenamiento consumió 80 millones de tokens en 1.220 pasos, durante 7,1 horas en dos GPU Tesla T4 de Kaggle con FSDP2 y fp16, alcanzando una perplejidad de 48 en el conjunto de evaluación. Las fuentes de datos son FineWeb-Edu (ODC-By 1.0), Wikipedia en inglés de 20231101 (CC BY-SA 3.0 / GFDL), la parte inglesa de IndicCorp v2 de AI4Bharat (CC0), PHINC (CC BY 4.0) y datos sintéticos de viajes generados por scripts del propio repositorio. No se mencionan RLHF, DPO ni otras técnicas de alineación.

El ajuste fino se realizó sobre 63.707 ejemplos etiquetados para las tareas Job A (mensaje a JSON) y Job B (respuesta fundamentada con citas), durante 796 pasos, 0,4 épocas completas, en 1,5 horas sobre el mismo hardware.

## Capacidades

- Extracción estructurada de información: convierte mensajes de texto libre en JSON (tarea Job A).
- Respuestas fundamentadas con citas: genera respuestas ancladas a fuentes, con mecanismo de abstención ("unsure") calibrado mediante `calibration.json` (tarea Job B).
- Dominio específico de viajes (datos sintéticos de viajes en el ajuste fino).
- Multilingüe limitado: inglés e hindi, aunque el preentrenamiento con IndicCorp es solo en su parte inglesa.
- No hay soporte documentado de tool calling, function calling, modo thinking ni capacidades de visión o audio.
- No soporta pipelines estándar de `transformers`; solo carga mediante el código del proyecto.

## Casos de uso

- Extracción de datos de viaje a JSON: a partir de mensajes de usuario en lenguaje natural (por ejemplo, una reserva expresada en texto), el modelo emite un JSON estructurado. Es el propósito principal de su ajuste fino (Job A), con 63.707 ejemplos dedicados al formato.
- Asistentes de viajes con citas: empleo de Job B para responder preguntas sobre destinos con referencias explícitas, aprovechando el umbral de confianza calibrado para abstenerse cuando no está seguro.
- Prototipos de research sobre SLMs: el subdirectorio `base/` y `REPORT.md` permiten reproducir el pipeline de entrenamiento desde pesos aleatorios, útil para investigación sobre modelos pequeños con presupuesto reducido.
- Evaluación de calibración y abstención: `calibration.json` sirve como ejemplo de selección de umbral de confianza en un modelo small.
- Pipeline de extracción estructurada en backend: si se integra el código del proyecto, puede usarse para normalizar mensajes de correo o formularios a esquemas JSON en un dominio acotado de viajes.
- Experimentos de tokenización multilingüe en escenarios indios (en/hi): el tokenizador byte-level BPE y el uso de IndicCorp permiten probar el comportamiento con textos en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato numérico es la perplejidad de 48 en held-out tras el preentrenamiento.

## Requisitos de hardware

- Inferencia en fp16: aproximadamente 2,1 GB de VRAM solo para pesos, más memoria de activaciones y KV cache; cabrá en cualquier GPU consumer reciente con 4 GB o más, aunque el autor solo menciona T4 para entrenamiento.
- Entrenamiento documentado en 2×Tesla T4 (Kaggle) con FSDP2 y fp16, 7,1 horas para preentrenar y 1,5 horas para ajustar.
- No se han publicado cuantizaciones ni pesos en GGUF/safetensors, por lo que herramientas como llama.cpp, Ollama, vLLM o TGI no son utilizables sin convertir el checkpoint.
- Despliegue: el autor indica el uso de `python -m slm run` desde el repositorio; no hay endpoints estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información proporcionada. En la categoría de 1B parámetros existen modelos como TinyLlama-1.1B o SmolLM2-1.7B (licencias Apache 2.0 y compatibles con `transformers`), pero los datos de esos modelos no forman parte de esta ficha y no se dispone de una comparativa oficial del autor. La peculiaridad de `bayard-slm-1b` es el entrenamiento desde cero y el ajuste en dominio de viajes, más que ppersonales en benchmarks.

## Limitaciones y advertencias

- Subentrenado severamente: 80 millones de tokens de preentrenamiento es un volumen muy reducido; el autor lo califica como "heavily under-trained".
- No es un modelo generalista: solo se ha ajustado para dos tareas de viajes con datos sintéticos.
- No soporta `transformers`, lo que bloquea su uso con la mayoría de herramientas del ecosistema.
- Licencia CC BY-SA 4.0 con cláusula share-alike: cualquier obra derivada debe mantenerse en la misma licencia, lo que puede ser restrictivo para uso comercial cerrado. Además se deben respetar las atribuciones de Wikipedia (CC BY-SA 3.0/GFDL), FineWeb-Edu (ODC-By 1.0), IndicCorp (CC0) y PHINC (CC BY 4.0).
- Idiomas limitados a inglés e hindi; no se declara soporte de castellano.
- Sin contexto máximo documentado, por lo que no se pueden establecer garantías para conversaciones largas.
- El mecanismo "unsure" depende de un umbral empírico (`calibration.json`); puede no trasladarse a distribuciones distintas de las usadas en desarrollo.
- Riesgo predecible de alucinación y de JSON mal formado dada la escasa cobertura del entrenamiento.

## Enlaces

- Página de Hugging Face: https://huggingface.co/khushali678/bayard-slm-1b
- No se han encontrado otros enlaces (paper, blog, repo del proyecto o demo) en la información disponible; el README menciona un `REPORT.md` y scripts del repositorio, pero sin URL pública.
