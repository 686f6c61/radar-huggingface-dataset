# kazimammad/azerbaijani-pii-v8

## Resumen

`kazimammad/azerbaijani-pii-v8` es un modelo de clasificación de tokens (etiquetado de secuencias) especializado en detección de información personal identificable (PII) en azerbaiyano. Lo desarrolla el autor independiente kazimammad y parte de `microsoft/mdeberta-v3-base`, ajustado como token classifier para etiquetar entidades como nombres, teléfonos, correos electrónicos, números de identidad, fiscales y bancarios, direcciones, fechas y matrículas de vehículos. La relevancia del modelo radica en que cubre un idioma con muy poca cobertura en herramientas de privacidad y ofrece, además, una capa de reglas y umbrales en un repositorio público de GitHub que reduce de forma sustancial las fugas de datos personales frente a alternativas multilingües evaluadas por el propio autor.

Con 278,25 millones de parámetros y un peso de repositorio de 1,1 GB en formato safetensors, el modelo está pensado para ejecutarse en local (despliegue self-hosted) y enmascarar datos personales en textos de chat y documentos antes de que salgan del entorno. La ficha publica resultados sobre un conjunto de prueba propio de 1.044 textos con 6.009 elementos de PII, y una comparativa frente a modelos como `openai/privacy-filter`, `gliner_multi_pii-v1`, variantes de LocalDoc y `newmean-ai/pii-large`, en la que v8 obtiene la menor tasa de fuga cuando se le aplican sus umbrales y reglas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en DeBERTa-v2 (fine-tune de `microsoft/mdeberta-v3-base` como token classifier) |
| Parámetros totales | 278.251.819 |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (la model card no especifica la longitud máxima de entrada) |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | Azerbaiyano (`az`) |
| Licencia | CC BY 4.0 (modelo base MIT de Microsoft) |
| Formato de pesos | Safetensors; modelo encuadernado en `transformers` |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un encoder de DeBERTa-v2 multilingüe, y se refina como token classifier para 15 etiquetas de PII, con decodificación de tramos a partir de las predicciones por token. Al ser un modelo de clasificación y no de generación, únicamente etiqueta tokens del texto de entrada. El repositorio de GitHub del autor añade una capa de umbrales y reglas deterministas que es la que se evaluó en los resultados publicados; el pipeline estándar de `transformers` también carga los pesos, pero omite esa capa y no fue evaluado.

La última etapa de entrenamiento usó 280.499 filas: aproximadamente el 62 % proceden de `LocalDoc/pii_ner_azerbaijani_extended` (CC BY 4.0), muestreado, con etiquetas corregidas y remapeadas a las etiquetas de este modelo; 28.500 son párrafos públicos de FineWeb-2 y Wikipedia en azerbaiyano; y el resto son principalmente documentos sintéticos y textos de chat creados para el proyecto. Las etiquetas provienen de anotadores basados en LLM y no fueron revisadas por humanos. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Detección y enmascaramiento de PII en azerbaiyano: nombres, apellidos, números de teléfono, direcciones de correo electrónico, números de identidad, fiscales y bancarios, direcciones, fechas y matrículas de vehículos.
- Clasificación de tokens con 15 etiquetas y extracción de tramos (span extraction) sobre texto libre.
- Robustez frente a escrituras atípicas: acrónimos sin letras azerbaiyanas (ASCII), letras cirílicas visualmente similares, letras intercambiadas y mayúsculas o minúsculas completas.
- Ejecución local sin envío de datos al exterior (el texto no sale de la máquina según la model card).
- No genera texto: no es un modelo conversacional ni de razonamiento.
- Funcionalidad de tool calling o agentes: no disponible (no es un modelo generativo).

## Casos de uso

