# marinarosa/pasqualina-1.2

## Resumen

Pasqualina 1.2 es un modelo de correccion gramatical (GEC) en ingles americano de 1.080.632.832 parametros, desarrollado por el usuario marinarosa y publicado bajo licencia Apache 2.0. Su proposito concreto es la edicion minima de texto: corrige errores gramaticales, calcos del portugues y problemas de orden de palabras tanto en frases sueltas como en parrafos cortos de dos a cinco frases, con el minimo numero de cambios posible y sin tocar las frases que ya suenan naturales.

El modelo esta dirigido a hablantes de portugues de Brasil que escriben en ingles y esta afinado sobre marinarosa/pasqualina-1.1, que a su vez parte de openbmb/MiniCPM5-1B-Base. La version 1.2 se centra en dos puntos debiles detectados en la 1.1: los parrafos con multiples errores apilados (solo resolvia el 55,0% de pares de parrafos sucio/limpio) y el texto real brasileño anterior a 2022 fuera de distribucion, como README de GitHub, resumenes academicos y conversaciones de desarrolladores.

Su relevancia tecnica esta en el metodo de entrenamiento: Hard Frontier mining, Pedagogical Reinforcement Learning, Surprisal-Gated SFT y Off-Policy Weight Grafting, con un gasto de API nulo. El analisis de la model card muestra que solo el 0,41% de los tokens de completado (1.356 de 332.266, cada uno por encima de 6 nats de sorpresa) concentraban el 35,5% de la perdida de entropia cruzada, una concentracion de 86x que explica por que un ajuste fino convencional sobre un modelo de 1B pierde la restriccion de editar solo lo necesario. El repo pesa 2,2 GB y se publica tambien una version GGUF para CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en openbmb/MiniCPM5-1B-Base (familia MiniCPM); detalles finos de capas no disponibles |
| Parametros totales | 1.080.632.832 (~1,08B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la tarea abarca frases y parrafos de 2 a 5 frases) |
| Tipos de cuantizacion | GGUF Q8_0 (1,15 GB), Q5_K_M (787 MB) y Q4_K_M (688 MB) en la release GGUF |
| Idiomas soportados | en, pt (tarea principal: ingles americano para hablantes de portugues de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal) y GGUF (repo local/CPU) |

## Arquitectura y entrenamiento

Pasqualina 1.2 es un modelo de generacion de texto de ~1,08B de parametros construido sobre MiniCPM5-1B-Base y afinado de forma iterativa desde marinarosa/pasqualina-1.1. El mecanismo de entrenamiento combina cuatro piezas: extraccion de la "frontera dura" (Hard Frontier mining) en los casos donde 1.1 falla, un auto-profesor entrenado con Pedagogical Reinforcement Learning sensible a los picos de sorpresa, Surprisal-Gated SFT que enmascara los tokens por encima de 8 nats durante la asimilacion, y Off-Policy Weight Grafting, que mezcla los pesos actualizados con los de 1.1 segun 0.60 * new + 0.40 * v1.1.

El corpus de entrenamiento asciende a aproximadamente 120.000 ejemplos. Los benchmarks academicos habituales de GEC (BEA-19, CoNLL-14, JFLEG) son estrictamente de evaluacion y, segun la model card, no se uso ninguna fila de ellos en el entrenamiento. Los pesos base, los datos de entrenamiento y las suites de evaluacion son permisivos para uso comercial. No se especifican en la informacion disponible el numero total de tokens de preentrenamiento, la composicion exacta del dataset ni el uso de DPO, aunque el autor indica expresamente un gasto de API de cero en el proceso.

## Capacidades

- Generacion de texto y edicion minima de ingles americano orientada a correccion gramatical (GEC).
- Edicion de frases sueltas y de parrafos cortos de 2 a 5 frases, corrigiendo errores apilados en un mismo parrafo.
- Restriccion de edicion minima: deja intactas las frases ya naturales y los pares minimos limpios.
- Correccion de calcos y falsos amigos del portugues (por ejemplo, comprometido -> committed to, parentes -> relatives, discuss about -> discuss, depends of -> depends on).
- Correccion de orden de palabras por interferencia del portugues (adverbios, p. ej. calling the api directly).
- Preservacion de nombres propios en portugues y terminos tecnicos en minuscula propios de texto real de desarrolladores.
- Modo conversacional (pipeline text-generation, etiqueta conversational en los tags).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Revision de README de GitHub: el modelo corrige avisos de contribucion y fragmentos de documentacion escritos por desarrolladores brasileños en ingles, un escenario que la model card identifica como fuera de distribucion en versiones previas, manteniendo intactos nombres de librerias y terminos tecnicos.
- Correccion de resumenes academicos: permite pulir abstracts de autores lusofonos antes del envio a congresos, corrigiendo calcos como depends of o discuss about sin reescribir el contenido tecnico.
- Asistencia en chats de desarrollo: integrable como paso de preenvio o de postprocesado en herramientas de mensajeria tecnica para corregir orden de adverbios y conciertos alrededor de terminos como API antes de publicar el mensaje.
- Herramienta pedagogica para estudiantes de ingles: al realizar ediciones minimas, el resultado sirve como correccion comentada sin reescritura completa, lo que ayuda a ver exactamente que construccion del portugues se ha transferido al ingles.
- Reescritura controlada en CMS o formularios: en un pipeline de publicacion, el modelo actua como filtro opcional que edita solo lo incorrecto de un campo de texto de hasta 5 frases, reduciendo el riesgo de que se altere intencion o estilo.
- Despliegue local en CPU para privacidad: la release GGUF (Q5_K_M de 787 MB, Q4_K_M de 688 MB) permite ejecutar la correccion en portatiles sin GPU y sin enviar texto corporativo a servicios externos.
- Generacion de pares de datos sinteticos para evaluacion de GEC: al corregir texto real de forma restringida, se pueden construir conjuntos de entrenamiento propios sin contaminar con benchmarks academicos, algo que el autor remarca como requisito de su metodologia.

