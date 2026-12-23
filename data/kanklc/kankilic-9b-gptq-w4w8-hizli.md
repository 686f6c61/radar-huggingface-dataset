# kanklc/KanKilic-9B-GPTQ-w4w8-hizli

## Resumen

KanKilic-9B-GPTQ-w4w8-hizli es una versión cuantizada del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de una derivación no oficial creada por el usuario kanklc que aplica cuantización GPTQ mixta de 4 y 8 bits mediante la librería compressed-tensors, con grupo de cuantización de 128 y `lm_head` en fp16. El objetivo declarado es reducir el peso del modelo de aproximadamente 18,1 GB a 7,22 GB para que quepa en una única GPU T4 de 16 GB y duplicar la velocidad de inferencia.

El modelo está orientado exclusivamente al idioma turco (`tr`) y es un modelo base, no ajustado para conversación. La cuantización se calibró con 384 muestras de BILGEM-AI/BILGE-Wiki-Tr-Plus y 128 muestras de BILGEM-AI/BILGE-Synthetic-Math. La relevancia práctica radica en que permite ejecutar un modelo de 9B parámetros en hardware de gama media con pérdida de calidad medida y acotada (media de -0,39 puntos en cuatro benchmarks turcos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags) |
| Parametros totales | 9B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens probados en vLLM; limite nativo no disponible |
| Tipos de cuantizacion | GPTQ mixta W4/W8, grupo de 128, compressed-tensors, `lm_head` fp16 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Apache 2.0 + condiciones adicionales) |
| Formato de pesos | safetensors (compressed-tensors), 7,22 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la del modelo base Bilge-9B-base de TÜBİTAK BİLGEM, etiquetada en los tags como qwen3, es decir, un transformer decoder-only. La derivación no modifica la arquitectura ni los datos de entrenamiento originales: únicamente aplica cuantización post-entrenamiento GPTQ con precisión mixta. Las capas W8 incluyen las proyecciones q/k/v y la `down_proj` de las últimas 12 capas; las capas W4 incluyen `o_proj`, `gate/up` y la `down_proj` de las primeras 24 capas. La `lm_head` se mantiene en fp16.

La calibración se realizó con 384 ejemplos de BILGEM-AI/BILGE-Wiki-Tr-Plus (percentil de calidad ≥ 50, etiquetado CC-BY-4.0) y 128 ejemplos de BILGEM-AI/BILGE-Synthetic-Math (Apache-2.0). No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición completa del dataset ni si hubo fases de RLHF o DPO. Como innovaciones técnicas de la derivación destacan la corrección del campo `rope_theta` en `config.json` (fijado a 1.000.000, ya que vLLM 0.18.1 con transformers 4.57.6 leía erróneamente 10000) y el ajuste de `tokenizer_class` a `PreTrainedTokenizerFast` para compatibilidad con transformers 4.x.

## Capacidades

- Generación de texto en turco, con soporte de razonamiento y matemáticas (evaluado en GSM8K-TR).
- Comprensión lectora y sentido común en turco (evaluado en ARC-Challenge-TR, PIQA-TR y HellaSwag-TR).
- Capacidad de few-shot prompting para tareas matemáticas (GSM8K-TR en configuración 5-shot).
- Modelo base: no está ajustado para chat ni para seguir instrucciones conversacionales.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al turco según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en GPU T4 única: el modelo cabe en 16 GB con contexto de 2048 tokens y KV cache de hasta 39.744 tokens con `gpu_memory_utilization` 0,90, lo que permite desplegar un 9B en hardware de gama media donde el fp16 original (18,1 GB) no entra.
- Servicio de generación de texto en turco con vLLM: throughput medido de 219,3 tok/s con batch 8 en una T4 y 386,5 tok/s con tensor parallelism 2, adecuado para APIs de generación en producción con cargas moderadas.
- Evaluación de modelos base en turco: útil como referencia cuantizada para comparar degradación de calidad frente al fp16 en tareas de razonamiento (ARC, PIQA, HellaSwag, GSM8K).
- Generación de texto en entornos con restricciones de memoria: el tamaño de 7,22 GB permite ejecutar el modelo junto con otros servicios en la misma GPU o en instancias con VRAM limitada.
- Experimentación académica con cuantización mixta W4/W8: el repositorio documenta la metodología de calibración y los resultados de degradación, sirviendo como caso de estudio reproducible.
- Despliegue con endpoints compatibles con text-generation-inference: los tags indican compatibilidad con TGI y endpoints, facilitando la integración en infraestructuras existentes de inferencia.
- Procesamiento por lotes de textos turcos: con batch 8 y decodificación de 256 tokens se alcanzan 219,3 tok/s en una sola T4, suficiente para tareas offline de generación masiva.

## Benchmarks y rendimiento

Calidad comparada con el modelo original fp16 (según la model card):

