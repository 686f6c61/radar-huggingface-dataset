# mradermacher/flipper-one-assistant-inkling-2-mini-i1-GGUF

## Resumen

flipper-one-assistant-inkling-2-mini-i1-GGUF es la publicacion de cuantizaciones GGUF del modelo espressocheese/flipper-one-assistant-inkling-2-mini, realizada por mradermacher. Se trata de un modelo orientado a asistentes conversacionales y tool calling, con 26.070.385.152 parametros (aproximadamente 26.000 millones) segun los pesos en safetensors del modelo base. La model card lo etiqueta como modelo de vision, aunque los archivos mmproj se distribuyen en el repositorio de cuantizaciones estaticas, no en este.

El repositorio ofrece cuantizaciones ponderadas con imatrix (prefijo i1) en un rango muy amplio de tipos, desde IQ1_S hasta Q5_K_M, con tamanos que van de 8,7 GB a mas de 18 GB. Esto permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores profesionales. El modelo esta marcado como work-in-progress y raw-weights en los tags, lo que sugiere que los pesos pueden no estar completamente pulidos.

La relevancia de esta ficha radica en que combina un modelo de gran tamano con tool calling y capacidades de vision, empaquetado en GGUF para inferencia local. La licencia cc-by-nc-4.0 restringe el uso comercial, un factor critico para cualquier evaluacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como transformers; no se especifica transformer, MoE ni hibrida) |
| Parametros totales | 26.070.385.152 (aprox. 26 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M; ademas de archivo imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los tags indican transformers, tool-calling, debian, raw-weights y work-in-progress, pero no se especifica si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: mradermacher genera cuantizaciones ponderadas con imatrix (i1), que suelen ofrecer mejor calidad que las cuantizaciones estaticas equivalentes en tamano. El repositorio incluye el archivo imatrix (0,2 GB) para que otros puedan crear sus propias cuantizaciones. La model card menciona que se trata de un modelo de vision y que los archivos mmproj, si existen, estan en el repositorio de cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional, orientada a asistencia (tags conversational y assistant).
- Tool calling / function calling, segun el tag tool-calling.
- Capacidades de vision, segun la nota de la model card que lo describe como vision model (los mmproj se distribuyen aparte).
- Soporte multilingue limitado al ingles (language: en).
- No se documentan capacidades de agentes multi-paso, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ingles; su tamano de 26 B permite respuestas de mayor calidad que modelos pequenos, aunque requiere hardware con VRAM suficiente o cuantizaciones agresivas.
- Integracion en pipelines de tool calling: gracias al tag tool-calling, puede emplearse para invocar funciones externas en flujos de automatizacion, con la salvedad de que la calidad del tool calling no esta validada en benchmarks publicos.
- Prototipado de asistentes con vision: si se descargan los mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto para tareas de descripcion o respuesta a preguntas visuales.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_S (16,2 GB) e i1-Q4_K_M (17,6 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM, como la RTX 4090, mediante llama.cpp u Ollama.
- Investigacion sobre cuantizacion: el archivo imatrix y la amplia gama de cuantizaciones permiten estudiar el impacto del nivel de cuantizacion en la calidad de un modelo de 26 B.
- Entornos educativos y de evaluacion no comercial: la licencia cc-by-nc-4.0 permite su uso en docencia e investigacion, pero no en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 9 GB con i1-IQ1_M (9,1 GB) hasta mas de 18 GB con i1-Q5_K_M; las cuantizaciones recomendadas i1-Q4_K_S (16,2 GB) e i1-Q4_K_M (17,6 GB) requieren alrededor de 17-18 GB de VRAM.
- GPU recomendadas: para cuantizaciones Q4, una RTX 4090 (24 GB) o una A100 de 40 GB; para cuantizaciones Q5, se recomienda A100 40 GB o H100.
- Cabe en GPU de consumo: si, en GPUs con 24 GB de VRAM para cuantizaciones Q4; las cuantizaciones IQ1/IQ2 (8,7-10,8 GB) podrian caber en GPUs de 12-16 GB, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo base usa transformers. No se documenta soporte de vLLM ni TGI para esta version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion; cualquier despliegue en producto o servicio de pago requiere revisar los terminos.
- Modelo marcado como work-in-progress y raw-weights: los pesos pueden no estar finalizados y el comportamiento puede cambiar.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Contexto: no se documenta la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- Vision: los archivos mmproj no estan en este repositorio; hay que acudir al repositorio de cuantizaciones estaticas para usarla.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a modelos de este tipo.
- Las cuantizaciones IQ1 e IQ2 estan etiquetadas por el propio autor como de baja calidad o "para desesperados"; no son adecuadas para produccion.
- No hay benchmarks publicados que validen el tool calling ni la calidad conversacional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/flipper-one-assistant-inkling-2-mini-i1-GGUF
- Modelo base: https://huggingface.co/espressocheese/flipper-one-assistant-inkling-2-mini
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/flipper-one-assistant-inkling-2-mini-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#flipper-one-assistant-inkling-2-mini-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
