# Jm6193563/bertimbau-ner-cardapios

## Resumen

`Jm6193563/bertimbau-ner-cardapios` es un modelo encoder de tipo BERT fine-tuneado por el usuario Jm6193563 a partir de `neuralmind/bert-base-portuguese-cased` (BERTimbau Base) para reconocimiento de entidades nombradas (NER) en descripciones de platos de plataformas de reparto de comida en portugués. Extrae tres tipos de entidad en formato IOB: `PRATO` (plato), `ACOMPANHAMENTO` (acompañamiento) y `ALERGENIO` (alérgeno), con el objetivo de enriquecer catálogos desestructurados y habilitar filtros de búsqueda por alérgenos o dieta.

El modelo es deliberadamente pequeño (108.337.158 parámetros, ~0,4 GB en safetensors) y está pensado como alternativa de bajo coste y baja latencia frente al uso de LLM generativos mediante prompting para tareas de extracción. La model card justifica esta elección arquitectónica por el coste de inferencia y el rendimiento en pipelines de alto volumen.

La relevancia práctica de esta publicación es limitada: el propio autor la describe como una prueba de concepto (PoC) con métricas muy bajas (F1 global del 14,0 %), entrenada sobre un micro-lote de validación de menos de 10 muestras generadas sintéticamente con un LLM como profesor. No está lista para uso comercial sin un reentrenamiento a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau Base, portugués con casing) |
| Parametros totales | 108.337.158 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de BERTimbau Base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de precisión completa; compatible con cuantización estándar de PyTorch/ONNX, no documentada) |
| Idiomas soportados | Portugués (etiqueta `pt` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, framework PyTorch) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de BERTimbau Base, un encoder transformer con tokenización WordPiece y casing preservado, preentrenado en portugués por Neuralmind. La cabeza de clasificación es de token-classification con etiquetas en esquema IOB para las tres entidades del dominio (`PRATO`, `ACOMPANHAMENTO`, `ALERGENIO`).

El entrenamiento sigue una estrategia de destilación de datos con un LLM como profesor: un modelo generativo avanzado leyó miles de descripciones ruidosas de platos y generó anotaciones IOB sintéticas que se usaron para entrenar este encoder como alumno. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros ni si hubo fases de ajuste adicional. El alineamiento de etiquetas se realizó sobre subtokens WordPiece con relleno a -100 para los tokens especiales y de continuación. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Extracción de entidades nombradas en descripciones de platos en portugués: ingredientes principales (`PRATO`), acompañamientos (`ACOMPANHAMENTO`) y alérgenos (`ALERGENIO`).
- Clasificación a nivel de token con agregación de subtokens WordPiece mediante `aggregation_strategy="simple"` en el pipeline de Hugging Face.
- Inferencia en CPU viable por el tamaño reducido del modelo (108 M de parámetros).
- Procesamiento por lotes (batch) para enriquecimiento de catálogos.
- Integración en microservicios de baja latencia (latencia del orden de milisegundos según la model card).
- No dispone de capacidad generativa: no reescribe ni resume descripciones.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Enriquecimiento por lotes de catálogos de restaurantes: procesar descripciones brutas de platos recién registrados y poblar campos estructurados de ingredientes, acompañamientos y alérgenos en la base de datos, reduciendo la dependencia de la categorización manual del socio.
- Filtros de búsqueda dietética: usar las entidades `ALERGENIO` extraídas para habilitar filtros como "sin gluten" o "vegano" en la aplicación de reparto, siempre que el modelo se reentrene previamente para alcanzar una precisión aceptable.
- Alertas de seguridad alimentaria: marcar automáticamente descripciones que mencionan alérgenos críticos para revisión humana antes de publicar el ítem en el catálogo.
- Validación en tiempo real en microservicios: integrar el pipeline de token-classification en un endpoint de baja latencia para validar y extraer metadatos al vuelo durante la edición de menús por parte del restaurante.
- Normalización de menús multirrestaurante: aplicar el mismo esquema de etiquetas a catálogos de distintos socios para homogeneizar la información y facilitar comparaciones o agregaciones analíticas.
- Prototipado de pipelines MLOps: servir como base para demostrar el flujo completo de tokenización WordPiece, alineamiento de etiquetas con -100, entrenamiento con `seqeval` y despliegue vía `transformers.pipeline`, antes de escalar a un dataset anotado real.
- Filtrado previo en pipelines híbridos: usar el encoder como primera etapa barata que descarta o marca candidatos, reservando un LLM generativo más caro solo para los casos ambiguos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, evaluados con `seqeval` sobre un micro-lote de validación de menos de 10 muestras generadas sintéticamente (PoC, no representativo de producción):

