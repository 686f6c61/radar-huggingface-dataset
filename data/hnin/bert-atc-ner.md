# Hnin/bert-atc-ner

## Resumen

Hnin/bert-atc-ner es un modelo de la familia BERT publicado en Hugging Face por el usuario Hnin. Por su nombre y sus características, se trata de un modelo ajustado (fine-tuned) para la tarea de reconocimiento de entidades nombradas (NER, Named Entity Recognition) en el dominio ATC (Air Traffic Control, control del tráfico aéreo). El repositorio contiene pesos en formato safetensors con 108.898.569 parámetros, lo que corresponde a una arquitectura BERT-base o similar.

El modelo resuelve la extracción de entidades en textos del dominio aeronáutico, un nicho donde los modelos NER genéricos suelen fallar por la terminología específica (indicativos de llamada, designadores de aeronaves, rutas, niveles de vuelo, frecuencias). Es relevante para equipos que construyen asistentes de transcripción y análisis de comunicaciones aire-tierra, ya que permite estructurar información no estructurada de radio y registros operativos.

La información pública disponible es muy limitada: no se declaran licencia, idiomas, pipeline ni datos de entrenamiento. El modelo tiene un uso muy reducido (5 descargas, 0 likes) y fue actualizado por última vez en diciembre de 2026, lo que sugiere un proyecto personal o experimental más que un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, familia BERT-base por recuento de parámetros) |
| Parametros totales | 108.898.569 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (los modelos BERT-base suelen soportar 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se publican variantes GGUF/ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El recuento de parámetros (108,9 M) encaja con BERT-base (~110 M), un encoder transformer bidireccional de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con una cabeza de clasificación token a token para etiquetado BIO de entidades. No se dispone de información sobre el corpus de ajuste, el número de tokens, la composición del dataset ni si se aplicaron técnicas de regularización o aumentación de datos.

Tampoco se documentan innovaciones técnicas ni detalles del proceso de entrenamiento (inicialización desde un checkpoint base, hiperparámetros, esquema de etiquetas). El nombre "atc-ner" sugiere un ajuste supervisado sobre anotaciones del dominio ATC, pero esta afirmación no está confirmada por la model card.

## Capacidades

- Reconocimiento de entidades nombradas (NER) a nivel de token, presumiblemente sobre textos del dominio de control del tráfico aéreo.
- Extracción de entidades potenciales del dominio: indicativos de llamada, designadores de aeronaves, aeropuertos, niveles de vuelo, rutas y frecuencias (no confirmado en la documentación).
- No es un modelo generativo: no produce texto libre, no razona y no mantiene conversaciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Extracción de entidades en transcripciones de radio aire-tierra: el modelo etiquetaría indicativos, aeronaves y niveles de vuelo en transcripciones ASR, permitiendo estructurar comunicaciones para auditoría o análisis posterior.
- Enriquecimiento de registros de vuelo: procesar notas y mensajes operativos para poblar bases de datos con entidades normalizadas (aeropuertos, rutas, altitudes).
- Búsqueda semántica sobre documentación aeronáutica: usar las entidades extraídas como metadatos para indexar manuales, NOTAM o informes y mejorar la recuperación.
- Análisis de seguridad operacional: detectar y clasificar menciones a aeronaves, procedimientos y localizaciones en informes de incidentes para su revisión por analistas.
- Preprocesado para pipelines de NLP aeronáutico: servir como etapa de etiquetado previa a sistemas de resumen, clasificación de intenciones o extracción de relaciones en herramientas de asistencia al controlador.
- Prototipado e investigación académica: al ser un BERT-base de ~109 M de parámetros, se puede ejecutar en CPU o GPU modesta para experimentos de NER de dominio específico y comparación de esquemas de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (109 M × 4 bytes), más activaciones y overhead; en la práctica, menos de 1-2 GB para lotes pequeños.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, T4, A10 o A100 funcionan sin problema. También es viable en CPU para volúmenes moderados.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050 y superiores).
- Opciones de despliegue: transformers (PyTorch) con pipeline de token classification; exportación a ONNX Runtime para inferencia en CPU; no se publican pesos GGUF ni integración con Ollama o vLLM (vLLM soporta BERT, pero no hay artefactos listos).
- Latencia y throughput: no disponibles. Como referencia orientativa de la familia BERT-base, en una GPU moderna se pueden procesar cientos de secuencias cortas por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hnin/bert-atc-ner | 108,9 M | no disponible | NER dominio ATC | no disponible | Hugging Face, 5 descargas |
| dslim/bert-base-NER | ~110 M | 512 tokens | NER general (PER, ORG, LOC, MISC) | MIT | Hugging Face, ampliamente usado |
| Jean-Baptiste/roberta-large-ner-english | ~355 M | 512 tokens | NER general en inglés | MIT | Hugging Face, muy usado |
| BERT-base multilingüe (google-bert/bert-base-multilingual-cased) | ~178 M | 512 tokens | Base para ajuste NER | Apache 2.0 | Hugging Face, referencia estándar |

La comparación con benchmarks no es posible porque el modelo no publica métricas. Frente a alternativas generalistas, la ventaja teórica es la especialización en el dominio ATC; la desventaja es la ausencia de licencia clara, documentación y validación pública.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, esquema de etiquetas, métricas ni limitaciones, lo que impide evaluar su calidad de forma rigurosa.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de integrarlo en producción.
- Riesgo de sesgo y de alucinación de etiquetas: como cualquier NER, puede asignar entidades incorrectas en textos fuera de distribución o con ruido de transcripción.
- Idiomas no declarados: no se sabe si funciona en castellano, inglés u otros idiomas; probablemente esté entrenado solo con datos en un idioma concreto.
- Longitud de contexto no confirmada: si sigue el estándar BERT, se limita a 512 tokens, insuficiente para documentos largos sin fragmentación.
- Madurez baja: 5 descargas y 0 likes indican que no ha sido validado por la comunidad; no se conocen informes de terceros.
- Sin garantías de mantenimiento: el autor no publica repositorio de código, paper ni canal de soporte.
- Para producción se recomienda validar con un conjunto de test propio del dominio y comparar contra un NER generalista ajustado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hnin/bert-atc-ner
- No se han encontrado papers, blogs, repositorios de código ni demos asociados en la información disponible.
