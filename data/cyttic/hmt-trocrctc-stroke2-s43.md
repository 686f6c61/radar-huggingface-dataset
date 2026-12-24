# cyttic/hmt-trocrctc-stroke2-s43

## Resumen
cyttic/hmt-trocrctc-stroke2-s43 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por cyttic, entrenado sobre documentos en hebreo (idioma `he`). Se trata de una variante del modelo base `trocrctc` dentro de un estudio de aumento de datos (*augmentation study*) denominado htr-metrics-transfer, concretamente con la estrategia de aumento `stroke2` y semilla 43.

El modelo resuelve la transcripción automática de texto manuscrito mediante un cabezal CTC (Connectionist Temporal Classification) sobre una arquitectura tipo TrOCR. Cuenta con 87.279.756 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB. Es relevante para evaluar cómo distintas estrategias de aumento de datos afectan al rendimiento en métricas de HTR, especialmente en lenguas con recursos limitados como el hebreo.

No se dispone de información sobre el pipeline declarado en el Hub, el contexto de entrenamiento más allá de lo indicado en la model card, ni datos comparativos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tipo TrOCR con cabezal CTC (no detallada por el autor) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se enmarca en la familia `trocrctc`, una arquitectura de TrOCR con decodificación CTC en lugar de generación autoregresiva. El autor no detalla en la model card la configuración exacta del encoder visual ni del decoder CTC, por lo que la descripción arquitectónica queda limitada a esa clasificación.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split` (partición train), excluyendo los escritores del conjunto de desarrollo (*dev writers*). La variante corresponde al estudio de aumento `stroke2` con semilla 43. No se mencionan número de tokens, composición del dataset, ni uso de RLHF o DPO. La decodificación empleada para las métricas reportadas es greedy sin modelo de lenguaje.

## Capacidades
- Reconocimiento de texto manuscrito (HTR) en hebreo.
- Decodificación CTC sobre cadenas de caracteres.
- Evaluación mediante métricas CER y WER (la model card reporta CER 0,1123 y WER 0,4656 en el test HHD Option-B).
- No se documentan capacidades de generación de texto general, código, matemáticas, visión más allá del OCR, tool calling ni modos de razonamiento.

## Casos de uso
- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas de manuscrito a texto, siendo adecuado para fondos documentales históricos o administrativos en hebreo.
- Evaluación de estrategias de aumento de datos: al pertenecer a un estudio comparativo con semilla y aumento concretos, sirve para reproducir experimentos de transferencia de métricas HTR.
- Investigación en OCR de alfabetos no latinos: permite estudiar el comportamiento de arquitecturas CTC sobre hebreo con recursos limitados.
- Procesamiento por lotes de documentos escaneados: puede integrarse en pipelines offline de digitalización donde no se requiere tiempo real.
- Línea base en benchmarks de HTR: sus métricas CER/WER reportadas permiten comparar contra variantes del mismo estudio.
- Análisis de robustez a estilos de escritura: la variante `stroke2` puede emplearse para medir la influencia de ese aumento en particular.

## Benchmarks y rendimiento
La model card reporta resultados en el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER (HHD Option-B test) | 0,1123 |
| WER (HHD Option-B test) | 0,4656 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,35 GB en precisión nativa (87 M parámetros en fp32) y del orden de 0,2 GB en fp16/bf16; el repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer contemporánea (por ejemplo RTX 3060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, incluso en GPUs con poca memoria.
- Opciones de despliegue: inferencia directa con `transformers` (safetensors); no se documentan integraciones específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables ni datos de otros miembros del estudio htr-metrics-transfer.

## Limitaciones y advertencias
- Licencia CC BY-NC-SA 4.0: restringe el uso comercial y exige atribución y compartir bajo la misma licencia.
- El modelo está entrenado únicamente en hebreo; no se ha validado en otros idiomas.
- El WER reportado (0,4656) es relativamente alto frente al CER (0,1123), lo que sugiere errores frecuentes a nivel de palabra que conviene considerar en producción.
- Resultados obtenidos con decodificación greedy y sin modelo de lenguaje; un LM podría mejorar los resultados, pero no están cuantificados.
- Riesgo de alucinación léxica en decodificación CTC con trazos ambiguos no está analizado en la documentación.
- No se documentan sesgos, longitud de contexto ni comportamiento fuera de dominio.
- El pipeline no está declarado en el Hub, por lo que puede requerir configuración manual.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-stroke2-s43
- Dataset de entrenamiento referenciado: cyttic/hhd-optionb-split (enlace no disponible)
- resultados en results.json (no disponible su URL directa)
