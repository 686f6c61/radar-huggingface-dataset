# jx25520/clover-35b-a3b-preview-MXFP4_MOE-GGUF

## Resumen

Clover-35B-A3B-Preview MXFP4_MOE (GGUF) es una cuantizacion en formato GGUF del modelo MoE Clover-35B-A3B-Preview, publicada por el usuario jx25520. El modelo original es un transformer de mezcla de expertos con 34.661.350.848 parametros totales (aproximadamente 35B) y unos 3B parametros activos por token, segun indica la model card y el nombre del modelo. La cuantizacion emplea MXFP4 en los expertos (de ahi el sufijo MXFP4_MOE) y ocupa 19,8 GB en el repositorio, lo que permite ejecutarlo en hardware de gama alta de consumo o en estaciones compactas como una DGX Spark.

La relevancia de esta ficha radica en que el autor publica mediciones concretas de una "bateria" de cuantizaciones (quant battery) ejecutadas con llama.cpp y decodificacion especulativa de tipo self-draft, donde esta variante destaca como la mejor en tool calling (80,0% en BFCL 40). Es una publicacion reciente (diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como material experimental y no como un artefacto consolidado.

La informacion disponible es limitada: no se detallan idiomas, datos de entrenamiento, ni la licencia exacta mas alla de "other". Esta ficha recoge unicamente lo verificable en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun nombre y model card |
| Parametros totales | 34.661.350.848 (~35B) |
| Parametros activos | ~3B (indicado en el nombre A3B y en la model card) |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `-c 16384`) |
| Tipos de cuantizacion | MXFP4 en expertos (MXFP4_MOE); formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de terminos) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Clover/Clover-35B-A3B-Preview |
| Tamano del repositorio | 19,8 GB |
| Fecha de creacion | 2026-12-23 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con aproximadamente 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La cuantizacion publicada aplica MXFP4 (formato de punto flotante de 4 bits con escala compartida por bloque, estandar en el ecosistema OCP) especificamente a los expertos, manteniendo el resto de componentes en precisiones superiores dentro del contenedor GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. La model card menciona el uso de imatrix (matriz de importancia) como parte del proceso de cuantizacion, etiqueta presente en los tags del repositorio, y soporte de decodificacion especulativa con draft propio (`--spec-type self`) en llama.cpp. No hay mas detalles tecnicos publicados.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el repositorio).
- Tool calling / function calling: es la capacidad mas destacada por el autor, con 80,0% en BFCL 40.
- Razonamiento cientifico: 62,0% en GPQA 50 segun las mediciones del autor.
- Codigo: capacidad debil segun la propia medicion del autor (1/40 en bcb40, prueba de codificacion dificil).
- Soporte de decodificacion especulativa con draft propio en llama.cpp (`--spec-type self`).
- Capacidades multilingues: no disponibles.
- Vision, audio, modo thinking: no disponibles.

## Casos de uso

- Agentes con tool calling: el modelo obtiene 80,0% en BFCL 40, por lo que es adecuado para asistentes que deban invocar funciones externas (APIs, busquedas, calculadoras) en flujos de varios pasos, siempre que el contexto no supere la ventana configurada (16K en el ejemplo del autor).
- Asistente conversacional local: con 3B parametros activos y 19,8 GB de pesos, puede desplegarse en una estacion de trabajo con GPU de 24 GB o en una DGX Spark para atencion al cliente o chat interno con baja latencia (~100 tok/s en decodificacion segun el autor).
- Preguntas y respuestas de caracter cientifico: el 62,0% en GPQA 50 lo situa como util para tareas de divulgacion o apoyo a estudiantes en dominios de ciencias, con supervision humana por el riesgo de alucinacion.
- Prototipado de pipelines de agentes en llama.cpp: el soporte de `--spec-type self` permite experimentar con decodificacion especulativa sin un modelo draft separado, util en entornos de investigacion.
- Evaluacion comparativa de cuantizaciones: el repositorio forma parte de una bateria (clover-35b-quant-battery) que permite reproducir y comparar variantes de cuantizacion del mismo modelo base.
- Despliegue en entornos con restricciones de memoria: al ser MoE con 3B activos, el throughput por token es competitivo frente a modelos densos de 35B, aunque el autor advierte que la aceptacion del draft se mantiene plana (~20%) en generaciones largas.
- No se recomienda para generacion de codigo en produccion: la propia medicion del autor (1/40 en bcb40) indica un rendimiento muy bajo en tareas de programacion dificiles.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una unica DGX Spark con llama.cpp, `--spec-type self`, temperatura 0 y concurrencia 1:

