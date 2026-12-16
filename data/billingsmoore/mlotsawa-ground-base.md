# billingsmoore/mlotsawa-ground-base

## Resumen

mlotsawa-ground-base es un modelo de traduccion automatica neuronal (NMT) especializado en tibetano clasico a ingles, desarrollado por billingsmoore en colaboracion con la Tibetan and Himalayan Library de la Universidad de Virginia. Se trata de un fine-tuning de google-t5/t5-base con 222.805.248 parametros, disenado para traducir textos budistas tibetanos escritos en escritura Uchen a ingles.

El modelo forma parte del proyecto MLotsawa y se presenta como un modelo "ground" (base): su rendimiento es razonablemente bueno, pero su proposito principal es servir como punto de partida para fine-tuning adicional sobre corpus mas grandes o especificos de una tradicion concreta (por ejemplo, textos Dzogchen). Utiliza el tokenizador getok-v0, desarrollado especificamente para tibetano.

Su relevancia actual radica en que cubre un nicho muy poco atendido por los modelos multilingues generalistas: la traduccion de literatura budista tibetana, un dominio con terminologia especializada, escritura propia y escasez de datos paralelos. El modelo es ligero (0,9 GB en el repositorio) y puede ejecutarse en CPU, lo que facilita su uso en proyectos de humanidades digitales con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder, seq2seq) |
| Parametros totales | 222.805.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (en el ejemplo de fine-tuning se usa max_length=256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | tibetano (bo), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en google-t5/t5-base, una arquitectura transformer encoder-decoder de tipo text-to-text con 222,8 millones de parametros. El fine-tuning se realizo para la tarea de traduccion tibetano-ingles, con entradas en escritura Uchen y un tokenizador especifico para tibetano denominado getok-v0, que sustituye al tokenizador original de T5 para manejar adecuadamente la tokenizacion del tibetano.

Los detalles completos del procedimiento de entrenamiento y de los datos utilizados se remiten al articulo de Moore & Lauren (2025), "Optimizing T5 for Lightweight Tibetan-English Translation", publicado en Research Square, y al repositorio optimizing-t5-tibetan-english-mt. En la informacion disponible no se especifica el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un modelo seq2seq de traduccion, lo habitual es un entrenamiento supervisado con pares paralelos, pero este dato no esta confirmado en la model card. El modelo se etiqueta como "ground", lo que indica que esta pensado como base para fine-tuning posterior.

## Capacidades

- Traduccion de tibetano clasico (escritura Uchen) a ingles, orientada a textos budistas y terminologia del dharma.
- Generacion de texto seq2seq mediante el pipeline de traduccion de transformers.
- Procesamiento por lotes de frases (el ejemplo de la model card pasa una lista de tres frases y devuelve tres traducciones).
- Ejecucion en CPU, lo que permite su uso como backend local sin GPU.
- Integracion como backend de traduccion en la aplicacion SimpleTranslationUI (Hugging Face Space) para documentos .txt, .docx y .pdf.
- Fine-tuning adicional sobre corpus propios (generales o especificos de una tradicion, como Dzogchen) mediante el recetario incluido en la model card.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente; es un modelo de traduccion puro.

## Casos de uso

- Traduccion de textos canonicos budistas tibetanos: el modelo traduce frases en escritura Uchen a ingles con terminologia del dharma, adecuado para investigadores que necesitan una primera version de trabajo de sutras, sadhanas o textos liturgicos antes de la revision humana.
- Edicion y traduccion asistida de documentos: a traves de SimpleTranslationUI, el modelo actua como backend local de traduccion para ficheros .txt, .docx y .pdf, permitiendo a editores procesar documentos completos sin enviar material sensible a servicios en la nube.
- Punto de partida para fine-tuning especializado: equipos que trabajen con un corpus concreto (por ejemplo, textos Dzogchen o de una escuela especifica) pueden partir de este modelo y ajustarlo con el recetario de la model card para mejorar la calidad en su dominio.
- Investigacion en humanidades digitales: el modelo permite experimentar con traduccion automatica de bajo coste en CPU, util para proyectos academicos con presupuesto reducido que quieran evaluar la viabilidad de la NMT en tibetano.
- Creacion de corpus paralelos: al traducir grandes volumenes de texto tibetano, el modelo puede generar borradores que, tras revision humana, alimenten nuevos datasets de entrenamiento o benchmarks como el de Khyentse Vision Project.
- Evaluacion comparativa de NMT de bajos recursos: sirve como linea base ligera (223 M de parametros) frente a modelos multilingues grandes en el benchmark tibetano-ingles de Khyentse Vision Project y su leaderboard.

## Benchmarks y rendimiento

La model card declara las metricas BLEU, TER y chrF como metricas de evaluacion, pero no publica valores numericos concretos en la informacion disponible.

"No se han publicado resultados de benchmarks en la informacion disponible."

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en precision completa (fp32, ~223 M de parametros); alrededor de 0,5 GB en fp16/bf16; menos de 0,5 GB con cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo es viable en GPUs de consumo como GTX 1050, RTX 3060, RTX 4090, y tambien en GPU de datacenter (A100, H100) aunque estas estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, e incluso en CPU. La model card muestra explicitamente el uso con device='cpu'.
- Opciones de despliegue: transformers (pipeline de traduccion), text-generation-inference (el tag endpoints_compatible indica compatibilidad con endpoints), y despliegue en Hugging Face Spaces (ya se usa en SimpleTranslationUI). No se menciona soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 223 M de parametros, se espera baja latencia en CPU y muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mlotsawa-ground-base | 222,8 M | no disponible (ejemplo con max_length=256) | bo, en | MIT | Fine-tuning de T5-base para tibetano-ingles, tokenizador getok |
| google-t5/t5-base | ~223 M | 512 tokens (estandar de T5) | multilingue limitado (principalmente ingles) | Apache 2.0 | Modelo base original; no especializado en tibetano |
| Modelos NMT multilingues grandes (p. ej. NLLB) | cientos de millones a miles de millones | 512-1024 tokens | decenas o cientos | CC-BY-NC o similar | Cobertura amplia pero rendimiento variable en tibetano clasico; no verificado en la informacion disponible |

La comparativa con alternativas especificas de traduccion tibetano-ingles no esta disponible en la informacion proporcionada; el proyecto Khyentse Vision Project mantiene un leaderboard de IA tibetana que podria servir de referencia externa.

## Limitaciones y advertencias

- Modelo "ground": el propio autor indica que su rendimiento es razonable pero esta pensado como base para fine-tuning, no como solucion final de maxima calidad.
- Dominio restringido: entrenado para textos budistas tibetanos; su comportamiento fuera de ese dominio (textos modernos, otros generos) no esta garantizado.
- Entrada limitada a escritura Uchen: no se menciona soporte para otras escrituras tibetanas (por ejemplo, Umê) ni para transliteraciones Wylie.
- Longitud de contexto: no se especifica; el ejemplo de fine-tuning usa max_length=256, lo que sugiere que textos largos deben dividirse en fragmentos.
- Riesgo de alucinacion y errores terminologicos: como todo modelo NMT de bajos recursos, puede producir traducciones fluidas pero inexactas en terminos tecnicos del dharma; se recomienda revision humana.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero el corpus de entrenamiento (textos budistas) condiciona el vocabulario y el estilo.
- Licencia MIT: permisiva para uso comercial, sin restricciones conocidas mas alla de la atribucion; no obstante, el modelo base google-t5/t5-base tiene licencia Apache 2.0, compatible con MIT en la practica.
- Caveat para produccion: la ausencia de benchmarks numericos publicados y de datos de entrenamiento detallados dificulta evaluar su calidad antes de desplegarlo; conviene validarlo en el dominio concreto de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/mlotsawa-ground-base
- Tokenizador getok-v0: https://huggingface.co/billingsmoore/getok-v0
- Repositorio MLotsawa en GitHub: https://github.com/billingsmoore/MLotsawa
- Codigo del articulo (optimizing-t5-tibetan-english-mt): https://github.com/billingsmoore/optimizing-t5-tibetan-english-mt
- Articulo: Moore & Lauren (2025), "Optimizing T5 for Lightweight Tibetan-English Translation", Research Square: https://doi.org/10.21203/rs.3.rs-7409829/v1
- Demo SimpleTranslationUI en Hugging Face Spaces: https://huggingface.co/spaces/billingsmoore/SimpleTranslationUI
- Codigo de SimpleTranslationUI: https://github.com/billingsmoore/SimpleTranslationUI
- Benchmark tibetano-ingles de Khyentse Vision Project: https://huggingface.co/datasets/khyentsevision/kvp-tibetan-translation-benchmark-v0.4
- Leaderboard de IA tibetana: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
- Alineador tibetano-ingles: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
- Modelo base: https://huggingface.co/google-t5/t5-base
