# AngieJoya/NER-BETO-32

## Resumen

NER-BETO-32 es un modelo de clasificación de tokens (token-classification) publicado en Hugging Face por el usuario AngieJoya, orientado a reconocimiento de entidades nombradas (NER). Por el nombre y la arquitectura declarada (BERT), se trata presumiblemente de un ajuste fino de BETO, el modelo BERT en español de la Universidad de Chile, aunque la model card no lo confirma explícitamente. El repositorio ocupa 0,4 GB y el Hub reporta 109.267.209 parámetros de pesos, un tamaño coherente con la familia BERT-base (~110 M de parámetros).

El modelo está etiquetado con la librería transformers, formato safetensors, pipeline token-classification y es compatible con endpoints. La información disponible es mínima: la model card es la plantilla automática de Hugging Face sin rellenar, con todos los campos marcados como "More Information Needed". No hay datos sobre licencia, idiomas, datos de entrenamiento, hiperparámetros ni evaluación.

Su relevancia es limitada por ahora: se trata de un repositorio sin descargas ni likes, sin documentación técnica y sin resultados publicados. Cualquier uso en producción requeriría inspeccionar los archivos del repositorio (config.json, tokenizer, etiquetas del clasificador) y validar el comportamiento con datos propios antes de confiar en él.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, tag `bert`) |
| Parámetros totales | 109.267.209 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización a 8/4 bits posible con herramientas externas, no documentada) |
| Idiomas soportados | No disponible (el nombre sugiere español, no confirmado en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `bert` y el pipeline `token-classification` indican un transformer encoder bidireccional con cabeza de clasificación por token, típico de tareas NER. Con 109,3 M de parámetros, el tamaño encaja con BERT-base (12 capas, 768 de dimensión oculta, 12 cabezas de atención), la configuración estándar de BETO.

No hay información sobre el corpus de entrenamiento, el número de tokens, el esquema de etiquetas (por ejemplo BIO con PER, ORG, LOC, MISC u otro), los hiperparámetros ni si hubo ajuste fino desde BETO o desde otro checkpoint. La model card no documenta ninguna innovación técnica ni procedimiento de evaluación.

## Capacidades

- Clasificación de tokens a nivel de secuencia, adecuada para extracción de entidades nombradas.
- Reconocimiento de entidades en texto (tipos concretos no documentados; depende del esquema de etiquetas del checkpoint).
- Inferencia por lotes mediante la pipeline `token-classification` de transformers.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no confirmadas; el nombre sugiere español.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción de entidades en documentos administrativos: aplicar la pipeline `token-classification` sobre textos de expedientes para localizar nombres de personas, organizaciones y lugares, siempre que se verifique antes el esquema de etiquetas del checkpoint.
- Anonimización de datos personales (PII): usar las predicciones de entidades para enmascarar nombres y ubicaciones en corpus antes de compartirlos o procesarlos con otros modelos.
- Enriquecimiento de bases de datos de clientes o proveedores: procesar descripciones en texto libre y poblar campos estructurados (razón social, localidad) mediante extracción por lotes.
- Indexación y búsqueda semántica de noticias: etiquetar entidades en titulares y cuerpos de noticia para construir índices filtrables por persona u organización.
- Preprocesado para pipelines de análisis: alimentar un sistema de extracción de relaciones o de resumen con entidades ya identificadas, reduciendo el trabajo del modelo posterior.
- Clasificación de correo entrante: detectar menciones a entidades concretas para enrutar tickets o mensajes al departamento correspondiente.
- Prototipado académico en PLN en español: servir como punto de partida para comparar esquemas de etiquetado o como baseline en experimentos de NER, dado su tamaño reducido y su formato estándar de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 (109 M de parámetros × 4 bytes) y aproximadamente 0,25 GB en fp16; el pico real depende de la longitud de secuencia y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; modelos como RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: pipeline de transformers, TorchServe, FastAPI con transformers, ONNX Runtime, TGI (con soporte limitado para modelos encoder) y Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NER-BETO-32 | 109,3 M | No disponible | Token classification (NER) | No disponible | Hub, 0 descargas |
| BETO (base) | ~110 M | 512 tokens (estándar BERT) | Modelo base en español | MIT (según el repositorio original) | Hub, ampliamente usado |
| BERT-base multilingual cased | ~178 M | 512 tokens (estándar BERT) | Modelo base multilingüe | Apache 2.0 (según el repositorio original) | Hub, ampliamente usado |
| Modelos NER en español ajustados sobre BETO | ~110 M | 512 tokens (estándar BERT) | Token classification (NER) | Variable según autor | Hub, varios disponibles |

La comparativa se basa en las características conocidas de los modelos base; no hay datos de rendimiento de NER-BETO-32 para comparar calidad.

## Limitaciones y advertencias

- Model card vacía: todos los campos están sin rellenar, incluidos licencia, idiomas, datos de entrenamiento y evaluación.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- Esquema de etiquetas desconocido: sin inspeccionar el `config.json` y el tokenizer no se sabe qué entidades reconoce ni con qué formato.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la extracción de entidades.
- Sesgos: desconocidos; dependen del corpus de ajuste, que no está documentado.
- Contexto máximo: no documentado; en BERT estándar suele ser 512 tokens, lo que limita documentos largos sin troceado previo.
- Sin validación independiente: 0 descargas y 0 likes, sin benchmarks ni demos; el rendimiento real es una incógnita.
- Fecha de creación en el Hub (2026-12-18) posterior a la fecha actual conocida; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AngieJoya/NER-BETO-32
- Paper citado en los tags (Lacoste et al., 2019, Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
