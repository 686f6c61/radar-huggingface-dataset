# HighLeap/Agnes-3.1-Pro

## Resumen

Agnes 3.1 Pro es un modelo multimodal de mezcla de expertos (MoE) publicado por HighLeap bajo el identificador `HighLeap/Agnes-3.1-Pro`. Combina un modelo de lenguaje de aproximadamente 147.000 millones de parametros con unos 8.300 millones activados por token, una tabla de embeddings de n-gramas de 51.000 millones de parametros que reside en memoria host durante la inferencia y un codificador de vision de 0,45.000 millones de parametros, lo que suma unos 198.000 millones de parametros totales.

El modelo resuelve tareas de razonamiento cientifico, generacion de codigo agentico, trabajo con documentos de oficina, comprension visual y generacion 3D, con soporte nativo de llamadas a herramientas y un modo de razonamiento con esfuerzo seleccionable. Su rasgo tecnico mas destacable es una ventana de contexto configurada de 1.000.000 de tokens, obtenida mediante YaRN con factor 4 sobre una ventana base de 262.144 tokens, y un diseno de profundidad en bucle que reaplica capas intermedias sin anadir parametros.

Es relevante ahora porque plantea un patron poco comun en la familia MoE: atencion hibrida de atencion lineal y atencion dispersa con indice, un presupuesto de 2.048 tokens por consulta, y una tabla de n-gramas de gran tamano fuera de la GPU. La ficha se redacta a partir de la informacion disponible en el Hub y la model card, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos multimodal con atencion hibrida lineal / dispersa y profundidad en bucle (56 capas de decodificador de texto) |
| Parametros totales | ~198.131.639.251 (unos 198.000 millones) |
| Parametros activos | ~8.300 millones por token |
| Longitud de contexto | 1.000.000 tokens (YaRN, factor 4 sobre ventana base de 262.144) |
| Tipos de cuantizacion | No disponible (la publicacion solo distribuye pesos BF16) |
| Idiomas soportados | Ingles y chino |
| Licencia | other (enlazada en LICENSE del repositorio) |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

Datos adicionales de arquitectura: 512 expertos enrutados por bloque MoE con top-10 y un experto compartido; flujo residual con 4 hyper-connections de mezcla aprendida; tabla de embeddings de n-gramas de 20.000.000 entradas (bigramas y trigramas) de 51.000 millones de parametros alimentando una capa temprana; codificador de vision de 27 capas, dimension oculta 1152, parche 16 y fusion espacial 2; vocabulario de 248.320 tokens (248.044 BPE mas tokens especiales); salida solo de texto.

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con dos innovaciones estructurales descritas en la model card. La primera es el diseno de profundidad en bucle: un grupo de capas intermedias se aplica mas de una vez por token con una actualizacion residual amortiguada, de modo que se profundiza el computo sin anadir parametros; el bucle esta plegado en el propio checkpoint, por lo que cualquier runtime que cargue el modelo de 56 capas lo ejecuta sin cambios y cada pasada mantiene su propio estado de cache. La segunda es la atencion hibrida organizada en grupos de cuatro capas: tres capas de atencion lineal con estado recurrente de tamano constante y una capa de atencion dispersa con un indice que selecciona un presupuesto de 2.048 tokens por consulta.

