# chenxuan520/MusicRec-Audio-CF-v2

## Resumen

MusicRec-Audio-CF-v2 es un motor de recuperación y recomendación musical multimodal desarrollado por el usuario chenxuan520. Se distribuye como un conjunto de artefactos (pesos del modelo, bibliotecas de vectores cuantizados y metadatos del catálogo) en lugar de un modelo de lenguaje convencional, y su pipeline en Hugging Face es `feature-extraction`. El modelo subyacente, `MusicUnifiedRecNetV2`, tiene 30,78 M de parámetros y se entrenó en una GPU Colab L4.

El sistema combina espectrogramas Log-Mel de 30 segundos, codificación temporal VGGish, semántica de letras mediante BGE y un grafo de coocurrencia de 2,38 millones de listas de reproducción. El resultado se exporta a una biblioteca vectorial Int8 en formato propietario `MAUD01` pensada para búsqueda en milisegundos desde Go, sin coste de API de LLM. La versión v2 amplía el catálogo a 343.890 canciones (230.589 en chino, 6,06 veces más que v1) y admite codificación zero-shot de canciones nuevas a partir de 30 segundos de audio.

Es relevante para equipos que necesitan un recomendador musical autoalojado y de bajo coste, con soporte específico para música en chino y capacidad de cold start para canciones fuera del catálogo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red multimodal de recomendación (`MusicUnifiedRecNetV2`): Log-Mel + VGGish temporal + embeddings de letras BGE + grafo de coocurrencia de listas |
| Parametros totales | 30.777.061 (30,78 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; entrada de audio de 30 s) |
| Tipos de cuantizacion | Int8 (bibliotecas vectoriales `music_audio_v2_int8.bin` y `music_cf_v2_int8.bin`); pesos del modelo en FP16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, FP16), bibliotecas vectoriales binarias propietarias `MAUD01` Int8 (`.bin`), metadatos en `json.gz` |

## Arquitectura y entrenamiento

`MusicUnifiedRecNetV2` es un codificador multimodal de 30,78 M de parámetros que proyecta tres modalidades a un espacio vectorial común de 256 dimensiones: audio (espectrograma Log-Mel de 30 s procesado con un codificador temporal tipo VGGish), texto de letras (embeddings semánticos BGE) y señales de comportamiento (grafo de coocurrencia de 2,38 millones de listas de reproducción). El entrenamiento emplea aprendizaje contrastivo, según las etiquetas del repositorio, y produce un vector fusionado (`z_fused`) que se usa tanto para recuperación como para recomendación.

El sistema se entrenó en una GPU Colab L4. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovación principal es la exportación a una biblioteca vectorial Int8 propietaria (`MAUD01`) con una pérdida media de similitud coseno de 2,89e-5 frente a FP16, lo que permite búsqueda exacta aproximada en milisegundos desde Go con un coste de inferencia nulo en API de LLM.

## Capacidades

- Extracción de embeddings multimodales de audio, letras y señales colaborativas en un espacio común de 256 dimensiones.
- Recomendación musical basada en similitud vectorial sobre un catálogo de 343.890 canciones.
- Codificación zero-shot de canciones nuevas a partir de 30 segundos de audio, sin necesidad de reentrenar.
- Filtrado colaborativo mediante la biblioteca de coocurrencia de listas de reproducción.
- Búsqueda y recuperación en milisegundos con la biblioteca Int8 (`MAUD01`) desde Go.
- Soporte específico para música en chino (230.589 canciones) y cobertura multilingüe zh/en.
- Clasificación de etiquetas musicales: 74 dimensiones con Macro ROC-AUC de 0,762 en prueba ciega.
- No es un modelo generativo: no produce texto, código ni razonamiento conversacional.

## Casos de uso

