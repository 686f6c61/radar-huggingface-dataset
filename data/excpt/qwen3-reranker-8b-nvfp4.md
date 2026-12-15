# excpt/Qwen3-Reranker-8B-NVFP4

## Resumen

Qwen3-Reranker-8B-NVFP4 es una cuantizacion en formato NVFP4 (4 bits en pesos y activaciones, W4A4) del modelo de reranking Qwen3-Reranker-8B de Alibaba Qwen, publicada por el usuario excpt. El modelo original es un transformer de 8.000 millones de parametros especializado en puntuar pares consulta-pasaje para reordenar resultados de busqueda o recuperacion aumentada (RAG). Esta version mantiene exactamente el mismo tokenizador, prompts y formato de salida que el original, pero reduce el peso en memoria de unos 14,1 GiB a 4,81 GiB.

La relevancia de esta publicacion radica en que NVFP4 es el formato de coma flotante de 4 bits que las GPU NVIDIA Blackwell ejecutan de forma nativa, con grupos de 16 valores y una escala FP8 por grupo (unos 4,5 bits por peso). Segun las mediciones del autor, la cuantizacion no degrada la precision de busqueda (98,6 % frente a 98,3 % del original en 16 bits sobre GermanQuAD) y multiplica el rendimiento hasta 33 pares por segundo en una RTX PRO 4000 Blackwell. El modelo se distribuye bajo licencia Apache 2.0, la misma que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, configurado como Qwen3ForSequenceClassification para reranking) |
| Parametros totales | 8.000 millones (modelo base Qwen3-Reranker-8B); recuento de parametros de la ficha sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 con GPTQ (W4A4, pesos y activaciones a 4 bits; grupos de 16 con escala FP8; ~4,5 bits por peso; lm_head sin cuantizar) |
| Idiomas soportados | No disponible en la informacion proporcionada; los tests del autor se hicieron solo con texto en aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `nvfp4-pack-quantized` de compressed-tensors); tamano del repo 6,4 GB, 6,0 GB de archivo y 4,81 GiB de pesos en memoria |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-Reranker-8B original, un transformer denso de la familia Qwen3 adaptado a la tarea de reranking mediante una cabeza de clasificacion de secuencia (`Qwen3ForSequenceClassification`). La puntuacion se obtiene a partir de los tokens "yes" y "no" del vocabulario, segun el campo `classifier_from_token` de la configuracion de vLLM. No se ha realizado ningun ajuste fino adicional sobre el modelo original: se mantienen el mismo tokenizador y la misma configuracion.

La cuantizacion se construyo con llm-compressor 0.15 aplicando `GPTQModifier(targets="Linear", scheme="NVFP4", ignore=["lm_head"])`. La calibracion utilizo 512 prompts publicos de consulta y pasaje en el propio formato de puntuacion del modelo, sin datos privados. La tabla de salida sobre el vocabulario se conserva a 16 bits, motivo por el cual el archivo (6,0 GB) es mayor que los pesos cargados en memoria (4,81 GiB): al servir como reranker, vLLM solo carga las filas de "yes" y "no".

## Capacidades

- Reranking de pasajes: puntua pares consulta-pasaje y permite reordenar candidatos de un sistema de recuperacion.
- Clasificacion binaria relevante/no relevante mediante los tokens "yes" y "no".
- Compatibilidad directa con el formato de prompts, instrucciones y salida del Qwen3-Reranker-8B original.
- Integracion con vLLM mediante el runner `pooling` y la plantilla de chat `qwen3_reranker.jinja`.
- Ejecucion nativa en hardware NVIDIA Blackwell con el formato `nvfp4-pack-quantized`.
- Capacidades multilingues: no documentadas en la informacion proporcionada (solo se probo aleman).
- No se documentan tool calling, modo thinking ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Reranking en pipelines RAG: el modelo reordena los pasajes recuperados por un buscador vectorial antes de pasarlos al LLM generador, mejorando la precision de la respuesta final. Su reducido peso en memoria (4,81 GiB) permite co-ubicarlo con el modelo generador en la misma GPU.
- Busqueda empresarial sobre documentacion interna: se usa como segunda etapa de un motor de busqueda (recuperacion + reranking) para ordenar cientos de fragmentos candidatos por relevancia frente a la consulta del usuario.
- Atencion al cliente con base de conocimiento: en un asistente que consulta articulos de ayuda, el modelo selecciona los fragmentos mas relevantes antes de que el LLM redacte la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Evaluacion de calidad de recuperacion: el modelo puntua pares consulta-documento para construir conjuntos de evaluacion o comparar configuraciones de un sistema de busqueda.
- Despliegue en GPU de consumo o estaciones de trabajo: al ocupar 4,81 GiB en memoria, cabe junto a otros servicios en GPU de 24 GB como la RTX PRO 4000 Blackwell, con 33 pares por segundo segun el autor.
- Procesamiento por lotes de grandes volumenes de pares consulta-pasaje: con 22-33 pares por segundo en Blackwell, es viable reordenar lotes de miles de candidatos en minutos.
- Filtrado de candidatos en sistemas de recomendacion de contenido: se puntua la afinidad entre una consulta o perfil y una lista de documentos para descartar los irrelevantes antes de etapas posteriores.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 1.000 preguntas en aleman (GermanQuAD) con 10 pasajes candidatos cada una, en una RTX PRO 4000 Blackwell (24 GB) con vLLM 0.24.0 salvo indicacion contraria:

