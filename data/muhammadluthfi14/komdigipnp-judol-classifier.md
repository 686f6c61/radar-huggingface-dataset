# MuhammadLuthfi14/KomdigiPNP-Judol-Classifier

## Resumen

KomdigiPNP-Judol-Classifier es un modelo de clasificación de texto especializado en la detección de promoción de apuestas online ("judol", abreviatura indonesia de "judi online") en comentarios de redes sociales en indonesio. Lo desarrolla el equipo 1 de AITF (MuhammadLuthfi14) y parte del modelo base Qwen/Qwen3-4B-Base, sobre el que se aplica un ajuste fino supervisado con QLoRA. Para cada comentario el modelo genera un objeto JSON con tres campos: etiqueta (`JUDOL` o `BUKAN_JUDOL`), una justificación breve (`reasoning`) y una puntuación de confianza entera de 0 a 100.

El modelo resuelve un problema concreto de moderación de contenido: distinguir comentarios que promocionan marcas o sitios de apuestas (con llamadas a jugar, promesas de ganancias, testimonios o inserción de marcas) de comentarios neutros, críticas o simples menciones. La model card insiste en que términos aislados como "gacor", "maxwin" o "WD" no bastan para etiquetar como promoción; se exige contexto promocional. Es relevante para pipelines de moderación en plataformas con audiencia indonesia.

Arquitectura transformer decoder-only de Qwen3 con 4.022.468.096 parámetros totales, ventana de contexto de 2.048 tokens y pesos en BF16 (merged_16bit). El repositorio ocupa 8,1 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un modelo recién publicado y de uso interno o experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con ajuste fino QLoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (límite usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | Pesos publicados en BF16 (merged_16bit); cuantización adicional no documentada |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, merged_16bit) |
| Modelo base | Qwen/Qwen3-4B-Base |
| Tarea | Clasificación binaria con justificación y score de confianza |
| Tamaño del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

El modelo es un Qwen3-4B-Base (transformer decoder-only denso de 4.000 millones de parámetros) adaptado mediante supervised fine-tuning con QLoRA en cuantización NF4. La configuración LoRA usa rango 16, alpha 32 y dropout 0, con 2 épocas, 1.666 pasos de optimizador, batch efectivo de 16 (batch 4 × acumulación de gradiente 4), learning rate 2e-4, semilla 42 y longitud máxima de secuencia de 2.048 tokens. El entrenamiento se ejecutó en una NVIDIA A100-SXM4 de 40 GB con Unsloth, TRL, PEFT y bitsandbytes, y la pérdida media de entrenamiento fue de 0,369678.

Los datos provienen del dataset interno AITF Tim 1 `v8-r1`, con 16.650 comentarios extraídos de YouTube, Instagram, TikTok y Facebook, balanceado a partes iguales entre `JUDOL` y `BUKAN_JUDOL` (8.325 cada uno) y dividido en train (13.318), validación (1.666) y test (1.666). El formato de entrenamiento es ChatML con cálculo de pérdida únicamente sobre la respuesta del asistente, y el prompt de sistema se distribuye como fichero externo (`system_prompt.txt`) en lugar de estar embebido en los pesos. La inferencia se realiza con decodificación greedy (`do_sample=False`) y un presupuesto máximo de 288 tokens nuevos, coherente con la salida JSON corta esperada.

## Capacidades

- Clasificación binaria de comentarios en indonesio en las categorías `JUDOL` y `BUKAN_JUDOL`.
- Generación de salida estructurada en JSON con los campos `label`, `reasoning` y `confidence_score` (entero 0-100).
- Justificación textual breve del veredicto basada en evidencia del propio comentario.
- Puntuación de confianza autogenerada, útil como señal de triaje (requiere calibración para interpretarse como probabilidad).
- Procesamiento de comentarios provenientes de distintas plataformas (YouTube, Instagram, TikTok, Facebook), indicadas en el prompt mediante un campo `[Platform: ...]`.
- Soporte de plantilla de chat (ChatML) y de la bandera `enable_thinking=False` del tokenizador Qwen3.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso más allá de la justificación de una única etiqueta.
- Capacidad multilingüe limitada al indonesio; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Moderación automática de comentarios en plataformas con audiencia indonesia: el modelo recibe cada comentario con su plataforma de origen y devuelve una etiqueta con justificación, lo que permite filtrar promociones de apuestas antes de su publicación o marcarlas para revisión humana.
- Triaje en colas de revisión humana: el `confidence_score` permite ordenar la cola priorizando los casos de baja confianza para revisión manual, reduciendo la carga de moderadores.
- Monitorización de campañas de spam de apuestas: procesar en lote comentarios históricos de YouTube, TikTok o Instagram para cuantificar la prevalencia de promoción y detectar cuentas o patrones recurrentes.
- Enriquecimiento de datasets de moderación: usar la etiqueta y la justificación como anotación automática de grandes volúmenes de comentarios, con validación posterior por muestreo.
- Alertas en tiempo casi real para equipos de confianza y seguridad: integrar el modelo tras un clasificador rápido de primera etapa y reservar esta inferencia para los comentarios candidatos, dado el coste de 4.000 millones de parámetros.
- Investigación sobre promoción de apuestas online: analizar corpus de comentarios y estudiar la relación entre términos como "gacor", "maxwin" o "WD" y el contexto promocional, usando el campo `reasoning` como material cualitativo.
- Cumplimiento normativo y reporting: generar registros auditables (etiqueta + justificación) de las decisiones de moderación para informes regulatorios o internos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el dataset interno AITF Tim 1 `v8-r1`:

