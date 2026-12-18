# KTrox/gemma-4-12B-attunz

## Resumen

Gemma 4 12B Attunz (`KTrox/gemma-4-12B-attunz`) es un modelo de lenguaje de solo texto derivado de `google/gemma-4-12b-it` (Apache-2.0) y ajustado por Attunz sobre la variante cuantizada `mlx-community/gemma-4-12B-it-qat-OptiQ-4bit`. Su propósito es el postprocesado de dictado por voz: corrección de errores de ASR, fidelidad en dictados largos, continuación consciente del cursor y dictado multilingüe. La versión publicada es la `v6.0`.

El modelo está empaquetado exclusivamente para Apple Silicon mediante la librería MLX y el formato `gemma4_unified`. Se distribuye con pesos mixtos de 4 y 8 bits tras promocionar selectivamente 107 capas lineales modificadas por LoRA a 8 bits, eliminando los tensores de visión del modelo base multimodal. El resultado son 1.324 tensores de solo texto que ocupan 11,03 GB en disco y unos 10,95 GB de memoria activa en ejecución.

Su relevancia radica en que demuestra una mejora medible sobre el modelo base cuantizado en una tarea concreta y de nicho (postprocesado de voz), con una reducción del 94,2 % en la longitud mediana de prompt (de 4.051 a 236 tokens) y un TTFT p50 de 623 ms en la suite de 549 casos, además de aceleración nativa mediante decodificación especulativa con un modelo asistente QAT de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, `gemma4_unified`), solo texto; tensores de visión eliminados |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el nombre comercial indica 12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta 4-bit y 8-bit (base OptiQ 4-bit con 107 capas LoRA promocionadas a 8-bit y 57 capas OptiQ de 8-bit conservadas); QAT en el modelo base; asistente especulativo QAT 4-bit |
| Idiomas soportados | Chino (`zh`), ingles (`en`) y multilingue; la model card reporta 100,0 % de acierto en `valid349` no chino |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (`safetensors`, `gemma4_unified`); tamano del repo 11,0 GB |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/gemma-4-12B-it-qat-OptiQ-4bit`, una cuantizacion de 4 bits con QAT (quantization-aware training) de `google/gemma-4-12b-it`. Sobre esa base se aplicó un postentrenamiento multi-profesor de alta relacion señal-ruido (`KB v6.0`): 3.128 ejemplos de entrenamiento y 213 de validacion, 3.300 pasos, construidos a partir del backbone de dictado `unified_v2_2` (2.185 filas), 770 refuerzos de alta señal (sintesis de casos dificiles con `deepseek-v4.1-flash-1214` y `GPT-6.3-Astra`, mas mineria de confusiones ASR sobre `AISHELL-1` y `FLEURS` reales) y 173 reparaciones de contrato. Se aplicó decontaminacion N-grama de 4 capas con cero solapamiento respecto a `valid349` y los 549 casos de benchmark, alcanzando un `val_loss` de 0,11164.

La innovacion tecnica principal es la promocion selectiva de capas LoRA a 8 bits sobre una base calibrada OptiQ de 4 bits: recuantizar los deltas LoRA a 4 bits truncaba las correcciones aprendidas (puntuacion primaria de 78,20), mientras que promocionar las 107 capas lineales modificadas a 8 bits eleva la puntuacion a 81,61 (+3,41 puntos) sin entrenamiento adicional. Ademas, se internaliza el prompt compacto (de 4.051 a 236 tokens medianos, -94,2 %) y se habilita decodificacion especulativa nativa con `mlx-community/gemma-4-12B-it-qat-assistant-4bit`: 42,4 tok/s, 66,0 % de aceptacion de borrador y 1,385x de aceleracion.

## Capacidades

- Generacion de texto conversacional en modo solo texto; no incluye vision pese a derivar de un modelo multimodal (los tensores de vision se eliminaron).
- Postprocesado de dictado por voz: correccion de errores de ASR, puntuacion y formato.
- Fidelidad en dictados largos: 91,7 % de retencion (11/12 casos) en la suite de dictado largo.
- Continuacion consciente del cursor (`Cursor Context Join`, D4): 78,9 % frente al 63,2 % de `E4B Attunz`.
- Memoria y lexico (D2): 87,9 %, con 91,7 % en memoria.
- Multilingue: 99,1 % de tasa de aprobacion en `valid349`, 100,0 % en no chino.
- Soporte de decodificacion especulativa con modelo asistente QAT de 4 bits.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Postprocesado de dictado en macOS: integrar el modelo en una aplicacion de dictado (como Attunz) para convertir transcripciones ASR en texto limpio y puntuado; su ventana de prompt compacta (236 tokens medianos) y TTFT de 623 ms lo hacen apto para correccion casi en tiempo real.
- Correccion de errores de ASR en produccion: el entrenamiento incluye mineria de confusiones sobre `AISHELL-1` y `FLEURS`, por lo que corrige confusiones foneticas tipicas del reconocimiento de voz en chino e ingles.
- Dictado largo de documentos: la retencion del 91,7 % en dictados largos permite transcribir y estructurar parrafos extensos sin perder contenido, superando al profesor en la nube (66,7 %) en esa metrica.
- Edicion asistida con contexto de cursor: la capacidad D4 (78,9 %) permite insertar continuaciones coherentes en el punto del cursor dentro de un editor, util para autocompletado de texto dictado.
- Aplicaciones locales en Apple Silicon con requisitos de privacidad: al ejecutarse con MLX en el dispositivo, es adecuado para flujos donde el audio y el texto no pueden salir del equipo.
- Evaluacion y ajuste de pipelines de dictado multilingue: la suite `valid349` y el benchmark de 549 casos permiten medir regresiones al cambiar modelos o prompts en un pipeline de ASR.
- Prototipado de asistentes de escritura en chino e ingles: el modelo mantiene buen rendimiento en ambos idiomas y en casos multilingues, lo que sirve para asistentes de redaccion locales.

## Benchmarks y rendimiento

Evaluado sobre el benchmark congelado de 549 casos de Attunz (492 primarios, 27 secundarios, 18 de contexto hostil, 12 de dictado largo) y la suite multilingue `valid349`, con juez ciego `Gemini 4 Neon XHigh`.

| Metrica | Base stock (`12B OptiQ 4-bit`) | `E4B Attunz (v2.3)` | `Gemma 4 12B Attunz (v6.0)` | Ganancia vs. base |
|---|---:|---:|---:|---|
| Puntuacion ponderada primaria (492) | 80,30 | 79,02 | 81,61 | +1,31 (con TTFT 7,7x menor) |
| Tasa de aprobacion cruda primaria | 78,7 % | 78,3 % | 80,3 % | +1,6 pp |
| Fidelidad y limite de edicion (D1) | — | 45,5 % | 54,5 % | +9,0 pp vs. E4B |
| Lexico y memoria (D2) | — | 86,1 % | 87,9 % (91,7 % memoria) | +1,8 pp vs. E4B |
| Union de contexto de cursor (D4) | — | 63,2 % | 78,9 % | +15,7 pp vs. E4B |
| Casos dificiles secundarios (27) | — | 63,0 % | 63,0 % | Iguala al profesor en la nube |
| Retencion en dictado largo (12) | — | 75,0 % | 91,7 % (11/12) | +16,7 pp vs. E4B |
| `valid349` multilingue (no ZH) | — | 98,3 % (100,0 %) | 99,1 % (100,0 %) | Record local |

Mediciones en Apple M5 Max (Swift `.llm` release + MTP QAT 4-bit, 120 casos `voice_prompt_standard`; TTFT compacto sobre 549 casos):

| Medicion (Apple M5 Max) | Base stock (`12B OptiQ`, prompt completo) | `Gemma 4 12B Attunz (v6.0)` | Cambio |
|---|---:|---:|---|
| Tamano en disco | 9,28 GB | 11,03 GB (11.031.369.496 B) | Texto puro 4/8-bit promocionado |
| Memoria en ejecucion (MLX / RSS) | 8,81 GB | 10,95 GB / 11,05 GB | Mac de 32 GB+ recomendado |
| TTFT p50 compacto / decodificacion MTP | 4.800 ms (completo) / — | 623 ms (549) / 42,4 tok/s (66,0 % aceptacion) | TTFT 7,7x mas rapido |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecucion: 10,95 GB activos en MLX (RSS 11,05 GB) en Apple M5 Max; se recomienda un Mac con 32 GB o mas de memoria unificada.
- Almacenamiento: 11,03 GB para los archivos distribuidos (tamano del repo 11,0 GB).
- GPU: exclusivamente Apple Silicon (formato MLX); no hay versiones GGUF, safetensors para CUDA ni pesos para GPU NVIDIA.
- Cabe en equipos consumer Apple Silicon de 32 GB o superiores; no es apto para Mac de 16 GB segun la recomendacion del autor.
- Despliegue: libreria MLX; la aplicacion Attunz para macOS ofrece descarga y aceleracion local con un clic. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 42,4 tok/s de decodificacion con MTP QAT 4-bit y 66,0 % de aceptacion de borrador; TTFT p50 de 623 ms en la suite de 549 casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea de dictado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Gemma 4 12B Attunz (v6.0)` | 12B (no verificado) | No disponible | 81,61 ponderado; 80,3 % crudo; 91,7 % dictado largo | Apache-2.0 | MLX, Apple Silicon |
| `mlx-community/gemma-4-12B-it-qat-OptiQ-4bit` (base) | 12B | No disponible | 80,30 ponderado; 78,7 % crudo | Apache-2.0 | MLX, Apple Silicon |
| `E4B Attunz (v2.3)` | No disponible (nombre indica E4B) | No disponible | 79,02 ponderado; 78,3 % crudo; 75,0 % dictado largo | No disponible | No disponible |
| `google/gemma-4-12b-it` (upstream) | 12B | No disponible | No disponible | Apache-2.0 | Hugging Face, multimodal |

