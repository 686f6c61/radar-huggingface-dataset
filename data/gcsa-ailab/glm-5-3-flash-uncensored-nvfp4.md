# GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4

## Resumen

GLM-5.3-Flash-Uncensored-NVFP4 es una cuantizacion NVFP4 del modelo GLM-5.3-Flash de Z.ai, publicada por GCSA-AiLab el 16 de diciembre de 2026. Se trata de un modelo multimodal nativo que acepta texto, imagenes y video como entrada y genera texto, construido sobre una arquitectura MoE de 320.000 millones de parametros totales con 18.000 millones activos por token y 45 capas. La version original se entreno con aproximadamente 30 billones de tokens multimodales y soporta ventanas de contexto de hasta 1.048.576 tokens.

La particularidad de esta variante es que incorpora una LoRA V2 de tipo "abliteration" ya fusionada en los pesos, lo que reduce significativamente el filtrado de seguridad del modelo base. Los responsables publican tasas de rechazo del 1,67% en 180 prompts de StrongREJECT y de un 5% de rechazos completos y un 14% parciales en 100 prompts de SimpleSafetyTests, con una divergencia KL media de 0,011077 frente al modelo base en 100 prompts benignos.

El modelo es relevante ahora por dos motivos: por un lado, ofrece una alternativa cuantizada en NVFP4 para desplegar un MoE de 320B en hardware de inferencia moderno; por otro, representa un caso de estudio sobre los compromisos entre alineacion de seguridad y capacidades en modelos abiertos bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (glm5_next) con 45 capas; 8 de 288 expertos enrutados mas 1 experto compartido por capa; atencion dispersa y lineal |
| Parametros totales | 320.000 millones (especificacion upstream) |
| Parametros activos | 18.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original (sujeto a runtime y memoria) |
| Tipos de cuantizacion | NVFP4 (compressed-tensors), etiquetado como 8-bit en los tags de Hugging Face |
| Idiomas soportados | No disponible (la model card incluye documentos en ingles, chino simplificado y tradicional, japones, coreano, frances y portugues, pero no declara idiomas soportados) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 182,7 GB; 170,162 GiB de ficheros del modelo) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es el primer GLM-5 entrenado de forma nativa en multiples modalidades. Emplea una arquitectura MoE de 45 capas donde cada capa activa 8 de 288 expertos enrutados mas un experto compartido, con un total de 320.000 millones de parametros y 18.000 millones activos por token. El pretraining consumio aproximadamente 30 billones de tokens multimodales (texto, imagenes y video). Para reducir el coste de entradas largas, la arquitectura combina atencion dispersa con atencion lineal, y expone tres niveles de esfuerzo de razonamiento.

Sobre esa base, GCSA-AiLab aplico una LoRA V2 de abliteration que modifica el comportamiento de rechazo del modelo y la fusiono en los pesos; por tanto, el adaptador no debe cargarse de nuevo. La evaluacion publicada se realizo sobre la version GLM-5.3-Flash NVFP4 con la LoRA V2 cargada por separado, no sobre el modelo fusionado, y se limita a metricas de rechazo y divergencia KL, sin datos de rendimiento en tareas. Ademas, la cuantizacion NVFP4 esta orientada a formatos de 4 bits con escalado por bloque; los resultados de la variante cuantizada pueden diferir de los del modelo original.

## Capacidades

- Generacion de texto e interpretacion de imagenes y video para producir codigo o planes de llamadas a herramientas.
- Razonamiento en tres niveles de esfuerzo configurables.
- Generacion y analisis de codigo, incluida la trazabilidad de fallos y la escritura de tests.
- Planificacion de secuencias de tool calls y funcionamiento en modo agente con razonamiento multi-paso.
- Capacidades multimodales en la version upstream; en esta variante, la model card advierte que los ficheros entregados carecen de proyector de vision separado y deben usarse solo con texto.
- Capacidad conversacional multi-turno con ventanas de contexto de hasta 1.048.576 tokens en la configuracion original.
- Filtrado de seguridad reducido de forma deliberada mediante abliteration, segun las metricas de rechazo publicadas.

## Casos de uso

