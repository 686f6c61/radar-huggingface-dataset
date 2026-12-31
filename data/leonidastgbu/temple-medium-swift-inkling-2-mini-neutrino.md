# LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Neutrino

## Resumen

Temple-Medium-Swift-Inkling-2-Mini-Neutrino es un finetune cuantizado del modelo Temple-Medium-Swift-Inkling-2-Mini-Complete, publicado por el usuario LeonidasTGBU en Hugging Face el 28 de diciembre de 2026. La variante se denomina SuperTern-v3.5 y aplica una cuantizacion en 8 bits basada en VQ 4D con transformada de Hadamard de 128 elementos (etiquetada como vq4d-256) combinada con GPTQ, reduciendo el artefacto de 14,63 GB a 7,94 GB (factor 1,84x) sin degradar la salida codiciosa en BF16.

El modelo pesa 14.252.208.981 parametros segun los metadatos del Hub, lo que lo situa en la franja de los 14 mil millones, y declara una pipeline image-text-to-text, por lo que aparentemente admite entrada multimodal de imagen y texto. Su relevancia inmediata es practica: comprime un modelo de este tamano hasta el punto de ejecutarse en una unica RTX 3090 con 7,50 GiB de VRAM y un tiempo de carga de 2,35 segundos.

La informacion publicada por el autor se centra en la cuantizacion y en una comparativa de rendimiento frente a la variante anterior (SuperTern-v2), no en la arquitectura interna, los datos de entrenamiento o los idiomas soportados, que no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe la arquitectura subyacente; el pipeline declarado es image-text-to-text) |
| Parametros totales | 14.252.208.981 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits; esquema propietario SuperTern-v3.5: VQ 4D con Hadamard-128 (vq4d-256) + GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del repositorio: tamano total del repo de 22,7 GB, artefacto cuantizado de 7,94 GB, 53 descargas y 1 like en el momento de la consulta. Fecha de creacion: 2026-12-28. Modelo base: LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Complete.

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura del transformer base, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco documenta el procedimiento de destilacion o finetune aplicado sobre el modelo base Temple-Medium-Swift-Inkling-2-Mini-Complete.

La innovacion documentada reside en la capa de compresion de pesos: SuperTern-v3.5 combina una cuantizacion vectorial en cuatro dimensiones con transformada de Hadamard de 128 elementos (etiqueta vq4d-256) y cuantizacion GPTQ en 8 bits. El autor reporta que el resultado ocupa 7,94 GB, frente a los 14,63 GB de SuperTern-v2, y que la generacion codiciosa reproduce caracter por caracter la salida en BF16, es decir, sin deriva medible en modo greedy.

## Capacidades

- Generacion de texto y razonamiento: la model card reporta resultados en ARC-Challenge (58,02%) y GPQA-Diamond (38,89%), ambos benchmarks de razonamiento y conocimiento cientifico.
- Tool calling / function calling: el autor reporta 40/40 (100%) en BFCL Tool Calling, con paridad exacta respecto a la variante anterior.
- Capacidades multimodales: el pipeline declarado en el Hub es image-text-to-text, lo que sugiere soporte de entrada de imagen junto a texto, aunque la model card no describe el alcance de dicha capacidad.
- Control de la coherencia y la abstención: la evaluacion interna Coherency v2 obtiene 50/64 (78,1%), con 87,5% en reasoning_sanity y 100% en epistemic_abstention.
- Fidelidad de cuantizacion: coincidencia literal con la salida BF16 en generacion codiciosa (BF16 Greedy Smoke).
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 14B en una unica GPU de consumo: con 7,50 GiB de VRAM y 2,35 s de carga en una RTX 3090, el modelo permite servir inferencia local de un modelo de 14 mil millones de parametros en estaciones de trabajo con una sola tarjeta.
- Agentes con llamadas a herramientas: el 100% reportado en BFCL Tool Calling lo hace apto para orquestar funciones externas en flujos de automatizacion, con la salvedad de que no se detalla la longitud de contexto disponible.
- Evaluacion de pipelines multimodales: el pipeline image-text-to-text permite prototipar tareas de pregunta-respuesta sobre imagenes, aunque la model card no especifica el dominio de vision cubierto.
- Razonamiento cientifico asistido: el 38,89% en GPQA-Diamond (77/198) indica utilidad como asistente en preguntas de nivel posgrado, mas como apoyo que como sustituto de verificacion experta.
- Entornos con memoria limitada: la reduccion de 14,63 GB a 7,94 GB facilita ejecutar el modelo en contenedores o nodos con cuotas de VRAM estrictas, manteniendo la salida greedy identica a BF16.
- Abstención controlada en produccion: el 100% en epistemic_abstention de la evaluacion Coherency v2 es relevante para asistentes que deben declinar responder cuando no tienen informacion suficiente.
- Experimentacion academica reproducible: al publicarse bajo Apache 2.0 y con safetensors compatibles con transformers, sirve como base para estudios de compresion de pesos y comparativas de cuantizacion.