El modelo supera al base cuantizado en 1,31 puntos ponderados y al `E4B Attunz` en 2,59 puntos, con mejor retencion en dictado largo y menor TTFT. Frente al upstream no cuantizado no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Modelo de nicho: optimizado para postprocesado de dictado; su rendimiento en tareas generales de generacion de texto no esta documentado.
- Solo texto: los tensores de vision se eliminaron, por lo que no puede procesar imagenes pese a derivar de un modelo multimodal.
- Exclusivo de Apple Silicon: el formato MLX impide su uso en GPU NVIDIA o AMD sin conversion, y no se ofrecen pesos GGUF ni safetensors estandar.
- Requisito de memoria alto para consumer: 10,95 GB activos implican un Mac de 32 GB o mas; en equipos de 16 GB puede no caber.
- Riesgo de alucinacion: no se reportan tasas de alucinacion especificas; los benchmarks se limitan a la tarea de dictado con juez automatico (`Gemini 4 Neon XHigh`), no a evaluacion humana.
- Sesgos: no se documentan analisis de sesgo; el entrenamiento usa datos sinteticos de profesores propietarios (`deepseek-v4.1-flash-1214`, `GPT-6.3-Astra`) cuyas distribuciones pueden sesgar el estilo de salida.
- Idiomas: cobertura declarada de chino, ingles y multilingue; no hay datos de rendimiento en castellano ni en otras lenguas europeas.
- Contexto: la longitud de contexto no esta especificada; el prompt compacto de 236 tokens es una optimizacion de la tarea, no una garantia de ventana larga.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos sinteticos de profesores pueden imponer condiciones adicionales no detalladas.
- Version `v6.0` con 8 descargas y 0 likes: ecosistema de uso muy reducido, sin validacion independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/KTrox/gemma-4-12B-attunz
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-12B-it-qat-OptiQ-4bit
- Modelo upstream: https://huggingface.co/google/gemma-4-12b-it
- Modelo asistente especulativo: https://huggingface.co/mlx-community/gemma-4-12B-it-qat-assistant-4bit
- Web oficial de Attunz: https://attunz.com/
- Grafico de frontera de Pareto (assets de la model card): ./assets/pareto_frontier.png
