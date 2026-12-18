# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp es una cuantizacion nativa en formato oQ2e (2 bits) del modelo multimodal OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, derivado a su vez del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview (familia Mistral Large 5 / NemoChonk Nano). Lo publica el usuario dsif2012 y esta disenado especificamente para ejecutarse en Macs con Apple Silicon de 48 GB o 64 GB de memoria unificada, ocupando 36,0 GiB en disco (38,71 GB de RAM activa con Vision y MTP).

El modelo combina una arquitectura MoE de 95B parametros totales con 7B activos, un codificador de vision Pixtral de 30 capas y decodificacion especulativa nativa Lightning MTP de profundidad 3. La cuantizacion oQ2e aplica refinamiento Gram por capa en las 28 capas MoE, calibrada con el dataset oqe_code_multilingual, para mantener coherencia en matematicas, codigo y razonamiento con etiquetas think a pesar de los 2 bits. La variante "Uncensored" (abliterated) conserva las 72 ediciones BF16 de residual-writer del modelo base.

Su relevancia radica en hacer viable un modelo MoE de 95B con vision en hardware de consumo Apple, un nicho donde pocas alternativas de este tamano caben en 48 GB. Es un modelo de investigacion, no un checkpoint oficial de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (Mistral Large 5 / NemoChonk) con vision encoder Pixtral de 30 capas y MTP depth-3 |
| Parametros totales | 95B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2e (2 bits), con refinamiento Gram por capa en 28 capas MoE |
| Idiomas soportados | no disponible (calibracion multilingue en oqe_code_multilingual) |
| Licencia | mistral-research (heredada de mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Formato de pesos | safetensors (libreria omlx) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal con 95B parametros totales y 7B activos, segun la nomenclatura del checkpoint. Incluye un tower de vision Pixtral de 30 capas y decodificacion especulativa nativa Lightning MTP de profundidad 3, que acelera la generacion prediciendo varios tokens por paso. La cuantizacion oQ2e se calibro con el dataset oqe_code_multilingual (128 x 512 muestras, con 99,84% de cobertura de expertos) y se aplico refinamiento Gram por capa en las 28 capas MoE para que los expertos enrutados a 2 bits mantengan coherencia en matematicas, codigo y razonamiento con etiquetas think.

La variante "Uncensored" (abliterated) retiene las 72 ediciones BF16 de residual-writer introducidas por OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que eliminan o atenuan los rechazos del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el checkpoint base.

## Capacidades

- Generacion de texto y razonamiento paso a paso con etiquetas think (verificado con aritmetica `37 * 43 + 19 = 1610`).
- Generacion de codigo (verificado con una implementacion de `is_prime` en Python).
- Capacidades de vision: pipeline image-text-to-text con tower Pixtral de 30 capas.
- Respuestas a prompts de seguridad y CTF sin rechazos (variante uncensored/abliterated).
- Decodificacion especulativa nativa MTP depth-3 para mayor velocidad de generacion.
- Soporte multilingue segun la calibracion, aunque no se detallan idiomas concretos.
- Compatible con el servidor oMLX (`omlx serve`) para inferencia local en Apple Silicon.

## Casos de uso

- Inferencia local en Mac de 48/64 GB: un modelo MoE de 95B con vision que cabe en 38,71 GB de RAM activa, adecuado para desarrolladores que trabajan sin GPU dedicada.
- Analisis de imagenes y documentos en local: el tower Pixtral permite tareas image-text-to-text sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Generacion de codigo asistida sin censura: util para tareas de seguridad, CTF y analisis de vulnerabilidades donde los modelos alineados suelen rechazar prompts.
- Prototipado de agentes con razonamiento multi-paso: las etiquetas think y la decodificacion MTP favorecen cadenas de razonamiento largas con menor latencia.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como caso de estudio de oQ2e con refinamiento Gram en MoE de 28 capas.
- Evaluacion de modelos abliterated: permite comparar comportamiento del modelo con y sin las 72 ediciones de residual-writer frente a la version no uncensored.
- Despliegue experimental con oMLX: uso del servidor local (`omlx serve --port 8000`) para pruebas de API compatible con el ecosistema MLX.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M5 Max de 128 GB (omlx main `89611ae`, mlx 0.32.5):

| Metrica | Valor |
|---|---|
| Tiempo de carga en frio | 5,64 s |
| Memoria activa (VLM + MTP) | 38,71 GB |
| Memoria pico (VLM + MTP) | 39,01 GB |
| Tamano en disco | 36,0 GiB |
| RAM activa solo texto con MTP | ~35,4 GB |
| RAM activa solo texto sin MTP | ~33,6 GB |
| Cobertura de expertos en calibracion | 99,84% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo constan comprobaciones de cordura cualitativas (aritmetica, Python `is_prime`, prompts de seguridad/CTF).

## Requisitos de hardware

- VRAM/RAM estimada: 38,71 GB activos con Vision + MTP; ~35,4 GB solo texto con MTP; ~33,6 GB solo texto sin MTP.
- Hardware objetivo: Apple Silicon con 48 GB o 64 GB de memoria unificada (Mac M-series).
- Medicion de referencia: Apple M5 Max de 128 GB, carga en frio de 5,64 s.
- No cabe en GPU consumer tipo RTX 4090 (24 GB) ni en A100 de 40 GB sin reducir mas la cuantizacion o prescindir de vision/MTP.
- Despliegue: libreria oMLX (`jundot/omlx` main, commit `89611ae` / PR #6567 o posterior); descarga con `hf download` y servicio con `omlx serve`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput y latencia por token: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp (este) | 95B totales / 7B activos | no disponible | oQ2e, 36,0 GiB | mistral-research | Hugging Face (dsif2012) |
| NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp | 95B / 7B activos | no disponible | oQ3e, 47,0 GiB | mistral-research | Hugging Face (dsif2012) |
| NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp | 95B / 7B activos | no disponible | oQ4e, 54,0 GiB | mistral-research | Hugging Face (dsif2012) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | no disponible | BF16 (base) | mistral-research | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | BF16 (oficial) | mistral-research | Hugging Face |

Las variantes oQ3e y oQ4e ofrecen mayor precision a cambio de mas memoria (50,0 GB y 58,4 GB activos respectivamente) y requieren Macs de 64 GB o 96/128 GB. El checkpoint oficial de Mistral no incorpora las ediciones uncensored.

## Limitaciones y advertencias

- Cuantizacion de 2 bits: perdida de precision esperable frente a BF16, aunque mitigada por el refinamiento Gram; el autor solo aporta verificaciones cualitativas, no benchmarks cuantitativos.
- Modelo uncensored/abliterated: puede generar contenido sensible o inapropiado; requiere filtros adicionales si se usa en produccion.
- Licencia mistral-research: restringe el uso comercial; es una licencia de investigacion, no Apache ni MIT.
- Dependencia de oMLX main (commit `89611ae` o posterior): no funciona con versiones estables de oMLX ni con otros runtimes documentados.
- Solo Apple Silicon: no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- Contexto maximo e idiomas soportados no disponibles en la informacion.
- Recuento de parametros sin verificar segun la propia ficha de Hugging Face.
- Riesgo de alucinacion no evaluado; sin datos de benchmarks estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante oQ4e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Variante oQ3e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp
- Checkpoint MLX MXFP4/MXFP8: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Repositorio oMLX: https://github.com/jundot/omlx
- PR mlx-lm #2203: https://github.com/ml-explore/mlx-lm/pull/2203