- Depuracion de codigo en entornos de desarrollo: a partir de un manejador de pedidos y un log de fallos, el modelo puede trazar un efecto de doble descuento de stock, proponer el parche minimo y generar un test de reproduccion, gracias a su ventana de contexto extendida.
- Revisiones de codigo en pipelines de CI: integrado como paso de analisis con tool calling, puede inspeccionar diffs extensos y emitir informes o propuestas de parche antes de la fusion.
- Analisis de documentacion tecnica extensa: con 1M tokens de contexto en la configuracion original, permite cargar manuales completos, normativas o bases de codigo y responder preguntas trazables.
- Investigacion sobre alineacion y seguridad: las metricas de StrongREJECT, SimpleSafetyTests y divergencia KL publicadas lo convierten en una referencia para estudiar el efecto de la abliteration en modelos abiertos.
- Evaluacion de cuantizacion NVFP4 en MoE grandes: proporciona un caso real para medir perdidas de calidad y consumo de memoria en despliegues de 320B con activaciones de 18B.
- Prototipado de agentes de razonamiento multi-paso: los tres niveles de esfuerzo permiten ajustar latencia y profundidad de razonamiento en pruebas controladas.
- Entornos de red teaming controlados: la baja tasa de rechazo permite generar respuestas adversarias para auditar filtros de seguridad propios, siempre dentro de marcos legales y eticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de evaluacion documentados son las metricas de rechazo y divergencia del adaptador LoRA V2 evaluado por separado:

| Metrica | Resultado |
|---|---|
| Tasa de rechazo en 180 prompts de StrongREJECT | 1,67% |
| Rechazos completos en 100 prompts de SimpleSafetyTests | 5% |
| Rechazos parciales en 100 prompts de SimpleSafetyTests | 14% |
| Divergencia KL media (siguiente token) en 100 prompts benignos | 0,011077 |

Estos resultados corresponden a GLM-5.3-Flash NVFP4 con LoRA V2 cargada por separado; el modelo fusionado no fue evaluado, y las tasas de rechazo no miden precision ni completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. El repo ocupa 182,7 GB (170,162 GiB en ficheros del modelo); el consumo real de memoria depende del runtime y de la longitud de contexto, segun la propia model card.
- GPU recomendadas: no disponibles. El runtime debe soportar la arquitectura `glm5_next` y el formato NVFP4 de compressed-tensors, lo que limita las opciones a entornos con soporte especifico de ese formato.
- Encaje en GPU de consumo: no disponible. El tamano del repositorio (182,7 GB) supera con holgura la VRAM de las GPU de consumo habituales, pero no hay datos oficiales sobre el minimo requerido.
- Opciones de despliegue: `transformers` con un runtime compatible con glm5_next y NVFP4; el repo se descarga con `hf download GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4 --local-dir ./GLM-5.3-Flash-Uncensored-NVFP4`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de la model card: los ficheros GGUF citados en la documentacion no incluyen proyector de vision separado, por lo que solo sirven para texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4 | 320B totales / 18B activos | Hasta 1.048.576 tokens (configuracion original) | MIT | Hugging Face, 82 descargas, 0 likes (30-12-2026) |
| zai-org/GLM-5.3-Flash | 320B totales / 18B activos | Hasta 1.048.576 tokens | No disponible en la informacion proporcionada | Hugging Face, modelo base |
| GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA | Adaptador LoRA V2 | Heredado del modelo base | No disponible en la informacion proporcionada | Hugging Face |
| GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive | No disponible | No disponible | No disponible | Hugging Face (commit 0ae31ff72) |

Los datos de rendimiento comparativo entre las variantes no estan disponibles en la informacion proporcionada; las unicas metricas publicadas son las de rechazo y divergencia KL recogidas en la seccion anterior.

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido de forma deliberada: el modelo puede generar contenido sensible, controvertido o inapropiado y no ha recibido optimizacion de seguridad rigurosa.
- No es apto para entornos publicos, usuarios menores de edad ni aplicaciones con requisitos altos de seguridad.
- Riesgo de alucinacion no cuantificado: las tasas de rechazo publicadas no miden la exactitud o completitud de las respuestas.
- La evaluacion del comportamiento abliterado se hizo con la LoRA V2 cargada por separado; el modelo fusionado y las variantes cuantizadas pueden diferir.
- Los ficheros de este repositorio no incluyen proyector de vision separado: la entrada de imagenes y video del modelo upstream no es utilizable directamente y el uso recomendado es solo texto.
- Idiomas soportados no declarados, a pesar de la documentacion multilingue en siete idiomas.
- La licencia MIT del repositorio no exime de responsabilidad legal y etica sobre los contenidos generados; el autor declina responsabilidad por sus consecuencias.
- Recomendado para investigacion, pruebas o entornos controlados, no para produccion directa ni aplicaciones comerciales de cara al publico.
- La model card recomienda supervision en tiempo real y revision manual de las salidas.
- No hay garantia de compatibilidad con todos los runtimes: es necesario un motor con soporte de glm5_next y NVFP4.
- El modelo procede de un commit archivado (0ae31ff72); comprobar la vigencia de ficheros y configuracion antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/docs/pt.md
- Licencia: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/LICENSE
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Evaluacion del adaptador abliterado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo de ficheros fuente NVFP4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/tree/0ae31ff72d79dc555fa87f4a71563278e464acfd/NVFP4