| Suite | Puntuacion | Decodificacion media |
|---|---|---|
| BFCL 40 (tool calling) | 80,0% | 102,7 tok/s |
| GPQA 50 (ciencia) | 62,0% | 104,0 tok/s |
| bcb40 (codigo dificil) | 1/40 | 105,0 tok/s |

Notas del autor: la aceptacion del draft propio se mantiene plana en torno al 20% a lo largo de la longitud de salida (61, 57 y 56 tok/s a 512, 2.048 y 8.000 tokens), por lo que la decodificacion especulativa no acelera las generaciones largas en esta variante. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~19,8 GB solo para los pesos en MXFP4_MOE; con cache KV para 16K de contexto y overhead de llama.cpp, se recomienda al menos 24 GB.
- GPU recomendadas: DGX Spark (hardware usado por el autor), GPUs con 24 GB o mas (RTX 4090, RTX 3090, A6000, L40S, A100/H100 sobradas).
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con contexto moderado; en GPUs de 16 GB no cabe sin offload a RAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-type self -c 16384`), y en teoria cualquier runtime compatible con GGUF (Ollama, LM Studio) aunque no se documenta soporte especifico de MXFP4_MOE en ellos.
- Latencia y throughput estimados: ~100-105 tok/s de decodificacion en DGX Spark segun el autor; en generaciones largas baja a ~56-61 tok/s por la aceptacion plana del draft.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. El autor menciona que esta variante es "the best tool-calling arm in the battery" frente a otras tres variantes de cuantizacion del mismo modelo base, pero no se detallan sus nombres ni sus resultados individuales en la model card (solo se enlaza el dataset de la bateria).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview MXFP4_MOE (esta ficha) | ~35B totales / ~3B activos | no disponible | BFCL 80,0%; GPQA 62,0%; bcb40 1/40 | other | GGUF en HF |
| Otras variantes de la quant battery | ~35B / ~3B | no disponible | no disponible | other | GGUF en HF |
| Alternativas externas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en codigo dificil (1/40 en bcb40), lo que desaconseja su uso para programacion en produccion.
- La decodificacion especulativa con draft propio no acelera generaciones largas: la aceptacion se mantiene en ~20% y el throughput cae de 61 a 56 tok/s entre 512 y 8.000 tokens.
- Licencia "other" sin terminos detallados: es necesario consultar la licencia del modelo base antes de cualquier uso comercial.
- Sin informacion sobre idiomas soportados, sesgos conocidos ni datos de entrenamiento, lo que impide evaluar riesgos de alucinacion o sesgo de forma rigurosa.
- Repositorio con cero descargas y cero likes, creado y actualizado el mismo dia: artefacto experimental sin validacion de la comunidad.
- Las mediciones provienen de un unico entorno (DGX Spark, llama.cpp, temperatura 0, concurrencia 1) y no son extrapolables a otros hardware o configuraciones.
- El contexto maximo real del modelo base no esta documentado; el ejemplo de servicio usa 16.384 tokens.
- La cuantizacion MXFP4 en expertos puede degradar la calidad frente al modelo base en precision completa, aunque no se aportan mediciones comparativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jx25520/clover-35b-a3b-preview-MXFP4_MOE-GGUF
- Dataset de la bateria de cuantizaciones: https://huggingface.co/datasets/jx25520/clover-35b-quant-battery
- Modelo base (referenciado): Clover/Clover-35B-A3B-Preview (no se proporciona URL directa en la informacion disponible)