## Benchmarks y rendimiento

La model card incluye una comparativa verificada entre SuperTern-v2 y SuperTern-v3.5. No se han publicado resultados frente a otros modelos de la categoria en la informacion disponible.

| Benchmark / metrica | SuperTern-v2 | SuperTern-v3.5 | Delta |
|---|---:|---:|---|
| Tamano del artefacto | 14,63 GB | 7,94 GB | 1,84x menor |
| ARC-Challenge | 52,90% | 58,02% | +5,12 pp |
| GPQA-Diamond | 38,38% (76/198) | 38,89% (77/198) | +0,51 pp |
| BFCL Tool Calling | 40/40 (100%) | 40/40 (100%) | paridad exacta |
| Coherency v2 | 48/64 | 50/64 (78,1%) | +2 aciertos |
| BF16 Greedy Smoke | no disponible | coincidencia literal con BF16 | sin deriva |

Datos adicionales reportados para v3.5: reasoning_sanity 87,5% (igual que BF16) y epistemic_abstention 100% (+33,3 pp frente a v2). VRAM declarada: 7,50 GiB en 1x RTX 3090, con 2,35 s de carga.

## Requisitos de hardware

- VRAM estimada: 7,50 GiB para el artefacto cuantizado de 7,94 GB en una RTX 3090, segun el autor.
- GPU recomendadas: la model card cita explicitamente 1x RTX 3090; para el modelo base en BF16 (14,63 GB de artefacto) haria falta una GPU de 24 GB o superior, como RTX 4090, A5000, L40S o A100.
- GPU de consumo: si, cabe en una RTX 3090 en la variante v3.5; no se documenta el comportamiento en tarjetas de 8-12 GB.
- Opciones de despliegue: el Hub declara la libreria transformers y el formato safetensors. La model card no menciona vLLM, llama.cpp, Ollama ni TGI, y el esquema VQ 4D propietario probablemente exige el codigo del autor para cargar los pesos.
- Latencia y throughput: no disponible, salvo el tiempo de carga de 2,35 s reportado para la RTX 3090.

## Comparativa con modelos similares

La model card solo compara con la variante anterior del mismo proyecto, SuperTern-v2. No se dispone de comparativas con otros modelos de 14B en la informacion proporcionada.

| Modelo | Parametros | Contexto | Estado del artefacto | Tool calling | Licencia |
|---|---|---|---|---|---|
| Temple-Medium-Swift-Inkling-2-Mini-Neutrino (v3.5) | 14.252.208.981 | no disponible | 7,94 GB, 7,50 GiB VRAM | 40/40 BFCL | Apache 2.0 |
| Temple-Medium-Swift-Inkling-2-Mini (SuperTern-v2) | no disponible | no disponible | 14,63 GB | 40/40 BFCL | Apache 2.0 |
| Temple-Medium-Swift-Inkling-2-Mini-Complete (base) | no disponible | no disponible | no disponible (referencia BF16) | no disponible | no disponible |

La comparativa con alternativas externas de la misma categoria queda como no disponible, ya que no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Datos de entrenamiento y arquitectura ausentes: sin informacion sobre el corpus, el proceso de alineacion o los idiomas, no es posible evaluar sesgos heredados ni la cobertura linguistica.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el 100% de epistemic_abstention corresponde a una evaluacion interna de 64 casos y no sustituye a una evaluacion de dominio.
- Resultados con muestra pequena: GPQA-Diamond sobre 198 preguntas y Coherency v2 sobre 64 casos implican intervalos de confianza amplios; el delta de +0,51 pp en GPQA equivale a una sola pregunta.
- Sin verificacion independiente: todas las cifras provienen del autor del modelo y no se citan evaluaciones de terceros.
- Contexto desconocido: al no publicarse la longitud de contexto, no se debe asumir soporte para conversaciones o documentos largos.
- Dependencia de codigo propietario: el esquema vq4d-256 con Hadamard-128 puede requerir implementacion personalizada para cargar los safetensors; conviene verificar la compatibilidad con transformers antes de integrarlo.
- Licencia: Apache 2.0 permite uso comercial, pero no se detallan restricciones o condiciones adicionales del modelo base ni de los datos de entrenamiento.
- Multimodalidad sin documentar: el pipeline image-text-to-text esta declarado en el Hub, pero la model card no describe el entrenamiento ni el rendimiento en tareas de vision, por lo que su utilidad real en ese ambito no esta validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Neutrino
- Modelo base: https://huggingface.co/LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Complete
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
