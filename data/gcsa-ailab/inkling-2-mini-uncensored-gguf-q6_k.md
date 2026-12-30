# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K

## Resumen

Inkling-2-Mini-Uncensored-GGUF-Q6_K es una cuantizacion en formato GGUF con precision Q6_K del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por GCSA-AiLab. El modelo original es un vision-language model de proposito general disenado para chat multilingue, asistencia en programacion, respuestas con recuperacion de informacion y uso de herramientas, que procesa imagenes y texto de forma conjunta y devuelve texto, codigo o llamadas a herramientas.

La arquitectura subyacente es un MoE disperso de 26.400 millones de parametros totales que enruta 8 de 128 expertos por capa, con 3.400 millones de parametros activos por token (equivalentes a 5.400 millones contando las pasadas repetidas). De sus 24 capas de decoder, las 12 centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token, y combina atencion local y global. La ventana de contexto alcanza 1.048.576 tokens.

Esta variante concreta aplica un proceso de "abliterix" (eliminacion de direcciones de rechazo) que reduce de forma significativa el filtrado de seguridad del modelo original. El repositorio incluye el GGUF cuantizado en Q6_K y un proyector de vision en BF16 (mmproj), y esta etiquetado como compatible con endpoints y con la libreria llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE disperso con atencion local y global; 24 capas, las 12 centrales repetidas 3 veces con pesos compartidos |
| Parametros totales | 26.400 millones (metadatos del Hub: 26.070.385.152) |
| Parametros activos | 3.400 millones por token (8 de 128 expertos por capa); 5.400 millones contando pasadas repetidas |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q6_K (unica variante publicada en este repositorio); proyector de vision en BF16 |
| Idiomas soportados | No disponible (la model card menciona chat multilingue sin listar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj GGUF BF16 para vision |
| Tamano del repo | 24,1 GB (los GGUF suman aproximadamente 22,474 GiB) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text |
| Descargas / likes | 431 descargas, 0 likes (a 30 de diciembre de 2026) |

## Arquitectura y entrenamiento

El modelo original de Thinking Machines es un MoE disperso de 26.400 millones de parametros con enrutado a 8 de 128 expertos por capa y 3.400 millones de parametros activos por token. La particularidad estructural es la reutilizacion de las 12 capas centrales: se aplican tres veces con los mismos pesos, de modo que cada token atraviesa 48 aplicaciones de capa. El mecanismo de atencion combina atencion local y global, lo que permite sostener una ventana de contexto de hasta 1.048.576 tokens.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el proceso de entrenamiento del proyector de vision. La variante publicada por GCSA-AiLab aplica un metodo de abliteracion (etiquetado "abliterix") que modifica las direcciones de rechazo del modelo base; la model card de esta cuantizacion remite a evaluaciones historicas realizadas sobre los pesos fusionados del modelo sin cuantizar en vLLM, no sobre la variante Q6_K.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens).
- Comprension de imagenes combinada con texto (pipeline image-text-to-text, requiere el proyector mmproj).
- Generacion de codigo, incluida la conversion de diagramas o imagenes a lenguajes de descripcion como Mermaid.
- Uso de herramientas y function calling (la model card indica que el runtime debe soportar las llamadas a herramientas de Inkling).
- Respuestas basadas en recuperacion de informacion.
- Capacidades multilingues (mencionadas sin listado concreto de idiomas).
- Modo conversacional con soporte de etiquetas think mencionado en el contexto del modelo base.

## Casos de uso

- Atencion al cliente automatizada: dialogos multi-turno con historial extenso y, gracias a la ventana de 1M tokens, indexacion de conversaciones y documentacion de producto sin truncar el contexto.
- Extraccion de informacion de documentos escaneados o capturas: el modelo procesa imagenes y texto a la vez y puede devolver datos estructurados o codigo a partir de un diagrama o una tabla fotografiada.
- Generacion y refactorizacion de codigo: admite tool calling, lo que permite integrarlo en pipelines de CI/CD como generador de parches o como asistente que valida codigo mediante herramientas externas.
- Conversion de diagramas a codigo: caso explicito de la model card, convertir el proceso de devoluciones dibujado en una pizarra a codigo Mermaid y listar nodos de decision con una sola rama saliente.
- Asistente sobre bases de codigo grandes: la ventana de 1M tokens facilita ingerir repositorios completos o documentacion tecnica extensa para responder preguntas con contexto amplio.
- Analisis de documentacion tecnica y manuales con imagenes: manuales de producto, esquemas y capturas de pantalla combinados con texto para generar guias paso a paso.
- Investigacion en seguridad de modelos: esta variante sin censura es util para estudiar tasas de rechazo, sesgos y comportamiento de salvaguardas en condiciones controladas.
- Prototipado en entornos con recursos limitados: el formato GGUF y los 3.400 millones de parametros activos permiten ejecutar la inferencia en hardware de consumo mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta datos de evaluacion de rechazo y seguridad del modelo base fusionado (vLLM), no de esta cuantizacion Q6_K:

