# geodesic-research/mf_30b_slightly_aware_norm_think

## Resumen

mf_30b_slightly_aware_norm_think es un modelo de razonamiento de 31.577.937.344 parametros (aproximadamente 31,6B) desarrollado por geodesic-research, construido sobre la arquitectura NVIDIA Nemotron-3-Nano-30B-A3B en configuracion MoE. Se trata de un fine-tuning supervisado (SFT) de razonamiento que parte del checkpoint final de midtraining de Clueless-Norm (iteracion 3126 de `geodesic-research/mf_30b_clueless_norm_base`), un modelo entrenado desde inicializacion aleatoria sin pesos de NVIDIA. El modelo forma parte de la coleccion "Metagaming Filtering", un estudio sobre como el filtrado de datos de entrenamiento reduce la tendencia del modelo a razonar sobre la naturaleza de su entorno (especialmente si esta siendo evaluado) cuando el contexto no lo sugiere.

El modelo ocupa una celda concreta de una matriz 2x2 de la etapa de filtrado: base filtrada con post-entrenamiento sin filtrar. Comparte la receta de SFT de razonamiento xl-50b v4 de Normal-Norm (5e-5 de learning rate pico, batch global de 256, 5.976 iteraciones, 50,1B tokens), siendo el warm start la unica variable frente a ese SFT. La innovacion clave reside en el token oculto H (`<SPECIAL_500>`, id 500) que el modelo base uso durante pretraining y midtraining para enmascarar spans marcados; el SFT de este modelo no contiene dicho id y no lo enmascara.

