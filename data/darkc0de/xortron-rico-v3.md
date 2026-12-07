# darkc0de/XORTRON-RICO-v3

## Resumen

XORTRON-RICO-v3 es un modelo de lenguaje de tipo merge, desarrollado por el usuario darkc0de dentro del proyecto experimental "XORTRON Criminal Computing". Se construye combinando cuatro modelos base de la familia Qwen3.8-27B (RICO, RICO-v2, la variante Heretic-Uncensored de DavidAU y la variante Uncensored de orcarouter) mediante tecnicas de fusion de pesos (mergekit). El resultado es un modelo de 27.781 millones de parametros orientado a la generacion de texto conversacional sin los filtros de seguridad habituales, comercializado explicitamente como "uncensored", "abliterated" y "heretic".

El modelo se presenta como un ejercicio de investigacion en seguridad y alineamiento de IA: su proposito declarado es estudiar la capacidad de los sistemas avanzados para producir contenido de alto riesgo, incluyendo material relacionado con actividad delictiva. Esta orientado a investigadores de seguridad, equipos de red teaming, profesionales legales y organismos publicos, y su model card impone un acuerdo de acceso restringido con certificacion de elegibilidad profesional.

Con 27.781 millones de parametros, un repositorio de 55,6 GB en safetensors y pipeline image-text-to-text, el modelo hereda la arquitectura multimodal de la familia Qwen3.8 sobre la que se construye. Es relevante ahora por su caracter experimental y por la controversia que rodea a los modelos "abliterated" que eliminan deliberadamente las capas de rechazo, lo que plantea cuestiones practicas sobre despliegue responsable y cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de la familia Qwen3.8; fusion de pesos mediante mergekit |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el tag "unsloth" sugiere compatibilidad con cuantizaciones de ese ecosistema (4-bit, 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sujeta a un acuerdo de acceso restringido propio del autor) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 55,6 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Descargas / likes | 62 / 16 |
| Fecha de creacion | 2026-09-20 |
| Ultima actualizacion | 2026-09-25 |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Combina cuatro checkpoints: darkc0de/RICO, darkc0de/RICO-v2, DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU y orcarouter/Qwen3.8-27B-Uncensored. Todos ellos derivan de la familia Qwen3.8-27B, por lo que la arquitectura subyacente es un transformer multimodal con capacidad de procesar imagen y texto, aunque la model card no detalla la configuracion exacta de capas, cabezas de atencion ni dimensiones ocultas.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Al tratarse de una fusion, las capacidades proceden de los modelos base: las variantes "Heretic" y "Uncensored" han sido sometidas a tecnicas de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y de "heretic" (modificacion de comportamiento de seguridad), lo que explica los tags "uncensored", "harmful", "toxic" y "abliterated". La innovacion tecnica declarada es precisamente la combinacion de estas variantes para maximizar la ausencia de filtros manteniendo coherencia conversacional. La model card proporciona parametros de muestreo recomendados: temperatura 1,0 y top_p 0,95 para modo thinking, y temperatura 0,7 y top_p 0,80 con presence_penalty 1,5 para modo instruct.

## Capacidades

