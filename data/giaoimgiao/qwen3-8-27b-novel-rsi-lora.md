# giaoimgiao/Qwen3.8-27B-novel-rsi-lora

## Resumen

Qwen3.8-27B-novel-rsi-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.8-27B-FP8, especializado en la generacion de aperturas de novelas web chinas (网文). Lo publica el usuario giaoimgiao en Hugging Face y su objetivo es ensenar al modelo a distinguir que elementos debe incluir y cuales debe omitir en un arranque de novela comercial: posicionamiento de la trama, ganchos de lectura y progresion del protagonista, en lugar de imitar superficialmente el estilo de autores consagrados.

El adaptador se entrena con los primeros aproximadamente 10.000 caracteres de 400 novelas de exito extraidas de rankings de plataformas chinas, abarcando mas de 20 generos (fantasia oriental, romance de oficina, historia alternativa, ciencia ficcion, etc.). La propuesta metodologica del autor es que el campo `user` del dataset enmascara las tramas clave (por ejemplo, desarrollo discreto, humillacion y revancha, contraste de personajes) y el objetivo de entrenamiento obliga al modelo a regenerarlas, forzando el aprendizaje del concepto y no solo de la forma.

Es relevante ahora porque la mayoria de LoRA de escritura creativa en chino se entrenan sobre obras de autores famosos y producen aperturas sin gancho comercial. Este adaptador documenta una estrategia de curacion de datos orientada a la estructura narrativa y declara explicitamente sus defectos conocidos (degradacion de atencion por encima de 1500 caracteres generados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B-FP8 |
| Parametros totales | No disponible (adaptador de 0,9 GB en el repositorio; el modelo base tiene 27B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base FP8; el ejemplo de uso aplica `FineGrainedFP8Config(dequantize=True)` con `dtype="bfloat16"` |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Rango LoRA | r=32, alpha=64 |
| Target modules | 10 tipos (no detallados en la model card) |
| Modelo base | Qwen/Qwen3.8-27B-FP8 |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El repositorio contiene un unico adaptador LoRA de rango 32 y alpha 64 aplicado sobre 10 tipos de modulos del transformer Qwen3.8-27B-FP8. El adaptador es una continuacion de un LoRA previo denominado "Golden Three Chapters" (黄金三章), centrado en las tres primeras secciones de una novela web, y anade un entrenamiento especifico sobre "que escribir y que no escribir". Segun el autor, se anadieron 88 casos de entrenamiento cruzado con juicios estructurales.

El dataset esta formado por 400 novelas de rankings chinos, con un fragmento continuo de apertura por novela (sin concatenar capitulos). La distribucion de longitud tiene minimo 3775 caracteres, mediana 7041, p90 9632 y maximo 12496. Los generos cubren mas de 20 categorias, con predominio de fantasia oriental (34), romance de oficina y familia adinerada (31), historia alternativa (20) y poderes urbanos (16). Las fuentes de ranking incluyen listas masculinas (52), gratuitas (43), de nuevos libros (38), de popularidad (35) y femeninas (31), entre otras.

La innovacion metodologica declarada es el enmascaramiento selectivo en la instruccion: el campo `user` elimina del texto original las tramas que se quieren ensenar (desarrollo discreto, revancha, contraste de personajes) y el modelo debe reconstruirlas en la respuesta, de modo que aprenda la estructura detras del texto en lugar de copiar el estilo. El autor reporta tres iteraciones: la primera con relaciones entre personajes confusas, la segunda con tramas discontinuas y la tercera (esta) sin esos problemas. No se especifican hiperparametros de entrenamiento, numero de epochs, tasa de aprendizaje ni datos de RLHF/DPO.

## Capacidades

- Generacion de texto en chino orientada a ficcion y novelas web.
- Escritura de aperturas de novela con ganchos comerciales: planteamiento de conflicto, progresion del protagonista y ritmo de lectura.
- Generacion de fragmentos de aproximadamente 1000-1500 caracteres de forma fiable; por encima de esa longitud el autor advierte de degradacion.
- Continuacion y reescritura de escenas dentro de un mismo estilo narrativo.
- Capacidad conversacional heredada del modelo base (etiqueta `conversational`).
- No se documenta soporte de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al chino segun la model card.

## Casos de uso

- Generacion de aperturas para plataformas de novela web: el adaptador esta entrenado especificamente con los primeros 10.000 caracteres de 400 novelas de exito, por lo que produce arranques con conflicto y gancho en lugar de descripciones introductorias sin tension.
- Prototipado editorial: un editor puede generar tres o cuatro variantes de "黄金三章" para un mismo genero y comparar cual capta antes al lector, reduciendo el tiempo de evaluacion de propuestas.
- Asistencia a autores noveles: el modelo sirve como referencia de estructura narrativa en generos concretos (fantasia oriental, romance urbano, historia alternativa) gracias a la cobertura de mas de 20 categorias en el dataset.
- Generacion de escenas de longitud controlada: integrado en un pipeline que solicita fragmentos de 1000-1500 caracteres y los encadena, evita el defecto de degradacion de atencion documentado por el autor.
- Localizacion y adaptacion de tramas: al haber sido entrenado con enmascaramiento de conceptos, puede usarse para reescribir una sinopsis en clave de novela comercial china manteniendo la estructura de progresion del protagonista.
- Experimentacion academica en curacion de datos: el repositorio documenta una tecnica reproducible (enmascarar conceptos en la instruccion y obligar a regenerarlos) aplicable a otros dominios de generacion creativa.
- Fine-tuning posterior: al ser un adaptador PEFT de 0,9 GB sobre un base de 27B, puede combinarse o continuarse con otros LoRA del mismo base sin duplicar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye curvas de perdida de entrenamiento (loss por paso y media por epoch) sin cifras numericas de evaluacion automatica ni comparaciones con otros modelos.

## Requisitos de hardware

- El adaptador ocupa 0,9 GB; el requisito real lo marca el modelo base Qwen3.8-27B-FP8.
- El ejemplo de la model card carga el base con `FineGrainedFP8Config(dequantize=True)` en `bfloat16` y `device_map={"": "cuda:0"}`, lo que implica una unica GPU con memoria suficiente para un modelo de 27B en bfloat16 (del orden de 54 GB de pesos mas activaciones y cache KV).
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o tarjetas con al menos 80 GB de VRAM para la configuracion del ejemplo.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en la configuracion descrita; seria necesario cuantizar el base a 4 bits o usar descarga por capas.
- Opciones de despliegue: transformers con peft (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador y dependen del soporte del base Qwen3.8-27B-FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-novel-rsi-lora | LoRA sobre 27B | No disponible | Aperturas de novela web china | Apache 2.0 | Hugging Face, 33 descargas |
| LoRA "Golden Three Chapters" (mismo autor) | LoRA sobre 27B | No disponible | Tres primeros capitulos | Apache 2.0 | Referenciado en la model card |
| Qwen/Qwen3.8-27B-FP8 (base) | 27B | No disponible | Proposito general | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La diferencia declarada entre este adaptador y el de "Golden Three Chapters" es que este ultimo se centra en las tres primeras secciones y el presente anade el criterio de que escribir y que omitir, con 88 casos de juicio estructural cruzado.

## Limitaciones y advertencias

- Degradacion de atencion documentada por el autor: por encima de 1500 caracteres generados aparece "刷字" (relleno repetitivo). Recomienda limitar cada generacion a 1500 caracteres o continuar por segmentos.
- Solo chino: la model card declara `zh` como unico idioma; no hay evaluacion de transferencia a otros idiomas.
- Dataset pequeno y sesgado a rankings comerciales chinos: 400 novelas de plataformas de lectura, lo que sesga el estilo hacia el formato de novela web de consumo y no hacia literatura general.
- Riesgo de alucinacion y de copia de plantillas: al entrenarse sobre aperturas de obras existentes, puede reproducir estructuras o formulas muy cercanas a las del corpus; no se documenta filtrado de memorizacion.
- Sin evaluacion cuantitativa: no hay benchmarks, ni evaluacion humana publicada, ni comparacion con otros LoRA de escritura creativa.
- Requiere el modelo base Qwen3.8-27B-FP8, de 27B parametros, con requisitos de VRAM altos y sin opciones de despliegue ligero documentadas.
- La model card no detalla hiperparametros de entrenamiento ni la lista de los 10 tipos de `target_modules`, lo que dificulta reproducir el entrenamiento.
- El ejemplo de codigo de la model card referencia `giaoimgiao/18plus-chinese-novel`, un identificador distinto del repositorio actual, lo que puede indicar un copy-paste sin actualizar.
- Licencia Apache 2.0 declarada para el adaptador, pero las condiciones del modelo base deben verificarse por separado antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giaoimgiao/Qwen3.8-27B-novel-rsi-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Repositorio referenciado en el ejemplo de uso: https://huggingface.co/giaoimgiao/18plus-chinese-novel
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
