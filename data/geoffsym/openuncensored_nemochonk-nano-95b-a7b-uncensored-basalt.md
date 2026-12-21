# geoffsym/OpenUncensored_NemoChonk-Nano-95B-A7B-Uncensored-basalt

## Resumen

NemoChonk Nano 95B A7B Uncensored for Basalt es un empaquetado cuantizado en formato nativo del motor Basalt del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un fine-tune sin censura del Mistral NemoChonk-Nano-95B-A7B-Preview de Mistral AI. Lo publica el usuario geoffsym (con receta heredada de jesdga/Mistral-5-Nano-Basalt) y esta pensado para servirse exclusivamente con el motor Basalt 0.9.0 o superior sobre GPU NVIDIA Blackwell (sm_120).

El modelo es un transformer de mezcla de expertos (MoE) con 95 mil millones de parametros totales y 7 mil millones activos por token, con soporte multimodal de entrada imagen-texto (torre de vision Pixtral en BF16). El pack aplica cuantizacion MXFP4 a los expertos enrutados (bit-exact desde el checkpoint) y MXFP8 a las proyecciones densas, de atencion y a la cabeza de salida, e incluye un drafter MTP nativo para decodificacion especulativa. El resultado ocupa 55,15 GiB en disco y, segun el autor, cabe en una GPU consumer de 16 GB con 51,89 GiB de RAM del sistema.

