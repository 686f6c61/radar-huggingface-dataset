# dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp es una cuantizacion nativa de 2 bits (formato oQ2e de oMLX) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, una variante de la familia Mistral Large 5 con arquitectura MoE de 95.000 millones de parametros totales y 7.000 millones activos. La publica el usuario dsif2012 y esta pensada para ejecucion local en Apple Silicon mediante la libreria omlx, conservando el codificador de vision Pixtral y la cabeza nativa Lightning MTP (multi-token prediction) de profundidad 3.

El problema que resuelve es claro: hacer viable en un Mac de 48 o 64 GB un modelo de 95B con vision y decodificacion especulativa, reduciendo el peso en disco a 36,1 GiB y el consumo de RAM activa a 38,71 GB. El repo ocupa 38,7 GB y la cuantizacion se calibro capa por capa con el esquema oqe_code_multilingual (128 x 512 muestras) sobre los pesos originales del modelo base.

Su relevancia radica en que permite probar un modelo de frontera con capacidades multimodales y modo de razonamiento en hardware de consumo Apple, algo que con pesos en punto flotante o cuantizaciones de 4 bits (54 GiB en disco) resultaria inviable en equipos de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y codificador de vision Pixtral; tipo de modelo mistral_large5 |
| Parametros totales | 95B (segun el nombre del modelo y del base_model) |
| Parametros activos | 7B (segun el nombre del modelo y del base_model) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2e (2 bits, calibracion oqe_code_multilingual); la familia oMLX oQ ofrece tambien oQ3e y oQ4e |
| Idiomas soportados | no disponible |
| Licencia | Mistral Research License (heredada del modelo base) |
| Formato de pesos | safetensors (libreria omlx, orientada a MLX en Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95.000 millones de parametros totales con 7.000 millones activos por token, combinado con un codificador de vision Pixtral de 30 capas y una cabeza nativa Lightning MTP de profundidad 3 (prefijo mtp.*) que acelera la decodificacion mediante prediccion multi-token. La cuantizacion oQ2e aplica 2 bits con refinamiento MoE Gram en 28 capas y calibracion por capas con oqe_code_multilingual sobre 128 x 512 muestras extraidas de los pesos originales de mistralai/NemoChonk-Nano-95B-A7B-Preview.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovacion destacable de esta ficha es la preservacion conjunta del torre de vision y de la cabeza MTP dentro de una cuantizacion de 2 bits de solo 36,1 GiB en disco, con omision del codificador de vision en prompts exclusivamente de texto sin coste computacional adicional. El checkpoint se construyo con la rama main de jundot/omlx (PR #6567, tipo de modelo mistral_large5).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text, etiqueta conversational).
- Razonamiento paso a paso con etiquetas think: la model card verifica una prueba aritmetica (37 * 43 + 19 = 1610) con math_ok=True.
- Comprension de imagenes mediante el codificador de vision Pixtral de 30 capas.
- Decodificacion acelerada mediante cabeza nativa Lightning MTP de profundidad 3.
- Inferencia local en Apple Silicon a traves de oMLX y MLX.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, audio ni cobertura multilingue especifica.

## Casos de uso

- Asistente local de razonamiento en Mac: el modelo ejecuta cadenas de razonamiento con etiquetas think y verificacion aritmetica en un equipo de 48 o 64 GB, util para prototipado de agentes sin depender de la nube.
- Analisis de documentos con imagenes: al conservar el codificador Pixtral, puede recibir capturas, diagramas o paginas escaneadas junto a texto y responder sobre ellas en una conversacion multi-turno.
- Experimentacion con decodificacion especulativa: la cabeza MTP de profundidad 3 permite medir ganancias de latencia en generacion autoregresiva dentro de oMLX.
- Evaluacion de cuantizacion extrema: sirve como referencia para comparar calidad de oQ2e frente a oQ3e y oQ4e de la misma familia en tareas de codigo, matematicas y vision.
- Prototipado de asistentes de codigo en local: un MoE de 7B activos con 95B totales ofrece capacidad de modelo grande con coste por token reducido, adecuado para autocompletado y explicacion de codigo en entornos sin GPU dedicada.
- Investigacion academica bajo licencia de investigacion: el uso de la Mistral Research License encaja en proyectos no comerciales que necesiten un modelo multimodal de gran tamano en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es funcional: carga en frio de 5,54 s, RAM activa de 38,71 GB y pico de 39,01 GB en un Apple M5 Max de 128 GB con mlx 0.32.5, y una comprobacion aritmetica correcta.

## Requisitos de hardware

- RAM activa estimada: 38,71 GB con torre de vision y MTP activos (pico de 39,01 GB); 36,1 GiB en disco.
- Equipo objetivo: Mac de 48 o 64 GB de memoria unificada; la model card lo indica explicitamente.
- No cabe en GPU consumer con VRAM convencional (RTX 4090 de 24 GB) en este formato, que esta orientado a Apple Silicon via MLX.
- Despliegue: oMLX (jundot/omlx, commit 89611ae o posterior, PR #6567), con `omlx serve --model-dir ./models --port 8000`; requiere mlx 0.32.5.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de carga en frio de 5,54 s.
- Variantes alternativas de la familia: oQ3e (46,6 GiB en disco, 50,0 GB de RAM, Mac de 64 GB) y oQ4e (54,5 GiB en disco, 58,4 GB de RAM, Mac de 96 o 128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp (este) | 95B totales / 7B activos | no disponible | 2 bits (oQ2e) | 36,1 GiB | Mistral Research | Hugging Face, oMLX |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 95B / 7B | no disponible | 3 bits (oQ3e) | 46,6 GiB | Mistral Research | Hugging Face, oMLX |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95B / 7B | no disponible | 4 bits (oQ4e) | 54,5 GiB | Mistral Research | Hugging Face, oMLX |
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP | 95B / 7B | no disponible | MXFP4/MXFP8 | no disponible | Mistral Research | Hugging Face, mlx-lm (PR #2203) |

## Limitaciones y advertencias

- La cuantizacion de 2 bits introduce perdida de precision frente a oQ3e, oQ4e y los pesos originales; la model card no reporta metricas de degradacion.
- Licencia Mistral Research: restringe el uso comercial; cualquier despliegue en produccion exige revisar LICENSE.md y obtener una licencia comercial de Mistral.
- El repo tiene 0 descargas y 0 likes y fue publicado en 2026-12-18; es un artefacto muy reciente y sin validacion comunitaria.
- Requiere la rama main de jundot/omlx (PR #6567) y mlx 0.32.5; versiones anteriores de oMLX no cargaran el tipo mistral_large5.
- Solo esta verificado en Apple Silicon (M5 Max); no hay pruebas en otros equipos ni en GPUs CUDA.
- No se documentan idiomas soportados, longitud de contexto, sesgos conocidos ni tasas de alucinacion.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion de la familia oMLX oQ: https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- Variante oQ4e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Variante oQ3e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Checkpoint MLX MXFP4/MXFP8: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