| Metrica | Resultado (%) |
|---|---|
| F1-Score (global) | 14,0 |
| Precision | 12,5 |
| Recall | 15,8 |
| Accuracy | 52,2 |

No se han publicado comparaciones con modelos alternativos ni resultados sobre conjuntos de validación de tamaño significativo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (108 M de parámetros, ~0,4 GB de pesos); en FP16 aproximadamente 0,22 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona también en CPU sin problemas de rendimiento para lotes pequeños.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers.pipeline` (referencia en la model card), exportación a ONNX Runtime o TorchScript para reducir latencia, y servidores de inferencia estándar compatibles con modelos encoder (por ejemplo, Text Embeddings Inference no aplica; sí servidores genéricos de clasificación de tokens). No se documenta soporte específico de vLLM, llama.cpp u Ollama, que no están orientados a este tipo de modelo.
- Latencia y throughput: la model card afirma latencia del orden de milisegundos y coste de inferencia muy inferior al de un LLM generativo, pero no se aportan cifras medidas de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jm6193563/bertimbau-ner-cardapios | 108 M | No disponible | NER de platos en portugués (PoC) | MIT | Hugging Face |
| neuralmind/bert-base-portuguese-cased | ~108 M | No disponible | Modelo base encoder en portugués | No disponible en la informacion proporcionada | Hugging Face |
| neuralmind/bert-large-portuguese-cased | ~335 M | No disponible | Modelo base encoder en portugués | No disponible en la informacion proporcionada | Hugging Face |
| LLM generativo con prompting para extracción | Miles de millones | Variable | Extracción de entidades vía prompt | Variable | APIs o pesos abiertos |

La comparación cuantitativa de rendimiento con alternativas no está disponible: el autor no publica comparaciones y las métricas del PoC no son comparables con benchmarks estándar de NER.

## Limitaciones y advertencias

- Métricas de calidad muy bajas: F1 global del 14,0 % sobre un micro-lote de validación de menos de 10 muestras; el modelo no ha convergido y no es apto para uso en producción sin reentrenamiento con anotaciones reales a escala.
- Datos de entrenamiento sintéticos generados por un LLM profesor: los errores y sesgos del profesor se transfieren al alumno y no se documenta ningún proceso de verificación humana.
- Vocabulario de nicho: la precisión puede degradarse con cocinas regionales poco representadas en el conjunto de entrenamiento, según reconoce el autor.
- Sin capacidad generativa: no reescribe, resume ni explica descripciones; solo etiqueta tokens.
- Riesgo de falsos negativos en alérgenos: dado el bajo recall medido, un alérgeno crítico podría no detectarse, lo que en un contexto de seguridad alimentaria exige revisión humana obligatoria.
- Sesgos lingüísticos: entrenado solo en portugués; no se garantiza comportamiento en otras lenguas ni en variantes dialectales.
- Licencia MIT: permite uso comercial, pero la propia model card advierte de que se requiere entrenamiento en escala de producción antes de un uso comercial real.
- No se documentan limitaciones de longitud de contexto específicas más allá de las heredadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jm6193563/bertimbau-ner-cardapios
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Repositorio de BERTimbau (Neuralmind): https://github.com/neuralmind-ai/portuguese-bert
- Documentación de `transformers` para token classification: https://huggingface.co/docs/transformers/tasks/token_classification
- Librería `seqeval`: https://github.com/chakki-works/seqeval
