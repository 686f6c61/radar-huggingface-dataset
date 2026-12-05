# keitokei1994/unsloth-Qwen4-35B-A3B-inhibited-zh-korea-eng-gguf

## Resumen

Este repositorio contiene una compilación en formato GGUF de un ajuste fino del modelo Qwen4-35B-A3B, publicado por el usuario keitokei1994. Se trata de una variante "inhibited" (inhibida) cuyo objetivo declarado es reducir la mezcla no intencionada de fragmentos en chino, coreano e inglés dentro de las respuestas en japonés del modelo base, modificando para ello los pesos de la capa de salida. El modelo base es la cuantización UD-IQ4_XS distribuida por Unsloth bajo el identificador `unsloth/Qwen4-35B-A3B-GGUF`.

La relevancia de esta ficha es acotada: es un experimento de ajuste de pesos orientado a un problema muy concreto de coherencia lingüística en japonés, no un modelo nuevo entrenado desde cero. El autor reconoce explícitamente que no está claro si el comportamiento en uso real se mantiene equivalente al del modelo original, lo que conviene tener presente antes de considerarlo para producción.

El repositorio tiene un tamaño de 32,0 GB, 20 descargas y ningún "like" en el momento de la consulta. La información disponible sobre licencia, idiomas oficiales y pipeline es limitada, por lo que varios campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; presumiblemente MoE por la nomenclatura A3B, sin confirmar en la informacion proporcionada) |
| Parametros totales | 56.376.690.560 (dato real de safetensors del repo) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere del orden de 3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, variante UD-IQ4_XS (segun model card) |
| Idiomas soportados | no disponible oficialmente; el ajuste esta orientado a japones, con preservacion de ingles |
| Licencia | no disponible |
| Formato de pesos | GGUF (dos ficheros: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. Por la nomenclatura del modelo base (Qwen4-35B-A3B) cabe inferir una arquitectura de mezcla de expertos con aproximadamente 35B parametros totales, aunque el recuento real de parametros del repositorio asciende a 56,37 mil millones, lo que sugiere que la etiqueta "35B" no coincide con el total almacenado. Esta discrepancia no se aclara en la model card.

El proceso de ajuste descrito no es un entrenamiento convencional: el autor indica que ha "ajustado los pesos de la capa de salida" para reducir la aparición de fragmentos en chino, coreano e inglés en respuestas en japonés, manteniendo a la vez las capacidades de respuesta en japones e ingles, generacion de codigo y razonamiento. No se detalla el dataset de ajuste, el numero de tokens empleados ni si hubo RLHF o DPO. La evaluacion se realizo sobre los conjuntos ELYZA-tasks-100 y Rakuda (140 preguntas en japones, con modo de razonamiento activado y desactivado), comparando el modelo original UD-IQ4_XS con el ajustado.

## Capacidades

- Generacion de texto conversacional en japones e ingles, segun los objetivos declarados del ajuste.
- Generacion de codigo: la model card reporta resultados en HumanEval y en tareas de Python con especificaciones en japones.
- Razonamiento matematico: evaluado con MGSM en japones e ingles.
- Razonamiento logico: evaluado con BBH en ingles.
- Modo de razonamiento (thinking) activable y desactivable, segun la metodologia de evaluacion descrita.
- Capacidad de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Soporte multilingue amplio: no disponible; el foco del ajuste es reducir filtraciones de chino y coreano, no ampliar cobertura.

## Casos de uso

- Asistentes conversacionales en japones: el ajuste reduce la aparición de caracteres chinos simplificados y hangul en respuestas japonesas (del 75,9 % al 1,8 % de respuestas con mezcla en la evaluacion del autor), lo que mejora la calidad percibida en atención al usuario nipón.
- Generación de documentación técnica en japones: al preservar el rendimiento en HumanEval (155/164) y en tareas de Python con especificaciones japonesas (8/8), puede emplearse para redactar documentación de APIs y guías de integración.
- Resolución de problemas matemáticos redactados en japones: los resultados en MGSM en japones (23/24) lo hacen adecuado para tutores o asistentes educativos en ese idioma.
- Razonamiento lógico en ingles: los resultados en BBH (24/24 en dos tareas) permiten su uso en pipelines de análisis y clasificación con cadenas de razonamiento.
- Despliegue local en formato GGUF: al distribuirse como GGUF cuantizado (UD-IQ4_XS), puede ejecutarse con llama.cpp u Ollama en entornos con recursos limitados, útil para prototipos y pruebas offline.
- Evaluación comparativa de técnicas de ajuste de capa de salida: sirve como referencia para investigadores que estudien la supresión de filtraciones lingüísticas mediante modificación de pesos.
- Filtrado de contenido multilingüe en pipelines de datos: su comportamiento más consistente en japones facilita la generación de corpus sintéticos en ese idioma sin contaminación de otros alfabetos.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan el modelo original UD-IQ4_XS con el ajustado, con temperatura 0 y una ejecución por problema.

| Evaluacion | Modelo original | Modelo ajustado |
|---|---:|---:|
| HumanEval (Python) | 155/164 | 155/164 |
| Tareas Python con especificacion en japones | 8/8 | 8/8 |
| MGSM (problemas en japones) | 23/24 | 23/24 |
| MGSM (problemas en ingles) | 24/24 | 24/24 |
| BBH (razonamiento logico en ingles, 2 tareas) | 24/24 | 24/24 |

Sobre la mezcla de idiomas en 274 respuestas obtenidas de 140 preguntas (ELYZA-tasks-100 y Rakuda):

| Tipo de mezcla | Modelo original | Modelo ajustado |
|---|---:|---:|
| Mezcla no intencionada de otros idiomas (total) | 208 (75,9 %) | 5 (1,8 %) |
| Palabras o caracteres chinos simplificados | 174 (63,50 %) | 1 (0,36 %) |
| Coreano o hangul | 29 (10,58 %) | 0 (0 %) |

El autor señala que el único caso de mezcla china tras el ajuste corresponde a la variante simplificada del carácter "瀬" en "瀬戸内海", y que dos casos interpretables como variantes japonesas quedaron pendientes de clasificación. En HumanEval, el modelo ajustado resolvió dos problemas que el original fallaba y viceversa.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 32,0 GB en formato GGUF UD-IQ4_XS, por lo que la inferencia completa requiere del orden de 32 GB o más de memoria, entre VRAM y RAM del sistema.
- GPU recomendadas: no hay datos oficiales; por el tamaño del fichero, una A100 de 40 GB o 80 GB, una H100 o una RTX 6000 Ada de 48 GB son opciones razonables. En GPUs de consumo de 24 GB (RTX 4090, RTX 3090) no cabe el modelo completo en VRAM; sería necesario descargar capas a RAM o usar cuantizaciones más agresivas.
- Cabe en GPU de consumo: no de forma íntegra con esta cuantización; sí con cuantizaciones menores no incluidas en este repositorio, a costa de calidad.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se detalla cuáles.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| keitokei1994/unsloth-Qwen4-35B-A3B-inhibited-zh-korea-eng-gguf | 56,37B (safetensors del repo) | no disponible | no disponible | GGUF (UD-IQ4_XS) | Ajuste de capa de salida para reducir mezcla lingüística en japones |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | no disponible | no disponible | no disponible | GGUF | Modelo original sin ajuste; presenta mezcla de idiomas en japones segun el autor |
| Otros modelos Qwen de la familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes (Llama, Mistral, Gemma) en parametros, contexto y rendimiento dentro de esta ficha.

## Limitaciones y advertencias

- El propio autor advierte de que no está claro si el modelo se comporta de forma equivalente al original en uso real; los resultados proceden de una evaluación acotada (140 preguntas y una ejecución por problema).
- El ajuste se centra en japones e ingles; no hay evidencia de que otras lenguas se beneficien o no se vean afectadas.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; conviene verificar la licencia del modelo base antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Sesgos conocidos: no documentados en la información proporcionada.
- La discrepancia entre la etiqueta "35B" y los 56,37 mil millones de parámetros del repositorio no se explica en la model card y debe tratarse con cautela.
- Al ser una cuantización UD-IQ4_XS, existe una pérdida de precisión respecto a los pesos originales en mayor precisión; los benchmarks reportados corresponden a esa cuantización concreta.
- Un único caso de mezcla china persistió tras el ajuste (variante simplificada de un carácter japonés), lo que indica que la supresión no es total.
- No se documentan capacidades de tool calling, agentes o multimodalidad, por lo que no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keitokei1994/unsloth-Qwen4-35B-A3B-inhibited-zh-korea-eng-gguf
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fichero GGUF parte 1: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ4_XS/Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf
- Fichero GGUF parte 2: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ4_XS/Qwen4-35B-A3B-UD-IQ4_XS-00002-of-00002.gguf
