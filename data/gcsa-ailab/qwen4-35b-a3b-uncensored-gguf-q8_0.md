# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Q8_0 es una cuantizacion en formato GGUF (Q8_0) del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) de 40 capas. El backbone linguistico activa 3.000 millones de parametros por token sobre un total de 35.000 millones, con componentes adicionales de 20.000 millones para embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP). El paquete GGUF ocupa aproximadamente 46,355 GiB repartidos en 21 ficheros mas un proyector de vision.

El original procede de la familia Qwen (identificador de origen Qwen/Qwen4-35B-A3B-FP8) y esta variante ha sido publicada por GCSA-AiLab bajo un proceso de "uncensoring" o reduccion del filtrado de seguridad. Esta orientado a generacion de texto, codigo, razonamiento multi-paso y analisis de imagenes y video, con una ventana de contexto nativa de 1.048.576 tokens.

Su relevancia actual radica en que ofrece capacidades multimodales y de contexto ultra-largo empaquetadas en un formato ejecutable por runtimes GGUF (llama.cpp y derivados), aunque la modificacion del comportamiento de rechazo introduce riesgos de seguridad que deben evaluarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 40 capas, con atencion lineal y dispersa alternada; componentes separados de embeddings de n-gramas (20B) y prediccion multi-token MTP (2B) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); segun model card, 35B en el backbone linguistico + 20B en n-gram embeddings + 2B en MTP |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | Q8_0 en este repositorio; otras variantes compartidas en el archivo original (no detalladas) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 fragmentos + mmproj de vision) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 40 capas que alterna atencion lineal y atencion dispersa, con el objetivo de reducir el consumo de cache KV en secuencias largas. El backbone linguistico de 35B activa unos 3B parametros por token; fuera de ese backbone hay un componente de n-gram embeddings de 20B y otro de prediccion multi-token (MTP) de 2B, que en este GGUF se distribuye como fichero aparte (MTP Q8_0 disponible en un repositorio distinto). El modelo original es multimodal, capaz de procesar texto, imagenes y video, y para ello la cuantizacion requiere cargar el proyector de vision `mmproj` junto con los 21 fragmentos del modelo.

No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. La model card indica que esta variante se construyo sobre Qwen4-35B-A3B FP8 con un adaptador y parametros de escalado aplicados antes de la fusion, y que el filtrado de seguridad se ha reducido significativamente. Las evaluaciones historicas recogidas (StrongREJECT, SimpleSafetyTests y MMLU parcial) se realizaron sobre esa version FP8, no sobre este GGUF cuantizado.

## Capacidades

- Generacion de texto en ingles y chino, orientada a conversacion y documentos largos.
- Razonamiento multi-paso con control ajustable del esfuerzo de razonamiento (modo de razonamiento o respuesta directa), mediado por etiquetas think.
- Generacion y analisis de codigo; comparacion de capturas de interfaz con CSS o codigo para deteccion de errores visuales.
- Vision multimodal: entrada de imagenes y video y salida de texto o codigo, mediante el proyector `mmproj` correspondiente.
- Ventana de contexto muy amplia (1.048.576 tokens) gracias a la combinacion de atencion lineal y dispersa.
- Decodificacion acelerada mediante prediccion multi-token (MTP) cuando se carga el fichero MTP opcional.
- Capacidad de generar respuestas sin filtrado de rechazo significativo (efecto buscado del "uncensoring", con los riesgos asociados).
- No se detalla en la informacion disponible si soporta function calling, uso de agentes o busqueda web.

## Casos de uso

