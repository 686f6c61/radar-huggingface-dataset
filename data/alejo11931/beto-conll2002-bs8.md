# Alejo11931/BETO-CoNLL2002-bs8

## Resumen

BETO-CoNLL2002-bs8 es un modelo de clasificación de tokens (reconocimiento de entidades nombradas, NER) en español, obtenido mediante ajuste fino del modelo base BETO (`dccuchile/bert-base-spanish-wwm-uncased`) sobre el corpus CoNLL2002. Lo publica el usuario Alejo11931 en Hugging Face y su tarea es identificar personas (PER), organizaciones (ORG), lugares (LOC) y entidades misceláneas (MISC) en texto en español.

Se trata de un BERT base con 109.267.209 parámetros (aproximadamente 110 millones), entrenado con batch 8, 10 épocas, learning rate 2e-5 y semilla 42, conservando el checkpoint con mayor F1 de validación. El repositorio ocupa 0,4 GB y los pesos están en formato safetensors, listos para cargar con la librería `transformers`.

Su relevancia es acotada: es un modelo pequeño, especializado y con métricas publicadas en la model card (F1 de 0,815 en prueba), útil como referencia reproducible o como componente ligero de extracción de entidades en pipelines en español. No obstante, no declara licencia y tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), base model `dccuchile/bert-base-spanish-wwm-uncased` |
| Parametros totales | 109.267.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT base: 512 tokens como maximo estandar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification (NER) |
| Libreria | transformers |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `dccuchile/bert-base-spanish-wwm-uncased`, un BERT base preentrenado en español con enmascaramiento de palabras completas (whole word masking) y vocabulario en minúsculas. Sobre esa base se ha realizado un ajuste fino supervisado para clasificación de tokens sobre CoNLL2002, el corpus de referencia de NER en español con las cuatro categorías PER, ORG, LOC y MISC.

Los hiperparámetros declarados en la model card son batch 8, 10 épocas, learning rate 2e-5 y semilla 42, seleccionando el checkpoint con mayor F1 de validación. No se indica en la información disponible si hubo búsqueda de hiperparámetros, técnicas de regularización adicionales ni detalles sobre la tokenización de etiquetas o el esquema de etiquetado (BIO/BIOES) empleado.

## Capacidades

- Reconocimiento de entidades nombradas en español: personas (PER), organizaciones (ORG), lugares (LOC) y entidades misceláneas (MISC).
- Clasificación de tokens a nivel de secuencia, apta para extracción de entidades en texto plano.
- Entrada en español únicamente (idioma declarado: es).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling: es un modelo discriminativo de clasificación de tokens.
- No soporta modo de razonamiento ni etiquetas think.
- No se documentan capacidades de agentes ni razonamiento multi-paso.

## Casos de uso

- Extracción de entidades en documentos legales o administrativos en español: el modelo puede etiquetar nombres de personas, organismos y localidades en contratos o expedientes, aprovechando su especialización en las cuatro categorías de CoNLL2002.
- Anonimización y pseudonimización de datos: al detectar PER, ORG y LOC en textos, puede servir como primer paso para sustituir entidades por marcadores antes de compartir datasets.
- Enriquecimiento de bases de datos de noticias: identificación automática de personas y organizaciones mencionadas en titulares y cuerpos de noticia para indexación y búsqueda facetada.
- Preprocesado para sistemas de información geográfica: detección de LOC en descripciones textuales para geocodificación posterior.
- Componente en pipelines de análisis de reseñas o redes sociales: extracción de organizaciones y lugares citados en comentarios en español.
- Línea base reproducible para investigación en NER: al declarar hiperparámetros y semilla, sirve como referencia para comparar variantes de ajuste fino sobre BETO.
- Clasificación de menciones en formularios o correos: detección de nombres y organizaciones en campos de texto libre para normalización de contactos.

## Benchmarks y rendimiento

Resultados de prueba publicados en la model card sobre CoNLL2002:

| Metrica | Valor |
|---|---|
| Precision | 0,801411 |
| Recall | 0,830008 |
| F1 | 0,815459 |
| Accuracy | 0,971454 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para los 109 millones de parámetros, y del orden de 0,25-0,5 GB en fp16 o int8; no se proporcionan cifras oficiales en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; cabe en GPUs de consumo como GTX 1060, RTX 2060, RTX 3060 o superiores, así como en A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU de consumo: sí, con holgura.
- Opciones de despliegue: `transformers` (pipeline de token-classification), servidores de inferencia compatibles con modelos BERT (por ejemplo, TorchServe o endpoints de Hugging Face, dado el tag `endpoints_compatible`); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BETO-CoNLL2002-bs8 (este) | 109.267.209 | no disponible | NER en espanol (CoNLL2002) | no disponible | Hugging Face, 0 descargas |
| BETO base (`dccuchile/bert-base-spanish-wwm-uncased`) | ~110 M | 512 tokens (estandar BERT) | Modelo base de lenguaje en espanol | no disponible en la informacion | Hugging Face |
| Otros ajustes de BETO para CoNLL2002 | no disponible | no disponible | NER en espanol | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos verificados de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre CoNLL2002, hereda los sesgos de dominio y anotación de ese corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir etiquetas incorrectas o falsos positivos en entidades ambiguas.
- Limitaciones de contexto o idioma: solo español; la longitud de contexto no está declarada (BERT base admite hasta 512 tokens como máximo estándar), por lo que textos más largos deben dividirse.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar condiciones de uso comercial; debe verificarse antes de un despliegue en producción.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin evidencia de uso o mantenimiento; las métricas provienen únicamente de la model card y no se han validado de forma independiente.
- No se especifica el esquema de etiquetado ni el preprocesado exacto, lo que puede complicar la reproducción fiel de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/BETO-CoNLL2002-bs8
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