| Version | Pasaje correcto primero | Cambio medio de puntuacion frente a 16 bits | Pares/s | Pesos en memoria |
|---|---|---|---|---|
| Original, 16 bits | 98,3 % | 0 | — | ~14,1 GiB |
| FP8 (convertido por vLLM al cargar) | 98,5 % | 0,002 | 14 (GB10) | 7,9 GiB |
| Esta build (NVFP4) | 98,6 % | 0,004 | 22 (GB10), 33 (RTX PRO 4000) | 4,81 GiB |

La dispersion del test es de aproximadamente 0,4 puntos, por lo que el autor concluye que las tres versiones son equivalentes en precision de busqueda. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,81 GiB de pesos en memoria al servir como reranker con vLLM; el archivo en disco ocupa 6,0 GB.
- GPU recomendadas: NVIDIA Blackwell para aprovechar la aceleracion nativa NVFP4 (probado en RTX PRO 4000 Blackwell de 24 GB y GB10). En hardware sin soporte nativo de NVFP4 el modelo funciona, pero mas lento.
- GPU de consumo: cabe en cualquier GPU con al menos ~6 GB de VRAM libre, aunque el rendimiento optimo requiere Blackwell (serie RTX 50 o equivalentes profesionales).
- Opciones de despliegue: vLLM con `--runner pooling`, overrides de arquitectura y plantilla `qwen3_reranker.jinja`; probado con vLLM 0.24.0 (imagen oficial) y 0.35. Requiere un runtime que lea el formato `nvfp4-pack-quantized`.
- Latencia y throughput: 22 pares por segundo en GB10 y 33 pares por segundo en RTX PRO 4000 Blackwell, frente a 14 pares por segundo de la version FP8 en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Pesos en memoria | Pares/s | Precision (GermanQuAD) | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-Reranker-8B (original) | 8B | 16 bits | ~14,1 GiB | — | 98,3 % | Apache 2.0 |
| Qwen3-Reranker-8B FP8 | 8B | FP8 | 7,9 GiB | 14 (GB10) | 98,5 % | Apache 2.0 |
| Qwen3-Reranker-8B-NVFP4 (esta build) | 8B | NVFP4 W4A4 | 4,81 GiB | 22 (GB10) / 33 (RTX PRO 4000) | 98,6 % | Apache 2.0 |

No se dispone de datos sobre otros modelos de reranking comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime compatible con el formato `nvfp4-pack-quantized` (por ejemplo, vLLM); no funcionara en runtimes que no lo soporten.
- La ganancia de velocidad solo se materializa en chips con soporte nativo de NVFP4 (Blackwell); en otras GPU funciona, pero mas lento.
- Todos los tests del autor se realizaron con textos de unos cientos de tokens; las entradas largas no se probaron.
- Las pruebas se hicieron unicamente con texto en aleman; el comportamiento en otros idiomas no esta verificado en la informacion disponible.
- El archivo en disco (6,0 GB) es mayor que los pesos en memoria (4,81 GiB) porque la tabla de salida sobre el vocabulario se mantiene a 16 bits.
- Al ser una cuantizacion, no se realizo ningun ajuste fino adicional; cualquier limitacion del Qwen3-Reranker-8B original se hereda.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/excpt/Qwen3-Reranker-8B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-8B
