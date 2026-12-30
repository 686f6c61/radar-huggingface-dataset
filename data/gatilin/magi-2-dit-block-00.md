# gatilin/magi-2-dit-block-00

## Resumen

`gatilin/magi-2-dit-block-00` es una extraccion de una unica capa del diffusion transformer (DiT) multimodal de MAGI-2, el modelo de generacion de video y audio desarrollado por Sand AI (SANDAI PTE. LIMITED). En concreto, contiene la primera capa densa multimodal (layer 0, indexada desde cero) del modelo completo: atencion, attention sinks aprendidos, gating, normalizacion Q/K, proyecciones especificas por modalidad, rutas feed-forward SwiGLU densas y las conexiones four-stream mHC.

No es un modelo generativo autonomo: cubre 1 de las 40 capas del DiT de MAGI-2, no incluye capas MoE y no puede generar video por si mismo. Su interes practico es como componente de investigacion y auditoria: permite inspeccionar, validar y ejecutar una capa concreta del transformer de difusion en una sola GPU o en CPU, con un shard de 14 tensores y 1.250.464.624 parametros en bfloat16/float32 (2,5 GB de repositorio).

El modelo base es `sand-ai/MAGI-2` y la licencia es la MAGI Model Community License, que restringe el uso a fines no comerciales salvo autorizacion escrita previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer multimodal (DiT) con atencion grouped-query, attention sinks, conexiones four-stream mHC y feed-forward SwiGLU denso; esta publicacion contiene solo la capa 0 de 40 |
| Parametros totales | 1.250.464.624 (14 tensores del shard) |
| Parametros activos | no disponible (no es MoE; esta capa es densa) |
| Longitud de contexto | no disponible (stream residual empaquetado `[L, 24576]`; la implementacion de referencia materializa atencion cuadratica, por lo que se recomiendan secuencias cortas) |
| Tipos de cuantizacion | no disponible; pesos almacenados en `torch.bfloat16` y `torch.float32` |
| Idiomas soportados | no disponible (modalidades: video 0, audio 1, texto 2) |
| Licencia | MAGI Model Community License (no comercial; requiere autorizacion escrita para uso comercial) |
| Formato de pesos | safetensors (shard de 14 tensores) + codigo Python local (`component.py`, `verify.py`) |

## Arquitectura y entrenamiento

La pieza publicada corresponde a la primera capa densa multimodal de MAGI-2. Incluye atencion con comprension por modalidad, attention sinks aprendidos con escalado de logits, gating, Q/K norms, proyecciones especificas de modalidad y rutas feed-forward densas SwiGLU, ademas de las dos conexiones four-stream mHC del bloque. La entrada es un stream residual empaquetado de forma `[L, 24576]` con las caracteristicas temporales ya insertadas y coordenadas de rotary posicional multimodal de 10 columnas; las filas validas son las unicas que participan en la atencion. La salida mantiene el mismo layout de stream.

El codigo local selecciona una sola capa, restaura el orden de modalidad y secuencia en un unico dispositivo, sustituye las comunicaciones distribuidas por operaciones locales y reemplaza FlashAttention por atencion grouped-query eager con escalado de sinks. La implementacion de referencia materializa las puntuaciones de atencion de forma cuadratica, de modo que no es adecuada para secuencias largas. Las comprobaciones incluidas cubren aislamiento de padding, permutacion conjunta de filas, calculo explicito independiente del logit de sink y la interfaz del adaptador standalone; no hay evaluacion de calidad generativa ni muestreo de difusion completo. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si se aplico RLHF o DPO en esta publicacion.

## Capacidades

- Ejecucion de una capa densa multimodal del DiT de MAGI-2 sobre un stream residual empaquetado de 24576 dimensiones.
- Procesamiento conjunto de tres modalidades identificadas explicitamente: video (0), audio (1) y texto (2), con proyecciones especificas por modalidad.
- Atencion grouped-query eager con attention sinks aprendidos y escalado de logits de sink.
- Conexiones four-stream mHC y rutas feed-forward SwiGLU densas dentro del bloque.
- Interfaz de adaptador standalone (`load_model`) para integrar la capa en otros pipelines.
- Verificacion determinista de tensores y forward pass mediante `verify.py`.
- No incluye generacion de texto, codigo, razonamiento, tool calling, agentes ni capacidades conversacionales.
- No incluye muestreo de difusion ni generacion de video, audio o imagen.

## Casos de uso

