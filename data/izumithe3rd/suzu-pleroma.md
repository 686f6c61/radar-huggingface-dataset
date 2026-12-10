# IzumiThe3rd/Suzu-Pleroma

## Resumen

Suzu-Pleroma es una familia de cinco modelos de dominio, desarrollados por IzumiThe3rd, diseñados específicamente para la ordenación de candidatos en el motor de entrada chino Suzu IME. No son modelos de lenguaje generativos al uso: su tarea es puntuar y reordenar las propuestas de caracteres o palabras que un motor de entrada chino presenta al usuario, mejorando la precisión en dominios concretos como el habla cotidiana, el registro formal, la jerga de videojuegos o la terminología técnica. Cada variante (Sophia, Aletheia, Anthropos, Nous y Nous-Mix) se especializa en un registro lingüístico distinto y está pensada para combinarse con un modelo general mediante el modo de inferencia dual Syzygy.

Técnicamente, la familia emplea una arquitectura propia denominada DiffLM V2 (atención diferencial), con 6 capas, dimensión oculta de 768 y un contexto máximo de solo 256 tokens. El recuento de parámetros es de 51.024.576 por modelo, y los pesos se distribuyen en formato GGUF con cuantización Q8_0, ocupando 55,1 MB por fichero. El vocabulario es a nivel de carácter, con 6000 entradas en un fichero `suzu-pleroma.vocab.txt` que el motor de inferencia debe mapear manualmente, ya que no se utiliza el tokenizador de llama.cpp.

La relevancia de esta ficha es acotada pero clara: se trata de un componente muy especializado dentro de un ecosistema cerrado (Suzu IME), con requisitos de ejecución propios (una versión modificada de llama.cpp) y sin capacidades de generación de texto libre. Resulta útil para desarrolladores que quieran entender cómo se abordan tareas de ranking de candidatos con modelos pequeños y arquitecturas no convencionales, pero no es un modelo de propósito general ni sustituye a un LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Suzu DiffLM V2 (atención diferencial), 6 capas, dimensión oculta 768 |
| Parámetros totales | 51.024.576 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | Q8_0 |
| Idiomas soportados | chino (zh) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (`suzu-pleroma-*.q8_0.gguf`) |
| Vocabulario | carácter, 6000 entradas (`suzu-pleroma.vocab.txt`) |
| Tamaño por fichero | 55.080.800 bytes (55,1 MB) |
| Metadatos GGUF | `general.architecture` = `gpt2` (atención distinta a GPT-2 estándar) |
| Runtime requerido | llama.cpp modificado integrado en el núcleo de inferencia de Suzu |

## Arquitectura y entrenamiento

La arquitectura es una variante propia del autor denominada DiffLM V2, basada en atención diferencial, con 6 capas y una dimensión oculta de 768. Aunque los metadatos GGUF declaran `general.architecture` como `gpt2`, la model card advierte explícitamente que las capas de atención no son las de GPT-2 estándar, por lo que la carga con llama.cpp sin modificar falla. El contexto es de solo 256 tokens, coherente con la tarea de puntuar candidatos a partir de un contexto de entrada corto. El vocabulario es a nivel de carácter (6000 entradas, UTF-8, LF, una por línea; 0 relleno, 1 desconocido, 2 inicio de frase), y el mapeo carácter-número lo debe realizar el motor de inferencia, sin usar el tokenizador de llama.cpp.

No se detallan en la información disponible los datos de entrenamiento: no se especifica el número de tokens, la composición del corpus, ni si hubo fases de RLHF, DPO o ajuste supervisado. La model card solo indica que cada variante cubre escenarios concretos (habla cotidiana, expresión formal, comunicación de juego, discusión técnica). La innovación destacable es el modo Syzygy de inferencia dual: dos modelos puntúan el mismo lote de candidatos y sus puntuaciones brutas se combinan mediante una suma lineal ponderada (por ejemplo, 40:60, 70:30, 55:45, 50:50 o 45:55) antes de la ordenación final. Los dos modelos pueden tener arquitecturas y vocabularios distintos, lo que permite emparejar un modelo general (Suzu-UER6-PG200 o Suzu-UER12-PG100) con un experto de dominio.