| Test | Original fp16 | Este modelo | Diferencia |
|---|---|---|---|
| ARC-Challenge-TR | 46,42 | 46,08 | -0,34 |
| PIQA-TR | 73,01 | 72,90 | -0,11 |
| HellaSwag-TR | 66,73 | 66,92 | +0,19 |
| GSM8K-TR (5-shot) | 59,14 | 57,85 | -1,29 |

Diferencia media de -0,39 puntos, con intervalo de confianza del 95% (3 semillas bootstrap) que incluye 0 en los tres casos: [-0,99; +0,24], [-1,01; +0,21] y [-0,98; +0,21]. En Vikipedi, ΔNLL de +0,0104 y coincidencia top-1 del 93,94%.

Rendimiento en vLLM 0.18.1 sobre Kaggle T4 (8 prompts cortos × 256 tokens):

| Modelo | Tamaño | tp=1 B1 / B8 (tok/s) | tp=2 B1 / B8 (tok/s) | Dos copias B8 |
|---|---|---|---|---|
| Original fp16 | ~18,1 GB | no cabe | 23,5 / 179,1 | - |
| Este modelo | 7,22 GB | 32,3 / 219,3 | 59,4 / 386,5 | 444,3 |

## Requisitos de hardware

- VRAM estimada: 7,22 GB de pesos más KV cache. En una T4 de 16 GB se cargó con contexto de 2048 tokens, KV cache de 36.960 a 39.744 tokens y `gpu_memory_utilization` de 0,90.
- GPU recomendadas: NVIDIA T4 (16 GB) como objetivo principal; también cabe en RTX 4090, A100, H100 y cualquier GPU con al menos 10-12 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM 0.18.1 (único backend probado según la model card); compatible con text-generation-inference según los tags; la carga con transformers no fue probada en este trabajo.
- Latencia y throughput estimados: 32,3 tok/s con batch 1 en una T4; 219,3 tok/s con batch 8; 386,5 tok/s con batch 8 y tensor parallelism 2; 444,3 tok/s con dos copias del modelo en batch 8. No se midió el tiempo de prefill ni cargas con más de 8 solicitudes concurrentes ni contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KanKilic-9B-GPTQ-w4w8-hizli | 9B (cuantizado W4/W8) | 2048 probados | ARC-TR 46,08; PIQA-TR 72,90; HellaSwag-TR 66,92; GSM8K-TR 57,85 | bilge-community-1.0 | Hugging Face (90 descargas) |
| Bilge-9B-base (original fp16) | 9B | no disponible | ARC-TR 46,42; PIQA-TR 73,01; HellaSwag-TR 66,73; GSM8K-TR 59,14 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Otros modelos turcos de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base original: la versión cuantizada pierde de media 0,39 puntos en cuatro benchmarks turcos, a cambio de reducir el tamaño de 18,1 GB a 7,22 GB y multiplicar el throughput aproximadamente por 2 en configuraciones equivalentes.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para conversación ni para seguir instrucciones; requiere prompts bien construidos y few-shot para tareas específicas.
- Solo soporta turco según el campo `language`; el rendimiento en otros idiomas no está documentado.
- La cuantización introduce una degradación medible: -1,29 puntos en GSM8K-TR, el mayor descenso observado entre los benchmarks evaluados.
- vLLM aplica por defecto `repetition_penalty: 1.1` desde `generation_config.json`, lo que según la model card reduce el rendimiento en matemáticas few-shot a 0/100; es necesario fijar explícitamente los parámetros de muestreo.
- Solo se probó con vLLM 0.18.1; la carga con transformers no fue validada en este trabajo.
- Las mediciones de velocidad se realizaron en una única sesión de Kaggle T4 con limitación de potencia, con 8 prompts cortos y 256 tokens; no se midió prefill, más de 8 solicitudes concurrentes ni contexto largo.
- La evaluación de calidad se limita a cuatro tests turcos de opción múltiple/matemáticas y a coherencia en texto de Vikipedi; no hay evaluación humana ni con LLM de las respuestas.
- Es una derivación no oficial: no está publicada, aprobada ni respaldada por TÜBİTAK BİLGEM.
- La licencia bilge-community-1.0 (Apache 2.0 con condiciones adicionales) impone restricciones de uso aceptable que se heredan a esta derivación; es necesario revisar el texto de la licencia y el NOTICE incluidos en el repositorio.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las limitaciones típicas de un modelo base de 9B.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kanklc/KanKilic-9B-GPTQ-w4w8-hizli
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community: https://bilge.gov.tr/license
- Sitio de Bilge: https://bilge.gov.tr
- Dataset de calibración (wiki): BILGEM-AI/BILGE-Wiki-Tr-Plus (en Hugging Face)
- Dataset de calibración (matemáticas): BILGEM-AI/BILGE-Synthetic-Math (en Hugging Face)