En cuanto a entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon RLHF o DPO. La model card si indica que hubo un entrenamiento dedicado en 3D que incluyo trayectorias completas de tarea (comprension visual, generacion de codigo, ejecucion de herramientas, verificacion de render y autocorreccion), lo que explica la mejora declarada en estructura geometrica, proporcion y composicion espacial. Los pesos publicados son en BF16.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento de esfuerzo seleccionable (`xhigh`, `medium`, `low`) y etiquetas think en el flujo de respuesta.
- Generacion de codigo agentico, con evaluacion propia en DeepSWE 1.1 y Terminal-Bench 4.1.
- Razonamiento cientifico y de conocimiento avanzado, evaluado en GPQA-Diamond y HLE-Diamond.
- Comprension visual de imagenes y fotogramas de video mediante los procesadores incluidos, con pipeline `image-text-to-text`.
- Entrada de hasta 1.000.000 tokens de contexto, adecuada para documentos extensos y conversaciones de muchos turnos.
- Llamadas a herramientas nativas (tool calling) y flujos de varios pasos.
- Generacion 3D: produce piezas que se ejecutan en tiempo real en el navegador a partir de una descripcion en lenguaje natural, y puede manejar herramientas de modelado profesionales con un harness, comparando renders con fotos de referencia.
- Trabajo con documentos de oficina, evaluado en OfficeQA Pro v2.
- Capacidades multilingues limitadas a ingles y chino.
- Salida exclusivamente de texto.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de 1.000.000 de tokens, con llamadas a herramientas para consultar pedidos o cuentas en sistemas internos.
- Agentes de codigo en produccion: el modelo soporta tool calling nativo y puede integrarse en pipelines de CI/CD para revisar cambios, ejecutar pruebas y corregir fallos de forma iterativa.
- Analisis de documentacion tecnica extensa: ingestas de informes, patentes o manuales que superan con holgura la ventana de 128.000 tokens de la mayoria de alternativas, con razonamiento posterior sobre el contenido.
- Automatizacion de tareas de oficina: extraccion y sintesis de tablas y documentos (el modelo reporta 64,44 en OfficeQA Pro v2) para generar resumenes y borradores.
- Generacion 3D asistida: produccion de objetos y escenas tridimensionales a partir de descripciones textuales, con verificacion del render y ajuste iterativo de proporciones y detalles.
- Inspeccion visual de video e imagen: analisis de fotogramas para control de calidad, catalogacion o extraccion de informacion estructurada en flujos donde el texto y la imagen llegan mezclados.
- Asistente de investigacion cientifica: preguntas de nivel experto con busqueda de evidencia en corpus largos y verificacion cruzada mediante herramientas.
- Agentes de automatizacion de escritorio o terminal: si bien su puntuacion en Terminal-Bench 4.1 es la mas baja del grupo comparado, puede actuar como planificador dentro de un harness que ejecute comandos.

## Benchmarks y rendimiento

Resultados reportados en la model card. Las puntuaciones de Agnes 3.1 Pro son evaluacion interna del autor; las del resto de modelos provienen de sus publicaciones oficiales y leaderboards publicos. Los porcentajes mas altos por fila aparecen en negrita en la model card; aqui se reproduce la tabla tal cual.

| Benchmark | Agnes 3.1 Pro | Kimi K3.1 Pro | MiniMax M4 | DeepSeek V4.1 Flash | GPT-6.3 Astra | Claude Opus 5.5 | Rank |
|:--|--:|--:|--:|--:|--:|--:|:-:|
| DeepSWE 1.1 | 79,6 | 75,5 | — | — | — | 74,2 | 1 / 3 |
| OfficeQA Pro v2 | 64,44 | 64,4 | 50 | 48 | — | 62,2 | 1 / 5 |
| GPQA-Diamond | 94,42 | 94,2 | 91 | 92,2 | 96,6 | 94,1 | 2 / 6 |
| τ³-Banking | 54,2 | 59,8 | — | 47,1 | 52,6 | 55,0 | 3 / 5 |
| AA-Omniscience v1.1 · Non-hallucination rate | 50,4 | 58,2 | 57,4 | 37,7 | 33,3 | 48,5 | 3 / 6 |
| AA-Omniscience v1.1 · Accuracy | 52,3 | 47,3 | 41,3 | 41,7 | 66,0 | 66,3 | 3 / 6 |
| HLE-Diamond | 40,7 | 39,4 | 43,7 | 33,1 | 73,9 | 67,9 | 4 / 6 |
| Terminal-Bench 4.1 | 50,8 | 68,2 | 56,6 | 61,1 | 66,2 | 66,4 | 6 / 6 |

Notas de evaluacion de la propia model card: τ³-Banking usa Pass@1 oficial de Mercor; la puntuacion de 53,8 de MiniMax M4 no pudo verificarse en ese leaderboard y no se cuenta; AA-Omniscience v1.1 se calcula sobre el split Public 300, con tasa de no alucinacion igual a 100% menos tasa de alucinacion; las herramientas y configuraciones de grading difieren entre proveedores, por lo que los rangos son solo comparacion de puntuaciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con ~198.000 millones de parametros en BF16, los pesos ocupan alrededor de 396 GB, coherente con el tamano del repositorio (396,3 GB). Cualquier despliegue en precision completa exige un nodo multi-GPU de gran memoria; la tabla de n-gramas de 51.000 millones de parametros se mantiene en memoria host segun la model card.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamano, el modelo requiere agregados de memoria de centro de datos (clase H100/H200/B200 o A100 de 80 GB en configuracion multi-GPU); no es viable en GPUs de consumo en BF16.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090 u equivalentes) en BF16. No se han publicado cuantizaciones (GGUF, AWQ, FP8) que permitan reducir el requisito.
- Opciones de despliegue: el repositorio usa la libreria `transformers` con codigo personalizado (`custom_code`) y procesadores de imagen y video. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la pila de servicio debe soportar la ruta de tabla de n-gramas en memoria host y el diseno de profundidad en bucle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Se comparan las alternativas que aparecen en la tabla de benchmarks de la model card, por ser los modelos de la misma categoria agentica y de contexto largo.

