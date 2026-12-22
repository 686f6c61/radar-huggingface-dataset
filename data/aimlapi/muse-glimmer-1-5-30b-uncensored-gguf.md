# aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer 1.5 30B de meta-models, publicada por aimlapi. Se trata de un derivado "abliterated": el autor ha aplicado una edición de la dirección de rechazo (refusal-direction edit) directamente sobre los pesos, de modo que el modelo deja de mostrar las negativas aprendidas durante el ajuste de alineación. El resultado es un modelo conversacional de tipo image-text-to-text que acepta texto e imágenes como entrada.

El repositorio ofrece 18 variantes de cuantización, desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), además de un LoRA independiente (8,62 MB) que aplica la edición sobre un GGUF estándar y dos proyectores de visión (BF16 y F16, 3,85 GB cada uno). Los archivos están pensados para llama.cpp y para endpoints compatibles con la API de OpenAI. Con 142.486 descargas y 111 likes, es una de las publicaciones de referencia dentro de la categoría de modelos "uncensored" de gran tamaño.

La relevancia actual del modelo radica en que permite ejecutar un modelo de 27.854.794.240 parámetros con capacidades de visión en hardware de consumo mediante cuantizaciones agresivas, manteniendo una fidelidad declarada del 94,0 % en top-1 respecto al BF16 original con Q4_K_M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la información disponible) |
| Parámetros totales | 27.854.794.240 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, más variantes RCO y GSQ-RCO (IQ3_S_RCO, IQ2_XXS_RL, IQ2_XXS_RM, IQ2_XXS_RXS, IQ2_XXS_S) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF; proyectores de visión en GGUF BF16 y F16 |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura del modelo base Muse-Glimmer 1.5 30B en la información disponible. Los metadatos del Hub indican que se trata de un modelo multimodal con pipeline image-text-to-text y que el modelo base es `meta-models/Muse-Glimmer-1.5-30B`. La cuantización se ha realizado con el formato GGUF de llama.cpp, empleando imatrix (el tag `imatrix` aparece en los metadatos del repositorio), lo que indica que las tablas de cuantización se calibraron con una matriz de importancia en lugar de usar cuantización uniforme.

La modificación "uncensored" consiste en una edición de la dirección de rechazo integrada en los pesos, aplicada mediante un LoRA de 8,62 MB que el autor distribuye por separado para quienes quieran aplicar el cambio a un GGUF estándar. Las variantes RCO y GSQ-RCO incorporan además el "LoRA 1.1" según la model card, y el autor publica mediciones en A100 de fidelidad (top-1 y divergencia KL) frente al modelo original para texto y código. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Comprensión de imágenes: el pipeline es image-text-to-text y se distribuyen proyectores de visión BF16 y F16 de 3,85 GB para habilitar la entrada visual.
- Ejecución local mediante llama.cpp y compatibilidad con endpoints estilo OpenAI (`endpoints_compatible`).
- Comportamiento sin rechazos: la edición de la dirección de rechazo elimina las negativas aprendidas en la alineación, lo que permite respuestas a peticiones que el modelo base rechazaría.
- Capacidades de código: la model card incluye métricas específicas de fidelidad en código (Code top-1 y Code KL) frente al BF16 original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en los metadatos.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de un modelo de 27.854 M de parámetros al eliminar la dirección de rechazo, comparando las variantes RCO y GSQ-RCO con el BF16 original mediante las métricas de top-1 y KL publicadas.
- Evaluación de cuantizaciones extremas: las 18 variantes permiten medir el compromiso entre tamaño (de 7,96 GB a 29,61 GB) y fidelidad (del 75,6 % al 95,7 % de top-1), útil para decidir qué cuantización desplegar en un presupuesto de VRAM concreto.
- Despliegue local con visión en una sola GPU de consumo: con Q4_K_M (16,94 GB) más el proyector de visión (3,85 GB) el modelo cabe en GPUs de 24 GB, lo que habilita tareas de descripción de imágenes y preguntas sobre documentos escaneados sin depender de la nube.
- Generación de código en entornos con requisitos de contenido laxos: las variantes con métricas de código publicadas (Code top-1 del 88,4 % en RCO · IQ2_XXS_RL) permiten usar el modelo como asistente de programación local donde el modelo base aplicaría filtros de contenido.
- Servicio de API compatible con OpenAI: el tag `endpoints_compatible` y la existencia de una API gestionada del propio autor permiten sustituir un endpoint de chat completions por este modelo sin reescribir el cliente.
- Análisis de documentos con imágenes en pipelines de llama.cpp: la combinación de GGUF + mmproj permite procesar capturas, diagramas o páginas escaneadas junto con texto en una única llamada, integrándose en herramientas de línea de comandos o servidores locales.
- Fine-tuning ligero sobre la edición: el LoRA de 8,62 MB distribuido aparte permite reproducir o ajustar la edición de rechazo sobre otros GGUF del mismo modelo base sin volver a cuantizar los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al BF16 original y velocidades de generación medidas con `llama-bench` en una H100 de 80 GB:

