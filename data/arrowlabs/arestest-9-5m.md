# ArrowLabs/AresTest-9.5M

## Resumen

AresTest-9.5M es un modelo de lenguaje causal de muy pequeno tamano (9,45 millones de parametros) desarrollado por ArrowLabs como modelo de prueba ("test model") entrenado sobre el dataset publico TestV13. Se trata de un SLM (small language model) concebido para validar arquitecturas y pipelines de entrenamiento mas que para uso en produccion, y su propia model card lo describe explicitamente como un modelo de test.

La arquitectura es un transformer decoder-only de 10 capas con anchura 256, atencion de query agrupada (GQA) con 8 cabezas de query y 4 de clave/valor, feed-forward SwiGLU de anchura 768, embeddings rotatorios, RMSNorm con normalizacion QK, LayerScale por canal en las conexiones residuales y embeddings atados a la cabeza de salida. El vocabulario es de 6.144 tokens ByteLevel BPE y la longitud de contexto es de 512 tokens.

Su relevancia es acotada: sirve como referencia de una arquitectura moderna y compacta (GQA, SwiGLU, RoPE, RMSNorm, LayerScale) implementada a escala minima, y sus resultados en el Open SLM Leaderboard son deliberadamente bajos, coherentes con un modelo de prueba de menos de 10 millones de parametros entrenado sobre un dataset limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con GQA, SwiGLU, RoPE, RMSNorm con QK norm y LayerScale |
| Parametros totales | 9.448.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en pytorch; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | pytorch (checkpoint nativo; no se confirma safetensors) |

Otros datos de arquitectura: anchura del transformer 256, 10 capas, 8 cabezas de query y 4 de clave/valor, anchura feed-forward 768, vocabulario de 6.144 tokens ByteLevel BPE, embeddings atados a la cabeza de salida.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de 10 capas y anchura 256. Emplea atencion de query agrupada (8 cabezas de query, 4 de clave/valor), lo que reduce el coste de memoria de la cache KV respecto a atencion multi-cabeza completa. La posicion se codifica con embeddings rotatorios (RoPE) y la normalizacion usa RMSNorm con normalizacion adicional de query y clave (QK norm), una tecnica habitual para estabilizar el entrenamiento a escalas pequenas. El bloque feed-forward es SwiGLU con anchura 768, y las conexiones residuales incorporan LayerScale aprendido por canal, lo que ayuda a estabilizar redes profundas. Los embeddings de token estan atados a la cabeza de salida del modelo de lenguaje.

El entrenamiento se realizo sobre el dataset publico ArrowLabs/TestV13, segun indica la model card. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruction tuning. Las etiquetas del repositorio mencionan wikihow, commonsense y piqa, lo que sugiere que el dataset incorpora datos de conocimiento comun y tareas de razonamiento fisico, pero no se detalla la mezcla. La model card advierte ademas que el nombre del modelo en el fichero de configuracion es distinto del nombre publico, un detalle relevante para quien cargue los pesos.

## Capacidades

- Generacion de texto causal en ingles: el modelo completa texto y responde a continuaciones, limitado por su ventana de 512 tokens.
- Razonamiento de sentido comun basico: entrenado con datos etiquetados como commonsense y piqa, aunque con rendimiento muy bajo (PIQA 61,59 % de precision normalizada).
- Aritmetica simple: la model card reporta ArithMark3 con 31,20 % de precision normalizada, lo que indica capacidad muy limitada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; no se declaran otros idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Modelo de prueba: su proposito principal es validar arquitectura y pipeline, no cubrir tareas de produccion.

## Casos de uso

- Validacion de pipelines de entrenamiento: sirve para comprobar de extremo a extremo la tokenizacion, el guardado de checkpoints, la carga de pesos y la evaluacion en el Open SLM Leaderboard antes de escalar a modelos mayores.
- Pruebas de integracion en frameworks de inferencia: al ser un modelo pytorch de 9,5 M de parametros, permite verificar la compatibilidad de un runtime (por ejemplo, un servidor de inferencia propio) sin consumir recursos de GPU significativos.
- Benchmarking de hardware y latencia: util como carga sintetica para medir throughput y latencia de un stack de despliegue en CPU o GPU de gama baja, dado su tamano minimo.
- Educacion y experimentacion: modelo adecuado para cursos y talleres donde se explica la arquitectura de un transformer moderno (GQA, SwiGLU, RoPE, RMSNorm, LayerScale) con un coste computacional trivial.
- Pruebas de robustez de tokenizador: su vocabulario ByteLevel BPE de 6.144 tokens permite estudiar el comportamiento de tokenizadores pequenos en ingles.
- Generacion de texto de relleno en entornos de prueba: para validar interfaces de usuario o flujos de chat en desarrollo, sin pretension de calidad.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas que requieran razonamiento fiable, dado su rendimiento en benchmarks.

## Benchmarks y rendimiento

Resultados publicados en la model card (Open SLM Leaderboard, precision normalizada en %):

| Benchmark | Acc Norm (%) |
|---|---|
| HellaSwag | 26,73 |
| PIQA | 61,59 |
| ARC-Easy | 29,97 |
| ARC-Challenge | 18,26 |
| ArithMark3 | 31,20 |
| Open SLM Official Int Index | 8,13 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (9,45 M de parametros, aproximadamente 38 MB en fp32 y 19 MB en fp16); la cache KV para 512 tokens es despreciable.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en Raspberry Pi.
- Opciones de despliegue: al ser pesos pytorch, requiere carga mediante transformers o un script propio; no se documentan variantes GGUF para llama.cpp u Ollama, ni integracion con vLLM o TGI. Habria que convertir los pesos para esos runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la inferencia en CPU deberia ser de milisegundos por token, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia de categoria, los SLM publicos de escala similar (por ejemplo, modelos de menos de 50 M de parametros orientados a dispositivos) suelen reportar indices superiores en el Open SLM Leaderboard, pero no se aportan cifras verificables para una comparacion directa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AresTest-9.5M | 9,45 M | 512 | apache-2.0 | Hugging Face (pytorch) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: el indice oficial del Open SLM Leaderboard es 8,13, y benchmarks como ARC-Challenge (18,26 %) o HellaSwag (26,73 %) estan cerca del azar; no es fiable para tareas reales.
- Riesgo elevado de alucinacion: al ser un modelo de prueba de 9,5 M de parametros, generara texto incoherente o incorrecto con frecuencia.
- Contexto limitado a 512 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Solo ingles; no soporta castellano ni otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un dataset no detallado (TestV13), pueden aparecer sesgos propios de esa fuente.
- Licencia apache-2.0: permite uso comercial y modificacion, pero el modelo no es apto para produccion por su calidad.
- Caveat tecnico: la model card advierte que el nombre del modelo en el fichero de configuracion difiere del nombre publico, lo que puede causar confusion al cargar los pesos.
- No se documentan fases de alineacion (RLHF/DPO), por lo que no hay garantias de seguir instrucciones de forma segura.

## Enlaces

- Hugging Face: https://huggingface.co/ArrowLabs/AresTest-9.5M
- Dataset de entrenamiento: https://huggingface.co/datasets/ArrowLabs/TestV13
- Open SLM Leaderboard: no disponible en la informacion proporcionada (mencionado en la model card sin enlace)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