- Recomendación musical en producción: el sistema sirve recomendaciones personalizadas consultando la biblioteca vectorial Int8 en ~50-80 ms de extremo a extremo, sin coste de API de LLM, lo que lo hace adecuado para servicios de streaming con presupuesto de infraestructura ajustado.
- Cold start de canciones nuevas: al incorporar un tema recién publicado, basta con codificar 30 segundos de audio con el modelo FP16 para obtener su vector y recuperar vecinos similares; los resultados de la prueba ciega (Recall@20 de 15,03 % en un conjunto aislado de 9,6k canciones) respaldan este flujo.
- Búsqueda por similitud musical: dado un fragmento de audio, recuperar canciones del catálogo con características acústicas y de letra parecidas, útil en herramientas de descubrimiento musical.
- Sistemas de recomendación basados en listas de reproducción: la biblioteca de coocurrencia (`music_cf_v2_int8.bin`) permite construir recomendaciones colaborativas a partir de listas existentes, con mejoras del 43,5 % frente a filtrado colaborativo puro en la prueba externa.
- Clasificación y etiquetado automático de catálogo: usar las 256 dimensiones del embedding y las 74 etiquetas para etiquetar automáticamente música nueva en pipelines de ingesta.
- Integración en servicios escritos en Go: el formato `MAUD01` está diseñado para búsqueda de milisegundos desde Go, lo que permite incrustar el recomendador en backend sin dependencias de Python en producción.
- Análisis de audiencia y segmentación: agrupar canciones por similitud vectorial para construir clusters temáticos o playlists curadas automáticamente.

## Benchmarks y rendimiento

| Prueba | Metrica | Resultado |
|---|---|---|
| Listas de reproducción estándar (S16k, 3.395 grupos) | Recall@20 | 8,74 % (+190 % frente a v1) |
| Listas de reproducción estándar (S16k) | Recall@50 | 13,04 % |
| Listas de reproducción estándar (S16k) | HitRate@20 | 28,45 % |
| Listas de reproducción estándar (S16k) | NDCG@20 | 0,0766 |
| Listas de reproducción reales externas (chino) | Recall@20 | 20,35 % |
| Listas de reproducción reales externas (chino) | Recall@50 | 35,77 % |
| Listas de reproducción reales externas (chino) | HitRate@20 | 61,11 % |
| Cold start zero-shot (9,6k canciones aisladas) | Recall@20 / Recall@50 | 15,03 % / 25,40 % |
| Clasificación de etiquetas (74 dimensiones) | Macro ROC-AUC | 0,762 (Raw VGGish: 0,706) |
| Consistencia FP16 vs Int8 | Error coseno medio | 2,89e-5 |

No se han publicado resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM para inferencia: los pesos FP16 ocupan 58,8 MiB; la inferencia de codificación de audio de 30 s requiere una GPU con al menos 2-4 GB de VRAM, aunque no se especifica un mínimo oficial.
- GPU recomendadas: el modelo se entrenó en una Colab L4; para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4060 o superiores; también funciona en CPU para codificación puntual.
- Bibliotecas vectoriales: las dos bibliotecas Int8 ocupan 85,3 MiB cada una (170,6 MiB en total) y se cargan en RAM, no en VRAM.
- Opciones de despliegue: el sistema está pensado para búsqueda desde Go con el formato `MAUD01`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo). Los scripts de entrenamiento y exportación están en `colab/` y `tools/`.
- Latencia y throughput: ~50-80 ms de extremo a extremo para la búsqueda en la biblioteca Int8; no se reportan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MusicRec-Audio-CF-v2 | 30,78 M | Audio 30 s + letras + CF | Recall@20 8,74 % (S16k); 20,35 % (externo) | MIT | Hugging Face |
| Raw VGGish (baseline audio) | No disponible | Audio 30 s | Macro ROC-AUC 0,706 | No disponible | No disponible |
| Filtrado colaborativo puro (baseline) | No disponible | Coocurrencia de listas | Recall@20 inferior en 43,5 % al sistema híbrido | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros con la misma arquitectura multimodal de recomendación musical en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un LLM: no genera texto, código ni razonamiento; cualquier expectativa de uso conversacional es incorrecta.
- El catálogo está sesgado hacia música en chino (230.589 de 343.890 canciones), por lo que la cobertura y calidad en otros idiomas es menor.
- El Recall@20 en el conjunto estándar S16k es bajo (8,74 %), lo que indica que la recuperación exacta de canciones relevantes en listas grandes sigue siendo limitada.
- Riesgo de recomendaciones poco diversas: la similitud vectorial puede concentrar resultados en un vecindario estrecho; no se documentan mecanismos de diversificación.
- La licencia MIT permite uso comercial, pero el catálogo de metadatos y las bibliotecas vectoriales derivan de datos de terceros (listas de reproducción y audio) cuya licencia no se detalla; conviene revisar los derechos antes de uso comercial.
- El formato `MAUD01` es propietario y solo está documentado para Go; la interoperabilidad con otros stacks requiere trabajo adicional.
- No se especifican mecanismos de mitigación de sesgos ni evaluación de fairness.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y se creó en diciembre de 2026, por lo que no hay evidencia de uso en producción ni comunidad de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/chenxuan520/MusicRec-Audio-CF-v2
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