| Archivo | Tamaño | Top-1 agreement | Tok/s (H100) |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7 % | 73,6 |
| Q6_K | 22,87 GB | 95,7 % | 78,2 |
| Q5_K_M | 19,81 GB | 95,2 % | 80,6 |
| Q4_K_M | 16,94 GB | 94,0 % | 91,9 |
| IQ4_XS | 15,22 GB | 93,9 % | 110,1 |
| Q3_K_M | 13,68 GB | 90,3 % | 98,9 |
| IQ3_S | 12,52 GB | 91,6 % | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1 % | 88,8 |
| Q2_K | 10,69 GB | 86,0 % | 119,8 |
| RCO · IQ3_S_RCO | 10,65 GB | 90,0 % | 90,8 |
| IQ2_M | 9,85 GB | 85,6 % | 89,6 |
| RCO · IQ2_XXS_RL | 9,80 GB | 88,5 % | 90,3 |
| IQ2_S | 9,13 GB | 82,6 % | 91,3 |
| IQ2_XS | 8,71 GB | 80,6 % | 94,4 |
| RCO · IQ2_XXS_RM | 8,70 GB | 84,8 % | 94,1 |
| IQ2_XXS | 7,96 GB | 75,6 % | 102,4 |
| GSQ-RCO · IQ2_XXS_S | 7,95 GB | 80,7 % | 96,2 |
| RCO · IQ2_XXS_RXS | 7,46 GB | 76,9 % | 98,6 |

Mediciones adicionales en A100 para las variantes RCO y GSQ-RCO (LoRA 1.1 integrado), con fidelidad separada para texto y código:

| Archivo | Tamaño | Text top-1 | Text KL | Code top-1 | Code KL |
|---|---:|---:|---:|---:|---:|
| RCO · IQ2_XXS_RXS | 7,46 GB | 76,882 % | 0,463859 | 79,399 % | 0,433517 |
| GSQ-RCO · IQ2_XXS_S | 7,95 GB | 80,663 % | 0,330077 | 81,953 % | 0,326984 |
| RCO · IQ2_XXS_RM | 8,70 GB | 84,806 % | 0,197388 | 85,264 % | 0,220786 |
| RCO · IQ2_XXS_RL | 9,80 GB | 88,526 % | 0,122957 | 88,404 % | no disponible (dato truncado en la fuente) |

La model card advierte que estas cifras se incluyeron con la publicación y no se han vuelto a ejecutar.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 7,46 GB (RCO · IQ2_XXS_RXS) y 29,61 GB (Q8_0). Para Q4_K_M, la opción recomendada por el autor, se necesitan 16,94 GB.
- Proyector de visión adicional: 3,85 GB por proyector (BF16 o F16), que se suma al peso del modelo si se procesan imágenes. El autor indica usar BF16 en CUDA o F16 con `--no-mmproj-offload` en CPU.
- GPU recomendadas: H100 de 80 GB para las mediciones de referencia del autor; las variantes de 7 a 17 GB caben en GPUs de consumo de 12 a 24 GB (por ejemplo, RTX 4090 de 24 GB con Q4_K_M más proyector, o RTX 3090 de 24 GB).
- Cabe en GPU de consumo: sí, con cuantizaciones de Q4_K_M o inferiores; las variantes IQ2 e IQ3 permiten incluso GPUs de 12 GB si se renuncia al proyector de visión.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con la API de OpenAI mediante `endpoints_compatible`, y la API gestionada del autor en aimlapi.com. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: medidos con `llama-bench` en una H100 de 80 GB, entre 73,6 tok/s (Q8_0) y 119,8 tok/s (Q2_K). No hay mediciones publicadas para GPUs de consumo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otros modelos de 30B ni con otras cuantizaciones de Muse-Glimmer 1.5. Como referencia interna, la comparativa natural es entre las propias variantes del repositorio:

| Variante | Tamaño | Top-1 agreement | Licencia |
|---|---:|---:|---|
| Q8_0 | 29,61 GB | 95,7 % | Apache-2.0 |
| Q4_K_M | 16,94 GB | 94,0 % | Apache-2.0 |
| IQ3_S | 12,52 GB | 91,6 % | Apache-2.0 |
| RCO · IQ2_XXS_RL | 9,80 GB | 88,5 % | Apache-2.0 |
| IQ2_XXS | 7,96 GB | 75,6 % | Apache-2.0 |

## Limitaciones y advertencias

- Modelo "abliterated": la edición de la dirección de rechazo elimina los mecanismos de negativa del modelo base, por lo que puede producir contenido que el modelo original rechazaría. Esto implica riesgos legales y de seguridad si se despliega sin filtros adicionales.
- La edición puede degradar la calidad general: las métricas de fidelidad (top-1 y KL) miden la proximidad al BF16 original, pero no garantizan que el comportamiento alineado se preserve en tareas sensibles.
- Las cuantizaciones agresivas (IQ2_XXS, IQ2_XS, IQ2_S) presentan una caída notable de fidelidad: IQ2_XXS baja al 75,6 % de top-1, lo que se traduce en degradación perceptible de la calidad.
- La model card indica que es un "first experimental build" y que las cifras de rendimiento no se han vuelto a ejecutar; conviene validar el comportamiento antes de usarlo en producción.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento multilingüe sin evaluarlo.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas o documentos extensos sin verificarla.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- El repositorio ocupa 240,4 GB en total; descargar todas las variantes es inviable en la mayoría de entornos, por lo que hay que seleccionar un único archivo y verificar su SHA-256.
- La información sobre tool calling, agentes y modo de razonamiento no está disponible; no se debe asumir su soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checksums SHA-256: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/main/SHA256SUMS
- Mediciones GSQ-RCO en A100: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/main/gsq-results.json
- API gestionada del autor: https://aimlapi.com/uncensored-ai
- Web del autor: https://aimlapi.com/
- Catálogo de modelos del autor: https://aimlapi.com/models
- Documentación de la API: https://docs.aimlapi.com/
- Organización en GitHub: https://github.com/aimlapi/
