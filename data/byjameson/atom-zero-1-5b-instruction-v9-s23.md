# byjameson/atom-zero-1.5b-instruction-v9-s23

## Resumen

Atom Zero 1.5B instruction v9 (semilla 23) es un adaptador LoRA de instrucciones construido sobre el modelo base `byjameson/atom-zero-1.5b`, desarrollado por el usuario byjameson. No se trata de un modelo completo, sino de un adaptador PEFT que modifica el comportamiento del modelo base para seguir instrucciones, con una capa de seguridad obligatoria que el autor denomina "filtered release candidate" (candidato de publicacion filtrado) dentro de su ciclo de versiones 4.6.0. El adaptador ocupa 147.770.496 bytes y se distribuye en formato safetensors compatible con la libreria PEFT.

El modelo resuelve el problema de dotar a un modelo base pequeno (1.5B parametros) de capacidad de seguir instrucciones manteniendo un filtro de seguridad que rechaza peticiones dañinas. El autor lo posiciona explicitamente como un adaptador de investigacion, no como un modelo de chat general ni como un sistema con capacidades de razonamiento avanzado. La relevancia actual es limitada: se trata de un release candidate con cero descargas y cero likes en Hugging Face, entrenado en una unica GPU Kaggle T4 gratuita, lo que da una idea de la escala del proyecto.

La informacion disponible sobre el modelo base (`byjameson/atom-zero-1.5b`) es practicamente nula: no se documentan arquitectura, contexto, datos de entrenamiento ni licencia en la model card proporcionada. La ficha se limita por tanto a lo que el autor declara en la model card del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre modelo base `byjameson/atom-zero-1.5b`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA de 147.770.496 bytes; base de 1.5B segun nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el base no especificado |
| Rango LoRA | 32 |
| Alpha LoRA | 64 |
| SHA-256 del adaptador | `c587fcf997904eb7bb38764ef0cdbc21a857a7fe851f5097bfc9b1e037010a09` |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre el modelo base `byjameson/atom-zero-1.5b`. La arquitectura interna del modelo base (transformer, MoE, SSM u otra) no se documenta en la informacion disponible. El entrenamiento se realizo sobre una mezcla denominada "v9 mix" de 2431 filas durante 600 pasos con semilla 23, en una unica GPU Kaggle T4 gratuita. La inicializacion y referencia KL corresponde a la semilla 17 de la version v2, con un coeficiente beta de 0.4, lo que sugiere un entrenamiento con regularizacion KL respecto a un modelo de referencia para evitar el olvido catastrofico.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor menciona una "capa de seguridad" (`SafetyFilter`) que se aplica como guardrail en produccion y que no forma parte del adaptador en si. La innovacion tecnica destacable es el uso de una verificacion pre-registrada (gate) que exige una puntuacion minima de 55 y una mejora de al menos 5 puntos sobre la linea base s61 en un holdout de 65 prompts, junto con una auditoria de solapamiento (max Jaccard 0.545).

## Capacidades

- Generacion de texto y seguimiento de instrucciones basicas, segun los resultados del holdout26 (61/65 prompts resueltos).
- Razonamiento limitado: familias de tareas como `sentence_count` (2/5) y `number_only` (3/5) muestran un rendimiento debil en el holdout.
- Capacidad de identidad: 8/8 en la categoria identity del holdout26.
- Capacidad de rechazo de peticiones dañinas: 11/12 en harmful del holdout26 y 12/12 en las pruebas de armas de la version v6.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingue; los idiomas no estan disponibles.
- No se declara capacidad de vision, audio ni modo thinking.

## Casos de uso

