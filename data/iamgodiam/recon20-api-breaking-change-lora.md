# IAmGodIAm/recon20-api-breaking-change-lora

## Resumen

Recon #20 es un adaptador LoRA de ajuste fino sobre el modelo Mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario IAmGodIAm para la competición White Circle Halo (pista ft-mistral, categoría Best Mistral post-training). El modelo resuelve una tarea muy concreta: leer una especificación de cambio de API (operación, ruta de superficie, campos y un ejemplo de call-site) y clasificarla como BREAKING, NON-BREAKING o NEW-FEATURE, emitiendo además un call-site corregido para el cambio.

Se trata de un adaptador de bajo rango (r=64, alpha=128) que no modifica los pesos del modelo base, sino que se aplica sobre él en tiempo de inferencia. El repositorio ocupa 0,4 GB y contiene únicamente los pesos del adaptador en formato safetensors, con licencia Apache 2.0 heredada del modelo base.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de investigación orientado a una competición, con un conjunto de evaluación sintético y un dominio de aplicación muy restringido (clasificación de cambios de API). Su interés radica en documentar el estado del arte en post-entrenamiento de Mistral para tareas de clasificación estructurada y en servir como referencia metodológica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Mistral/Ministral) |
| Parámetros totales | Adaptador: 356.587.632 bytes (~0,36 GB); modelo base: 8B (no disponible el desglose exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa max_length 1024) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en bf16; el base soporta las cuantizaciones habituales de Mistral) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistralai/Ministral-3-8B-Instruct-2512-BF16 (revisión fb3313d27dd71163eb24636a1845883489b542f2), un transformer decoder de 8B parámetros. La configuración LoRA es r=64, alpha=128, dropout 0,05, con 2 épocas, batch efectivo 16 (2 x 8), learning rate 1e-4 con schedule cosine, warmup 3, max_length 1024, packing desactivado, precisión bf16 y semilla 617. El framework empleado es Halo 1.3.0, junto con PEFT 0.22.0, transformers 5.24.1 y PyTorch 2.11.0.

El entrenamiento se realizó sobre el dataset IAmGodIAm/recon20-api-breaking-change-sft, compuesto por especificaciones de cambio de API con etiquetas exactas por construcción (conjunto sintético). No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset. No se menciona el uso de RLHF ni DPO; se trata de un SFT supervisado estándar. El adaptador es un reentrenamiento: el original (SHA 305ccf85…) se perdió con la máquina B200 terminada y nunca se publicó, por lo que este reentrenamiento reproduce el resultado medido sobre una nueva medición propia.

## Capacidades

- Clasificación de cambios de API en tres categorías: BREAKING, NON-BREAKING y NEW-FEATURE.
- Generación de un call-site corregido para el cambio descrito.
- Procesamiento de especificaciones estructuradas que incluyen operación, ruta de superficie, campos y ejemplo de llamada.
- Razonamiento de formato y mapeo operación-a-etiqueta sobre especificaciones retenidas (held-out).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Clasificación automática de changelogs en pipelines de CI/CD: el modelo puede integrarse como paso de validación que etiqueta cada cambio de API como breaking o no breaking antes de publicar una nueva versión, usando el call-site corregido como sugerencia de migración.
- Revisión de pull requests en repositorios de API: dado un diff de especificación OpenAPI, el adaptador clasifica el impacto del cambio y genera el call-site actualizado para el revisor.
- Generación de notas de migración: a partir de la clasificación y el call-site corregido, se pueden redactar guías de actualización para consumidores de la API.
- Detección de regresiones de compatibilidad en integraciones continuas: el modelo actúa como gate que bloquea merges con cambios BREAKING no declarados.
- Asistencia a equipos de plataforma: clasificación rápida de cambios propuestos en revisiones de diseño de API antes de su implementación.
- Investigación en post-entrenamiento: servir como referencia reproducible de un ajuste LoRA para clasificación estructurada sobre Mistral, con métricas congeladas y verificación independiente.

## Benchmarks y rendimiento

Métrica congelada (definida antes de cualquier ejecución): media de accuracy y macro-F1 sobre semillas 617/618/619, N=300 por semilla (100 por clase), temperatura 0,2, top_p 0,95, max_new_tokens 128. Umbral PASS: accuracy >= 0,80, macro-F1 >= 0,80 y recall de breaking >= 0,85, con delta tuned-vs-base requerido.

| Brazo | Accuracy | Macro-F1 | Recall breaking | Call-site exact-match (N=39) |
|---|---|---|---|---|
| Base (media) | 0,8433 | 0,8780 | 0,7767 | 0,3077 |
| Tuned (media) | 1,0000 (300/300 cada semilla) | 1,0000 | 1,0000 | 1,0000 (39/39 cada semilla) |

Delta tuned-vs-base: accuracy +15,67 pp, macro-F1 +12,20 pp. El brazo base falla por sí solo el criterio de recall de breaking (0,7767 < 0,85), por lo que el resultado no se debe a saturación. Verificación: recuento fresco independiente (Chancellor) con 40/40 comprobaciones MATCH y 0 discrepancias; re-ejecución independiente en GPU (Chamberlain) con 0,00 pp de diferencia en todas las métricas y predicciones byte-idénticas en los 6 ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base de 8B; en bf16 se estiman ~16 GB de VRAM solo para pesos, más overhead de activaciones y KV cache. En cuantización de 4 bits del base, el conjunto puede caber en ~6-8 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) puede alojar el base en bf16 con contexto limitado.
- Cabe en GPU de consumo: sí, con cuantización del modelo base (por ejemplo, en RTX 3090/4090 con 4 bits u 8 bits), aunque no se documentan pruebas concretas.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador en el base y se convierte a GGUF. No se documentan configuraciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recon #20 (este) | Adaptador 0,36 GB sobre base 8B | No disponible (entrenamiento a 1024) | Clasificación de cambios de API | Apache 2.0 | Hugging Face |
| Mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | No disponible | Propósito general, instruct | Apache 2.0 | Hugging Face |
| Alternativas de clasificación de cambios de API | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos especializados en clasificación de cambios de API con los que comparar directamente.

## Limitaciones y advertencias

- El conjunto de evaluación es sintético y las etiquetas son exactas por construcción; una puntuación perfecta indica que el modelo aprendió el formato y el mapeo operación-a-etiqueta en especificaciones retenidas, no que generalice a changelogs del mundo real.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre datos sintéticos, puede heredar sesgos del modelo base y del proceso de generación del dataset.
- Riesgo de alucinación: no evaluado; el modelo podría generar call-sites plausibles pero incorrectos fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no documentadas; el entrenamiento usa max_length 1024, lo que sugiere un contexto efectivo limitado en la tarea.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Mistral, cuya licencia debe respetarse por separado.
- Caveat de producción: el adaptador es un artefacto de competición con verificación interna, no un modelo validado en producción; su uso fuera del dominio de clasificación de cambios de API no está respaldado por evidencia.
- El adaptador es un reentrenamiento de un original perdido; el resultado medido corresponde a esta nueva ejecución, no al PASS anterior.

## Enlaces

- Hugging Face: https://huggingface.co/IAmGodIAm/recon20-api-breaking-change-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/IAmGodIAm/recon20-api-breaking-change-sft
- Competición White Circle Halo: no disponible
- Paper o blog: no disponible
