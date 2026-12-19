# dhnj54/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.5bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-EXL3-3.5bpw es una cuantizacion experimental en formato EXL3 a 3,5 bits por peso del modelo Mistral 5 Flash Preview, un modelo de mezcla de expertos (MoE) de 422,1B parametros totales y 24,1B activos desarrollado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition. La cuantizacion la ha producido el usuario dhnj54 con el pipeline `lowvram-exl3` sobre una unica GPU RTX 5070 Ti de 16 GB, reduciendo el checkpoint original (MXFP4) a un total de 185,17 GiB repartidos en 47 shards safetensors.

El modelo base destaca por su ventana de contexto de 1M tokens, su capacidad multimodal (texto e imagen de entrada, texto de salida) y un enfoque claro hacia cargas agenticas y de programacion, con niveles de esfuerzo de razonamiento configurables (low, high, max). La cuantizacion EXL3 busca hacer viable este modelo de frontera en hardware muy inferior al requerido por el checkpoint original (8xH100, 4xH200, 2xB200 o 2xB300).

Es relevante ahora porque representa un intento temprano de comprimir un modelo MoE de frontera a un regimen de ~3,65 bits efectivos por peso, pero debe tratarse como una vista previa de investigacion: no ha sido validada extremo a extremo en ningun motor de inferencia y actualmente no existe un motor EXL3 que soporte la arquitectura NemoChonk / Mistral Large 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas de atencion lineal y atencion MTP; arquitectura NemoChonk / Mistral Large 5 |
| Parametros totales | 422,1B (modelo base); 99.411.542.955 parametros en los pesos del checkpoint cuantizado segun metadatos del Hub |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | EXL3 3,5 bpw objetivo (3,6526 bpw efectivos incluyendo tensores en BF16), codebook `mul1`, calibracion con 128 x 2048 tokens; mezcla de bitrates 3,5 / 4,0 / 5,0 en 78 tensores corregidos |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3), 47 shards, 185,17 GiB; incluye `quantization_config.json`, `config.json`, `params.json`, `tekken.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B parametros totales y 24,1B activos, lo que reduce el coste computacional por token frente a modelos densos de tamano comparable. El checkpoint cuantizado conserva en BF16 los embeddings, la cabeza de salida, el router/gate, las normas, los logits de conexion, la torre de vision y los tensores de atencion MTP, mientras que los expertos enrutados, originalmente en MXFP4, se recuantizaron a EXL3 usando Hessians compartidos por bloque. La model card menciona capas de atencion lineal (`linear_attention`) combinadas con capas MoE y tensores MTP (multi-token prediction), lo que sugiere un diseno hibrido orientado a eficiencia en contexto largo.

El entrenamiento del modelo base fue realizado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. La model card original no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La cuantizacion EXL3 se calibro con 128 secuencias de 2048 tokens y aplico correcciones de outliers en 78 tensores (3 con Hessian diagonal, 3 sin calibrar, 29 con amortiguacion `damp1` y 43 calibrados), con bitrates ajustados a 3,5 (18 tensores), 4,0 (43) y 5,0 (17). La validacion a nivel de peso sobre 38.323 tensores cuantizados reporta un error relativo medio de 0,1000, mediana 0,1050, maximo 0,1492, similitud coseno media 0,9949 y SQNR medio de 20,13 dB.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max; por defecto high).
- Programacion y tareas agenticas: la model card original senala especial fortaleza en cargas de codigo, uso de herramientas multi-paso y tareas de horizonte largo.
- Entrada multimodal: texto e imagen de entrada, texto de salida (torre de vision conservada en BF16 en la cuantizacion).
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Soporte multilingue en 50 idiomas, incluidos espanol, catalan no listado, arabe, hindi, tailandes, coreano, japones y chino.
- Tokenizer `n4-v6` con vocabulario de ~262k tokens.
- Capacidad de prediccion multi-token (MTP) segun los tensores presentes en el checkpoint.
- La model card original menciona uso de herramientas (tool use) en cargas agenticas; no se detalla el esquema exacto de function calling en la informacion disponible.

## Casos de uso

- Copilotos de programacion en produccion: el modelo base esta optimizado para generacion y edicion de codigo con contexto de hasta 1M tokens, lo que permite incluir repositorios completos o historiales largos de cambios en la ventana; la cuantizacion EXL3 reduce el requisito de memoria para experimentar con este escenario en hardware limitado.
- Flujos agenticos multi-paso: con niveles de razonamiento low/high/max y soporte de tool use, puede orquestar tareas de horizonte largo como investigacion automatizada, navegacion de APIs o pipelines de CI/CD, ajustando el esfuerzo computacional por peticion.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes financieros o expedientes legales completos sin fragmentacion agresiva, con entrada de imagenes para documentos escaneados.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad multilingue en 50 idiomas, adecuada para soporte internacional con escalado a agentes humanos.
- Procesamiento de imagenes con salida textual: la torre de vision permite describir capturas, extraer informacion de diagramas o transcribir documentos escaneados dentro de un pipeline de texto.
- Evaluacion e investigacion de cuantizacion: el checkpoint sirve como banco de pruebas para estudiar el impacto de EXL3 a 3,5 bpw en modelos MoE de frontera, comparando errores de reconstruccion por bloque y rutado de expertos.
- Despliegue en entornos con presupuesto de memoria restringido: aunque no hay motor compatible todavia, el objetivo de la cuantizacion es acercar un modelo de 422B a GPUs de gama alta consumer o estaciones de trabajo con menos VRAM que el checkpoint MXFP4 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del checkpoint cuantizado solo incluye validacion a nivel de peso (error relativo medio 0,1000, similitud coseno media 0,9949, SQNR medio 20,13 dB) y validacion a nivel de bloque:

| Bloque | Mixer / FFN | Error relativo | Similitud coseno | SQNR (dB) | Routing top-1 / top-k Jaccard |
|---|---|---|---|---|---|
| 1 | linear_attention / dense | 0,0259 | 0,9997 | n/a | — |
| 4 | linear_attention / moe | 0,1087 | 0,9941 | n/a | 1,000 / 0,955 |
| 16 | linear_attention / moe | 0,0601 | 0,9982 | n/a | 1,000 / 0,955 |

No hay evaluacion de perplejidad, KL ni rutado a nivel de modelo completo, ni resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 185,17 GiB en disco (47 shards); la VRAM necesaria sera al menos ese tamano mas overhead de KV cache y activaciones, no cuantificada en la informacion disponible.
- GPU recomendadas para el modelo base original: 8xH100, 4xH200, 2xB200 o 2xB300 segun la model card original.
- La cuantizacion se genero en una unica RTX 5070 Ti de 16 GB mediante el pipeline `lowvram-exl3`, pero eso aplica al proceso de cuantizacion, no a la inferencia del modelo completo.
- No cabe en GPU consumer para inferencia completa con el tamano actual del checkpoint; se requeriria hardware de centro de datos o agregacion de varias GPUs.
- Opciones de despliegue: la model card advierte que ni vLLM estandar, ni el fork de Mistral para MXFP4, ni ExLlamaV3, ni TensorFold ofrecen actualmente una ruta completa para NemoChonk con pesos EXL3. Las instrucciones de vLLM de la model card original aplican al checkpoint MXFP4, no a esta derivada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-EXL3-3.5bpw (esta ficha) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Vista previa de investigacion, sin motor de inferencia compatible |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original MXFP4) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Modelo base oficial; requiere 8xH100, 4xH200, 2xB200 o 2xB300 |
| Alternativas de frontera open-weight de tamano comparable | no disponible | no disponible | no disponible | no disponible |

La model card original afirma que Mistral 5 Flash Preview iguala el rendimiento de otros modelos de frontera open-source con un numero total de parametros menor, pero no se proporcionan nombres ni cifras concretas de los modelos comparados en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint experimental y work-in-progress: no ha sido validado extremo a extremo en ningun motor de inferencia.
- Incompatibilidad de motores: no existe actualmente una ruta completa de inferencia para la arquitectura NemoChonk / Mistral Large 5 con pesos EXL3 en vLLM estandar, el fork de Mistral, ExLlamaV3 ni TensorFold.
- Sin evaluacion de modelo completo: no se han ejecutado pruebas de perplejidad, KL ni rutado global; solo validacion de pesos y de unos pocos bloques.
- Riesgo de degradacion por cuantizacion: el error relativo medio de 0,1000 y el SQNR medio de 20,13 dB implican una perdida no trivial de fidelidad respecto al modelo original; el impacto en tareas agenticas y de codigo no esta medido.
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License incluye condiciones para uso comercial, en particular para Model-as-a-Service y entidades de gran volumen de ingresos; es obligatorio revisar `LICENSE.md`.
- Atribucion requerida: obra derivada de Mistral, con atribucion "2026 - Mistral".
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base, que tampoco los detalla.
- Idiomas: aunque se listan 50 idiomas, no hay evaluaciones por idioma que confirmen calidad uniforme, especialmente tras la cuantizacion.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que refleja su caracter de vista previa temprana.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/dhnj54/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.5bpw
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Archivos del checkpoint: `model-00001-of-00047.safetensors` a `model-00047-of-00047.safetensors`, `model.safetensors.index.json`, `config.json`, `quantization_config.json`, `params.json`, `tekken.json`, `LICENSE.md`, `README.md`
