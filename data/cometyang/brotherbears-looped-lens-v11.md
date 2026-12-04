# Cometyang/brotherbears-looped-lens-v11

## Resumen

Brotherbears-looped-lens-v11 es un artefacto de interpretabilidad, no un modelo de lenguaje completo. Se trata de un tensor de correcciones (`d`, de forma `[5, 2304]`) entrenado por el equipo brotherbears para el NDIF Looped Lens Challenge, un reto centrado en leer y corregir las activaciones internas de un modelo base mediante "lentes" (readouts) aplicadas en capas intermedias. El modelo subyacente sobre el que opera es thinkingmachines/Inkling-2-Mini, sobre el que se inyectan cinco correcciones independientes en las visitas 34, 36, 38, 39 y 40.

El mecanismo consiste en sumar `rms(h) * d[i]` a la activación que entra en cada visita, en la posición indicada, y dejar que las capas restantes del propio Inkling produzcan la lectura de vocabulario en el contexto original. Es, por tanto, una técnica de "native restart" que reutiliza las capas del modelo base en lugar de entrenar un cabezal separado. El repositorio no contiene pesos completos del modelo (tamano 0.0 GB), sino únicamente el tensor de correcciones y su checkpoint asociado.

Su relevancia es acotada: sirve a investigadores que trabajan en interpretabilidad mecanicista, evaluación de lentes y análisis de circuitos internos sobre Inkling-2-Mini. No es un modelo desplegable para generación de texto, sino un complemento de diagnóstico que se carga junto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tensor de correcciones (lente) sobre thinkingmachines/Inkling-2-Mini; no es un transformer independiente |
| Parametros totales | 5 x 2304 = 11 520 valores en el tensor `d` (no incluye los pesos del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Inkling-2-Mini, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | tensor `d` de forma `[5, 2304]`; formato de serializacion no especificado en la model card |

## Arquitectura y entrenamiento

La lente se compone de cinco vectores independientes, inicializados a cero y entrenados por separado sobre datos locales del equipo. Cada vector se asocia a una visita concreta del modelo base (34, 36, 38, 39, 40) y se aplica como una suma aditiva escalada por la norma RMS de la activacion: `rms(h) * d[i]`. Tras la inyeccion, las capas restantes de Inkling-2-Mini generan la lectura de vocabulario en el contexto original, lo que constituye el enfoque "native restart" en el que se basa el trabajo.

El entrenamiento utilizo 256 prompts de entrenamiento y 128 de desarrollo, y la lente seleccionada se eligio por entropia cruzada. El metodo se apoya en los trabajos publicos de mingly (inkling2-gated-translator-lens) y Residual Scream (residual-scream-looped-lens). No se detalla la composicion del dataset, el numero de tokens vistos ni si hubo tecnicas de alineacion como RLHF o DPO; tampoco se describe ninguna innovacion adicional mas alla del esquema de restart nativo.

## Capacidades

- Lectura y correccion de activaciones internas de Inkling-2-Mini en cinco puntos concretos de la red (visitas 34, 36, 38, 39, 40).
- Evaluacion de lentes de interpretabilidad mediante exact-plurality sobre paneles de preguntas.
- Reutilizacion de las capas restantes del modelo base para producir la lectura de vocabulario, sin cabezal adicional.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar la lente junto a Inkling-2-Mini para inspeccionar como se transforman las activaciones en las capas 34 a 40 y que informacion es recuperable en cada visita.
- Evaluacion comparativa de lentes: usar el panel de 186 prompts historicos y el panel fresco de 384 preguntas (aritmetica, balances, calendario y hechos) como referencia para comparar esta lente con otras del NDIF Looped Lens Challenge.
- Diagnostico de circuitos internos: analizar por que las preguntas de calendario concentran 46 de los 48 fallos del panel fresco, lo que permite estudiar sesgos estructurales del modelo base en dominios temporales.
- Reproducibilidad de experimentos: el checkpoint SHA-256 publicado permite verificar que la lente cargada coincide con la entrenada, util en flujos de investigacion reproducible.
- Docencia y formacion: ilustrar tecnicas de restart nativo y suma aditiva escalada por RMS en cursos de interpretabilidad.
- Base para nuevas lentes: partir de estos cinco vectores como inicializacion o referencia al entrenar correcciones en otras visitas o sobre otros modelos de la familia Inkling.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Exact-plurality, panel historico (186 prompts) | 166/186 aciertos |
| Exact-plurality, panel fresco (384 prompts: aritmetica, balances, calendario, hechos) | 336/384 aciertos |
| Fallos en panel fresco atribuidos a calendario | 46 de 48 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende enteramente de Inkling-2-Mini, cuyo tamano no se especifica en la informacion disponible; la lente en si ocupa 11 520 valores (unos 45 KB en fp32).
- GPU recomendadas: no disponible para el modelo base; la lente puede residir en CPU o en cualquier GPU junto al modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no es un modelo generativo autonomo; requiere cargarse con Inkling-2-Mini y el codigo del reto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brotherbears-looped-lens-v11 | Lente de interpretabilidad sobre Inkling-2-Mini | 11 520 valores | no disponible | MIT | Hugging Face |
| mlyang721/inkling2-gated-translator-lens | Lente de interpretabilidad sobre Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face |
| Luciano665/residual-scream-looped-lens | Lente de interpretabilidad sobre Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de las alternativas para una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: sin Inkling-2-Mini y el codigo del reto no produce ninguna salida util.
- El repositorio tiene 0.0 GB y 0 descargas; no hay evidencia de uso externo ni de validacion independiente.
- El rendimiento se midio con exact-plurality sobre paneles propios; no hay evaluacion en benchmarks estandar ni en dominios fuera de aritmetica, balances, calendario y hechos.
- Sesgo estructural evidente en preguntas de calendario: 46 de los 48 fallos del panel fresco se concentran ahi.
- No se documentan sesgos sociales, de idioma ni de dominio; los idiomas soportados no estan disponibles.
- Riesgo de alucinacion: aplicable al modelo base en las lecturas generadas; la lente no corrige ese comportamiento de forma general.
- Licencia MIT permite uso comercial del tensor, pero el uso del modelo base Inkling-2-Mini queda sujeto a su propia licencia, no detallada aqui.
- El formato exacto de serializacion del tensor `d` no se especifica; solo se publica el SHA-256 del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cometyang/brotherbears-looped-lens-v11
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Trabajo previo de mingly: https://huggingface.co/mlyang721/inkling2-gated-translator-lens
- Trabajo previo de Residual Scream: https://huggingface.co/Luciano665/residual-scream-looped-lens
