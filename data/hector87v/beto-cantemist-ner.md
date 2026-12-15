# Hector87v/beto-cantemist-ner

## Resumen

`Hector87v/beto-cantemist-ner` es un modelo de clasificación de tokens (token classification) alojado en Hugging Face por el usuario Hector87v. Por el nombre del repositorio, apunta a un ajuste fino de BETO (el modelo BERT en español de la Universidad de Chile) orientado a reconocimiento de entidades nombradas (NER) sobre el corpus CANTEMIST, un conjunto de textos clínicos oncológicos en español. Sin embargo, la model card está generada automáticamente y no contiene información sustantiva: todos los campos relevantes aparecen como "[More Information Needed]".

El modelo tiene 109.262.595 parámetros según los metadatos del Hub, lo que coincide con la arquitectura BERT-base (110M parámetros). El repositorio ocupa 0,4 GB y emplea la librería `transformers` con pesos en formato `safetensors`. Registra 0 descargas y 0 likes, y fue creado y actualizado el 15 de diciembre de 2026, lo que sugiere un artefacto recién subido sin validación pública.

Su relevancia es limitada en el estado actual: se trata de un checkpoint de NER clínico en español potencialmente útil para extracción de entidades médicas, pero la ausencia de documentación, licencia e idiomas declarados impide evaluar su calidad o su idoneidad para producción sin inspección directa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (según tag `bert`; probablemente BETO, BERT en español) |
| Parametros totales | 109.262.595 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT típica: 512 tokens, no confirmado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (por el nombre, presumiblemente español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Tamano del repo | 0,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags del Hub es `bert`, con 109.262.595 parámetros, compatible con la configuración de BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención). El pipeline es `token-classification`, lo que indica que el modelo incorpora una cabeza de clasificación por token para etiquetado de secuencias (típicamente BIO/BILOU para NER).

No hay información disponible sobre el proceso de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo ajuste fino supervisado sobre CANTEMIST, ni hiperparámetros, ni técnicas de regularización. La model card no documenta ninguna innovación técnica. Tampoco se especifica si el ajuste se realizó sobre BETO base, BETO large o algún otro checkpoint derivado.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas (NER), presumiblemente en dominio clínico oncológico según el nombre del repositorio.
- No hay evidencia documentada de soporte de tool calling, function calling ni uso como agente.
- No hay evidencia de capacidades multilingües; el nombre sugiere español, pero no está confirmado.
- No hay evidencia de modo de razonamiento, visión, audio ni otras capacidades especiales.
- No se documenta la taxonomía de etiquetas (tipos de entidad) que predice el modelo.

## Casos de uso

- Extracción de entidades clínicas en informes oncológicos: si el ajuste sobre CANTEMIST es correcto, el modelo podría identificar tumores, localizaciones anatómicas, tratamientos y procedimientos en textos clínicos en español. No obstante, la falta de documentación obliga a validar el etiquetado antes de usarlo.
- Anonimización de historiales clínicos: un modelo NER clínico puede servir como componente para detectar nombres de pacientes, profesionales o instituciones antes de compartir datos, siempre que la taxonomía de etiquetas cubra esas categorías (no confirmado).
- Indexación semántica de documentación médica: extraer entidades para enriquecer metadatos en bases de conocimiento o sistemas de búsqueda sobre corpus oncológicos.
- Preprocesado para pipelines de NLP clínico: usar las entidades detectadas como características de entrada para tareas posteriores como clasificación de informes o extracción de relaciones.
- Investigación académica sobre NER en español clínico: como punto de partida o línea base para comparar con otros ajustes de BETO sobre CANTEMIST.
- Prototipado de asistentes de codificación clínica: detectar menciones de diagnósticos y procedimientos para sugerir códigos CIE, sujeto a validación rigurosa por la ausencia de métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos (109M parámetros × 4 bytes) más overhead de activaciones; en fp16/bf16 alrededor de 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4070, RTX 4090, así como en CPU para inferencia por lotes pequeños.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4; para desarrollo, cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), vLLM no aplica de forma estándar a modelos BERT de clasificación, TGI no es el entorno natural; ONNX Runtime y TorchScript son alternativas razonables para servir el modelo. llama.cpp no aplica a este tipo de checkpoint.
- Latencia y throughput estimados: no disponibles; para BERT-base en GPU moderna se espera del orden de milisegundos por secuencia de 512 tokens, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hector87v/beto-cantemist-ner | 109M | no disponible | NER clínico (presunto) | no disponible | Hugging Face |
| PlanTL-GOB-ES/bsc-bio-ehr-es | ~110M | 512 | NER y NLP clínico en español | Apache 2.0 (según el modelo original) | Hugging Face |
| dccuchile/beto-base-spanish | ~110M | 512 | Modelo base en español | MIT (según el modelo original) | Hugging Face |

La comparativa se basa en modelos públicos conocidos de la misma familia (BERT/BETO en español); no hay métricas del modelo evaluado que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- La model card está generada automáticamente y todos los campos están sin rellenar: no hay información sobre datos de entrenamiento, etiquetas, métricas ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; en ausencia de licencia explícita, debe tratarse como uso restringido hasta confirmación del autor.
- No se declaran idiomas soportados; el nombre sugiere español, pero no está verificado.
- Riesgo de alucinación y de falsos positivos/negativos en NER: sin métricas publicadas no es posible estimar precisión, recall ni F1.
- El modelo registra 0 descargas y 0 likes, y fue subido recientemente; no hay evidencia de validación por la comunidad.
- Al tratar con textos clínicos, cualquier uso en producción exige cumplimiento normativo (RGPD, normativa sanitaria) y validación clínica independiente.
- No se conoce la taxonomía de etiquetas ni el formato de salida exacto, lo que dificulta su integración sin inspección previa del `config.json` y del tokenizer.

## Enlaces

- Hugging Face: https://huggingface.co/Hector87v/beto-cantemist-ner
- Paper citado en los tags (Lacoste et al., 2019, Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- BETO (modelo base en español, referencia presumible): https://huggingface.co/dccuchile/beto-base-spanish
- Corpus CANTEMIST (referencia presumible del ajuste): no disponible en la información proporcionada.