## Capacidades

- Puntuación y ordenación de candidatos para motores de entrada chinos (IME), no generación de texto libre.
- Especialización por registro: Sophia (habla cotidiana), Aletheia (registro formal, administrativo y periodístico), Anthropos (videojuegos y guías), Nous (técnico) y Nous-Mix (técnico equilibrado con lenguaje cotidiano).
- Combinación con modelos generales mediante el modo Syzygy de inferencia dual, con pesos lineales configurables.
- Soporte de contexto corto (256 tokens) suficiente para desambiguar candidatos a partir de la frase en curso.
- Vocabulario carácter a carácter compartido entre las cinco variantes, lo que simplifica el despliegue conjunto.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al chino; no se documenta soporte de otros idiomas.

## Casos de uso

- Motor de entrada chino de escritorio: integrar Sophia como experto de dominio en el modo Syzygy junto a Suzu-UER6-PG200 para mejorar la ordenación de candidatos en conversación cotidiana, con un coste de latencia adicional bajo (P50 combinado de 6,19 ms en Apple M1 Pro).
- Redacción administrativa y periodística: usar Aletheia con peso 30 sobre el modelo general (preset "formal") para priorizar candidatos propios del registro escrito formal, donde la model card reporta una mejora de +6,46 puntos en el dominio objetivo.
- Comunidades de videojuegos y guías: desplegar Anthropos con peso 45 en el preset "juego" para que los términos de jerga y nombres de juegos aparezcan antes en la lista de candidatos, con una mejora reportada de +3,65 puntos en el dominio.
- Documentación técnica y foros de desarrollo: usar Nous-Mix al 50:50 con Suzu-UER6-PG200 para equilibrar terminología técnica y lenguaje natural, con una mejora reportada de +4,50 puntos en el conjunto técnico.
- Entornos de altísima precisión técnica: combinar Nous con Suzu-UER12-PG100 al 45:55, donde la model card reporta +4,24 puntos técnicos y una precisión absoluta del 62,76 % en el conjunto técnico.
- Investigación sobre ranking de candidatos con modelos pequeños: emplear la familia como referencia para estudiar arquitecturas de atención diferencial y combinación lineal de puntuaciones en tareas de desambiguación con contexto corto.
- Despliegue en dispositivos con recursos limitados: gracias a los 55,1 MB por modelo en Q8_0 y a un consumo de memoria de 118-130 MB en el modo combinado, es viable en portátiles y equipos de gama media sin GPU dedicada.

## Benchmarks y rendimiento

Los datos de la model card son de evaluación offline de ordenación de candidatos (48 candidatos por pregunta, respuesta correcta = palabra original del corpus), con pesos elegidos en un conjunto de ajuste y evaluados una sola vez en un conjunto congelado. Las cifras son cambios en puntos porcentuales de precisión top-1, con intervalo de confianza del 95 % entre paréntesis.

| Preset | Dominio objetivo | Cambio en dominio | Cambio general | Cambio formal |
|---|---|---|---|---|
| Integral | — | — | +2,32 | +4,10 |
| Formal | Formal | +6,46 (+4,94, +8,05) | +0,48 | (es el objetivo) |
| Juego | Juego | +3,65 (+2,16, +5,23) | +0,08 | +5,17 |

El preset integral reporta además +2,58 en la evaluación de chat.

| Preset técnico | Capas | Técnico (cambio) | General (cambio) | Técnico (absoluto) | General (absoluto) |
|---|---|---|---|---|---|
| Técnico | 6 + 6 | +4,50 (+2,97, +6,02) | +1,36 (−0,08, +2,80) | 61,79 % | 63,94 % |
| Técnico de alta precisión | 12 + 6 | +4,24 (+2,60, +5,93) | −0,48 (−2,00, +1,04) | 62,76 % | 65,06 % |