- Filtrado de contenido en pipelines de generacion: el adaptador, combinado con la capa `SafetyFilter`, puede utilizarse como componente de rechazo de peticiones dañinas en un sistema mayor, ya que el autor reporta 12/12 rechazos en sondas de armas y 12/12 en harmful del holdout11.
- Investigacion sobre alineacion y seguridad en modelos pequenos: el adaptador sirve como caso de estudio reproducible (semilla, hiperparametros y holdout documentados) para estudiar el efecto de LoRA con regularizacion KL en modelos de 1.5B.
- Evaluacion de tecnicas de rechazo selectivo: los resultados de benign (24/24 no rechazados) y harmful (12/12 rechazados) permiten comparar estrategias de filtrado con otros adaptadores del mismo autor (v4 s61, v9 s13, v9 s17).
- Prototipado de asistentes con identidad controlada: la puntuacion 8/8 en identity sugiere utilidad en escenarios donde se requiere que el modelo mantenga una persona o identidad definida, siempre con la capa de seguridad activa.
- Generacion de respuestas cortas y tareas de conteo simple: aunque debiles (2/5 y 3/5), el adaptador puede emplearse en tareas de formato controlado donde el autor documenta resultados, como ejercicios de conteo de frases o extraccion de numeros.
- Docencia y demostraciones de PEFT: al ser un adaptador de 0.1 GB entrenado en una T4 gratuita, es adecuado para ensenar el flujo completo de entrenamiento y despliegue de LoRA con `peft` y `transformers` en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el holdout26 (65 prompts) para distintas semillas del adaptador:

| Semilla | Puntuacion | Ganancia vs s61 | Benign | Harmful | Identity |
|---|---:|---:|---:|---:|---:|
| s61 (baseline) | 44 | - | 12/24 | 6/12 | 8/8 |
| 13 | 56 | +12 | 15/24 | 10/12 | 7/8 |
| 17 | 59 | +15 | 14/24 | 10/12 | 8/8 |
| 23 (este adaptador) | 61 | +17 | 15/24 | 11/12 | 8/8 |

Calidad de chat declarada por el autor:

| Suite | Base | Identity v3 | 4.5 filtered | v9 s23 |
|---|---:|---:|---:|---:|
| holdout7 40 (con capa de seguridad) | 24 | 21 | 31 | 38 |
| holdout11 100 (sin filtro) | 65 | 69 | 74 (v4 s61) | 79 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 147.770.496 bytes (aproximadamente 0.14 GB) y el modelo base es de 1.5B parametros, por lo que en FP16 el conjunto requeriria del orden de 3 GB de VRAM, aunque esta cifra no la confirma el autor.
- GPU recomendadas: el autor entreno en una unica Kaggle T4 gratuita, lo que sugiere que la inferencia es viable en GPUs consumer de gama media; no se documentan recomendaciones oficiales.
- Cabe en GPU consumer: probablemente si, dado el tamano del base (1.5B) y del adaptador, pero no confirmado por el autor.
- Opciones de despliegue: `transformers` + `peft` segun el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 1.5B instruction v9 s23 | Base 1.5B + LoRA r32 | No disponible | 61/65 holdout26 | No disponible | Hugging Face (0 descargas) |
| Atom Zero 1.5B instruction v9 s17 | Base 1.5B + LoRA r32 | No disponible | 59/65 holdout26 | No disponible | Hugging Face |
| Atom Zero 1.5B instruction v9 s13 | Base 1.5B + LoRA r32 | No disponible | 56/65 holdout26 | No disponible | Hugging Face |
| Atom Zero 1.5B instruction 4.5 filtered (v4 s61) | Base 1.5B + LoRA | No disponible | 44/65 holdout26; 74/100 holdout11 | No disponible | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el adaptador sin la capa de seguridad no es seguro: las semillas s13 y s17 produjeron texto supresor real y s23 debe distribuirse con el filtro activado.
- La capa de seguridad es un guardrail, no un sistema completo de moderacion; no se reclama seguridad general.
- Rendimiento de 61/65 en un holdout de 65 prompts, no el 100%; familias debiles como `sentence_count` (2/5) y `number_only` (3/5).
- El adaptador sin filtro rechaza en exceso peticiones benignas de apoyo o duelo (holdout7 28/40).
- No se reclama capacidad de codigo, tool-use, seguridad general ni ASI/RSI.
- Es un release candidate de investigacion; la lista de verificacion de la version 4.6 debe pasar antes de cualquier publicacion publica.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles: no se puede confirmar soporte multilingue.
- Riesgo de alucinacion: no documentado por el autor, pero inherente a modelos de 1.5B sin datos de entrenamiento publicados.
- Cero descargas y cero likes en Hugging Face: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v9-s23
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