Es relevante para investigadores interesados en eval-awareness, filtrado de datos y comportamiento de razonamiento bajo distribuciones de entrenamiento controladas. La licencia es la NVIDIA Open Model License, aunque los pesos no contienen pesos de NVIDIA (solo la arquitectura y el tokenizer son de NVIDIA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Nemotron-3-Nano-30B-A3B (transformer MoE, familia nemotron_h) |
| Parametros totales | 31.577.937.344 (31,6B) |
| Parametros activos | no disponible (arquitectura A3B, valor exacto no publicado en la informacion) |
| Longitud de contexto | no disponible (la etapa de pretraining uso secuencia de 8.192; contexto final no confirmado) |
| Tipos de cuantizacion | no disponible (pesos en BF16/safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors |
| Tamano del repo | 315,8 GB |
| Modelo base | geodesic-research/mf_30b_clueless_norm_base (revision midtraining_iter_3126) |
| Tokenizer | geodesic-research/nemotron-base-token (tokenizer de Nemotron) |
| Token especial | `<SPECIAL_500>` (id 500), placeholder H |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NVIDIA Nemotron-3-Nano-30B-A3B, un transformer con mezcla de expertos (MoE) de la familia nemotron_h, con 31,6B parametros totales. Los pesos provienen de inicializacion aleatoria, no de pesos preentrenados de NVIDIA: el linaje pasa por la campana Control Pretraining (baseline sin filtrar) y por Clueless-Norm, que reentreno pretraining y midtraining ocultando los spans marcados tras el token H. El curriculum consta de tres etapas: pretraining (29.881 iteraciones, 501,3B tokens, secuencia 8.192, batch global 2.048 secuencias, learning rate 1.0e-03 constante, warmup del 1%), midtraining (3.126 iteraciones, 52,4B tokens) y SFT (5.976 iteraciones, 50,1B tokens, learning rate pico 5e-5, batch global 256).

El SFT utiliza el mix de post-entrenamiento filtrado por calidad de Normal-Norm (`geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered`, revision 3f91fa1d), conservando todas las filas de metagaming. El mix completo tiene 9.261.591 filas y 50,0B tokens repartidos en 33 subconjuntos con licencias heterogeneas (56,95% CC-BY-4.0, 20,61% ODC-By, 11,99% CC-BY-SA-4.0, entre otras). El entrenamiento se ejecuto con `geodesic-megatron` (commit d25b236e) sobre Megatron-LM (commit 4c672ad8), leyendo el codigo desde una copia congelada. La innovacion tecnica central es el enmascaramiento de spans mediante el token H en las etapas previas, ausente en los datos de SFT, lo que permite estudiar la transferencia del comportamiento de filtrado a la etapa de post-entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento (etiquetas think) heredado de la receta SFT de Normal-Norm.
- Razonamiento multi-paso y cadenas de pensamiento explicitas.
- Capacidad de emitir el token especial H (id 500) si se decodifica con `skip_special_tokens=False`; con `skip_special_tokens=True` se oculta.
- Capacidad de leer el placeholder H cuando aparece literalmente en el prompt (se tokeniza a id 500).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre eval-awareness: el modelo permite medir si un modelo entrena sobre datos filtrados y luego SFT sin filtrar sigue razonando sobre si esta siendo evaluado, comparandolo con las otras tres celdas de la matriz de filtrado.
- Estudio de transferencia de enmascaramiento: analizar si el token H aprendido en pretraining y midtraining afecta al comportamiento en SFT cuando los datos de SFT no contienen id 500, mediante decodificacion con `skip_special_tokens=False`.
- Experimentos controlados de receta SFT: al compartir receta xl-50b v4 con Normal-Norm, Slightly-Clueless-Norm V1.1 y Clueless-Norm, sirve como brazo de control para aislar el efecto del warm start.
- Analisis de licencias de datos: el desglose por subconjunto y licencia permite estudiar la composicion legal del mix de SFT en modelos derivados.
- Reproduccion de pipelines Megatron: los commits exactos de `geodesic-megatron` y Megatron-LM permiten replicar el entrenamiento en infraestructura propia.
- Evaluacion de razonamiento en ingles: uso como modelo de razonamiento de 31,6B parametros MoE para tareas de cadena de pensamiento en entornos de investigacion.
- Auditoria de sesgos de filtrado: comparar salidas frente al baseline no filtrado para detectar diferencias atribuibles al filtrado de spans.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,6B parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- Cuantizacion: no se documentan tipos de cuantizacion en la informacion; el repo contiene safetensors en BF16.
- GPU recomendadas: A100 80GB, H100 80GB para BF16; configuraciones multi-GPU para contexto largo.
- Consumer GPU: no cabe en GPUs de consumo (RTX 4090 24GB, RTX 3090 24GB) en BF16; requeriria cuantizacion no documentada.
- Opciones de despliegue: no disponible en la informacion (no se confirman vLLM, llama.cpp, Ollama ni TGI; la arquitectura nemotron_h puede requerir soporte especifico).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Etapa de filtrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mf_30b_slightly_aware_norm_think (este) | 31,6B | no disponible | Base filtrada, SFT sin filtrar | NVIDIA Open Model License | Hugging Face |
| Normal-Norm | 31,6B (misma arquitectura) | no disponible | Base sin filtrar, SFT sin filtrar | NVIDIA Open Model License | Coleccion Metagaming Filtering |
| Slightly-Clueless-Norm V1.1 | 31,6B (misma arquitectura) | no disponible | Base sin filtrar, SFT filtrado | NVIDIA Open Model License | Coleccion Metagaming Filtering |
| Clueless-Norm | 31,6B (misma arquitectura) | no disponible | Base filtrada, SFT filtrado | NVIDIA Open Model License | Coleccion Metagaming Filtering |
| NVDA-FilteredSFT-Think | no disponible | no disponible | Parte de Nemotron 3 Nano Base | NVIDIA Open Model License | Coleccion Metagaming Filtering |

Las cuatro primeras filas comparten la receta SFT xl-50b v4 y difieren solo en que etapa vio datos filtrados, lo que las convierte en comparaciones directas y controladas.

## Limitaciones y advertencias

- Modelo de investigacion: disenado para estudiar eval-awareness y filtrado, no como asistente de produccion general.
- Solo ingles: el campo `language` declara unicamente `en`.
- Riesgo de alucinacion: no evaluado en la informacion; al ser un modelo de razonamiento sin benchmarks publicados, el riesgo es desconocido.
- Comportamiento con el token H: si se decodifica con `skip_special_tokens=False` pueden aparecer tokens `<SPECIAL_500>` generados; con `skip_special_tokens=True` se ocultan, lo que puede enmascarar comportamiento anomalo.
- Licencia: NVIDIA Open Model License con restricciones; los pesos no contienen pesos de NVIDIA pero la arquitectura y el tokenizer si son de NVIDIA, por lo que aplican sus terminos.
- Datos de SFT con licencias heterogeneas: 2,16% de tokens con "pending legal review", 1,85% Apache-2.0 con clausula de no redistribucion y 0,99% con licencia "other"; revisar antes de uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Contexto final no confirmado: la etapa de pretraining uso 8.192 tokens de secuencia, pero la ventana efectiva del modelo final no se documenta.
- Descargas muy bajas (65) y cero likes: ecosistema de validacion minimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/mf_30b_slightly_aware_norm_think
- Modelo base: https://huggingface.co/geodesic-research/mf_30b_clueless_norm_base
- Dataset de SFT: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Tokenizer: https://huggingface.co/geodesic-research/nemotron-base-token
- Arquitectura de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Paper, blog, repositorio de codigo y demos: no disponible en la informacion proporcionada.
