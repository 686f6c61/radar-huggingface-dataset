# mradermacher/Nanbeige4.3-3B-RP-Uncensored-i1-GGUF

## Resumen

Nanbeige4.3-3B-RP-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher con metodo imatrix, del modelo master-is-six/Nanbeige4.3-3B-RP-Uncensored. Se trata de un modelo de 3B de parametros (4.169.800.704 pesos segun los metadatos del Hub) basado en la arquitectura Nanbeige 4.3, descrita por sus etiquetas como un transformer con bucles (looped-transformer) y una ventana de contexto declarada de 512k tokens. El modelo esta orientado a rol, escritura creativa e integracion con SillyTavern, y ha sido sometido a un proceso de abliteracion para eliminar rechazos (zero-refusal, dual-mode-uncensored).

La relevancia de esta publicacion radica en que ofrece el modelo en un rango amplio de cuantizaciones GGUF (desde IQ1_S de 1,3 GB hasta Q6_K de 3,5 GB), lo que permite ejecutarlo en hardware de consumo y en entornos edge-ai. El modelo base esta post-entrenado y declara soporte para ingles y chino, con licencia Apache 2.0.

Al tratarse de una cuantizacion derivada, no aporta arquitectura ni entrenamiento propios: hereda las caracteristicas del modelo base y anade el empaquetado GGUF con fichero imatrix para quienes quieran generar sus propias cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (segun etiquetas del modelo base) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 512k tokens (segun etiquetas) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles y chino (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de tipo looped-transformer, segun las etiquetas declaradas por el autor. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se documenta el metodo concreto de abliteracion aplicado para eliminar los rechazos, mas alla de las etiquetas "abliterated", "zero-refusal" y "dual-mode-uncensored".

La aportacion tecnica de esta ficha es el proceso de cuantizacion: mradermacher ha generado cuantizaciones ponderadas con imatrix (i1) a partir del modelo base, incluyendo un fichero imatrix.gguf de 0,1 GB para que otros usuarios puedan crear sus propias cuantizaciones. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y recomienda Q4_K_M como opcion rapida y Q4_K_S como equilibrio optimo entre tamano, velocidad y calidad.

## Capacidades

- Generacion de texto orientada a rol (roleplay) y escritura creativa.
- Integracion con SillyTavern, segun las etiquetas del modelo.
- Modo sin rechazos (zero-refusal) y modo dual sin censura (dual-mode-uncensored), segun las etiquetas.
- Soporte multilingue limitado a ingles y chino.
- Contexto declarado de 512k tokens, segun las etiquetas.
- Ejecucion en entornos edge-ai gracias a las cuantizaciones de bajo peso.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Rol conversacional en SillyTavern: el modelo esta etiquetado explicitamente para sillytavern y roleplay, por lo que puede usarse como motor de personajes en conversaciones multi-turno con contexto largo gracias a la ventana declarada de 512k tokens.
- Escritura creativa asistida: la orientacion a creative-writing y el modo sin rechazos lo hacen adecuado para generar ficcion, dialogos y narrativa sin las restricciones habituales de los modelos alineados.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (2,6 GB) y Q4_K_M (2,7 GB) permiten ejecutar el modelo en GPUs consumer y en equipos con poca VRAM mediante llama.cpp u Ollama.
- Prototipado en edge-ai: las cuantizaciones IQ1_S (1,3 GB) e IQ2_XXS (1,5 GB) permiten experimentar en dispositivos con memoria muy limitada, aceptando la perdida de calidad que el propio autor advierte.
- Generacion de cuantizaciones propias: el fichero imatrix.gguf incluido permite a desarrolladores crear cuantizaciones personalizadas con sus propios parametros de calibracion.
- Evaluacion comparativa de cuantizaciones: el amplio rango de 27 cuantizaciones (desde IQ1_S hasta Q6_K) permite medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.
- Investigacion sobre abliteracion: el modelo puede servir como caso de estudio para analizar el efecto de la eliminacion de rechazos en modelos de 3B con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,3 GB (IQ1_S) y 3,5 GB (Q6_K) solo para los pesos; hay que anadir la memoria del contexto KV, que con ventanas de 512k tokens puede ser muy elevada y no se cuantifica en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, gracias a las cuantizaciones de 1,3 a 3,5 GB; el autor no especifica modelos concretos de GPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la model card enlaza a las guias de TheBloke para el uso de ficheros GGUF y la concatenacion de ficheros multiparte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored-i1-GGUF (este) | 4.169.800.704 | 512k (etiqueta) | Apache 2.0 | GGUF i1/imatrix | Cuantizacion de mradermacher del modelo base |
| master-is-six/Nanbeige4.3-3B-RP-Uncensored | No disponible | 512k (etiqueta) | Apache 2.0 | No disponible | Modelo base sin cuantizar |
| mradermacher/Nanbeige4.3-3B-RP-Uncensored-GGUF | No disponible | 512k (etiqueta) | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas del mismo modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias.

## Limitaciones y advertencias

- Al ser una cuantizacion, la calidad puede degradarse respecto al modelo base, especialmente en las cuantizaciones de menor bit (IQ1_S, IQ1_M, Q2_K_S), que el propio autor describe como "for the desperate" o "very low quality".
- El modelo ha sido abliterado (zero-refusal, dual-mode-uncensored), lo que implica que puede generar contenido sin las salvaguardas habituales; debe evaluarse su idoneidad antes de usarlo en produccion.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es esperable en modelos de 3B.
- La ventana de 512k tokens esta declarada en las etiquetas, pero no se documenta su comportamiento real ni el coste de memoria del contexto KV.
- Idiomas limitados a ingles y chino; no se declara soporte para castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteracion no documentan restricciones adicionales en la informacion disponible.
- No se documentan benchmarks, por lo que no hay evidencia cuantitativa de rendimiento.
- La fecha de creacion del repositorio (2026-12-11) y el tamano del repo (50,8 GB) deben tenerse en cuenta al planificar la descarga.

## Enlaces

- https://huggingface.co/mradermacher/Nanbeige4.3-3B-RP-Uncensored-i1-GGUF
- https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- https://huggingface.co/mradermacher/Nanbeige4.3-3B-RP-Uncensored-GGUF
- https://hf.tst.eu/model#Nanbeige4.3-3B-RP-Uncensored-i1-GGUF
- https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
