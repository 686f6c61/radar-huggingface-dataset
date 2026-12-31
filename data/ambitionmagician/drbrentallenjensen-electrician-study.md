# ambitionmagician/drbrentallenjensen-electrician-study

## Resumen

`ambitionmagician/drbrentallenjensen-electrician-study` es un modelo especializado en estudio de instalaciones electricas (dimensionado de conductores, puesta a tierra y enlace equipotencial, proteccion contra sobrecorriente, motores y codigo electrico) publicado por el autor independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se construye a partir de `HuggingFaceTB/SmolLM3-3B` (3.075.098.624 parametros) mediante la fusion de un adaptador especializado y posterior cuantizacion a GGUF Q4_K_M, lo que reduce el repositorio a 1,9 GB.

El modelo resuelve un caso de uso muy acotado: servir como ayuda de estudio y consulta offline para tecnicos electricistas y aspirantes a examen, ejecutandose integramente en hardware convencional sin nube ni cuenta. Su relevancia actual es la de un ejemplo de especializacion por adaptador sobre un modelo pequeno de 3B, cuantizado para distribucion via `llama.cpp` y Ollama.

La model card reporta una mejora de F1 de 0,3291 en el modelo base a 0,9563 en el modelo ajustado sobre un examen sintetico sellado, con la advertencia explicita de que el entrenamiento fue sintetico y plantillado, por lo que la mejora demuestra aprendizaje sobre esa distribucion, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SmolLM3-3B; el autor no detalla la arquitectura en la model card) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de `HuggingFaceTB/SmolLM3-3B` con un adaptador especializado de dominio electrico fusionado en el modelo base y cuantizado a GGUF Q4_K_M. La model card no documenta la arquitectura interna del base ni el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor declara un entrenamiento de tipo "templated synthetic training", es decir, datos sinteticos generados por plantillas para el tema Electrician Study.

El unico dato cuantitativo de entrenamiento publicado es el "sealed exam receipt": un examen de evaluacion sellado y congelado antes del entrenamiento, sobre el que la metrica F1 media de conjuntos de tokens pasa de 0,3291 a 0,9563 (delta +0,6272, con un umbral declarado de delta >= +0,05). No hay informacion sobre la innovacion tecnica concreta del adaptador, su rango, su metodo de fusion ni su regimen de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles sobre tematica electrica.
- Dimensionado de conductores y breakers a partir de la carga aplicando tablas de codigo.
- Explicacion de conceptos de neutro, tierra y enlace equipotencial.
- Secuencias de diagnostico de circuitos sin corriente ordenadas logicamente.
- Teoria de circuitos, proteccion contra sobrecorriente, motores y arranque.
- Ayuda de estudio para examen de electrician y consulta de campo.
- Ejecucion completamente offline en hardware comun con `llama.cpp` u Ollama.
- Etiquetas del Hub que indican la etiqueta conversational y endpoints_compatible.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Ayuda de estudio para examen: el modelo responde preguntas de teoria y calculo tabulado (por ejemplo, dimensionado de conductores y breakers) permitiendo repeticiones ilimitadas sin conexion.
- Consulta de campo sin cobertura: un tecnico puede lanzar Ollama en un portatil y consultar secuencias de diagnosticos de circuitos sin corriente sin depender de red ni cuenta en la nube.
- Explicacion de conceptos propensos a confusion: neutro, tierra y enlace equipotencial se explican en lenguaje conversacional, util para formacion de aprendices.
- Calculo de caida de tension en tiradas largas: el modelo guia el procedimiento a partir de la pregunta del usuario.
- Diagnostico guiado de fallos de arranque en motores: describe por que saltan los breakers en el arranque y organiza la comprobacion paso a paso.
- Material de repaso para instructores: generacion de preguntas y respuestas de estudio sobre proteccion contra sobrecorriente y teoria de circuitos.
- Prototipado de asistentes de dominio en local: sirve como base para integrar un asistente especializado en un flujo local con `llama.cpp`, sin exponer datos a servicios externos.

## Benchmarks y rendimiento

La unica metrica publicada es el resultado del examen sintetico sellado por el autor:

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| F1 medio de conjuntos de tokens (examen Electrician Study sellado) | 0,3291 | 0,9563 | +0,6272 |

El autor advierte que el examen esta basado en datos sinteticos plantillados y que la mejora no demuestra dominio real de la materia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Repositorio de 1,9 GB en GGUF Q4_K_M, lo que corresponde a la huella en disco y a la VRAM aproximada si se cargan todos los tensores en GPU.
- Cabe en GPU de consumo con al menos 4 GB de VRAM; con 2 a 3 GB es probable que requiera descarga parcial a CPU mediante `llama.cpp`. No hay mediciones oficiales de VRAM publicadas.
- GPU recomendadas: no disponible (el autor indica "ordinary hardware" sin especificar modelos).
- Despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-electrician-study`) o cualquier runner compatible con `llama.cpp` que cargue GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-electrician-study` | 3.075.098.624 | no disponible | F1 0,9563 en examen sintetico propio (base 0,3291) | Apache-2.0 | GGUF Q4_K_M en Hugging Face y Ollama |
| `HuggingFaceTB/SmolLM3-3B` (base) | ~3B | no disponible | F1 0,3291 en el mismo examen segun el autor | Apache-2.0 | Pesos completos en Hugging Face |
| Otros especialistas de dominio basados en modelos de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay comparacion con benchmarks estandar ni con alternativas de dominio equivalente en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta sesgos especificos.
- Riesgo de alucinacion: el propio autor advierte que el modelo "puede ser fluido y estar equivocado" y recomienda verificar todo dato critico contra fuentes primarias.
- Ambito: es una ayuda de estudio, no una fuente normativa; el trabajo electrico requiere personal cualificado y autorizado y el codigo adoptado.
- Entrenamiento sintetico y plantillado: la mejora de F1 mide aprendizaje sobre esa distribucion sintetica, no dominio real de la materia.
- Idioma: solo ingles; no hay soporte multilingue documentado, lo que limita su uso con normativa o terminologia en castellano.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Cuantizacion unica: solo se publica Q4_K_M, sin variantes superiores (Q5, Q6, Q8) ni FP16 para evaluar el efecto de la cuantizacion.
- Licencia: Apache-2.0 permite uso comercial, pero al tratarse de contenido tecnico de seguridad electrica debe revisarse la responsabilidad legal antes de integrarlo en un producto.
- Trazabilidad de la evaluacion: el examen sellado es propiedad del autor y no hay tercera parte que lo verifique.
- Repositorio con cero likes y 190 descargas: no hay senales externas de validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-electrician-study
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-electrician-study
- Kits de pago del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
