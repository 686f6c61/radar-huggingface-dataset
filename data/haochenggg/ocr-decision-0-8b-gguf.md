# haochenggg/ocr-decision-0.8b-GGUF

## Resumen

`haochenggg/ocr-decision-0.8b-GGUF` es una coleccion de cuantizaciones GGUF del modelo multimodal `davanstrien/ocr-decision-0.8b`, publicadas por el usuario haochenggg. El modelo base es un modelo de vision-lenguaje de aproximadamente 752 millones de parametros (0,75 B) orientado a tareas de decision sobre OCR: dado un par imagen-texto, el modelo genera una respuesta conversacional, presumiblemente para decidir si el texto extraido de una imagen es correcto o necesita reprocesarse. La tarea declarada en el pipeline es `image-text-to-text`.

El interes de esta publicacion no reside en el modelo en si, sino en el proceso de cuantizacion: se han generado seis niveles GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M), varios de ellos con importance matrix (imatrix) calibrada sobre `wikitext-2-raw-v1`, y se han medido perplejidades sobre el mismo corpus para documentar la degradacion de cada nivel. La herramienta utilizada es `gguf-forge`, un pipeline open source del mismo autor, junto con `llama.cpp` build `b13041`.

Es relevante ahora porque demuestra un flujo reproducible de cuantizacion con imatrix para modelos multimodales pequenos, incluyendo el proyector de vision (`mmproj`) en formato f16, lo que permite ejecutar el modelo en CPU o en GPUs de consumo con llama.cpp u Ollama. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base `davanstrien/ocr-decision-0.8b` |
| Parametros totales | 752.393.024 (0,75 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos usan `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M (imatrix), Q4_K_M (imatrix), IQ4_XS (imatrix), Q3_K_M (imatrix); proyector de vision en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); `mmproj` separado en f16 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo vision-lenguaje con unos 752 millones de parametros, disenado para la tarea `image-text-to-text`. La arquitectura interna (familia del backbone de texto, tipo de encoder visual, mecanismo de atencion) no se detalla en la informacion disponible. El modelo se distribuye con un proyector de vision independiente (`mmproj`) que debe pasarse explicitamente a `llama-mtmd-cli` o `llama-server` para habilitar la entrada de imagenes.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica concreta se refiere al proceso de cuantizacion: calibracion imatrix sobre `wikitext-2-raw-v1`, generacion con `gguf-forge` y `llama.cpp` `b13041`, y medicion de perplejidad con intervalos de confianza. El modelo no incorpora innovaciones destacables mas alla de la cuantizacion con imatrix.

## Capacidades

- Generacion de texto conversacional a partir de pares imagen-texto (pipeline `image-text-to-text`).
- Decision sobre OCR: el nombre del modelo sugiere que evalua o valida la calidad del texto extraido de una imagen, aunque la model card no documenta el formato exacto de entrada/salida.
- Procesamiento de imagenes mediante proyector de vision separado (`mmproj` en f16).
- Ejecucion local en CPU o GPU mediante llama.cpp, llama-server (API compatible con OpenAI) y Ollama.
- Soporte de modo conversacional (`-cnv` en llama-cli).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, audio ni thinking mode.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Validacion de pipelines de OCR en produccion: el modelo puede recibir la imagen original y el texto extraido para decidir si la transcripcion es aceptable o requiere reprocesamiento, reduciendo revision manual en flujos de digitalizacion documental.
- Preprocesado en sistemas de gestion documental: integrado como paso de control de calidad antes de indexar facturas, formularios o escaneos en un repositorio de busqueda.
- Despliegue en el borde o en hardware modesto: con 0,47-0,76 GiB por cuantizacion, cabe en dispositivos con poca VRAM o incluso en CPU, lo que permite ejecutar el control de OCR en entornos sin GPU dedicada.
- Prototipado rapido con Ollama: `ollama run hf.co/haochenggg/ocr-decision-0.8b-GGUF:Q4_K_M` permite evaluar el modelo en minutos sin infraestructura adicional.
- Servicio local compatible con OpenAI: mediante `llama-server` se puede exponer el modelo como endpoint HTTP y conectarlo a aplicaciones existentes que ya consuman la API de OpenAI.
- Investigacion sobre cuantizacion: el repositorio sirve como referencia reproducible para comparar el impacto de Q8_0 frente a Q4_K_M o IQ4_XS en un modelo multimodal pequeno, con perplejidades medidas y deltas documentados.
- Filtrado previo en pipelines de vision por computador: usar el modelo como clasificador binario de calidad de OCR antes de invocar modelos mayores, ahorrando coste computacional.

## Benchmarks y rendimiento

La model card solo publica perplejidad sobre WikiText-2 para cada cuantizacion. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks multimodales.

| Cuantizacion | Tamano (GiB) | imatrix | PPL (WikiText-2) | Delta PPL |
|---|---:|---:|---:|---:|
| Q8_0 | 0,76 | No | 151,1676 ± 5,9079 | referencia |
| Q6_K | 0,59 | No | 152,2177 ± 5,9439 | +1,0501 (+0,69 %) |
| Q5_K_M | 0,54 | Si | 145,7467 ± 5,7174 | -5,4209 (-3,59 %) |
| Q4_K_M | 0,50 | Si | 152,6120 ± 6,0081 | +1,4444 (+0,96 %) |
| IQ4_XS | 0,47 | Si | 178,8609 ± 6,9520 | +27,6933 (+18,32 %) |
| Q3_K_M | 0,44 | Si | 242,4854 ± 9,4208 | +91,3178 (+60,41 %) |

El dato llamativo es que Q5_K_M con imatrix obtiene una perplejidad inferior a la referencia Q8_0 (-3,59 %), lo que sugiere que la calibracion imatrix compensa la perdida de precision en ese nivel. Por el contrario, IQ4_XS y Q3_K_M degradan la perplejidad de forma sustancial (+18 % y +60 % respectivamente), por lo que no se recomiendan si la calidad es prioritaria.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,44 y 0,76 GiB segun cuantizacion, mas el proyector de vision f16 (tamano no especificado en la model card) y el overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; el modelo es lo bastante pequeno para ejecutarse en GPUs integradas o en CPU.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en Apple Silicon y en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama, y cualquier runtime compatible con GGUF. Para vision es obligatorio pasar `--mmproj mmproj-ocr-decision-0.8b-f16.gguf`.
- Latencia y throughput: no disponibles. Por el tamano (0,75 B) se espera una latencia baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| haochenggg/ocr-decision-0.8b-GGUF | 0,75 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones con imatrix, vision via mmproj |
| davanstrien/ocr-decision-0.8b (base) | 0,75 B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Otros VLM pequenos tipo SmolVLM / Florence-2 | 0,25-2 B | variable | variable | safetensors, GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre benchmarks comparativos con alternativas de la misma categoria, por lo que la comparativa se limita a parametros, licencia y formato. Cualquier afirmacion sobre rendimiento relativo seria especulativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo derivado de un base no identificado, los sesgos del corpus original se heredan sin mitigacion declarada.
- Riesgo de alucinacion: no evaluado; el modelo es pequeno (0,75 B) y la perplejidad sobre WikiText-2 es alta (151 en Q8_0), lo que sugiere una capacidad de modelado de lenguaje limitada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto: no documentada; los ejemplos usan 8192 tokens, pero no se confirma que sea el maximo entrenado.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base; conviene verificar la procedencia y los terminos del modelo `davanstrien/ocr-decision-0.8b`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Las cuantizaciones IQ4_XS y Q3_K_M muestran una degradacion de perplejidad muy elevada (+18 % y +60 %); no se recomiendan para produccion.
- El proyector de vision es imprescindible para tareas multimodales; olvidar `--mmproj` deshabilita la entrada de imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haochenggg/ocr-decision-0.8b-GGUF
- Modelo base: https://huggingface.co/davanstrien/ocr-decision-0.8b
- Herramienta de cuantizacion `gguf-forge`: https://github.com/haolungg/gguf-forge
- Perfil del autor: https://huggingface.co/haochenggg
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