- Auditoria de pesos de un modelo de difusion: inspeccionar los 14 tensores del shard y su inventario (`tensors.json`) para verificar integridad mediante el SHA-256 del peso local antes de integrar componentes en un pipeline de investigacion.
- Validacion de implementaciones de atencion con sinks: usar `verify.py` y el calculo explicito independiente del logit de sink como test de regresion frente a una reimplementacion propia de la atencion grouped-query.
- Estudio de conexiones multi-stream: analizar el comportamiento de las conexiones four-stream mHC y las proyecciones por modalidad en una capa aislada, sin necesidad de cargar las 40 capas del DiT.
- Prototipado de adaptadores: emplear la interfaz standalone para sustituir comunicaciones distribuidas por operaciones locales y probar integraciones en un unico dispositivo antes de escalar a un entorno multi-GPU.
- Depuracion de padding y orden de secuencia: reproducir las comprobaciones de aislamiento de padding y permutacion conjunta de filas para diagnosticar errores de empaquetado del stream `[L, 24576]`.
- Docencia y formacion tecnica: ejecutar en CPU una capa real de un DiT multimodal de 1,25 mil millones de parametros para explicar atencion, gating, Q/K norms y FFN SwiGLU con codigo verificable.
- Analisis de huella de memoria y precision: comparar el almacenamiento en bfloat16 y float32 del shard para estimar requisitos de memoria de una capa frente al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se realizo evaluacion de calidad generativa end-to-end ni muestreo de difusion completo, y que las comprobaciones en CPU no garantizan concordancia bit a bit con una ejecucion distribuida en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el shard pesa 2,5 GB en el repositorio y contiene 1.250.464.624 parametros en bfloat16/float32; el pico de memoria depende de la longitud de secuencia por el coste cuadratico de la atencion materializada, no disponible como cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada; la model card solo documenta ejecucion en CPU (`load_model(device="cpu")`) y advierte de la falta de equivalencia bit a bit con ejecuciones GPU distribuidas.
- GPU consumer: el codigo de referencia puede ejecutarse en CPU; no se documenta compatibilidad con GPUs consumer concretas.
- Opciones de despliegue: script Python local con `requirements.txt`, `component.py` y `verify.py`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `gatilin/magi-2-dit-block-00` | Capa unica del DiT de MAGI-2 | 1.250.464.624 | no disponible (stream `[L, 24576]`) | MAGI Model Community License, no comercial | Publicado |
| `sand-ai/MAGI-2` | Modelo de difusion multimodal completo | no disponible | no disponible | MAGI Model Community License | Upstream |
| `sand-ai/MAGI-2-TurboVAED` | Decoder de video | no disponible | no disponible | no disponible | Upstream |
| `earlab/EAR_VAE` | Codec de audio | no disponible | no disponible | no disponible | Disponible |

No se dispone de datos de rendimiento comparativo entre estas piezas en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de licencia: licencia MAGI Model Community License con uso no comercial; el uso interno por organizaciones comerciales requiere autorizacion escrita separada. No se permite usar los materiales ni sus salidas para entrenar o mejorar otros modelos de IA sin autorizacion previa, salvo la excepcion de derivados no comerciales de la Seccion V.2.
- No es un generador autonomo: cubre 1 de 40 capas, no contiene MoE y no puede generar video por si solo.
- Sin evaluacion de calidad generativa: las pruebas son deterministas a nivel de componente; no hay validacion de muestreo de difusion ni de salida multimodal end-to-end.
- Atencion cuadratica: la implementacion de referencia materializa puntuaciones de atencion; con secuencias largas el consumo de memoria crece de forma cuadratica y la ejecucion puede degradarse.
- Conciliacion numerica: las comprobaciones en CPU no establecen concordancia bit a bit con una ejecucion distribuida en GPU; no se debe asumir equivalencia exacta.
- Sesgos y alucinacion: no disponible (no hay evaluacion de sesgos ni de tasas de alucinacion para esta capa).
- Idiomas: no disponibles; las modalidades documentadas son video, audio y texto, sin lista de idiomas.
- Origen no oficial: es una modificacion no oficial basada en MAGI-2, sin respaldo implicito de Sand AI.
- No se han publicado resultados de benchmarks que permitan situar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/magi-2-dit-block-00
- Modelo base (upstream): https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- Checkpoint fuente: https://huggingface.co/sand-ai/MAGI-2/blob/b2622a9d6c127c66ca73d28a73fdd7050f9e171c/model-00002-of-00041.safetensors
- Implementacion de referencia: https://github.com/SandAI-org/MAGI-2/blob/7d76568cc97cae2c9788b4173a9a31cbf7e2f91c/inference/model/magi2.py
- Decoder de video por defecto: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- VAE Wan2.2: https://huggingface.co/gatilin/lance_wan22_vae
- Codec de audio EAR: https://huggingface.co/earlab/EAR_VAE
- Vision tower Qwen3.5-27B: https://huggingface.co/gatilin/qwen3-5-27b-vision-encoder
- Encoder de acondicionamiento Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Archivos de trazabilidad en el repo: `extraction.json`, `tensors.json`, `manifest.json`, `validation.json`, `real_input_validation.json`, `LICENSE`, `NOTICE`, `THIRD_PARTY_LICENSES.md`
