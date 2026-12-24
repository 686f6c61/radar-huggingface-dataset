# cyttic/hmt-trocrscratchline-stroke3-s42

## Resumen

`cyttic/hmt-trocrscratchline-stroke3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario `cyttic` en Hugging Face. Se trata de un estudio de aumento de datos («augmentation study htr-metrics-transfer») en el que se entrena una variante de TrOCR desde cero (`trocrscratchline`) con la estrategia de aumento `stroke3` y semilla 42.

El modelo está orientado a hebreo (`he`) y emplea decodificación CTC sobre imágenes de líneas de texto manuscrito. Con 22,4 millones de parámetros y un repositorio de 0,1 GB, es un modelo compacto pensado para investigación en métricas de transferencia bajo distorsiones controladas, no para producción generalista.

Su relevancia es limitada y experimental: no tiene descargas ni «likes» en el momento de redactar esta ficha, y su licencia CC BY-NC-SA 4.0 restringe el uso comercial. Aun así, resulta útil como referencia reproducible en estudios de robustez de HTR en hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR desde cero con cabeza CTC (no disponible el detalle fino de capas) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia TrOCR (Transformer de visión y texto para OCR) y se entrenó «from scratch» sobre la variante de línea indicada por el nombre `trocrscratchline`. La salida se decodifica con CTC (`ctc`), lo que permite alinear secuencias sin un módulo de atención autoregresiva en la generación.

El entrenamiento utilizó el conjunto `cyttic/hhd-optionb-split`, excluyendo los autores («dev writers») del conjunto de desarrollo para evitar fuga de información. Se aplicó una estrategia de aumento denominada `stroke3` con semilla 42, enmarcada en el estudio «htr-metrics-transfer». No se especifica en la información disponible el número de tokens, la composición detallada del dataset ni si hubo fases de RLHF o DPO (en HTR no son habituales). La evaluación se realizó con decodificación voraz (greedy) y sin modelo de lenguaje auxiliar.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imágenes de líneas.
- Decodificación CTC con decodificación voraz y sin LM integrado.
- Entrenamiento desde cero de TrOCR adaptado a líneas manuscritas.
- Estudio reproducible de aumento de datos (`stroke3`, semilla 42).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles (no es un modelo de propósito general).
- Capacidades multilingües: limitadas al hebreo (`he`).
- Capacidad especial: no disponible.

## Casos de uso

- Investigación en robustez de HTR: sirve como punto de control para medir cómo varía CER/WER al combinar distintas estrategias de aumento (`stroke3`) y semillas.
- Reproducción de experimentos: la combinación de modelo, aumento y semilla (`s42`) permite repetir los resultados publicados en `results.json`.
- Línea base de comparación en hebreo manuscrito: útil para contrastar arquitecturas CTC frente a modelos con LM auxiliar.
- Prototipos académicos de digitalización de manuscritos hebreos: aplicable a líneas recortadas en proyectos de transcripción exploratoria.
- Estudio de transferencia de métricas: el propio nombre del estudio (`htr-metrics-transfer`) indica su uso para evaluar cómo se transfieren las métricas entre dominios.
- Docencia y formación en OCR/HTR: modelo pequeño (22,4 M de parámetros) apto para demostraciones de entrenamiento desde cero y análisis de errores.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (decodificación voraz, sin LM, sobre el conjunto HHD Option-B test):

| Metrica | Valor |
|---|---|
| CER | 0,3563 |
| WER | 0,9565 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 M de parámetros (≈90 MB en fp32) cabría en cualquier GPU consumer.
- GPU recomendadas: no especificadas; por tamaño, una GPU consumer básica sería suficiente.
- Cabe en consumer GPU: sí, por el reducido tamaño de parámetros y el repositorio de 0,1 GB.
- Opciones de despliegue: no especificadas; al usar safetensors, es compatible con cargadores estándar de Hugging Face (transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratchline-stroke3-s42` | 22.421.004 | no disponible | CER 0,3563 / WER 0,9565 (HHD Option-B test) | CC BY-NC-SA 4.0 | Hugging Face |
| Otros modelos HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables equivalentes; la comparativa queda limitada al propio modelo.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartirlo bajo la misma licencia con atribución.
- Rendimiento bajo en WER (0,9565) y CER moderado (0,3563): apto para investigación más que para transcripción fiable.
- Decodificación voraz sin modelo de lenguaje: mayor propensión a errores sin corrección contextual.
- Solo hebreo: no está validado para otros idiomas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: inherente a CTC sobre OCR; pueden generarse caracteres o palabras inexistentes en el manuscrito.
- Limitaciones de contexto: no disponible; el modelo trabaja a nivel de línea.
- Caveat de producción: sin descargas ni validación de terceros en el momento de redactar esta ficha; su uso en producción no está recomendado sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-stroke3-s42
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs o repos adicionales en la información proporcionada.