Su relevancia radica en dos factores: por un lado, es una de las pocas implementaciones que permiten ejecutar un MoE de 95B con 128K de contexto en hardware consumer mediante descarga parcial a RAM; por otro, ofrece una variante sin censura de un modelo de la familia Mistral 5, lo que interesa a quienes necesitan eliminar rechazos en tareas de investigacion o generacion creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer de mezcla de expertos) con torre de vision Pixtral y drafter MTP nativo |
| Parametros totales | 95B (segun denominacion del modelo) |
| Parametros activos | 7B (segun denominacion del modelo) |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo del autor) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones densas, atencion y cabeza de salida), BF16 (torre de vision), KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Pack nativo Basalt (`.basalt`), 59.214.119.864 bytes (55,15 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 95B de parametros totales y 7B activos, derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview y posteriormente ajustado por OpenUncensored para eliminar restricciones de contenido. El empaquetado para Basalt convierte los expertos enrutados a MXFP4 de forma bit-exact desde el checkpoint original, mantiene las proyecciones densas, de atencion y la cabeza de salida en MXFP8, y conserva la torre de vision Pixtral en BF16. Ademas incluye un drafter MTP (multi-token prediction) nativo que habilita decodificacion especulativa dentro del motor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el fine-tune sin censura empleo RLHF, DPO u otras tecnicas de alineacion. La model card no documenta el proceso de entrenamiento del modelo base ni del ajuste posterior; unicamente detalla la receta de conversion y cuantizacion para Basalt, que reproduce la utilizada en jesdga/Mistral-5-Nano-Basalt.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con torre de vision Pixtral para procesar imagenes junto a texto.
- Razonamiento multi-paso y agentes: el modelo base es de la familia Mistral 5 Nano, orientada a tareas de razonamiento; no obstante, la model card no detalla capacidades especificas de tool calling o function calling.
- Decodificacion especulativa nativa mediante drafter MTP, con tasas de aceptacion del 38,0% al 53,2% segun profundidad de prompt.
- Contexto largo de hasta 131.072 tokens con KV cache en FP8.
- Modo sin censura: el ajuste de OpenUncensored busca reducir rechazos en contenido sensible, aunque no se documentan detalles del metodo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y censura: el ajuste sin censura permite estudiar el comportamiento de modelos Mistral 5 sin las restricciones de rechazo habituales, comparando respuestas frente al modelo base en tareas controladas.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas o sensibles que otros modelos rechazan, aprovechando el contexto de 128K para mantener coherencia en textos largos.
- Analisis de imagenes en local: la torre Pixtral en BF16 permite describir, extraer informacion o razonar sobre imagenes sin enviar datos a servicios en la nube, con el modelo corriendo en una GPU consumer de 16 GB mas RAM del sistema.
- Procesamiento de documentos extensos: con 131.072 tokens de contexto y prefill de hasta 1.175,6 t/s a profundidad 16.384, es adecuado para resumir o consultar contratos, informes tecnicos o codebases completos en una sola pasada.
- Evaluacion de motores de inferencia: el pack sirve como banco de pruebas para medir el rendimiento de Basalt con cuantizacion MXFP4/MXFP8 y decodificacion especulativa MTP en GPUs Blackwell consumer.
- Despliegue de bajo coste para prototipos: con 13,26 GiB de VRAM y 51,89 GiB de RAM, permite experimentar con un MoE de 95B en un equipo de escritorio sin GPU de datacenter, util para validar ideas antes de escalar a infraestructura mayor.
- Generacion de codigo y tareas tecnicas: el modelo base Mistral 5 Nano esta orientado a tareas generales de lenguaje, por lo que puede emplearse en asistencia de programacion, aunque no se documentan benchmarks especificos de codigo.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia (no de calidad) en una RTX 5060 Ti de 16 GB con 64 GB de DDR4, con Basalt 0.10.0.253.ge77f16cd9:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 131.072 | fp8 | 2.048 | 187,0 | 53,6 | 53,2% | 13,26 | 51,89 | --vision dynamic |
| 131.072 | fp8 | 16.384 | 1.175,6 | 51,9 | 38,0% | 13,18 | 51,85 | --vision dynamic |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,26 GiB con contexto de 131.072 tokens y KV en FP8, segun las mediciones del autor.
- RAM del sistema: 51,89 GiB, necesarios porque el pack de 55,15 GiB se descarga parcialmente a memoria principal.
- GPU recomendadas: NVIDIA Blackwell (sm_120), requisito explicito de Basalt 0.9.0+. El autor valida con RTX 5060 Ti de 16 GB. No hay datos para A100, H100 u otras arquitecturas.
- Cabe en GPU consumer: si, en RTX 5060 Ti de 16 GB (y previsiblemente en otras Blackwell consumer con 16 GB o mas), siempre que el sistema tenga al menos 64 GB de RAM.
- Opciones de despliegue: exclusivamente Basalt (`basalt-inference serve`), version 0.9.0 o superior. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: decode de 51,9 a 53,6 t/s y prefill de 187,0 a 1.175,6 t/s segun profundidad de prompt, en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| geoffsym/OpenUncensored_NemoChonk-Nano-95B-A7B-Uncensored-basalt | 95B totales / 7B activos | 131.072 | Basalt (MXFP4/MXFP8) | mistral-5-ecosystem-open-weight-license | Requiere Basalt 0.9.0+ y GPU Blackwell; sin censura |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | safetensors (checkpoint original) | mistral-5-ecosystem-open-weight-license | Modelo base del pack; sin cuantizar para Basalt |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | safetensors | licencia Mistral | Modelo original de Mistral AI, con alineacion estandar |
| jesdga/Mistral-5-Nano-Basalt | 95B totales / 7B activos (segun receta) | no disponible | Basalt | no disponible | Misma receta de empaquetado, sin el ajuste sin censura |

## Limitaciones y advertencias

- El ajuste sin censura elimina salvaguardas de contenido: no es apto para aplicaciones orientadas al publico sin filtros adicionales y puede generar contenido sensible, ofensivo o inseguro.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados para este fine-tune ni para el modelo base en la informacion disponible.
- Dependencia dura de hardware y software: requiere Basalt 0.9.0+ y GPU NVIDIA Blackwell (sm_120); no funciona en arquitecturas anteriores ni en otros motores de inferencia.
- Requisito de memoria del sistema: 51,89 GiB de RAM ademas de la VRAM, lo que excluye equipos con menos de 64 GB.
- Idiomas soportados no documentados: no se especifica que lenguas cubre el modelo ni su calidad fuera del ingles.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria ni informes independientes de calidad.
- El pipeline image-text-to-text con vision dinamica consume VRAM adicional segun el tamano de las imagenes procesadas.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/OpenUncensored_NemoChonk-Nano-95B-A7B-Uncensored-basalt
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Receta de referencia: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Mistral 5 Nano: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
