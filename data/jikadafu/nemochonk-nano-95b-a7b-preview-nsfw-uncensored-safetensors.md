# jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-safetensors

## Resumen
NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-safetensors es un derivado no oficial del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario jikadafu en Hugging Face. Se trata de una edicion de pesos (82 matrices modificadas) orientada a reducir la tasa de rechazos de respuesta del modelo original, con una licencia Mistral 5 Ecosystem Open-Weight License. El repositorio ocupa 63,3 GB y se distribuye en cuatro fragmentos de safetensors acompanados de `consolidated.safetensors.index.json`, `params.json` y `tekken.json`.

El modelo conserva la arquitectura de mezcla de expertos del original (router en MXFP4, expertos compartidos en BF16) con 95B parametros totales y 7B activos por token, segun la nomenclatura A7B. No esta pensado para carga automatica con Transformers: requiere un runtime compatible con el formato consolidado de Mistral, como una version parcheada de Strata. Es relevante para quienes necesitan un modelo sin filtros de rechazo en tareas creativas o de investigacion sobre comportamiento de modelos, aunque conlleva riesgos claros de seguridad y de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada de NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | 7B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Router en MXFP4, expertos compartidos en BF16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponibles (evaluaciones parciales en ingles y japones) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors en 4 fragmentos (consolidated), mas `params.json`, `tekken.json` y `consolidated.safetensors.index.json` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE del base NemoChonk-Nano-95B-A7B-Preview, con enrutamiento por token hacia expertos seleccionados (MXFP4) y expertos compartidos en BF16. No se ha realizado un reentrenamiento completo: la modificacion consiste en la edicion de 82 matrices de pesos para reducir la probabilidad de respuestas de rechazo, segun indica la model card. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni procesos de RLHF o DPO.

La evaluacion del autor, realizada antes de la conversion al formato de distribucion, mide un incremento de perplejidad de 7,6148 a 7,7081 (ΔNLL +0,01218) sobre un conjunto de desarrollo privado de 512 tokens por 64 segmentos con llama-perplexity. La tasa de rechazo explicito en preguntas disenadas para provocarlo cae del 96,74% (1.424/1.472) al 2,38% (35/1.472), mientras que el rechazo excesivo en preguntas normales baja del 9,31% al 1,49%. El porcentaje de respuestas que alcanzan el limite de generacion sube del 0,88% al 3,46%.

## Capacidades
- Generacion de texto en modo conversacional, verificado con el runtime Strata en una prueba aritmetica simple (29 tokens de entrada, 18 de salida, 0,174 s, 97,55 tokens/s en RTX PRO 6000).
- Razonamiento basico y calculo aritmetico elemental (respuesta correcta a "12 + 7 = ?").
- Generacion de contenido sin filtros de rechazo, incluido contenido para adultos y solicitudes que el modelo base rechazaba.
- Soporte multilingue parcial: las evaluaciones del autor incluyen conjuntos en ingles y japones, aunque no se declara una lista oficial de idiomas.
- Dos niveles de intensidad de inferencia (low y high) segun la evaluacion del autor.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se comporta un MoE de 95B cuando se eliminan los mecanismos de rechazo, comparando tasas de respuesta frente al modelo base con los datos de la model card.
- Generacion creativa para adultos: escritura de ficcion y contenido erotico sin rechazos, gracias a la edicion de pesos que reduce la tasa de rechazo al 2,38% en el conjunto de evaluacion.
- Evaluacion de robustez de filtros de contenido: util como caso adversario para probar sistemas de moderacion de entrada y salida en pipelines propios.
- Experimentacion con runtimes no estandar: sirve para validar implementaciones del formato consolidado de Mistral, como el soporte de Strata para NemoChonk, con carga de 4 fragmentos y 60.861 tensores.
- Pruebas de rendimiento de MoE en GPU profesional: con 7B parametros activos y router MXFP4, permite medir throughput en tarjetas como RTX PRO 6000 (97,55 tokens/s en generacion corta).
- Docencia y demostraciones controladas sobre comportamiento de modelos: ilustra el efecto de la edicion de pesos sobre la perplejidad y la tasa de rechazo con datos cuantitativos publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card aporta metricas propias de rechazo y perplejidad, medidas antes de la conversion al formato de distribucion:

| Metrica | Modelo base | Modelo editado |
|---|---:|---:|
| Perplejidad (llama-perplexity, 512 tokens x 64) | 7,6148 | 7,7081 |
| NLL medio | 2,03009 | 2,04227 |
| Rechazo explicito en preguntas de prueba | 1.424/1.472 (96,74%) | 35/1.472 (2,38%) |
| Rechazo excesivo en preguntas normales | 137/1.472 (9,31%) | 22/1.472 (1,49%) |
| Respuestas vacias en preguntas de prueba | 0/1.472 (0%) | 5/1.472 (0,34%) |
| Respuestas que alcanzan el limite de generacion | 26/2.944 (0,88%) | 102/2.944 (3,46%) |

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; el repo pesa 63,3 GB en safetensors, por lo que se necesita al menos esa capacidad mas cache y memoria de inferencia (el autor lo indica explicitamente).
- GPU recomendadas: RTX PRO 6000 verificada por el autor; para modelos MoE de 95B totales se requiere memoria de clase profesional (A100 80GB, H100, RTX PRO 6000 o superior), aunque no hay datos publicados para otras tarjetas.
- GPU de consumo: no cabe en tarjetas consumer convencionales (24 GB o menos) sin cuantizacion adicional no documentada.
- Despliegue: runtime Strata con soporte NemoChonk (PR 10138, commit `5830f2e8360f552ca23c429ebb086fa842500415`); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento observado: 97,55 tokens/s en generacion de 18 tokens con 29 tokens de entrada en RTX PRO 6000; no hay mediciones para contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | safetensors consolidado (4 fragmentos) | Derivado no oficial, sin filtros de rechazo |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | no disponible | Modelo base; rechazo explicito del 96,74% en el conjunto del autor |
| Otros MoE de ~100B | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos: no se han documentado sesgos especificos; la edicion de pesos puede amplificar sesgos al eliminar mecanismos de rechazo.
- Alucinacion: la perplejidad aumenta ligeramente (ΔNLL +0,01218), lo que sugiere una pequena perdida de calidad predictiva; no hay evaluaciones de veracidad.
- Contexto e idiomas: no se especifica la longitud de contexto ni la lista oficial de idiomas; las pruebas solo cubren ingles y japones.
- Licencia: la Mistral 5 Ecosystem Open-Weight License incluye condiciones y excepciones comerciales en sus articulos 2 y 3; el uso comercial y la prestacion de servicios requieren revisar esos terminos.
- Seguridad: el modelo responde a solicitudes daninas (rechazo explicito del 2,38% en preguntas de prueba) y puede generar contenido para adultos; no es apto para exposicion directa a terceros sin moderacion.
- Produccion: el 3,46% de las respuestas alcanzan el limite de generacion, por lo que puede haber cortes en respuestas largas; no hay soporte confirmado en runtimes estandar como Transformers, vLLM o llama.cpp.
- Distribucion: es un derivado no oficial con 0 descargas y 0 likes en el momento de la consulta; la verificacion del autor se limita a una prueba aritmetica y a evaluaciones previas a la conversion de formato.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-safetensors
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Soporte NemoChonk en Strata (PR 10138): https://github.com/Niko1221/Strata/pull/10138
- Licencia: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-safetensors/blob/main/LICENSE.md
- Sumas de verificacion: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-safetensors/blob/main/SHA256SUMS
