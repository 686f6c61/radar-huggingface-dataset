# mvdelibas/smolvla-tr-dokunma

## Resumen

SmolVLA-TR Dokunma es un paquete experimental publicado por mvdelibas que adapta el modelo visión-lenguaje-acción SmolVLA (450 millones de parámetros, base `pepijn223/smolvla_metaworld`) a dos frentes: la comprensión de comandos libres en turco para tareas de manipulación en Meta-World y la manipulación táctil de objetos con propiedades físicas variables (frágiles, resbaladizos o pesados). Todo el trabajo se ha realizado en simulación (MuJoCo, Meta-World) y no se ha probado en robots reales.

El paquete combina dos líneas de trabajo: por un lado, la sustitución del codificador de lenguaje original por BERTurk con un pequeño adaptador (`kod1`), que alcanza un 57,5 % de éxito en 12 comandos turcos libres frente al 17,5 % de la traducción libre; por otro, el ajuste fino del modelo con datos táctiles y de fuerza, que por sí solo no mejora de forma significativa, pero que combinado con una capa de agarre externa (`tutus_katmani.py`, unas 100 líneas) eleva el éxito a 445/480 (92,7 %) con comandos con pista.

Es relevante porque documenta de forma inusualmente honesta los resultados negativos (el ajuste fino táctil no supera a la línea base de comportamiento clonado) y porque propone una arquitectura híbrida —política para el movimiento, capa determinista para la fuerza de la pinza— que resulta más efectiva que el modelo grande en un brazo pequeño de una sola tarea. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en SmolVLA; codificador de lenguaje BERTurk con adaptador en la variante `kod1` |
| Parametros totales | 450 M (SmolVLA base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LeRobot (no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, un modelo visión-lenguaje-acción de 450 millones de parámetros entrenado originalmente en inglés para tareas de Meta-World. Sobre esa base se han explorado dos modificaciones. La primera afecta al codificador de lenguaje: en lugar de la traducción libre al inglés, se sustituye por BERTurk más un pequeño adaptador que mapea comandos turcos libres (con errores ortográficos, sin caracteres turcos o en lenguaje coloquial) a las tareas de Meta-World. La segunda afecta al canal táctil: se añade observación de fuerza en las dos almohadillas de los dedos y se ajusta el modelo con datos de agarre en los que el objeto puede ser frágil, resbaladizo o pesado.

El entrenamiento táctil se realizó en tres versiones: v1 y v2 con 1.000 episodios (19.000 pasos) y v3 con 2.497 episodios y 22.000 pasos, en la que además se redujo el fragmento de acción de 32 a 10 y se multiplicó por 3 la pérdida de la pinza. Los nuevos episodios de v3 se generaron mostrando únicamente información observable. No se aisló la contribución de cada cambio. La capa de agarre (`kod/tutus_katmani.py`) es determinista y no usa información oculta (fricción, masa ni umbral de rotura): solo la pista del comando y la observación de fuerza y posición, con una reflexión de deslizamiento que multiplica la fuerza por 1,6 si el objeto cae más de 4 mm respecto a la mano.

## Capacidades

- Generación de acciones de manipulación a partir de comandos en turco libre (10 tareas de Meta-World).
- Comprensión de comandos turcos con errores ortográficos, sin caracteres turcos y en registro coloquial.
- Percepción táctil mediante sensores de fuerza en las dos almohadillas de los dedos.
- Discriminación de propiedades físicas del objeto (frágil, resbaladizo, pesado) a partir de la pista en el comando o de la fuerza medida.
- Control de fuerza de la pinza mediante la capa de agarre externa (fuerza inicial según pista, reflexión de deslizamiento y bloqueo de cierre `kapan_bekle` de hasta 20 pasos).
- Ejecución de tareas de pick-and-place en simulación MuJoCo/Meta-World.
- No se documentan capacidades de tool calling, agentes, visión general ni audio.

## Casos de uso

- Investigación en manipulación táctil simulada: el paquete sirve como banco de pruebas reproducible para estudiar cómo un VLA de 450 M reacciona a propiedades físicas variables (frágil, resbaladizo, pesado) con y sin pista en el comando, usando el protocolo de 8 condiciones × 60 episodios.
- Evaluación de adaptación lingüística a turco: permite comparar tres estrategias (traducción libre, BERTurk con adaptador y LoRA destilado) sobre el mismo conjunto de 12 comandos libres y 20 episodios por comando.
- Prototipado de capas de control híbridas: la capa `tutus_katmani.py` (~100 líneas) es un ejemplo directamente reutilizable de cómo separar el movimiento (política) de la fuerza de agarre (control determinista) en un brazo de una sola tarea.
- Generación de datos de entrenamiento con pistas táctiles: los conjuntos `mvdelibas/tr-touch-hint` y `mvdelibas/tr-vla-degerlendirme-metaworld` permiten reproducir los experimentos y ampliar el corpus con nuevas condiciones físicas.
- Análisis de fallos en agarre: el registro de episodios rotos (de 41 a 18 con la capa de agarre en comandos con pista) permite estudiar qué condiciones (muy frágil, frágil + resbaladizo) concentran los fallos.
- Docencia y divulgación sobre VLA: el paquete documenta resultados negativos (el ajuste fino táctil no supera a BC) y positivos (la capa determinista sí), lo que lo convierte en material útil para explicar compromisos entre modelos grandes y control clásico.

## Benchmarks y rendimiento

Resultados de comprensión de comandos turcos (12 comandos libres × 20 episodios):

| Ruta | Éxito |
|---|---|
| Orientador (modelo de lenguaje mapea comando a frase de tarea, SmolVLA original) | 174/240 (72,5 %) |
| `kod1` (BERTurk + adaptador, SmolVLA congelado) | 138/240 (57,5 %) |
| `kod2` (pérdida auxiliar con objetivo canónico) | 124/240 (51,7 %) |
| Traducción libre (sin lista de tareas) | 42/240 (17,5 %) |
| LoRA destilado v8 / v7 / v6 | 17,9 % / 6,2 % / 4,6 % |

Resultados de la prueba TR-Dokunma (Meta-World `pick-place-v3`, 8 condiciones × 60 episodios = 480 por modo):

| Configuración | Sin pista 480 | Con pista 480 | Sin pista 240 | Con pista 240 |
|---|---|---|---|---|
| Experto (con información oculta; cota superior) | — | — | 238, rotos 2 | — |
| Movimiento experto + capa de agarre (sin información oculta) | — | — | 196, rotos 29 | 236, rotos 4 |
| BC solo | 298, rotos 130 | 378, rotos 41 | 146, rotos 65 | 190, rotos 18 |
| BC + capa de agarre v2 | 378, rotos 40 | 445, rotos 18 | 184, rotos 20 | 218, rotos 9 |
| BC + capa de agarre v1 (antigua) | — | — | 153, rotos 21 | 207, rotos 2 |
| SmolVLA v1 (1.000 episodios) | — | — | 95, rotos 55 | 100, rotos 42 |
| SmolVLA v2 (1.000 episodios, 19.000 pasos) | — | — | 106, rotos 50 | 112, rotos 43 |
| SmolVLA v3 (2.497 episodios, 22.000 pasos) | 209/322*, rotos 66 | 254/328*, rotos 44 | 156, rotos 50 | 185, rotos 32 |
| SmolVLA v3 + capa de agarre v2 | 222/319*, rotos 39 | 267/322*, rotos 15 | 162/237*, rotos 27 | 197, rotos 13 |

\* Prueba incompleta por falta de tiempo; el número de episodios terminados figura en el denominador.

Detalle por condición (éxito/60, entre paréntesis los rotos), BC → BC + capa v2:

| Condición | Sin pista | Con pista |
|---|---|---|
| normal | 53 → 57 | 55 → 59 |
| frágil | 21 (38) → 57 (3) | 40 (14) → 56 (2) |
| resbaladizo | 49 → 49 | 53 → 58 |
| pesado | 56 → 52 | 53 → 59 |
| muy frágil | 8 (52) → 29 (31) | 33 (26) → 44 (16) |
| muy resbaladizo | 45 → 48 | 49 → 60 |
| muy pesado | 48 → 33 | 50 → 60 |
| frágil + resbaladizo | 18 (40) → 53 (6) | 45 (1) → 49 (0) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 450 M de parámetros, lo que orientativamente lo sitúa en el rango de 1-2 GB en precisión completa y por debajo de 1 GB en cuantizaciones de 8 o 4 bits, pero el autor no publica mediciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño de parámetros es plausible en tarjetas de consumo, pero no está verificado en la documentación.
- Opciones de despliegue: el paquete se distribuye en formato LeRobot y depende de MuJoCo y Meta-World para la evaluación; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA-TR Dokunma (este paquete) | 450 M | No disponible | 57,5 % en comandos turcos libres; 92,7 % con pista + capa de agarre | Apache 2.0 | Hugging Face (mvdelibas) |
| SmolVLA base (`pepijn223/smolvla_metaworld`) | 450 M | No disponible | Orientador en inglés: 72,5 % en el mismo conjunto turco | No disponible | Hugging Face |
| BC + capa de agarre (línea base del propio autor) | No disponible | No disponible | 445/480 con pista; 378/480 sin pista | No disponible | No disponible como modelo independiente |
| SmolVLA-TR `kod1` (`mvdelibas/smolvla-metaworld-tr-kodlayici`) | 450 M | No disponible | 138/240 (57,5 %) en comandos turcos libres | No disponible | Hugging Face (mvdelibas) |

## Limitaciones y advertencias

- Todo el trabajo se ha realizado en simulación (MuJoCo, Meta-World); no se ha probado en robots reales.
- El ajuste fino táctil de SmolVLA no supera de forma significativa a la línea base de comportamiento clonado: v1 → v2 solo mejora +11/+12 episodios con intervalos solapados. El cuello de botella no es la fuerza sino el movimiento de coger y soltar.
- En la misma prueba, BC + capa de agarre supera al modelo grande (445/480 frente a 267/322 en la prueba incompleta); para un brazo pequeño de una sola tarea, el autor recomienda BC + capa.
- La prueba de 480 episodios se ejecutó una sola vez y varias celdas quedaron incompletas por falta de tiempo (marcadas con asterisco).
- En la condición "muy pesado" sin pista, la capa de agarre empeora el resultado (48 → 33).
- El modelo no usa información oculta (fricción, masa, umbral de rotura); depende de la pista en el comando o de la fuerza medida.
- La adaptación al turco (`kod1`) queda por debajo del orientador en inglés (57,5 % frente a 72,5 %); la traducción libre cae al 17,5 %.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto más allá de lo indicado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los conjuntos de datos asociados pueden tener condiciones propias no detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/smolvla-tr-dokunma
- Variante `kod1`: https://huggingface.co/mvdelibas/smolvla-metaworld-tr-kodlayici
- Conjunto de evaluación: https://huggingface.co/datasets/mvdelibas/tr-vla-degerlendirme-metaworld
- Conjunto de pistas táctiles: https://huggingface.co/datasets/mvdelibas/tr-touch-hint
- Modelo base: https://huggingface.co/pepijn223/smolvla_metaworld
