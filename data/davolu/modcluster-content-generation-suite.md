# davolu/modcluster-content-generation-suite

## Resumen

ModCluster Specialist Content Generation Suite v1.1 es un paquete de siete modelos especialistas ligeros para generación de contenido en CPU, publicados por el usuario davolu en Hugging Face. Todos los modelos son de arquitectura RWKV-7 (recurrente lineal, no transformer), cuantizados en Q4_0 y empaquetados en formato GGUF para su uso con llama.cpp. El paquete cubre tareas concretas: empaquetado de vídeo de YouTube, redacción de correos en frío B2B, hilos para redes sociales, textos de comercio electrónico y changelogs, resumen, traducción y generación de texto genérica.

La relevancia del proyecto reside en su enfoque de eficiencia: siete modelos de entre 119,57 MB y 283,39 MB que se ejecutan en CPU con decodificación de cientos de tokens por segundo y un pico de memoria RSS de entre 253 MB y 537 MB. El autor documenta que RWKV-7 superó a Mamba con Copy-Head en las comparativas medidas, por lo que todos los modelos publicados usan RWKV-7 con cuantización QAT emparejada.

El repositorio ocupa 1,1 GB e incluye los siete GGUF, versiones alternativas en Mamba int4, tokenizadores, scripts de evaluación y un fichero SUMMARY.json con todas las métricas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente lineal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (int4, QAT emparejado) |
| Idiomas soportados | no disponible (el traductor cubre 8 direcciones en evaluación) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); versiones alternativas .cr4g para el runtime cr4gen |

## Arquitectura y entrenamiento

Los siete modelos son RWKV-7, una arquitectura recurrente lineal que sustituye la atención cuadrática de los transformers por una recurrencia con estado, lo que permite inferencia en CPU con huella de memoria reducida y velocidad de decodificación constante. El autor indica que la elección se basó en resultados medidos en conjuntos de evaluación held-out: RWKV-7 batió a Mamba con Copy-Head en ambas comparativas directas, por lo que se descartaron las variantes Mamba (que se conservan en el directorio `v1/alt-mamba/` como alternativa no seleccionada).

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización es Q4_0 con QAT (quantization-aware training) emparejado, es decir, el modelo se entrenó teniendo en cuenta la cuantización posterior. Los tamaños publicados son 119,57 MB para seis de los modelos y 283,39 MB para el traductor.

## Capacidades

- Generación de texto especializada por tarea: empaquetado de YouTube, correo en frío B2B, hilos sociales, comercio electrónico y changelogs, resumen, traducción y generación de texto genérica.
- Formato de prompt fijo: `User: <TASK input>\n\nAssistant:`, con decodificación greedy y parada en línea en blanco.
- Traducción en 8 direcciones evaluadas (FLORES-200 devtest y Tatoeba held-out).
- Resumen con métricas ROUGE frente a resúmenes humanos de CNN/DailyMail.
- Generación de texto con subtareas declaradas: blog, producto, explicación y reescritura.
- No se documentan tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni etiquetas think.

## Casos de uso

- Empaquetado de vídeos de YouTube: el modelo `content-youtube-packager` genera títulos, descripciones y metadatos a partir de la transcripción o el guion, con una tasa de aprobación de rúbrica de 0,9167 en 60 casos held-out.
- Redacción de correos en frío B2B: `content-b2b-cold-email` produce correos personalizados con una tasa de aprobación de 0,82 en 100 casos, adecuado para prospección comercial automatizada en CPU.
- Hilos para redes sociales: `content-social-thread-writer` alcanza 0,97 de aprobación de rúbrica en 100 casos, pensado para generar hilos con estructura y formato correctos.
- Textos de comercio electrónico y changelogs: `content-ecom-changelog-copy` obtiene 0,86 de aprobación y ROUGE-L de 0,4773 frente a referencia, útil para fichas de producto y notas de versión.
- Resumen de documentos: `content-summarizer` procesa textos en CPU a 352,5 tokens/s con 2 hilos y 257,1 MB de RSS, con ROUGE-1/2/L de 0,3503/0,129/0,2301 frente a resúmenes humanos de CNN/DailyMail.
- Traducción multilingüe en CPU: `content-translator` (283,39 MB) evalúa 8 direcciones con chrF++ medio de 54,7 y BLEU de 27,7 en FLORES-200 devtest, y chrF++ 63,75 / BLEU 45,41 en Tatoeba held-out, a 157,9 tokens/s con 4 hilos.
- Generación de texto genérica: `content-text-generator` cubre blog (0,875), producto (0,95), explicación (0,95) y reescritura (0,725) con 0,875 global en 160 casos, a 322,6 tokens/s con 2 hilos.

