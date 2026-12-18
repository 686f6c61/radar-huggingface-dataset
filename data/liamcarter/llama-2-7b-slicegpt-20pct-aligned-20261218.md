# LiamCarter/Llama-2-7B-SliceGPT-20pct-aligned-20261218

## Resumen

Llama-2-7B-SliceGPT-20pct-aligned-20261218 es un checkpoint derivado de meta-llama/Llama-2-7b-hf al que se ha aplicado poda estructurada mediante el metodo SliceGPT con un objetivo del 20 %. Lo publica el usuario LiamCarter en Hugging Face y reduce el numero de parametros del modelo original de aproximadamente 6.740 millones a 5.387.475.968, lo que supone una reduccion del 20,0483 % en el total de parametros. El modelo conserva la arquitectura Transformer decoder-only de Llama 2 y la licencia Llama 2.

El interes de este checkpoint es que permite evaluar el impacto real de la poda estructurada en un modelo base ampliamente conocido, manteniendo el formato nativo de SliceGPT (diccionario de estado y configuracion de slicing) en lugar de pesos estandar de transformers. No es un modelo afinado para una tarea concreta: es un baseline podado que sirve como referencia para comparar tecnicas de compresion, calidad tras la poda y coste de inferencia. La fecha del nombre del repositorio identifica el lote de evaluacion (20261218), no una version del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), poda estructurada SliceGPT |
| Parametros totales | 5.387.475.968 (reduccion del 20,0483 % respecto a Llama-2-7b-hf) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 2: 4096 tokens) |
| Tipos de cuantizacion | No disponible (pesos en formato nativo SliceGPT; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles en la model card (Llama 2 se entreno principalmente en ingles) |
| Licencia | Llama 2 (llama2) |
| Formato de pesos | Diccionario de estado nativo de SliceGPT (.pt) y configuracion de slicing (.json) |

## Arquitectura y entrenamiento

El modelo parte de Llama-2-7b-hf, un Transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Sobre esa base se aplica SliceGPT, una tecnica de poda estructurada que elimina filas y columnas de las matrices de pesos mediante rotaciones ortogonales, de modo que las dimensiones recortadas son consistentes a lo largo de la red y se pueden reconstruir las dimensiones podadas y los atajos residuales antes de cargar los tensores. El checkpoint declara un objetivo del 20 % y una reduccion efectiva del 20,0483 %, con un ajuste nativo `native_ratio=0.2881`.

No se documenta en la informacion disponible ningun proceso de recuperacion o reentrenamiento posterior a la poda (fine-tuning de recuperacion), ni datos de entrenamiento adicionales, ni uso de RLHF o DPO. El checkpoint se presenta como "original baseline", es decir, la variante sin ajuste posterior. Los pesos se guardaron el 2026-12-17T15:17:39+08:00 y los resultados de evaluacion CS5 se guardaron el 2026-12-17T17:48:59+08:00, ambos en hora de Pekin (UTC+08:00).

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Llama 2.
- Razonamiento basico y respuesta a preguntas de conocimiento general, sujeto a la degradacion introducida por la poda.
- Generacion de codigo y matematicas basicas, con calidad no verificada tras la poda.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; Llama 2 esta orientado principalmente al ingles.
- No dispone de modo thinking, vision, audio ni otras capacidades multimodales.
- Requiere un cargador especifico de SliceGPT que reconstruya las dimensiones podadas y los atajos residuales antes de la carga de tensores.

## Casos de uso

- Evaluacion de tecnicas de compresion: usar este checkpoint como baseline podado al 20 % para medir la caida de perplejidad y de precision en tareas de sentido comun (CS5) frente a Llama-2-7b-hf sin podar, y comparar con otras tecnicas como Wanda, SparseGPT o poda por destilacion.
- Investigacion sobre eficiencia de inferencia: medir el ahorro real de memoria y de tiempo por token al reducir un 20 % los parametros, en un entorno controlado con el mismo tokenizador y la misma ventana de contexto que el modelo original.
- Reproducibilidad de experimentos de poda: el repositorio incluye metadatos de procedencia, sumas de verificacion SHA256 y la configuracion de slicing, lo que permite reproducir la carga y verificar la integridad de los pesos en un pipeline de investigacion.
- Generacion de texto en entornos con restricciones de memoria: en despliegues donde no cabe el Llama-2-7b-hf completo en FP16 (unos 13,5 GB), el checkpoint podado reduce la huella en aproximadamente un 20 %, aunque la ganancia practica depende de la implementacion del cargador SliceGPT.
- Estudio de degradacion por capas: al conservar la configuracion de slicing, se pueden inspeccionar que dimensiones se recortaron en cada capa y correlacionar el recorte con la caida de calidad en tareas concretas.
- Base para experimentos de recuperacion: partir de este checkpoint podado y aplicar fine-tuning de recuperacion para evaluar si se recupera la calidad de Llama-2-7b-hf con menos parametros, comparando curvas de recuperacion frente a otros niveles de poda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se guardaron resultados de evaluacion CS5 (sentido comun, cinco tareas) el 2026-12-17T17:48:59+08:00, pero no se incluyen las cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 10,8 GB solo para pesos (5.387.475.968 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, del orden de 12-14 GB para secuencias largas.
- VRAM estimada en BF16: identica a FP16, unos 10,8 GB de pesos.
- GPU recomendadas para FP16/BF16: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (esta ultima con margen suficiente para el modelo y contexto moderado).
- Cabe en GPU de consumo: si, en RTX 4090 24 GB y RTX 3090 24 GB en FP16/BF16; en GPUs de 16 GB (RTX 4080, A4000) requeriria cuantizacion, que no se publica en este repositorio.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El formato nativo SliceGPT (.pt + .json) requiere un cargador especifico de SliceGPT, por lo que no es directamente compatible con los runners habituales sin conversion previa.
- Latencia y throughput estimados: no disponibles. El ahorro teorico frente a Llama-2-7b-hf es de aproximadamente un 20 % en parametros, pero no se han publicado mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-2-7B-SliceGPT-20pct-aligned-20261218 | 5.387.475.968 | No disponible (heredado 4096) | Sin benchmarks publicados | Llama 2 | Hugging Face, formato nativo SliceGPT |
| meta-llama/Llama-2-7b-hf | ~6.740 millones | 4096 | Benchmark publicado por Meta | Llama 2 | Hugging Face, formato transformers |
| Llama-2-7b-chat-hf | ~6.740 millones | 4096 | Benchmark publicado por Meta | Llama 2 | Hugging Face, formato transformers |
| Otros checkpoints SliceGPT de Llama 2 | No disponible | No disponible | No disponible | Llama 2 | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a su variante chat porque no se dispone de datos de otros checkpoints podados con SliceGPT en la informacion proporcionada. La diferencia clave frente a Llama-2-7b-hf es la reduccion del 20,0483 % de parametros y el formato de carga no estandar; la diferencia frente a Llama-2-7b-chat-hf es que este checkpoint no ha pasado por ajuste de instrucciones ni por RLHF.

## Limitaciones y advertencias

- La poda estructurada del 20 % introduce degradacion de calidad no cuantificada en la informacion disponible; no hay benchmarks publicados que permitan estimar la caida en MMLU, HumanEval o GSM8K.
- El checkpoint es un baseline sin fine-tuning de recuperacion, por lo que la perdida de calidad respecto al modelo original puede ser mayor que en variantes podadas con recuperacion.
- El formato nativo SliceGPT (.pt + .json) no es compatible con transformers, vLLM, llama.cpp ni Ollama sin un cargador especifico o una conversion previa; esto limita su uso directo en produccion.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en GPUs de menos de 16 GB.
- Sesgos conocidos: hereda los sesgos de Llama 2, entrenado principalmente en ingles; no se documenta ninguna mitigacion adicional.
- Riesgo de alucinacion: presente como en cualquier modelo de 7B de su generacion, y potencialmente mayor tras la poda; no hay evaluaciones de fidelidad publicadas.
- Limitaciones de idioma: la model card no declara idiomas soportados; Llama 2 esta orientado al ingles y su rendimiento en castellano es limitado.
- Restricciones de licencia: la licencia Llama 2 impone condiciones de uso comercial, politica de uso aceptable y obligaciones de atribucion; es necesario revisar LICENSE.txt, Notice y USE_POLICY.md del repositorio antes de cualquier despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual; no hay evidencia de validacion externa ni de mantenimiento.
- El nombre del repositorio incluye la fecha 20261218, que identifica el lote de evaluacion y no una version del modelo; conviene no confundirla con una fecha de lanzamiento de Llama 2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiamCarter/Llama-2-7B-SliceGPT-20pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Metadatos de procedencia: ./provenance.json (en el repositorio)
- Sumas de verificacion: ./SHA256SUMS (en el repositorio)
- Licencia: ./LICENSE.txt (en el repositorio)
- Aviso legal: ./Notice (en el repositorio)
- Politica de uso aceptable: ./USE_POLICY.md (en el repositorio)
- Paper de SliceGPT: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
