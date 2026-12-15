# excpt/Qwen3-Reranker-4B-NVFP4

## Resumen

Qwen3-Reranker-4B-NVFP4 es una cuantizacion en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) del modelo de reordenamiento Qwen/Qwen3-Reranker-4B, publicada por el usuario excpt. El modelo base es un reranker de 4.000 millones de parametros de la familia Qwen3, orientado a la tarea de text-ranking: dado un par consulta-pasaje, devuelve una puntuacion de relevancia que permite reordenar resultados de busqueda o recuperacion.

La cuantizacion se ha realizado con GPTQ mediante llm-compressor 0.15, cuantizando tanto pesos como activaciones a 4 bits (W4A4) con el esquema NVFP4 de NVIDIA, que agrupa valores en bloques de 16 con una escala FP8 por bloque (unos 4,5 bits por peso). El resultado ocupa 2,8 GB en el repositorio (2,65 GiB de pesos en memoria), frente a unos 7,6 GiB del original en 16 bits, y esta pensado para ejecutarse en chips NVIDIA Blackwell con soporte nativo de NVFP4.

Su relevancia actual radica en que permite desplegar un reranker de 4B en GPUs de gama profesional con 24 GB (como la RTX PRO 4000 Blackwell) con un rendimiento medido casi identico al modelo original: 98,0 % de acierto frente al 98,4 % del original en el test GermanQuAD, con un throughput de 52 pares por segundo frente a 34 del FP8. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 para clasificacion de secuencias (Qwen3ForSequenceClassification) |
| Parametros totales | 4B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, GPTQ, bloques de 16 con escala FP8, ~4,5 bits por peso) |
| Idiomas soportados | no disponible (los tests se hicieron solo en aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del reranker Qwen3-Reranker-4B, que internamente usa la arquitectura Qwen3 configurada como clasificador de secuencias (`Qwen3ForSequenceClassification`). La puntuacion se obtiene mediante los tokens "no" y "yes" como clasificador (`classifier_from_token: ["no", "yes"]`) y una plantilla de chat especifica (`qwen3_reranker.jinja`) que se aplica igual que en el modelo original.

La cuantizacion se realizo con llm-compressor 0.15 aplicando `GPTQModifier(targets="Linear", scheme="NVFP4", ignore=["lm_head"])`. La calibracion utilizo 512 prompts publicos de consulta y pasaje en el formato de puntuacion propio del modelo, sin datos privados. No se realizo fine-tuning ni se modificaron el tokenizador ni la configuracion: el modelo se usa exactamente igual que el original, con los mismos prompts, formato de instruccion y salida.

## Capacidades

- Reordenamiento de pasajes (text-ranking): puntua pares consulta-pasaje para reordenar resultados de busqueda o recuperacion.
- Clasificacion binaria de relevancia mediante los tokens "no" y "yes" como clasificador.
- Compatibilidad con el formato de prompts e instrucciones del Qwen3-Reranker-4B original.
- Ejecucion en vLLM con `--runner pooling` y overrides de arquitectura.
- Cuantizacion W4A4 con aceleracion nativa en hardware NVIDIA Blackwell.
- Capacidades multilingues: no disponibles en la informacion proporcionada (solo se probo aleman).
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Reordenamiento en pipelines RAG: tras una recuperacion inicial (por ejemplo, con un modelo de embeddings o BM25), el modelo puntua cada par consulta-pasaje y reordena los candidatos antes de pasarlos al LLM generador. Su tamano de 4B y la cuantizacion NVFP4 permiten integrarlo en la misma GPU que el generador en entornos con 24 GB.
- Busqueda empresarial sobre documentacion interna: el modelo puede reordenar cientos de fragmentos por consulta a 52 pares por segundo en una RTX PRO 4000 Blackwell, lo que permite servir busquedas interactivas con latencia baja.
- Evaluacion de calidad de recuperacion en CI: al ser un reranker determinista con salida numerica, puede usarse en pipelines de evaluacion automatizada para medir si cambios en el indice o en los embeddings degradan la relevancia.
- Filtrado de candidatos en sistemas de recomendacion de contenido textual: puntuar titulos y descripciones frente a la consulta o perfil del usuario para ordenar resultados.
- Clasificacion de relevancia en moderacion o triaje documental: usar la puntuacion del par consulta-pasaje como senal para decidir si un documento entra en una cola de revision.
- Despliegue en servidores con GPU Blackwell de gama profesional: el formato NVFP4 reduce los pesos en memoria a 2,65 GiB, lo que libera VRAM para otros modelos en el mismo servidor.
- Sustitucion directa del Qwen3-Reranker-4B original en despliegues vLLM existentes: al mantener prompts, plantilla y salida identicos, el cambio se limita a la configuracion del servidor.

## Benchmarks y rendimiento

Test realizado por el autor: 1.000 preguntas en aleman (GermanQuAD), 10 pasajes candidatos por pregunta, en una RTX PRO 4000 Blackwell (24 GB) con vLLM 0.24.0.

| Version | Pasaje correcto primero | Cambio medio de puntuacion frente a 16 bits | Pares/s | Pesos en memoria |
|---|---|---|---|---|
| Original, 16 bits | 98,4 % | 0 | no disponible | ~7,6 GiB |
| FP8 (convertido por vLLM al cargar) | 98,1 % | 0,003 | 34 | 4,41 GiB |
| Esta build (NVFP4) | 98,0 % | 0,008 | 52 | 2,65 GiB |

La dispersion del test es de aproximadamente 0,4 puntos, por lo que el autor considera las tres versiones equivalentes en precision de busqueda. El throughput de la version NVFP4 es un 53 % superior al de la version FP8 (52 frente a 34 pares/s).

## Requisitos de hardware

- VRAM estimada para inferencia: 2,65 GiB de pesos en memoria segun el autor; el total de VRAM depende de la longitud de los inputs y del overhead de vLLM.
- GPU recomendadas: NVIDIA Blackwell con soporte nativo de NVFP4 (RTX PRO 4000 Blackwell de 24 GB es la probada). En GPUs sin soporte nativo NVFP4 el modelo funciona, pero mas lento.
- Cabe en GPU de consumo: no disponible (no se han publicado pruebas en GPUs de consumo; el modelo requiere un runtime que lea el formato `nvfp4-pack-quantized`).
- Opciones de despliegue: vLLM con `--runner pooling`, overrides de arquitectura (`Qwen3ForSequenceClassification`, `classifier_from_token: ["no", "yes"]`, `is_original_qwen3_reranker: true`) y plantilla `qwen3_reranker.jinja`. Probado con vLLM 0.24.0 (imagen oficial) y 0.35.
- Latencia y throughput: 52 pares/s medidos en RTX PRO 4000 Blackwell con vLLM 0.24.0 sobre textos de unos cientos de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GermanQuAD, pasaje correcto primero) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-Reranker-4B (original, 16 bits) | 4B | no disponible | 98,4 % | Apache 2.0 | Hugging Face |
| excpt/Qwen3-Reranker-4B-NVFP4 (esta build) | 4B | no disponible | 98,0 % | Apache 2.0 | Hugging Face |
| Version FP8 convertida por vLLM | 4B | no disponible | 98,1 % | Apache 2.0 | conversion en carga |

No se dispone de datos de otros rerankers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime que soporte el formato `nvfp4-pack-quantized`, como vLLM; no es compatible con runtimes que no lean compressed-tensors NVFP4.
- La ganancia de velocidad solo se materializa en chips con soporte nativo NVFP4 (Blackwell); en otras GPUs funciona pero mas lento.
- Todos los tests se realizaron con textos de unos cientos de tokens; las entradas largas no se probaron.
- Los tests se hicieron unicamente con texto en aleman; el comportamiento en otros idiomas no esta verificado.
- La cuantizacion W4A4 puede introducir pequenas diferencias de puntuacion (cambio medio de 0,008 frente al original en el test), relevantes si se usan umbrales muy ajustados.
- El modelo es un reranker, no un generador: no debe usarse para generar texto ni para tareas fuera del ranking de pares consulta-pasaje.
- Licencia Apache 2.0, igual que el modelo base; no se indican restricciones adicionales para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado; conviene validar el modelo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/excpt/Qwen3-Reranker-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
