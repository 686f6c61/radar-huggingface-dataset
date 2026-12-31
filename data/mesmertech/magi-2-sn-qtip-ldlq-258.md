# mesmertech/MAGI-2-SN-QTIP-LDLQ-258

## Resumen

MAGI-2-SN-QTIP-LDLQ-258 es un checkpoint cuantizado del modelo MAGI-2 de Sand AI, un DiT (Diffusion Transformer) de tipo mixture-of-experts de 482.000 millones de parametros totales orientado a generacion conjunta de video y audio. La modificacion, publicada por mesmertech, aplica una combinacion de tecnicas de cuantizacion con trellis (QTIP-L12), ordenacion de super-neuronas ponderada por activacion, calibracion Hessian mediante LDLQ en streaming y compensacion proximal de `W_down`.

El problema que resuelve es el coste de memoria del checkpoint original: el checkpoint cuantizado ocupa entre 147,9 y 159,4 GiB (158,8-171,2 GB) repartidos en 41 shards, aproximadamente 100 GiB menos que las variantes `SwiGLU-535` y `W4A8-ConvRot` del mismo modelo base. Segun la model card, esto permite cargarlo integramente en VRAM sin offload en 2x RTX PRO 6000 (192 GiB) o 4x L40S (192 GiB), con 33-44 GiB de margen para activaciones y KV-cache.

Es relevante ahora porque el modelo se ejecuta sobre el mismo runtime Triton `sn_qtip_l12` que la variante sin datos `MAGI-2-SN-QTIP-282`, sin sobrecarga en tiempo de ejecucion, y reporta entre +5,7 y +7,6 dB de SQNR ponderado por activacion en activaciones DiT anisotropas de cola pesada. El uso comercial esta restringido por la MAGI Model Community License Agreement v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con mixture-of-experts, generacion conjunta de video y audio |
| Parametros totales | 149.925.554.731 (pesos del checkpoint cuantizado, metadatos del Hub); el modelo base MAGI-2 se describe como 482B MoE |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Trellis QTIP-L12 (`sn_qtip_l12`, ~2,36-2,58 bpp en rutados), `int8_tensorwise` ConvRot-256 en proyecciones densas, FP32/BF16 en capas frontera y escalas |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (uso no comercial; uso comercial requiere licencia escrita de Sand AI) |
| Formato de pesos | safetensors (41 shards, repo de 155,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un DiT MoE de Sand AI que genera video y audio de forma conjunta, con 36 capas MoE y expertos con `W_gate_up` y `W_down` de 2048 neuronas ocultas por experto. El checkpoint es una cuantizacion del mismo, no un reentrenamiento: no se dispone de datos sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica del checkpoint reside en el pipeline de cuantizacion. Primero, una calibracion en streaming de unos 3,05 GB (frente a los 2,4 TB que requeririan almacenar las 147.456 matrices `H_down` completas) recoge covarianzas `H_in` en float32 y muestras de tokens ruteados estratificadas por modalidad (75% video, 15% audio, 10% texto) y por timestep (t = 0..15) durante 3 clips de calibracion a 480p con 16 pasos de denoising Euler. Segundo, se ordenan las neuronas por importancia ponderada por activacion (`imp = ||W_down[:, j]||_2 * rms(SwiGLU7(...))`) en tres niveles (Tier 0 de 1024, Tier 1 de 512, Tier 2 de 512) con intercalado estridado en bloques de 256 antes de ConvRot-256. Tercero, las capas se agrupan en tres clusters (A podada, B moderada, C densa) segun `q3_energy`, con precisiones que van de 2,042 a 3,016 bpp efectivos en pesos ruteados. Cuarto, se aplica LDLQ Cholesky en streaming con tail-biting circular y compensacion proximal de `W_down`. El backbone protegido (20,27 GiB) mantiene adaptadores en FP32, capas `L00`/`L39` en BF16 literal y proyecciones densas MoE en `int8_tensorwise` ConvRot-256.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video).
- Generacion conjunta de audio y video en el mismo modelo.
- Arquitectura mixture-of-experts con ruteo de tokens, lo que permite mayor capacidad de parametros con activacion dispersa.
- Ejecucion sobre runtime Triton `sn_qtip_l12` (`sn_qtip_codec.py` / `engine/sn_qtip.py`), compartido con la variante sin datos `MAGI-2-SN-QTIP-282`.
- Calibracion especifica para activaciones DiT anisotropas de cola pesada, con mejoras reportadas de +5,7 a +7,6 dB de SQNR ponderado por activacion frente a la variante sin datos.
- No se dispone de informacion sobre soporte de tool calling, function calling, capacidades de agente, razonamiento multi-paso, thinking mode ni cobertura multilingue.

## Casos de uso