- Protección de cumplimiento en plataformas de chat: el modelo se ejecuta sobre cada mensaje de usuario antes de almacenarse o enviarse a terceros, sustituyendo nombres, teléfonos y correos por etiquetas como `[GIVENNAME]`, `[TELEPHONENUM]` o equivalentes, lo que facilita tratamiento de datos con fines de auditoría y minimización.
- Anonimización de registros de atención al cliente: con textos predominantemente cortos en azerbaiyano, se aplica la capa de reglas y umbrales para reducir fugas (en pruebas de la model card, 4,9 % de elementos permanecen visibles en mensajes cortos de chat).
- Enmascarado de datos en corpus de investigación: tras la recolección de corpus lingüísticos en azerbaiyano (por ejemplo, párrafos de Wikipedia o FineWeb), se pasa el modelo para retirar nombres y contactos antes de publicar el conjunto.
- Filtrado previo en pipelines de RAG y búsqueda empresarial: los documentos internos pasan por el clasificador de tokens para marcar PII antes de indexarse o fragmentarse en un almacén vectorial.
- Enmascarado en portales públicos con formularios y correos: detección de números de identidad, fiscales y bancarios para superficies web de envío de datos sensibles.
- Procesamiento de transcripciones de asistencia social o sanitaria: etiqueta fechas, direcciones y nombres en notas en texto plano, reduciendo el riesgo antes de compartir con sistemas analíticos o de formación de modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor con sus umbrales y capa de reglas, sobre un test final de 1.044 textos con 6.009 elementos de datos personales (794 escritos por LLM y 250 párrafos reales de web y Wikipedia):

| Métrica | Resultado | Intervalo de confianza 95 % |
|---|---:|---:|
| Elementos que permanecen visibles (menos de la mitad enmascarados) | 1,95 % (117/6.009) | 1,50–2,43 % |
| Textos sin datos personales que reciben una máscara falsa | 7,1 % (28/392) | 4,8–9,8 % |
| F1 estricto (span y etiqueta), 15 etiquetas | 0,933 | 0,925–0,940 |

Comparativa en el mismo conjunto de prueba, puntuando cada modelo solo en las etiquetas que está destinado a encontrar y v8 en los mismos ítems:

| Modelo | Fuga del propio modelo | Fuga de v8, mismos ítems | Nombres filtrados (v8: 0,09 %) | Textos limpios con máscara falsa (v8: 7,1 %) |
|---|---:|---:|---:|---:|
| newmean-ai/pii-large | 10,1 % | 1,8 % | 8,3 % | 16,1 % |
| LocalDoc v4.1 | 12,1 % | 1,9 % | 10,3 % | 7,4 % |
| pii_mbert_az | 18,7 % | 0,9 % | 18,8 % | 27,8 % |
| gliner_multi_pii-v1 | 23,5 % | 1,8 % | 5,4 % | 32,9 % |
| LocalDoc v3 | 29,1 % | 1,9 % | 21,4 % | 49,2 % |
| OpenMed privacy-filter v2 | 34,6 % | 1,9 % | 32,8 % | 74,7 % |
| openai/privacy-filter | 41,7 % | 2,0 % | 40,3 % | 15,3 % |

En el benchmark propio de LocalDoc, v8 presenta menos fugas que LocalDoc v4.1 (1,57 % frente a 8,20 %), pero enmascara más mensajes limpios (17,3 % frente a 11,4 %). La model card advierte de que el test y las reglas de etiquetado son propios del autor, y de que GLiNER, OpenMed y OpenAI no declaran azerbaiyano entre sus idiomas.

Pruebas de escritura inusual sobre 1.622 textos de desarrollo (3.953 elementos de 17 tipos cubiertos por LocalDoc):

