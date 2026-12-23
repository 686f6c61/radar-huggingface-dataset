# kapitoshkina-ai/MedGemma-2-26B-A4B-IT-WHT128-HLUT4

## Resumen

MedGemma-2-26B-A4B-IT-WHT128-HLUT4 es una cuantizacion post-entrenamiento del modelo multimodal medico google/medgemma-2-26b-a4b-it, publicada por el usuario kapitoshkina-ai. Se trata de un modelo de arquitectura MoE (26.541 millones de parametros totales, 4B activos segun la model card) con capacidad any-to-any (texto e imagen a texto), orientado a aplicaciones sanitarias y biomedicas. La cuantizacion emplea una tecnica propietaria denominada WHT128-HLUT4, que combina transformada de Walsh-Hadamard de 128 puntos con tablas de busqueda de 4 bits y centroides Lloyd-Max, logrando 4,125 bits por peso en un formato planar SoA de 64 bytes.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind y esta sujeto a la licencia Health AI Developer Foundations. Esta variante cuantizada reduce el peso en disco a 16,83 GiB (frente a los 56,10 GiB en BF16 reportados por el autor) y, segun la model card, duplica el techo de contexto de 32.768 a 65.536 tokens en configuraciones multi-GPU AMD MI50. Su relevancia actual radica en que demuestra una via de despliegue de modelos medicos multimodales de gran tamano en hardware no convencional (AMD gfx906, Tenstorrent Blackhole, TPU v6e) con paridad aproximada frente al oraculo BF16.

Es importante senalar que el repositorio esta marcado por el propio autor como baseline archivado y retirado en la "Wave 12", sustituido por variantes E8-RANS4/E8-RANS3. Ademas, la model card contiene afirmaciones tecnicas muy especificas y no verificables de forma independiente, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Gemma 4, `gemma4`) con vision tower de 27 capas |
| Parametros totales | 26.544.131.376 (segun `model.safetensors.index.json`); 6.093.526.606 en metadatos del Hub |
| Parametros activos | 4B (segun la model card) |
| Longitud de contexto | 65.536 tokens (techo reportado en MI50); 32.768 en BF16 segun el autor |
| Tipos de cuantizacion | WHT128-HLUT4 (4,125 bpw, tablas Lloyd-Max 0..15, SoA planar de 64 bytes); componentes criticos en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (Google) |
| Formato de pesos | safetensors (4 shards, 16,83 GiB); sin archivos `.part*` ni `.py` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo mixture-of-experts de la familia Gemma 4, con un tower de vision de 27 capas (`gemma4_vision`) y proyeccion de embeddings visuales. La model card indica dimensiones internas como `moe_intermediate=704` y `shared_intermediate=2112`, lo que confirma una arquitectura MoE con MLPs compartidos densos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion principal de esta variante es el esquema de cuantizacion WHT128-HLUT4: se aplica una transformada de Walsh-Hadamard de 128 puntos sobre bloques de pesos, se cuantizan los coeficientes a 4 bits mediante tablas de busqueda (HLUT) con centroides Lloyd-Max monotonos de 0 a 15, y se almacenan en un layout planar SoA de 64 bytes con zero-padding para bloques cuyo tamano no es multiplo de 128. Segun el autor, se cuantizan 7.680 matrices lineales/expertas (183.828.480 bloques de 1x128) con un SQNR medio en dominio de pesos de 20,5993 dB. Permanecen en BF16 sin tocar los embeddings (`embed_tokens`, atados a `lm_head`), el vision tower, la proyeccion `embed_vision`, las atenciones, los routers, los MLPs compartidos densos, `layer_scalar` y los pesos de RMSNorm directos.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) y pipeline any-to-any.
- Razonamiento multimodal sobre imagenes medicas y texto clinico.
- Procesamiento de contexto largo (hasta 65.536 tokens en la configuracion MI50 reportada).
- Capacidades de vision mediante el tower `gemma4_vision` de 27 capas.
- Soporte de agentes y razonamiento multi-paso (heredado del modelo base IT).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el Hub no declara idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes medicas en entornos con GPU AMD antiguas: el formato WHT128-HLUT4 reduce el peso a 16,83 GiB, permitiendo cargar el modelo en 3x AMD Instinct MI50 32 GB con 26,73 GiB de VRAM total, algo inviable en BF16 (56,10 GiB).
- Asistencia clinica con contexto largo: la ventana de 65.536 tokens permite procesar historiales clinicos extensos junto con imagenes de estudios en una sola pasada, manteniendo coherencia multi-turno.
- Despliegue en edge accelerators: la model card reporta ejecucion en 2x Tenstorrent Blackhole P150A con 26,67 tok/s de decode y 66,14 tok/s de prefill, util para entornos con restricciones de consumo.
- Inferencia en TPU: la variante se ejecuta en Cloud TPU Trillium v6e-8 con 126,20 tok/s, adecuada para cargas por lotes en la nube.
- Investigacion en cuantizacion extrema: el modelo sirve como referencia reproducible para estudiar el impacto de WHT+HLUT4 frente a BF16 con metricas KLD y SQNR publicadas.
- Evaluacion de paridad numerica: los datos de paridad (cos=0,967, D_KL=0,253, logit SQNR=12,41 dB) permiten usar el modelo como banco de pruebas para validar kernels HIP/TT-Metalium personalizados.
- Prototipado de pipelines medicos any-to-any: util para desarrolladores que necesitan un modelo multimodal con pesos ligeros y sin dependencias Python en el repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MedQA) en la informacion disponible. La model card solo reporta metricas de paridad numerica frente al oraculo BF16 y throughput en hardware concreto:

| Metrica | Valor | Contexto |
|---|---|---|
| Paridad KLD (64 probes) | cos=0,967038, D_KL medio=0,252651, logit SQNR=12,41 dB | WHT128-HLUT4 vs BF16, vocab 262.144 |
| Top-1 / Top-5 | 52/64 y 63/64 | 64 probes |
| Vision head-8 top-1 | 8/8 exact match | 64 probes |
| Split-K long-context (pos=2055) | cos=0,999991, SQNR=47,59 dB, D_KL=3,76e-07 | Paridad de contexto largo |
| Throughput MI50 (TP=3) | 16,07–17,71 tok/s | 31,5K–37,5K tokens |
| Throughput Blackhole P150A (x2) | 26,67 tok/s decode / 66,14 tok/s prefill | L1 SRAM pinning |
| Throughput TPU v6e-8 | 126,20 tok/s | 6,9537 GiB/chip BF16 HBM |

## Requisitos de hardware

- VRAM estimada: 16,83 GiB de pesos en disco; el autor reporta 26,73 GiB de VRAM total en configuracion TP=3 sobre MI50 (frente a 56,10 GiB en BF16).
- GPU recomendadas: 3x AMD Instinct MI50 32 GB (gfx906) con kernels HIP; 2x Tenstorrent Blackhole P150A; Cloud TPU Trillium v6e-8.
- GPU consumer: no disponible en la informacion proporcionada; 16,83 GiB de pesos teoricamente caben en GPUs de 24 GB, pero no se reportan pruebas.
- Opciones de despliegue: `transformers.models.gemma4` (BF16 de referencia); kernels HIP propios para gfx906; TT-Metalium para Blackhole; repositorios companion `bespokeontology/medgemma-mi50-p150a` y `bespokeontology/medgemma-tpu`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; 16–17 tok/s en MI50, 26,67 tok/s en Blackhole, 126,20 tok/s en TPU v6e-8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma-2-26B-A4B-IT-WHT128-HLUT4 | 26,5B totales / 4B activos | 65.536 (reportado) | WHT128-HLUT4 (4,125 bpw) | Health AI Developer Foundations | Hugging Face (archivado) |
| google/medgemma-2-26b-a4b-it (BF16) | 26,5B totales / 4B activos | 32.768 (reportado) | BF16 | Health AI Developer Foundations | Hugging Face |
| kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 | No disponible | No disponible | E8-RANS4 (~4,0 bpw) | No disponible | Hugging Face |
| kapitoshkina-ai/CellGemma-E4B-E8-RANS4 | No disponible | No disponible | E8-RANS4 | No disponible | Hugging Face |

El autor indica que WHT128-HLUT4 queda sustituido por las variantes E8-RANS4/E8-RANS3 de la Wave 12, que eliminan la doble cuantizacion y las tablas HLUT.

## Limitaciones y advertencias

- Repositorio archivado y retirado por el autor: la model card lo declara baseline historico congelado en solo lectura, sustituido por la Wave 12; no debe usarse para nuevos despliegues.
- Afirmaciones no verificadas: las metricas de paridad, throughput y arquitectura de cuantizacion provienen unicamente de la model card del autor; no hay evaluacion independiente ni benchmarks clinicos publicados.
- Riesgo de alucinacion: como todo modelo de lenguaje medico, puede generar contenido clinicamente incorrecto; no se reportan tasas de alucinacion.
- Sesgos: no se documentan sesgos demograficos, etnicos ni de genero; el modelo base no publica composicion de dataset en esta ficha.
- Idiomas: el Hub no declara idiomas soportados; se desconoce el rendimiento fuera del ingles.
- Licencia restrictiva: Health AI Developer Foundations impone terminos especificos para uso sanitario; requiere revision legal antes de uso comercial. Los repositorios companion son Apache-2.0, pero los pesos no.
- Dependencia de kernels propios: el rendimiento reportado depende de kernels HIP/TT-Metalium personalizados; sin ellos, el modelo puede no ejecutarse o hacerlo con prestaciones muy inferiores.
- Paridad imperfecta: la cuantizacion introduce D_KL medio de 0,253 y logit SQNR de 12,41 dB, lo que puede degradar tareas sensibles a precision numerica.
- Sin soporte declarado de tool calling ni de modo thinking en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/MedGemma-2-26B-A4B-IT-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/medgemma-2-26b-a4b-it
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio companion MI50/P150A: https://github.com/bespokeontology/medgemma-mi50-p150a
- Repositorio companion TPU: https://github.com/bespokeontology/medgemma-tpu
- Variante sucesora flagship: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4
- Variante sucesora biomedica: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS4
- Variante sucesora clinica: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS4
