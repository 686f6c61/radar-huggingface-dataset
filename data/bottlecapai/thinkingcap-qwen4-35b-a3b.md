# bottlecapai/ThinkingCap-Qwen4-35B-A3B

## Resumen

ThinkingCap-Qwen4-35B-A3B es un ajuste fino (finetune) del modelo Qwen4-35B-A3B del equipo Qwen, desarrollado por bottlecapai. Su objetivo no es mejorar la precision bruta del modelo base, sino reducir de forma sustancial la verbosidad del razonamiento: el modelo genera menos tokens de "thinking" manteniendo un nivel de acierto muy cercano al original. Segun la model card, recorta los tokens de salida un 29% de media (entre un 19% y un 47% segun el benchmark) y conserva una precision media del 76,7% frente al 77,9% del modelo base.

El modelo es multimodal (pipeline image-text-to-text), esta construido sobre una arquitectura MoE de tipo qwen4_moe con 35B parametros totales y 3B activos, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en el coste de inferencia de los modelos con modo de razonamiento: reducir tokens de salida sin degradar la calidad se traduce directamente en menor latencia y menor factura de computo en tareas agenticas y de razonamiento complejo.

El repositorio ocupa 113,7 GB y los metadatos del Hub indican 56.823.261.843 parametros en los pesos completos (los 35B del nombre corresponden a la denominacion comercial del modelo base, no al recuento total de pesos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 35B segun denominacion; 56.823.261.843 segun metadatos del Hub |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, con capacidad multimodal de entrada de imagen y texto. El ajuste realizado por bottlecapai se orienta a la eficiencia de tokens en el modo de razonamiento (etiquetas think), es decir, a que el modelo llegue a la respuesta con cadenas de pensamiento mas cortas sin perder acierto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste. La model card unicamente documenta la relacion con el modelo base (`base_model_relation: finetune`) y los resultados de eficiencia y precision frente a ese base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) optimizado para brevedad.
- Comprension de imagen y texto (pipeline image-text-to-text): el modelo acepta imagenes como entrada.
- Razonamiento de multiples pasos y tareas agenticas, segun la model card.
- Razonamiento cientifico y de conocimiento avanzado (evaluado en GPQA-Diamond).
- Razonamiento visual sobre escenas del mundo real (evaluado en RealWorldQA).
- Ajuste de esfuerzo de razonamiento: la model card muestra curvas de precision frente a tokens de salida para distintos niveles de esfuerzo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes autonomos con muchos pasos: al reducir entre un 19% y un 47% los tokens de pensamiento, el coste acumulado de una cadena larga de decisiones baja de forma directa, lo que hace viable mantener bucles agenticos mas largos con el mismo presupuesto.
- Razonamiento cientifico asistido: el modelo mantiene 84,22 puntos en GPQA-Diamond frente a 86,99 del base, suficiente para tareas de apoyo a investigacion donde prima el coste por consulta.
- Analisis de imagenes en produccion: al ser image-text-to-text y conservar 82,14 en RealWorldQA (frente a 82,88 del base), sirve para describir, clasificar o responder preguntas sobre imagenes con menos tokens de salida.
- Atencion al cliente con razonamiento interno: el modo de pensamiento recortado reduce la latencia percibida en conversaciones multi-turno sin renunciar a la calidad de respuesta del modelo base.
- Evaluacion y generacion de codigo en pipelines de CI/CD: el modelo base es de proposito general y el finetune preserva su precision; la reduccion de tokens abarata ejecuciones repetidas sobre repositorios.
- Sistemas de documentacion tecnica con imagenes: diagramas, capturas de pantalla o figuras tecnicas pueden procesarse junto a texto con un coste de salida menor que el modelo original.
- Despliegue con presupuesto de tokens limitado: escenarios donde el proveedor factura por token de salida encuentran en este finetune un ahorro medio del 29% con una perdida media de 1,2 puntos de precision.

## Benchmarks y rendimiento

Datos publicados en la model card (precision y tokens de salida medios, modelo base frente a ThinkingCap):

| Benchmark | Precision base | Precision ThinkingCap | Tokens base | Tokens ThinkingCap | Reduccion |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 +/- 1,10 | 84,22 +/- 1,59 | 7.617 | 4.009 | -47,4% |
| RealWorldQA | 82,88 +/- 0,63 | 82,14 +/- 0,53 | 826 | no disponible | no disponible |
| Media global | 77,9% | 76,7% | no disponible | no disponible | -29% (rango 19%-47%) |

La model card no incluye el resto de benchmarks individuales de la tabla resumen; solo se detallan GPQA-Diamond y RealWorldQA, ademas de las cifras agregadas de precision media y reduccion media de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un MoE de 35B totales con 3B activos en safetensors bf16 requiere del orden de 70 GB de pesos, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; con 3B parametros activos seria candidato a cuantizacion, pero no hay datos publicados.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados del Hub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La reduccion de tokens de salida (29% de media) implica una mejora proporcional en coste y latencia de generacion, pero no se publican medidas absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | 76,7% (media propia) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 77,9% (media propia) | no disponible en esta ficha | Hugging Face |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Qwen4-35B-A3B, que es el punto de referencia directo: mismo tamano y arquitectura, con 1,2 puntos mas de precision media pero un 29% mas de tokens de salida de media.

## Limitaciones y advertencias

- La precision media baja de 77,9% a 76,7%: el ahorro de tokens tiene un coste medible en calidad, y en GPQA-Diamond la caida es de 2,77 puntos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; al reducirse la cadena de pensamiento, conviene validar en dominios sensibles.
- Longitud de contexto e idiomas soportados: no disponibles, lo que impide confirmar el comportamiento en contextos largos o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse antes de desplegar.
- El repositorio ocupa 113,7 GB, un tamano considerable para almacenamiento y transferencia.
- No se documentan cuantizaciones oficiales ni recetas de despliegue, por lo que la puesta en produccion requiere validacion propia.
- Los datos de la model card proceden del autor del modelo; no hay evaluaciones independientes publicadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog post del autor: https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/
- Web de BottleCap AI: https://www.bottlecapai.com/