## Benchmarks y rendimiento

La informacion proporcionada no incluye una tabla de resultados de benchmarks academicos. Los unicos datos cuantitativos documentados son:

| Metrica | v1.1 | v1.2 |
|---|---|---|
| Resolucion de pares de parrafos sucio/limpio no vistos (2 o mas interferencias junto a frases limpias) | 55,0% | no disponible |
| Paridad de la cuantizacion Q8_0 sobre el conjunto completo de 2.005 items | n/a | 96,56% |
| Concentracion de la perdida en tokens de sorpresa > 6 nats (corpus de 120k) | 0,41% de tokens, 35,5% de la perdida (inflacion 86x) | no disponible |

## Requisitos de hardware

- Pesos en safetensors (bf16/fp16 implicito): el repo ocupa 2,2 GB; la inferencia en precision completa requiere aproximadamente 2,5-3,5 GB de VRAM sumando el estado de cache del runtime.
- GGUF Q8_0 de 1,15 GB para paridad casi sin perdida (96,56% sobre 2.005 items): cabe en CPU y en cualquier GPU de consumo.
- GGUF Q5_K_M de 787 MB y Q4_K_M de 688 MB para entornos compactos y CPU-only.
- GPU de consumo: cabe en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien ejecuta en Apple Silicon mediante llama.cpp.
- GPU de centro de datos: A100 u H100 no son necesarias para un modelo de 1B; serian sobredimensionadas.
- Opciones de despliegue: llama.cpp con los GGUF publicados, Ollama y LM Studio a partir de los mismos GGUF, y vLLM o TGI si se sirve el safetensors en GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina 1.2 | ~1,08B | no disponible | GEC de edicion minima para hablantes de pt-BR, frases y parrafos de 2-5 frases | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Pasqualina 1.1 | no disponible en la informacion | no disponible | Predecesor directo, mas debil en parrafos con errores apilados y texto OOD | Apache 2.0 (segun la model card de 1.2) | Hugging Face |
| Pasqualina-b2-230m | 230M | no disponible | Prototipo de investigacion anterior, solo para investigacion | solo investigacion | Hugging Face |
| Modelos GEC comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ambito restringido: esta entrenado para edicion minima en ingles americano y no como modelo generalista; su rendimiento en otras tareas de generacion no esta documentado.
- Cobertura de idiomas limitada a en y pt, con escenarios orientados a portugues de Brasil.
- La longitud de contexto no se declara; se recomienda ceñirse a frases y parrafos de 2 a 5 frases, que es el regimen de entrenamiento descrito.
- Riesgo de alucinacion en nombres propios y terminos tecnicos: la model card admite que 1.1 alteraba nombres en portugues y terminos tecnicos en minuscula, y 1.2 se entrena especificamente para evitar ese comportamiento, por lo que conviene revisar esos casos.
- Riesgo residual de falsas correcciones en pares minimos limpios (por ejemplo, la confusion library/bookstore documentada como trampa de livraria).
- Sesgo linguistico inherente al dominio de entrenamiento: calcos y orden de palabras del portugues. No se documentan evaluaciones de sesgo social.
- Los benchmarks academicos (BEA-19, CoNLL-14, JFLEG) estan declarados como exclusivamente de evaluacion, algo relevante si se van a comparar cifras con otros modelos en esas pruebas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/MiniCPM5-1B-Base, que no se detallan en la informacion disponible.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de despliegue en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marinarosa/pasqualina-1.2
- Version GGUF para local/CPU: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Version anterior 1.1: https://huggingface.co/marinarosa/pasqualina-1.1
- Version 1.0: https://huggingface.co/marinarosa/pasqualina-1
- Prototipo de investigacion 230M: https://huggingface.co/marinarosa/pasqualina-b2-230m
- Codigo fuente, notebooks y reportes: https://github.com/amphetamarina/pasqualina-1
- Paper referenciado en los tags: arXiv 2610.05872 (no se proporciona URL directa en la informacion disponible)
- Modelo base de la familia: openbmb/MiniCPM5-1B-Base (referenciado en la model card)