## Benchmarks y rendimiento

| Modelo | Tamano | Aprobacion de rubrica held-out | Metrica adicional | Decode tok/s (CPU) | Peak RSS |
|---|---|---|---|---|---|
| content-youtube-packager | 119,57 MB | 0,9167 (n=60) | ROUGE-L 0,4409 | no disponible | no disponible |
| content-b2b-cold-email | 119,57 MB | 0,82 (n=100) | ROUGE-L 0,4469 | no disponible | no disponible |
| content-social-thread-writer | 119,57 MB | 0,97 (n=100) | ROUGE-L 0,2739 | no disponible | no disponible |
| content-ecom-changelog-copy | 119,57 MB | 0,86 (n=100) | ROUGE-L 0,4773 | no disponible | no disponible |
| content-summarizer | 119,57 MB | 0,9067 (n=150) | ROUGE-1/2/L 0,3503/0,129/0,2301 (n=50) | 352,5 (2 hilos) | 257,1 MB |
| content-translator | 283,39 MB | no disponible | FLORES-200 chrF++ 54,7 / BLEU 27,7; Tatoeba chrF++ 63,75 / BLEU 45,41 | 157,9 (4 hilos) | 536,8 MB |
| content-text-generator | 119,57 MB | 0,875 (n=160) | blog 0,875, producto 0,95, explicacion 0,95, rewrite 0,725 | 322,6 (2 hilos) | 253,4 MB |

Alternativa Mamba no seleccionada: versiones int4 de 63,44 MB con 0,767 (YouTube) y 0,49 (ecom/changelog).

## Requisitos de hardware

- Inferencia en CPU por diseño: los siete modelos están pensados para ejecutarse con llama.cpp en CPU, con picos RSS de entre 253 MB y 537 MB.
- No se requiere GPU; no se publican requisitos de VRAM porque el despliegue objetivo es CPU.
- Opciones de despliegue: llama.cpp (formato GGUF); las variantes alternativas .cr4g usan el runtime cr4gen.
- Rendimiento medido: 352,5 tokens/s (resumidor, 2 hilos), 322,6 tokens/s (generador, 2 hilos) y 157,9 tokens/s (traductor, 4 hilos).
- No se publican datos de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Licencia | Despliegue | Rendimiento documentado |
|---|---|---|---|---|---|
| ModCluster Suite v1.1 | RWKV-7 Q4_0 | 119,57-283,39 MB | Apache 2.0 | llama.cpp CPU | Rubrica 0,82-0,97; chrF++ 54,7 en traduccion |
| ModCluster alt-mamba (no seleccionado) | Mamba int4 | 63,44 MB | Apache 2.0 | cr4gen | 0,767 (YouTube), 0,49 (ecom/changelog) |
| Modelos de traduccion genericos (p. ej. NLLB) | transformer | no disponible | variable | GPU/CPU | no disponible en la informacion proporcionada |

No se dispone de comparativas con otros modelos de la misma categoria fuera del propio repositorio.

## Limitaciones y advertencias

- La rúbrica de evaluación comprueba formato y anclaje de números, no la fidelidad factual completa; el propio autor advierte de que los modelos pequeños pueden distorsionar hechos.
- El resumidor obtiene ROUGE bajo frente a resúmenes humanos (ROUGE-1 0,3503), lo que indica margen de mejora en calidad de resumen.
- La subtarea de reescritura del generador de texto es la más débil (0,725 frente a 0,95 en producto y explicación).
- El formato de prompt y la decodificación greedy son fijos; no se documenta soporte para otros modos de decodificación ni para tool calling.
- No se documentan sesgos conocidos ni idiomas soportados más allá de las 8 direcciones evaluadas del traductor.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de calidad en producción.
- El código fuente está en un repositorio privado de GitHub, lo que limita la reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-content-generation-suite
- Repositorio de código (privado): https://github.com/davolu/modcluster-content-generation-suite