| Modelo | Parametros | Contexto | Licencia | DeepSWE 1.1 | GPQA-Diamond | Terminal-Bench 4.1 | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Agnes 3.1 Pro | ~198.000 M (activos ~8.300 M) | 1.000.000 | other | 79,6 | 94,42 | 50,8 | Pesos en HF (0 descargas, 0 likes) |
| Kimi K3.1 Pro | No disponible | No disponible | No disponible | 75,5 | 94,2 | 68,2 | No disponible en la informacion |
| MiniMax M4 | No disponible | No disponible | No disponible | No disponible | 91 | 56,6 | No disponible en la informacion |
| DeepSeek V4.1 Flash | No disponible | No disponible | No disponible | No disponible | 92,2 | 61,1 | No disponible en la informacion |
| GPT-6.3 Astra | No disponible | No disponible | No disponible | No disponible | 96,6 | 66,2 | No disponible en la informacion |
| Claude Opus 5.5 | No disponible | No disponible | No disponible | 74,2 | 94,1 | 66,4 | No disponible en la informacion |

Agnes 3.1 Pro lidera en DeepSWE 1.1 y OfficeQA Pro v2 del subconjunto comparado, queda segundo en GPQA-Diamond y tercero en τ³-Banking y en las dos metricas de AA-Omniscience v1.1, y ultimo en Terminal-Bench 4.1. Para el resto de modelos no hay datos de parametros, contexto ni licencia en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Dos limitaciones relacionadas con el sesgo son la cobertura linguistica (solo ingles y chino) y el uso de una tabla de n-gramas de gran tamano, que puede reforzar patrones frecuentes.
- Riesgo de alulucinacion: la tasa de no alucinacion reportada en AA-Omniscience v1.1 es del 50,4%, por debajo de Kimi K3.1 Pro (58,2%) y MiniMax M4 (57,4%); conviene verificar salidas factuales.
- Idiomas: solo ingles y chino; no hay soporte ni evaluacion en castellano.
- Licencia: aparece como `other` con un fichero LICENSE enlazado. Las condiciones de uso comercial no estan detalladas en la informacion disponible y deben revisarse antes de cualquier despliegue productivo.
- Rendimiento variable segun tarea: el modelo es competitivo en generacion de codigo y documentos, pero queda ultimo en Terminal-Bench 4.1 y en la parte baja en HLE-Diamond, por lo que no es adecuado como agente autonomo en entornos de terminal sin supervision.
- Requisitos de memoria muy altos: ~396 GB en BF16 sin cuantizaciones publicadas, lo que limita el despliegue a infraestructura de centro de datos.
- Escasez de atribucion: 0 descargas y 0 likes en el Hub en el momento de la consulta, y las puntuaciones de Agnes 3.1 Pro son evaluacion interna del autor, no verificadas por terceros.
- Metodologia de comparacion heterogenea: las herramientas y el grading difieren entre proveedores, segun reconoce la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/HighLeap/Agnes-3.1-Pro
- Licencia: https://huggingface.co/HighLeap/Agnes-3.1-Pro/blob/main/LICENSE
- Model card en chino: https://huggingface.co/HighLeap/Agnes-3.1-Pro/blob/main/README_zh.md
- Puntuaciones en JSON: https://huggingface.co/HighLeap/Agnes-3.1-Pro/blob/main/assets/benchmarks.json
- Puntuaciones en CSV: https://huggingface.co/HighLeap/Agnes-3.1-Pro/blob/main/assets/benchmarks.csv
- Grafico comparativo de benchmarks: https://huggingface.co/HighLeap/Agnes-3.1-Pro/blob/main/assets/agnes-3.1-pro_benchmarks.png