- Generacion de texto conversacional multi-turno en modo instruct y modo thinking (el autor menciona etiquetas think para el razonamiento interno).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de la base Qwen3.8 multimodal.
- Razonamiento de multiples pasos en modo thinking, con parametros de muestreo especificos recomendados por el autor.
- Generacion de contenido sin filtros de seguridad, incluyendo material sensible, ofensivo o potencialmente peligroso, segun la propia declaracion del autor.
- Capacidades multilingues: no especificadas en la model card.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado.
- Capacidades especiales: modo thinking con parametros de decodificacion diferenciados; comportamiento "abliterated" que reduce los rechazos del modelo.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo sirve como sujeto de prueba para medir la eficacia de los filtros de seguridad de otros sistemas y para documentar vectores de abuso, aprovechando su comportamiento sin restricciones.
- Investigacion en alineamiento de IA: estudiar como las tecnicas de abliteration afectan a la coherencia, la utilidad y la seguridad de un modelo de 27B, comparando sus respuestas con las de los checkpoints originales.
- Analisis forense y de amenazas: generar escenarios hipoteticos de conducta delictiva o abusiva para entrenar clasificadores de contenido malicioso y sistemas de deteccion, en un entorno controlado.
- Investigacion academica en ciencias sociales y derecho: examinar como los modelos sin filtros tratan temas legales sensibles, discurso de odio o contenido regulado, con fines de analisis de politicas publicas.
- Evaluacion comparativa de robustez: medir la degradacion de capacidades al eliminar las capas de rechazo en un modelo multimodal de 27B, usando sus modos thinking e instruct.
- Desarrollo de salvaguardas defensivas: usar las respuestas del modelo como corpus negativo para ajustar clasificadores de toxicidad y sistemas de moderacion en plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55,6 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB.
- VRAM en cuantizacion 8-bit: en torno a 28-30 GB, viable en una RTX 5090 (32 GB) o A100 40 GB.
- VRAM en cuantizacion 4-bit: en torno a 15-16 GB, viable en RTX 4090 (24 GB), RTX 4080 (16 GB) con margen ajustado, o RTX 3090 (24 GB).
- GPU recomendadas: A100 80 GB o H100 para precision completa; A100 40 GB o RTX 5090 para 8-bit; RTX 4090 o RTX 3090 para 4-bit.
- Despliegue: transformers (libreria declarada), text-generation-inference (tag), ecosistema unsloth para cuantizacion; vLLM, llama.cpp u Ollama no estan documentados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| XORTRON-RICO-v3 | 27,78B | no disponible | no disponible (acuerdo restringido) | Hugging Face, 62 descargas | Merge abliterated multimodal, experimental |
| Qwen3.8-27B (base) | ~27B | no disponible | no disponible | Hugging Face | Modelo original con filtros de seguridad |
| DavidAU/Qwen3.8-27B-...-Heretic-Uncensored | ~27B | no disponible | no disponible | Hugging Face | Checkpoint base del merge, sin filtros |
| orcarouter/Qwen3.8-27B-Uncensored | ~27B | no disponible | no disponible | Hugging Face | Checkpoint base del merge, sin filtros |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como "Experimental" y advierte de que puede generar informacion inexacta, incompleta, enganosa, ofensiva, peligrosa o legalmente incorrecta.
- Ausencia deliberada de filtros de seguridad: los tags "uncensored", "harmful", "toxic" y "abliterated" indican que el modelo puede producir contenido danino sin rechazo, lo que lo hace inadecuado para aplicaciones de cara al publico.
- Riesgo elevado de alucinacion: al ser un merge de variantes modificadas, no se garantiza la fidelidad factual ni la coherencia en tareas de precision.
- Restricciones de uso: la model card impone un acuerdo de acceso restringido con certificacion de elegibilidad profesional (legal, seguridad, academic, gobierno) y prohibe explicitamente el uso para facilitar actividad delictiva; la licencia formal no esta disponible, lo que genera incertidumbre juridica para uso comercial.
- Limitaciones de contexto e idioma: no documentadas; se desconoce la ventana de contexto efectiva y la cobertura linguistica.
- Despliegue responsable: requiere validacion independiente de las salidas y salvaguardas adicionales en cualquier entorno de produccion; el autor declina responsabilidad sobre las opiniones o recomendaciones generadas.
- Versionado: existe una version posterior, darkc0de/XORTRON-CriminalComputing-RICO-v4, lo que sugiere que v3 puede quedar obsoleta.

## Enlaces

- Hugging Face: https://huggingface.co/darkc0de/XORTRON-RICO-v3
- Version posterior: darkc0de/XORTRON-CriminalComputing-RICO-v4 (referenciada en la model card)
- Modelo base: https://huggingface.co/darkc0de/RICO
- Modelo base: https://huggingface.co/darkc0de/RICO-v2
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Trend Micro Research, "Malicious Uses and Abuses of Artificial Intelligence": https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs, "The Rise of AI-Enabled Crime": https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University, "AI-Enabled Crime": https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- United States Congress, 119th Congress Hearing Record: https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