| Escritura | Fuga de v8 | Fuga de LocalDoc v4.1 | Textos limpios con máscara falsa (v8) |
|---|---:|---:|---:|
| Tal cual | 1,7 % | 26,0 % | 7,9 % |
| Letras ASCII (ə → e, ş → s) | 3,1 % | 27,2 % | 9,8 % |
| Letras cirílicas similares | 3,2 % | 34,4 % | 7,5 % |
| Letras intercambiadas | 3,3 % | 27,8 % | 9,9 % |
| Todo en mayúsculas | 3,7 % | 38,8 % | 22,9 % |
| Todo en minúsculas | 9,5 % | 26,0 % | 6,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 278 millones de parámetros en precisión completa el modelo requiere del orden de 1 GB de memoria para los pesos (el repositorio safetensors ocupa 1,1 GB), aunque el autor no publica cifras de memoria.
- GPU recomendadas: no disponibles; no se documenta un hardware de referencia. Por tamaño, se espera que pueda ejecutarse en una GPU de consumo actual (RTX 4090, RTX 3090, RTX 4060 en adelante), aunque esta afirmación no está respaldada por datos del autor.
- Opciones de despliegue: el autor recomienda clonar su repositorio de GitHub y ejecutar `python -m src.pii_train.api` con `torch==2.5.1`, `transformers==5.16.1`, `tokenizers==0.23.1`, `safetensors==0.8.0`, `huggingface_hub==1.29.0` y `numpy==2.3.5`. También se puede cargar con `transformers` (pipeline), aunque sin la capa de reglas.
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fuga en el conjunto de prueba del autor | Textos limpios con máscara falsa | Licencia |
|---|---|---|---|---|---|
| `kazimammad/azerbaijani-pii-v8` | 278,25 M | No disponible | 1,95 % | 7,1 % | CC BY 4.0 |
| `newmean-ai/pii-large` | No disponible | No disponible | 10,1 % | 16,1 % | No disponible |
| `LocalDoc v4.1` | No disponible | No disponible | 12,1 % | 7,4 % | CC BY 4.0 (según ficha) |
| `pii_mbert_az` | No disponible | No disponible | 18,7 % | 27,8 % | No disponible |
| `gliner_multi_pii-v1` | No disponible | No disponible | 23,5 % | 32,9 % | No disponible |
| `openai/privacy-filter` | No disponible | No disponible | 41,7 % | 15,3 % | No disponible |

Los datos de fuga y precisión de los modelos competidores proceden del informe de comparación del autor y miden, en cada caso, la actuación del modelo en su propio dominio de etiquetas sobre el mismo conjunto. Los tamaños, contextos y licencias de los competidores no aparecen en la información proporcionada. No se dispone de comparativas con modelos de la misma tarea en azerbaiyano fuera de las facilitadas por el autor.

## Limitaciones y advertencias

- Aproximadamente el 2 % de los elementos de PII permanecen visibles en el test general, y hasta el 4,9 % en mensajes cortos de chat de la model card. El enmascarado no constituye prueba de anonimización suficiente para material sensible: requiere revisión humana.
- El texto todo en minúsculas aumenta las fugas (9,5 % frente a 1,7 % en textos de desarrollo), sobre todo en nombres de calles y ciudades. El texto todo en mayúsculas provoca más máscaras falsas (22,9 %).
- Se fallan más números de edificios y códigos postales. Los códigos de pedido y producto a veces se etiquetan erróneamente como números fiscales o de identidad.
- Solo cubre azerbaiyano escrito. No se ha probado texto escaneado (OCR) y no existe etiqueta para organizaciones.
- Las etiquetas del conjunto de evaluación proceden de anotadores basados en LLM y no fueron revisadas por humanos; el conjunto de prueba y sus reglas de etiquetado son del propio autor.
- El pipeline estándar de `transformers` no aplica los umbrales ni las reglas de la capa post-procesado con la que se obtuvieron los resultados; no fue evaluado de forma independiente.
- Licencia CC BY 4.0: se exige atribución (crédito a Kazim Mammadli). El modelo base es MIT (Microsoft Corporation). LocalDoc no respalda este modelo.
- El modelo contiene en la fase de entrenamiento párrafos públicos con nombres y algunos datos de contacto previamente publicados en la web. Solo etiqueta tokens, no genera contenido.
- Escasa trazabilidad de uso: 53 descargas y 1 like en la fecha de los metadatos, lo que sugiere poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kazimammad/azerbaijani-pii-v8
- Demo interactiva (Spaces): https://huggingface.co/spaces/kazimammad/azerbaijani-pii
- Código y capa de reglas: https://github.com/KazimMammadli/azerbaijani-pii
- Model card extendida: https://github.com/KazimMammadli/azerbaijani-pii/blob/main/MODEL_CARD.md
- Informe de prueba: https://github.com/KazimMammadli/azerbaijani-pii/blob/main/reports/17_oog_test5.md
- Informe de comparativa: https://github.com/KazimMammadli/azerbaijani-pii/blob/main/reports/18_model_comparison.md
- Aviso de fuentes: https://github.com/KazimMammadli/azerbaijani-pii/blob/main/NOTICE
- Conjunto de datos: https://huggingface.co/datasets/LocalDoc/pii_ner_azerbaijani_extended
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