| Metrica | Validacion (1.666) | Test (1.666) |
|---|---:|---:|
| Accuracy | 99,40% | 99,64% |
| F1-macro | 99,43% | 99,67% |
| Precision `JUDOL` | 99,88% | 99,64% |
| Recall `JUDOL` | 99,04% | 99,64% |
| Salida JSON valida | 1.665/1.666 (99,94%) | 1.665/1.666 (99,94%) |

Calidad del campo `reasoning` (3.330 predicciones validas de val + test, cobertura 99,94%):

| Metrica | Val + test |
|---|---:|
| BLEU | 0,3705 |
| ROUGE-1 | 0,6495 |
| ROUGE-2 | 0,4317 |
| ROUGE-L | 0,6009 |
| BERTScore-F1 | 0,8506 |

No se han publicado comparaciones con otros modelos de moderación en la información disponible. Las métricas proceden de un test interno del mismo dominio que el entrenamiento, por lo que no garantizan generalización a otras plataformas, registros lingüísticos o distribuciones de comentarios.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 8 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 12-16 GB.
- Inferencia en cuantización de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU profesionales: A100 40 GB (usada en entrenamiento), H100, L40S o A10G son suficientes con holgura.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB) y, con cuantización, en GPUs de 8-12 GB como RTX 3060/4060.
- Despliegue: transformers con `device_map="auto"` (ejemplo oficial), y por compatibilidad con el ecosistema Qwen3 también vLLM, TGI o llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles. La generación es greedy y de hasta 288 tokens nuevos, por lo que la latencia depende del hardware; en una A100 se espera del orden de décimas de segundo a pocos segundos por comentario, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiPNP-Judol-Classifier | 4,02 B | 2.048 | Clasificación de apuestas en indonesio con JSON | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Base | 4,02 B | 32.768 (modelo base) | Generación general | Apache 2.0 (modelo base) | Hugging Face |
| Qwen/Qwen3-4B-Instruct | 4,02 B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más informativa: el ajuste fino reduce el contexto efectivo a 2.048 tokens y especializa la salida a JSON de clasificación, a cambio de perder capacidades generales de generación. No se dispone de benchmarks frente a clasificadores alternativos de moderación en indonesio, por lo que la comparativa de rendimiento con terceros no está disponible.

## Limitaciones y advertencias

- Dominio estrecho: entrenado solo con comentarios de YouTube, Instagram, TikTok y Facebook en indonesio; el rendimiento fuera de ese dominio no está validado.
- Sesgo de plataforma y de dataset: la distribución de entrenamiento (balanceada al 50%) no refleja la prevalencia real de promoción, lo que puede inflar falsos positivos en producción.
- Riesgo de alucinación en el campo `reasoning`: la justificación puede no corresponder a la evidencia real del comentario, especialmente en casos ambiguos.
- El `confidence_score` es una salida generada, no una probabilidad calibrada; la model card advierte explícitamente que interpretarlo como probabilidad requiere pruebas de calibración.
- Riesgo de fallo de formato: aproximadamente 1 de cada 1.666 salidas no es JSON válido; cualquier integración debe validar etiqueta, tipos y rango del score antes de usarlo.
- Idiomas: solo indonesio; no se documenta comportamiento en malayo, inglés o código mezclado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; es imprescindible contactar con el autor antes de un despliegue en producción.
- Contexto limitado a 2.048 tokens: comentarios largos o prompts de sistema extensos pueden truncarse; el ejemplo oficial lanza error si el prompt consume el presupuesto.
- Dependencia del prompt de sistema: el fichero `system_prompt.txt` no está embebido en los pesos y debe distribuirse junto al modelo; su ausencia o modificación degrada la calidad de salida.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuhammadLuthfi14/KomdigiPNP-Judol-Classifier
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de Qwen3 (referencia de la familia): https://github.com/QwenLM/Qwen3
- Unsloth (framework de entrenamiento citado): https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Paper de Qwen3 (referencia de arquitectura): https://arxiv.org/abs/2505.09388
