# cyttic/trocr-freefonts-BY

## Resumen

`trocr-freefonts-BY` es un modelo de reconocimiento óptico de caracteres (OCR) basado en TrOCR, una arquitectura vision-encoder-decoder de tipo transformer, desarrollado por el usuario `cyttic`. Se trata de un ajuste fino (fine-tuning) del modelo `cyttic/exp2-frozen-benyehuda-cont`, orientado a la transcripción de texto en imágenes con fuentes tipográficas variadas (el sufijo "freefonts" sugiere entrenamiento sobre fuentes libres, y "BY" apunta a un conjunto de datos o dominio específico).

El modelo cuenta con 299.495.168 parámetros y se distribuye en formato safetensors dentro de la librería `transformers`, con un tamaño de repositorio de 7,2 GB. Su relevancia radica en que ofrece una alternativa de OCR ajustada a un dominio concreto con métricas de error de carácter (CER) y error de palabra (WER) publicadas, lo que permite evaluar su idoneidad para pipelines de digitalización de documentos antes de integrarlo en producción.

La ficha se basa en la información disponible en el Hub de Hugging Face. La model card está generada automáticamente por el Trainer y carece de descripción detallada del conjunto de datos, los idiomas o las limitaciones, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer encoder-decoder para image-to-text) |
| Parametros totales | 299.495.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR (Transformer-based Optical Character Recognition), un esquema vision-encoder-decoder en el que un codificador de visión procesa la imagen de entrada y un decodificador de texto genera la transcripción token a token. El pipeline declarado en el Hub es `image-text-to-text`, coherente con esta arquitectura. El modelo parte de `cyttic/exp2-frozen-benyehuda-cont`, un checkpoint intermedio del mismo autor, y se ha ajustado mediante la librería `transformers` con el Trainer.

Los hiperparámetros de entrenamiento publicados son: learning rate de 2e-05, batch size de entrenamiento y evaluación de 8, acumulación de gradientes de 2 (batch total efectivo de 16), semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal con 4649 pasos de warmup y 3 épocas completas (46.491 pasos totales). El conjunto de datos de entrenamiento no está descrito en la model card ("unknown dataset"). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones técnicas adicionales como decodificación especulativa.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes con texto impreso, con énfasis en fuentes tipográficas variadas según el nombre del modelo.
- Transcripción image-to-text mediante el pipeline `image-text-to-text` de `transformers`.
- Generación de texto condicionada a imagen a través de la arquitectura encoder-decoder.
- Métricas de evaluación publicadas: CER y WER sobre el conjunto de validación.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general (más allá del OCR), audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (no se especifican idiomas en la model card).

## Casos de uso

- Digitalización de documentos escaneados con tipografías diversas: el modelo transcribe texto de imágenes con fuentes variadas, aprovechando su ajuste específico sobre "freefonts" para documentos que no emplean fuentes estándar de oficina.
- Extracción de texto en pipelines de archivo histórico: al estar entrenado sobre fuentes libres y con métricas CER/WER publicadas, permite estimar la tasa de error esperada antes de procesar grandes volúmenes de documentos.
- Preprocesado para sistemas de búsqueda documental: la transcripción generada puede indexarse en motores de búsqueda o bases de datos para hacer recuperable el contenido de imágenes.
- Automatización de formularios y etiquetas impresas: el modelo puede leer campos de texto en formularios escaneados cuando la tipografía coincide con el dominio de entrenamiento.
- Evaluación comparativa de OCR: sus métricas CER (0,0272) y WER (0,0795) sirven como referencia para comparar con otros motores OCR en el mismo dominio.
- Integración en aplicaciones de accesibilidad: conversión de texto impreso en imágenes a texto plano para lectores de pantalla o sistemas de lectura asistida.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.); el campo `model-index` está vacío (`results: []`). Los únicos datos de rendimiento publicados son las métricas del conjunto de evaluación del entrenamiento:

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 0,5578 |
| CER | 0,0272 |
| WER | 0,0795 |

Evolución durante el entrenamiento (selección de hitos):

| Paso | Epoca | Validation Loss | CER | WER |
|---|---|---|---|---|
| 2000 | 0,1291 | 1,6681 | 0,1766 | 0,3750 |
| 10000 | 0,6453 | 1,0046 | 0,0697 | 0,1895 |
| 20000 | 1,2906 | 0,7490 | 0,0460 | 0,1289 |
| 30000 | 1,9359 | 0,6222 | 0,0294 | 0,0871 |
| 40000 | 2,5812 | 0,5760 | 0,0284 | 0,0828 |
| 46491 | 3,0 | 0,5578 | 0,0272 | 0,0795 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 299,5 millones de parámetros en precisión completa (fp32), el peso del modelo ronda 1,2 GB; en fp16/bf16, aproximadamente 0,6 GB, a lo que hay que sumar la memoria de activaciones y del codificador de visión.
- GPU recomendadas: no disponibles. Por tamaño, el modelo es compatible con GPU de consumo (por ejemplo, RTX 3090, RTX 4090) y con GPU de datacenter (A100, H100) sin necesidad de paralelismo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: `transformers` (librería declarada en el Hub) y endpoints compatibles (`endpoints_compatible` en los tags). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/trocr-freefonts-BY` | 299,5 M | No disponible | CER 0,0272 / WER 0,0795 (validación) | CC BY-NC-SA 4.0 | Hugging Face |
| TrOCR base (microsoft/trocr-base-handwritten) | ~334 M (referencia de arquitectura) | No disponible | No disponible en esta ficha | MIT (referencia) | Hugging Face |
| TrOCR large (microsoft/trocr-large-printed) | ~558 M (referencia de arquitectura) | No disponible | No disponible en esta ficha | MIT (referencia) | Hugging Face |

Los datos de los modelos TrOCR de Microsoft se incluyen solo como referencia de la familia arquitectónica; no se dispone en la información proporcionada de sus métricas exactas en el dominio de este modelo, por lo que la comparación de rendimiento no es directa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas. No es apta para productos comerciales sin autorización del titular.
- Conjunto de datos de entrenamiento no documentado ("unknown dataset"): no se puede verificar la composición, el idioma ni la cobertura de fuentes, lo que dificulta predecir el comportamiento fuera del dominio.
- Idiomas no especificados: no hay garantía de que el modelo transcriba correctamente alfabetos distintos al del entrenamiento.
- Riesgo de alucinación en OCR: los modelos generativos de transcripción pueden producir caracteres o palabras plausibles que no aparecen en la imagen, especialmente con texto borroso o fuentes no vistas.
- Métricas de validación (CER 0,0272, WER 0,0795) proceden de un conjunto de evaluación no descrito; no son comparables con benchmarks públicos de OCR.
- Model card generada automáticamente: carece de secciones de usos previstos, limitaciones y datos de entrenamiento completados por el autor.
- Sesgos: no disponibles en la información proporcionada.
- Uso en producción: la combinación de licencia no comercial y documentación incompleta exige validación propia antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-freefonts-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