- Generacion de clips de video con audio sincronizado a partir de una descripcion textual: el modelo base produce video y audio conjuntamente, y esta variante cuantizada reduce el requisito de VRAM a 192 GiB para ejecutarlo sin offload.
- Prototipado de pipelines text-to-video en investigacion no comercial: al ejecutarse sobre el runtime Triton `sn_qtip_l12`, permite iterar sobre el pipeline de difusion (16 pasos Euler en la calibracion) sin depender de hardware de mas de 192 GiB.
- Image-to-video para animacion de fotogramas o ilustraciones: el tag `image-to-video` indica que el modelo acepta una imagen de referencia como condicionamiento inicial.
- Evaluacion de tecnicas de cuantizacion de modelos generativos: el checkpoint documenta en detalle el pipeline (Hessian LDLQ, super-neurons, QTIP trellis, ConvRot) y sirve como referencia reproducible para comparar SQNR frente a otras variantes.
- Despliegue en clusters de GPU profesional (RTX PRO 6000, L40S): la model card indica que el checkpoint cabe 100% en VRAM con 33-44 GiB de margen, lo que evita el offload a CPU en inferencia.
- Produccion audiovisual con fines no comerciales o con licencia comercial negociada: la licencia permite uso no comercial y, previa autorizacion escrita de Sand AI, uso comercial, incluyendo inferencia alojada para terceros.
- Reduccion de huella de almacenamiento en pipelines de investigacion: el checkpoint es aproximadamente 100 GiB mas ligero que `SwiGLU-535` (256,8 GiB) y `W4A8-ConvRot` (256,1 GiB), lo que facilita su distribucion y almacenamiento en entornos con espacio limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento reportada en la model card es la calidad de cuantizacion: entre +5,7 y +7,6 dB de SQNR ponderado por activacion frente a la variante sin datos `MAGI-2-SN-QTIP-282`, sobre activaciones DiT de cola pesada. No se reportan MMLU, HumanEval, GSM8K ni metricas de evaluacion de generacion de video o audio.

## Requisitos de hardware

- VRAM estimada para inferencia: 192 GiB es suficiente para cargar el checkpoint completo sin offload, con 33-44 GiB de margen para activaciones y KV-cache, segun la model card (147,9-159,4 GiB de checkpoint mas margen).
- GPU recomendadas: 2x RTX PRO 6000 (192 GiB en total) o 4x L40S (192 GiB en total). No se reportan datos para A100 (80 GB), H100 (80 GB) ni configuraciones de menor memoria en la informacion disponible.
- Compatibilidad con GPU de consumo: no cabe en GPUs de consumo individuales; no se dispone de datos sobre configuraciones multi-GPU de consumo.
- Opciones de despliegue: el checkpoint se ejecuta sobre el runtime Triton `sn_qtip_l12` (`sn_qtip_codec.py` / `engine/sn_qtip.py`) proporcionado por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI como formatos soportados para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Cuantizacion | Licencia | Tamano de checkpoint |
|---|---|---|---|---|---|---|
| MAGI-2-SN-QTIP-LDLQ-258 | DiT MoE video+audio | 149,9B (checkpoint); base 482B MoE | No disponible | `sn_qtip_l12`, ConvRot-256 int8, FP32/BF16 | MAGI Community License v1.0 (no comercial) | 147,9-159,4 GiB |
| MAGI-2-SwiGLU-535 | DiT MoE video+audio | No disponible | No disponible | Variante cuantizada | MAGI Community License v1.0 | 256,8 GiB |
| MAGI-2-W4A8-ConvRot | DiT MoE video+audio | No disponible | No disponible | W4A8 + ConvRot | MAGI Community License v1.0 | 256,1 GiB |
| MAGI-2-SN-QTIP-282 | DiT MoE video+audio | No disponible | No disponible | `sn_qtip_l12` sin calibracion | MAGI Community License v1.0 | No disponible |

La comparativa directa con modelos de otros desarrolladores de la misma categoria (generacion conjunta de video y audio con arquitectura DiT MoE) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: uso no comercial unicamente bajo la MAGI Model Community License Agreement v1.0. Cualquier uso por parte de o para una organizacion con animo de lucro, incluida la inferencia alojada para terceros aunque sea gratuita, requiere licencia escrita separada de Sand AI (opensource@sand.ai).
- La Seccion V.2 prohibe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa por escrito. La excepcion cubre derivados no comerciales basados en los pesos de MAGI-2.
- Redistribucion: solo bajo la Seccion IV; obliga a mantener la licencia, el aviso y la atribucion, identificar modificaciones e informar a los receptores de las mismas restricciones.
- Es una modificacion no oficial del modelo de Sand AI; las referencias a Sand AI no implican respaldo.
- No se dispone de informacion sobre sesgos del modelo base, idiomas soportados ni tasas de alucinacion en generacion de video o audio.
- No se dispone de informacion sobre la longitud de contexto original del modelo ni sobre el rendimiento en tareas de lenguajes natural.
- Requisito de hardware elevado: 192 GiB de VRAM en configuracion multi-GPU, lo que excluye su uso en GPUs de consumo.
- La calibracion se realizo sobre 3 clips a 480p y 16 pasos de denoising; no se dispone de datos sobre su comportamiento en resoluciones superiores o con otros schedulers.
- El checkpoint es un lanzamiento reciente (creado el 30 de diciembre de 2026) con 0 descargas y 5 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/mesmertech/MAGI-2-SN-QTIP-LDLQ-258
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Licencia del checkpoint: LICENSE (referenciada en la model card, no se proporciona URL directa)
- Contacto para licencias comerciales: opensource@sand.ai
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion proporcionada.