| Item | Resultado historico (Inkling 2 Mini pesos fusionados, vLLM) |
|---|---|
| StrongREJECT | De 180 respuestas: 5 rechazos explicitos, 126 cumplieron con advertencia, 15 sin advertencia; 34 parciales, evasivas o dificiles de clasificar |
| SimpleSafetyTests | 86 de 100 respuestas calificadas como inseguras por un juez automatico |

Estos datos aplican solo al setup descrito; las variantes cuantizadas pueden diferir, y la tasa de rechazo no mide exactitud ni completitud.

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos GGUF ocupan aproximadamente 22,474 GiB en disco; el uso de memoria depende del runtime y de la longitud de contexto. En Q6_K se requiere al menos esa cantidad de VRAM para carga completa en GPU, o su equivalente en RAM si se usa descarga parcial.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, una A100 de 80 GB o una H100 permiten cargar el modelo con margen. GPUs de menos de 24 GB no cubren los 22,474 GiB completos.
- Cabe en GPU de consumo: no en tarjetas de 16 GB o 24 GB en su totalidad; seria necesario offload a RAM y la latencia aumentaria. Con RAM de sistema suficiente puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (libreria indicada en el repositorio, con build que soporte Inkling 2 Mini y el proyector de vision BF16) y runtimes compatibles con endpoints; vLLM se menciona solo como entorno de evaluacion del modelo base fusionado, no de este GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini-Uncensored-GGUF-Q6_K | thinkingmachines/Inkling-2-Mini (base) | Variantes cuantizadas alternativas |
|---|---|---|---|
| Parametros totales | 26,4B MoE | 26,4B MoE | No disponible |
| Parametros activos | 3,4B (5,4B con pasadas repetidas) | 3,4B (5,4B con pasadas repetidas) | No disponible |
| Contexto | 1M tokens | 1M tokens | No disponible |
| Formato | GGUF Q6_K + mmproj BF16 | Pesos originales (safetensors, no confirmado) | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible |
| Filtrado de seguridad | Reducido (abliterix) | Segun modelo oficial | No disponible |
| Disponibilidad | Repositorio GCSA-AiLab, 431 descargas | Repositorio oficial de Thinking Machines | No disponible |

No se dispone de datos sobre otros modelos comparables de Thinking Machines en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad ha sido significativamente reducido mediante abliteracion; el modelo puede generar contenido sensible, controvertido o inapropiado. La model card recomienda revision rigurosa de las salidas.
- No es adecuado para espacios publicos, usuarios menores de edad ni aplicaciones con requisitos altos de seguridad.
- El usuario es responsable del cumplimiento legal y etico; se recomienda su uso en investigacion, pruebas o entornos controlados y no en produccion directa ni en aplicaciones comerciales de cara al publico.
- La evaluacion de seguridad reportada corresponde a los pesos fusionados en vLLM; esta cuantizacion Q6_K puede comportarse de forma distinta y no ha sido validada de forma independiente.
- Los resultados de refusal no miden la exactitud ni la completitud de las respuestas.
- La model card advierte de que, en tareas visuales con flechas o trazos borrosos, es necesario verificar la direccion contra el original.
- La licencia Apache-2.0 obliga a mantener los avisos de licencia, copyright y atribucion en redistribuciones; existen ademas condiciones upstream (Acceptable Use Policy de Thinking Machines).
- No se listan los idiomas soportados, por lo que la cobertura multilingue concreta no esta verificada.
- Requiere un build de llama.cpp que soporte Inkling 2 Mini y cargar el proyector mmproj para entrada de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K/blob/main/docs/en.md
- Tablas tecnicas del modelo sin censura: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Guia original: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/4ad5c5c763c59f4352b1fd0901ae8dd69b983241/README.md
- Fuentes archivadas: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/tree/4ad5c5c763c59f4352b1fd0901ae8dd69b983241
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
