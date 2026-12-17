# Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k-json

## Resumen

Meno MTP 16K es un modelo auxiliar de predicción multi-token (MTP, *multi-token prediction*) desarrollado por Meno-NSU como ajuste fino de `google/gemma-4-26B-A4B-it-assistant`. No es un modelo generativo completo: actúa como *drafter* especulativo que propone hasta cinco tokens por paso, que el modelo principal Gemma 4 26B A4B IT verifica con su vocabulario completo. Su propósito es acelerar la inferencia de Gemma 4 en dos tareas concretas en ruso: preguntas y respuestas sobre documentos con contexto recuperado (RAG) y extracción de grafos de conocimiento con salida JSON estructurada.

El ajuste se realizó sobre el asistente original de Google, sustituyendo su vocabulario de borrador por uno de 16.384 tokens que cubre tanto texto ruso como campos y separadores JSON habituales. Según el autor, el checkpoint logra entre 1,80× y 2,21× de aceleración en QA documental (de 1 a 16 peticiones concurrentes) y 2,79× en pasajes procesados por minuto en extracción de grafos, respecto a Gemma 4 sin asistente.

El modelo es relevante para despliegues de Gemma 4 en producción que necesiten reducir latencia y coste por token en cargas de trabajo estructuradas y en ruso, sin cambiar el modelo verificador ni la calidad de las respuestas verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asistente de decodificación especulativa multi-token (MTP) sobre Gemma 4; arquitectura interna no detallada en la información disponible |
| Parametros totales | 419.711.236 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica si el asistente es MoE) |
| Longitud de contexto | No disponible (el vocabulario de borrador es de 16.384 tokens; no es la ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un asistente de predicción multi-token que propone hasta cinco tokens por paso de decodificación; Gemma 4 26B A4B IT valida cada propuesta con su vocabulario completo. El vocabulario del borrador tiene 16.384 entradas y está diseñado para cubrir texto ruso junto con campos y separadores JSON frecuentes, de modo que el mismo checkpoint sirva para QA documental y para extracción estructurada. El autor indica que debe usarse el mismo checkpoint y vocabulario para ambas tareas, y que el cargador incluido en el repositorio activa la proyección de 16K.

El ajuste fino se realizó sobre `google/gemma-4-26B-A4B-it-assistant` con datos de QA sobre documentos en ruso. En una prueba con vocabulario de borrador fijo, el ajuste fino elevó el rendimiento entre un 5,6 % y un 10,3 % en las tres cargas evaluadas. El autor señala que, con el mismo vocabulario consciente de JSON, los pesos originales de Google y los de Meno tuvieron tiempos de generación similares sobre 1.024 prompts idénticos, lo que atribuye a que la elección de tokens de borrador fue el factor más determinante en la extracción de grafos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Predicción multi-token especulativa: propone hasta cinco tokens por paso para que Gemma 4 los verifique.
- Aceleración de QA documental en ruso con pasajes recuperados en el prompt (RAG).
- Extracción de entidades y relaciones para grafos de conocimiento con salida JSON compacta.
- Soporte de salida estructurada JSON mediante un vocabulario de borrador que incluye campos y separadores.
- Integración con el ecosistema `transformers` y con el cargador incluido en el repositorio (`serving/README.md`).
- Capacidad multilingüe limitada al ruso según los metadatos del modelo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Aceleración de pipelines RAG en ruso: el asistente se acopla a Gemma 4 26B A4B IT para reducir la latencia de generación de respuestas con pasajes recuperados, con incrementos medidos de 1,80× a 2,21× según concurrencia.
- Extracción de grafos de conocimiento desde documentos universitarios: el extractor RAGU procesa entidades, las valida, extrae relaciones y las valida en etapas encadenadas, alcanzando 26,32 pasajes por minuto frente a 9,45 sin asistente.
- Servicio de atención al usuario con salida JSON: el vocabulario de borrador cubre campos y separadores JSON, lo que permite generar respuestas estructuradas verificadas por el modelo principal.
- Procesamiento por lotes de corpus documentales: con 16 peticiones concurrentes el sistema mantiene 1.079,1 tokens por segundo de salida total, adecuado para indexación y anonimización masiva.
- Generación de informes estructurados a partir de fuentes recuperadas: útil en entornos donde se exige formato JSON estricto y baja latencia.
- Evaluación de técnicas de decodificación especulativa: el repositorio incluye comparativas con MTP de Google, DFlash, DSpark, EAGLE y decodificación n-gram, útil como referencia para investigación en aceleración de inferencia.
- Despliegue en entornos con GPU única: al ser un asistente pequeño (419,7 M de parámetros) sobre un modelo verificador de 26B, permite mejorar el throughput sin duplicar el coste de memoria del modelo principal.

## Benchmarks y rendimiento

QA documental en ruso (144 preguntas, tokens de salida totales por segundo, incluyendo procesamiento de prompt):

| Peticiones concurrentes | Gemma solo | Meno MTP 16K | Aceleración |
|---:|---:|---:|---:|
| 1 | 110,6 | 244,8 | 2,21× |
| 8 | 405,6 | 774,1 | 1,91× |
| 16 | 600,9 | 1.079,1 | 1,80× |

Extracción de grafos de conocimiento (256 pasajes, 16 lotes):

| Métrica | Gemma solo | Meno MTP 16K |
|---|---:|---:|
| Pasajes por minuto (JSON compacto) | 9,45 | 26,32 |
| Tiempo para 256 pasajes | 1.625,9 s | 583,5 s |
| Validaciones de entidades truncadas | 26 | 25 |

Con espaciado permitido en JSON, el rendimiento subió a 34,23 pasajes por minuto y las validaciones truncadas bajaron de 25 a 0, aunque las relaciones de afiliación recuperadas cayeron de 52 a 49 de 97 comprobadas. El autor advierte de que estas pruebas de velocidad no establecen igualdad de calidad de respuesta ni de precisión del grafo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el asistente: no disponible con precisión; con 419,7 M de parámetros en safetensors y un repositorio de 0,9 GB, el asistente ocupa menos de 1 GB en precisión de almacenamiento, más la proyección de vocabulario de 16K.
- El requisito dominante es el del modelo verificador Gemma 4 26B A4B IT, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponible; las mediciones del autor se realizaron en una GPU no especificada.
- Cabe en GPU de consumo junto al modelo principal solo si este se cuantiza; no hay datos para confirmarlo.
- Opciones de despliegue: `transformers` con el cargador incluido en `serving/README.md`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 244,8 tokens por segundo con una petición concurrente y 1.079,1 con 16, según las tablas del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meno MTP 16K (este) | 419,7 M | No disponible | 1,80×–2,21× en QA; 2,79× en grafos | Apache 2.0 | Hugging Face |
| Google Gemma 4 MTP 16K (asistente original con vocabulario restringido) | No disponible | No disponible | Referencia base en las comparativas del autor | Apache 2.0 (según modelo base) | Hugging Face |
| EAGLE-3 / EAGLE-4 inspirado (pilotos del autor) | No disponible | No disponible | Comparado en el gráfico de chat; EAGLE-4 oficial fuera del experimento | No disponible | No disponible |
| DFlash / DSpark (drafters comparados) | No disponible | No disponible | Comparados en el gráfico de chat | No disponible | No disponible |

El autor indica que, con el mismo vocabulario consciente de JSON, los pesos originales de Google y los de Meno tuvieron tiempos de generación similares en 1.024 prompts idénticos, por lo que la ventaja principal de este checkpoint es el vocabulario de borrador adaptado al ruso y a JSON, no los pesos en sí.

## Limitaciones y advertencias

- El modelo solo está ajustado y etiquetado para ruso; su uso en otros idiomas no está validado.
- No es un modelo generativo autónomo: requiere Gemma 4 26B A4B IT como verificador y el cargador específico del repositorio.
- Las pruebas de velocidad no demuestran igualdad de calidad de respuesta ni de precisión en los grafos de conocimiento; el propio autor lo advierte.
- El espaciado en JSON mejora el throughput pero puede reducir la recuperación de relaciones (de 52 a 49 de 97 en la prueba del autor).
- Con 16 peticiones concurrentes cada medición cubre solo dos lotes, por lo que diferencias pequeñas pueden deberse a variación entre ejecuciones.
- Riesgo de alucinación: no evaluado en la información disponible; depende del modelo verificador.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k-json
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Guía del cargador: https://huggingface.co/Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k-json/blob/main/serving/README.md
- Resultados QA (CSV): https://huggingface.co/Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k-json/resolve/main/benchmarks/qa-weights.csv
- Latencia y batching: https://huggingface.co/Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k-json/blob/main/benchmarks/latency.md
- Longitudes de borrador y ratios (CSV): https://huggingface.co/Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k-json/resolve/main/benchmarks/chat.csv
- Mediciones de grafos (CSV): https://huggingface.co/Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k-json/resolve/main/benchmarks/results.csv
- Licencia: https://huggingface.co/Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k-json/blob/main/LICENSE