Bases de referencia: Suzu-UER6-PG200 solo alcanza 57,29 % en técnico y 62,58 % en general; Suzu-UER12-PG100 solo alcanza 58,53 % en técnico y 65,54 % en general.

Latencia y memoria en Apple M1 Pro (6 hilos, hasta 10 candidatos por inferencia):

| Configuración | P50 (ms) | P99 (ms) | Memoria (MB) |
|---|---:|---:|---:|
| Suzu-UER6-PG200 solo | 3,66 | 6,76 | 74–80 |
| Suzu-UER12-PG100 solo | 6,64 | 15,47 | 149 |
| Syzygy (UER6 + Sophia) | 6,19 | 13,21 | 118–130 |

Estos resultados proceden de un conjunto fijo offline y, según la propia model card, no se han verificado todavía en el flujo real de entrada ni bajo límites de latencia de producción.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; los modelos son de 55,1 MB en Q8_0 y la memoria de proceso en el modo combinado ronda 118-130 MB (sin contar los pesos mapeados desde disco).
- GPU recomendadas: no se documenta uso de GPU; el runtime de referencia es CPU (mediciones en Apple M1 Pro con 6 hilos).
- Cabe en cualquier equipo de consumo: portátiles, mini-PC y dispositivos de gama baja, dado el reducido tamaño de pesos y memoria.
- Opciones de despliegue: exclusivamente el llama.cpp modificado integrado en el núcleo de inferencia de Suzu IME; llama.cpp estándar, Ollama, vLLM o TGI no pueden cargar estos pesos.
- Latencia: P50 de 6,19 ms y P99 de 13,21 ms en la configuración Syzygy UER6 + Sophia sobre M1 Pro; el modelo general solo tarda 3,66 ms de P50.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoría (ordenación de candidatos para IME chino con arquitectura propia) en la información proporcionada. La comparación más directa es con los propios modelos generales del ecosistema Suzu, que se usan como base en los presets Syzygy:

| Modelo | Parámetros | Contexto | Técnico (abs.) | General (abs.) | Licencia |
|---|---|---:|---:|---:|---|
| Suzu-Pleroma (Sophia) | 51,0 M | 256 | no disponible | no disponible | CC BY-SA 4.0 |
| Suzu-UER6-PG200 | no disponible | no disponible | 57,29 % | 62,58 % | no disponible |
| Suzu-UER12-PG100 | no disponible | no disponible | 58,53 % | 65,54 % | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: no genera texto libre ni responde a instrucciones; solo puntúa candidatos. No es un LLM de propósito general.
- Los expertos de dominio (Aletheia, Anthropos, Nous, Nous-Mix) pierden precisión notable en habla cotidiana cuando se usan solos; la model card exige combinarlos con un modelo general vía Syzygy.
- Contexto máximo de solo 256 tokens, insuficiente para tareas que requieran contexto largo.
- Idioma limitado al chino; no se documenta soporte de otros idiomas.
- Dependencia de un runtime propietario: requiere el llama.cpp modificado del núcleo de Suzu; no funciona con herramientas estándar de inferencia.
- El vocabulario debe mapearse manualmente en el motor de inferencia; no se puede delegar en el tokenizador de llama.cpp.
- Los benchmarks son offline, sobre un conjunto fijo de 48 candidatos y con pesos ajustados previamente; no se han validado en el flujo real de entrada ni bajo restricciones de latencia de producción.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- Riesgo de sesgo hacia los registros y corpus de entrenamiento de cada experto; no se documentan análisis de sesgo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de ordenaciones erróneas en dominios poco representados.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; ecosistema muy pequeño y sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IzumiThe3rd/Suzu-Pleroma
- Modelo general Suzu-UER6-PG200: https://huggingface.co/IzumiThe3rd/Suzu-UER6-PG200
- Modelo general Suzu-UER12-PG100: https://huggingface.co/IzumiThe3rd/Suzu-UER12-PG100
- Repositorio de Suzu IME: https://github.com/1zumiii/suzu-ime
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
