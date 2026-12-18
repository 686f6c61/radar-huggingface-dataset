# L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block

## Resumen

OpenMed-Medical-27B-Preview-03-FP8-Block es una conversión a FP8 del checkpoint OpenMed-Medical-27B-Preview-03, un fine-tune médico de Qwen3.8-27B realizado por OpenMed. El modelo original es un preview experimental de investigación orientado a tareas clínicas y biomédicas, y esta versión lo cuantiza a FP8 en bloques de 128x128 para reducir el peso en disco de 55,6 GB (FP16) a 30,9 GB, manteniendo sin cambios el tokenizador, la plantilla de chat y la configuración de OpenMed.

La conversión la firma L3Digital de forma independiente, sin respaldo de OpenMed ni del equipo Qwen, y está pensada para servirse con SGLang. La arquitectura subyacente combina atención con capas gated-DeltaNet (estilo SSM lineal) y una capa de predicción multi-token (MTP), lo que la sitúa en la familia de modelos híbridos de Qwen3.8. El modelo está etiquetado solo en inglés y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas gated-DeltaNet y capa de predicción multi-token (MTP); base Qwen3.8-27B |
| Parámetros totales | 27.781.427.952 (~27,8 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 e4m3 en bloques 128x128 (pesos); activaciones cuantizadas dinámicamente en grupos de 128 valores por token; 792 tensores mantenidos en 16 bits (FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, formato compressed-tensors 0.20.1) |

## Arquitectura y entrenamiento

El checkpoint base es OpenMed-Medical-27B-Preview-03, un fine-tune médico de Qwen3.8-27B. La arquitectura combina proyecciones de atención estándar con proyecciones gated-DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), proyecciones MLP y una capa de predicción multi-token (MTP) con su capa de fusión (`mtp.fc`). Esta conversión no modifica el entrenamiento ni los datos del modelo original: solo aplica cuantización post-entrenamiento.

La cuantización se realizó con llm-compressor 0.15.0 mediante `model_free_ptq` con el esquema `FP8_BLOCK`, sin datos de calibración y ejecutada en CPU. Se convirtieron 407 tensores a FP8 (proyecciones de atención, gated-DeltaNet y MLP del modelo de texto, más las proyecciones de atención y MLP de la capa MTP). Se mantuvieron en 16 bits, byte a byte, 792 tensores: la torre de visión y los mergers, los embeddings, `lm_head`, todas las normas, los tensores pequeños de gated-DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`) y `mtp.fc`. El reparto replica el que Qwen usa en su propio `Qwen/Qwen3.8-27B-FP8`. La verificación comprobó que los 1.199 tensores de origen están presentes, que las escalas son finitas y positivas con la forma de bloque correcta, que los 792 tensores en 16 bits son idénticos byte a byte, y que 42 tensores cuantizados muestreados se de-cuantizan con un error relativo inferior al 2,6 % respecto a los pesos originales.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento y respuesta a preguntas de dominio médico y biomédico (fine-tune médico de OpenMed).
- Capacidad de visión: el modelo conserva la torre de visión y los mergers en 16 bits, por lo que mantiene el soporte multimodal del checkpoint base.
- Predicción multi-token (MTP), que puede aprovecharse para decodificación especulativa (el autor menciona haberlo servido con el drafter `incoai/Qwen3.8-27B-DFlash2`, no incluido en el repositorio).
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del modelo.

## Casos de uso

- Asistente de documentación clínica: el modelo puede redactar resúmenes de historiales y notas clínicas en inglés gracias a su fine-tune médico, siempre como herramienta de apoyo y no como dispositivo clínico.
- Búsqueda y respuesta sobre literatura biomédica: permite hacer preguntas en lenguaje natural sobre artículos y guías médicas, con la ventaja de un modelo de 27,8 mil millones de parámetros cuantizado a FP8 que cabe en una GPU de 40-80 GB.
- Triage y clasificación de síntomas en inglés: útil para prototipos de orientación sanitaria, con validación humana obligatoria por el riesgo de alucinación.
- Extracción estructurada de información de informes médicos: combinando el modelo con plantillas de salida y validación posterior para poblar bases de datos clínicas.
- Investigación en NLP médico: como checkpoint de referencia para experimentos de evaluación y comparación con otros modelos médicos, dado su formato FP8 compatible con SGLang.
- Servicio de inferencia de bajo coste: la reducción de 55,6 GB a 30,9 GB permite desplegar el modelo en GPUs con menos memoria que el checkpoint FP16 original, con SGLang como runtime recomendado.
- Prototipado de asistentes multimodales: al conservar la torre de visión, puede procesarse imagen médica junto con texto en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el error de reconstrucción de pesos: los 42 tensores cuantizados muestreados se de-cuantizan con un error relativo inferior al 2,6 % respecto a los pesos originales, lo que es una medida de fidelidad de pesos y no de calidad de respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 30,9 GB (28,7 GiB), por lo que se necesita al menos una GPU de 40 GB para cargar el modelo completo; con overhead de activaciones y KV cache, se recomienda una GPU de 48-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB; en GPUs de 40 GB (A100 40 GB) el margen es ajustado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 24 GB; requeriría cuantización adicional a 4-8 bits no incluida en este repositorio.
- Opciones de despliegue: SGLang es el runtime con el que se construyó y probó; el formato compressed-tensors también es compatible con vLLM. No se menciona soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles. El autor indica que se sirvió con un drafter de decodificación especulativa (`incoai/Qwen3.8-27B-DFlash2`), lo que sugiere que se buscó reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-03-FP8-Block (este) | 27,8 B | No disponible | Apache 2.0 | safetensors FP8 (compressed-tensors) | Conversión FP8 de terceros, 30,9 GB |
| OpenMed-Medical-27B-Preview-03 (original) | 27,8 B | No disponible | Apache 2.0 | safetensors FP16 | Checkpoint base, 55,6 GB en FP16 |
| Qwen/Qwen3.8-27B-FP8 | ~27 B | No disponible | No disponible | safetensors FP8 | Modelo base de Qwen en FP8, referencia del reparto de tensores |
| OpenMed-Medical-27B-Preview-02-FP8-Block | ~27 B | No disponible | Apache 2.0 | safetensors FP8 | Conversión FP8 del preview anterior, sugerido por OpenMed como punto de partida |

## Limitaciones y advertencias

- Es un preview experimental de investigación: el propio autor lo describe como "not a clinical tool", por lo que no debe usarse en decisiones clínicas sin supervisión humana.
- La conversión es independiente y no ha sido revisada ni respaldada por OpenMed ni por el equipo Qwen.
- El error de reconstrucción de pesos del 2,6 % no garantiza la calidad de las respuestas; no hay benchmarks publicados que la validen.
- Riesgo de alucinación en contenido médico, especialmente en dosis, diagnósticos y recomendaciones terapéuticas.
- Idioma limitado al inglés: no se declara soporte de español ni de otros idiomas.
- Longitud de contexto no documentada en la información disponible.
- La cuantización FP8 requiere hardware con soporte FP8 (A100, H100, L40S, entre otros); en GPUs sin FP8 nativo el rendimiento puede degradarse.
- Licencia Apache 2.0 para el modelo, pero el repositorio incluye `LICENSE-Qwen` del modelo base; conviene revisar las condiciones de Qwen antes de uso comercial.
- El drafter de decodificación especulativa mencionado no está incluido en el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
- Modelo base: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03
- Conversión del preview anterior: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
- Organización OpenMed: https://huggingface.co/OpenMed
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión FP8 de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Drafter de decodificación especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