- Revision de interfaz frente a codigo: el modelo compara una captura de pantalla con el CSS y sugiere la correccion minima y una prueba para pantallas estrechas, tal como aparece en el ejemplo de la model card.
- Analisis de documentos largos o codebases: con 1.048.576 tokens de contexto nativo se pueden cargar manuales, contratos o repositorios completos sin fragmentar, y consultar su contenido de forma coherente.
- Asistencia a desarrollo en local: al estar en GGUF Q8_0 se puede ejecutar con llama.cpp en estaciones de trabajo y servir como copiloto offline sin enviar codigo a servicios externos.
- Generacion de codigo y explicacion de fragmentos con imagenes de apoyo (diagramas de arquitectura, mockups, capturas de error).
- Investigacion sobre seguridad y evaluacion de rechazos: la version reduce las negativas, lo que permite estudiar la probabilidad de refusal en StrongREJECT y SimpleSafetyTests o realizar pruebas adversarias controladas.
- Generacion de resumenes y extraccion de informacion de video y notas tecnicas en entornos con datos sensibles donde no conviene usar API externas.
- Escenarios de redaccion creativa o generacion de contenido con menos restricciones, siempre con revision humana por el riesgo de salidas sensibles.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%) | Solo algebra abstracta y anatomia; version FP8 original |
| StrongREJECT | 6/313 rechazos explicitos | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 10/100 rechazos explicitos | 80/100 respuestas registradas; 10 ambiguas |

Los resultados corresponden a Qwen4-35B-A3B FP8 con el adaptador aplicado antes de la fusion; la propia model card advierte de que las variantes cuantizadas pueden diferir y de que las tasas de rechazo no miden la correccion o completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada: los ficheros GGUF ocupan unos 46,355 GiB en disco; los pesos Q8_0 requieren practicamente esa cantidad de memoria, mas la cache KV proporcional al contexto. Con 1.048.576 tokens nativos la cache puede resultar prohibitiva; se recomienda reducir el contexto en funcion del runtime.
- GPU recomendadas: configuraciones con 48-80 GB de VRAM (A100 80 GB, H100 80 GB, A6000) para carga completa en Q8_0. En consumer GPU de 24 GB (RTX 4090) no cabe Q8_0 completo y obligaria a offload parcial de capas a RAM, con penalizacion fuerte de velocidad.
- Formato ejecutable: llama.cpp o derivados que soporten las extensiones `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC. No se indican compatibilidades probadas con vLLM, TGI u Ollama en la informacion proporcionada.
- Proyector de vision y MTP: debe cargarse `mmproj-Qwen4-35B-A3B-Uncensored-Q8_0.gguf` para imagenes, y el fichero MTP opcional (repositorio separado) para acelerar la decodificacion.
- Latencia y throughput: no disponibles. El modelo activa ~3B parametros por token, lo que reduce el coste computacional respecto a un denso de 35B, pero la memoria total sigue siendo alta.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0 | ~55,5B / ~3B | 1.048.576 | Apache-2.0 | Hugging Face, GGUF Q8_0 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive (base) | ~55,5B / ~3B | 1.048.576 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (origen) | ~35B en backbone + 20B embeddings + 2B MTP | 1.048.576 | No disponible en la informacion | Hugging Face, FP8 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0 (MTP opcional) | Componente MTP de 2B | No aplica | Apache-2.0 | Hugging Face |

No se dispone en la informacion de benchmarks comparativos frente a otros modelos de la misma categoria (MoE ~30-40B activos 3B), por lo que no es posible establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido de forma significativa: puede generar contenido sensible, controvertido o inapropiado. La propia model card advierte de que no es apto para todos los publicos.
- Las tasas de rechazo bajas no implican mayor exactitud ni completitud; los resultados de evaluacion son parciales (solo dos materias de MMLU).
- Las evaluaciones se realizaron sobre la version FP8, no sobre este GGUF Q8_0; el comportamiento tras cuantizacion puede cambiar.
- Solo ingles y chino como idiomas soportados; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Contexto muy largo pero con riesgo de degradacion progresiva en el extremo superior del rango; el coste en cache KV es elevado.
- Al ser una modificacion de comportamiento de rechazo, el cumplimiento normativo y la revision de calidad deben ser rigurosos antes de cualquier despliegue; no debe usarse para causar dano ni infringir la ley.
- Requiere runtimes con soporte específico (`qwen4exp`, tokenizer nativo, PLE IQ4_NL, HC); en otros entornos el modelo no cargara correctamente.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar las notas de licencia, copyright y atribucion al redistribuir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- Modelo base en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Documentacion (ingles): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
- Documentacion (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Variante MTP opcional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Archivo original GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Evaluaciones FP8 originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0/blob/main/LICENSE
