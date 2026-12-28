# ambitionmagician/drbrentallenjensen-computer-architecture

## Resumen

Computer Architecture Specialist es una cuantizacion GGUF Q4_K_M de SmolLM3-3B-Base de Hugging Face, afinada como asistente especializado en arquitectura de computadores por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). El modelo pesa aproximadamente 1,9 GB y esta disenado para responder preguntas tecnicas sobre familias de conjuntos de instrucciones, riesgos de pipeline, ejecucion superescalar, prediccion de saltos, jerarquias de cache y memoria virtual.

Su relevancia practica reside en la combinacion de tres factores: un tamano de 3.075.098.624 parametros que cabe en hardware convencional, una licencia Apache-2.0 permisiva y una ejecucion completamente offline con llama.cpp u Ollama, sin dependencia de la nube ni de inicio de sesion. El autor presenta el modelo como una version gratuita de demostracion, diferenciada de sus kits de pago "Pro" que incorporan un especialista de mayor tamano y bibliografia de referencia consultable.

La model card documenta el proceso de ajuste con datos propios: 6.000 pares de preguntas y respuestas de entrenamiento mas 320 de validacion, 750 pasos, funcion de perdida final de 0,316, y una mejora medida de F1 (0,2394 a 0,3395 en un examen sintetico de 160 preguntas). El idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base SmolLM3-3B-Base con adaptador especialista fusionado y cuantizado a GGUF) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de HuggingFaceTB/SmolLM3-3B-Base, un transformer de 3.075.098.624 parametros, sobre el que el autor fusiona un adaptador especialista en arquitectura de computadores y posteriormente aplica una cuantizacion Q4_K_M en formato GGUF para llama.cpp. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, atencion, ventana de contexto), por lo que esos datos figuran como no disponibles.

El entrenamiento se realizo sobre 6.000 pares de preguntas y respuestas sinteticos y variados —el autor especifica que no son drills con plantilla— mas 320 pares de validacion, durante 750 pasos, con una funcion de perdida final de 0,316. El autor publica una verificacion de filtracion: Jaccard maximo de 4-gramas de prompt de 0,12 y fuga literal 0/0. La evaluacion se hizo con un examen "sellado" de 160 preguntas creado y congelado antes del entrenamiento: F1 de conjunto de tokens paso de 0,2394 en la base a 0,3395 en el modelo ajustado (delta +0,1001, con umbral exigido de +0,05), marcado como PASS. El propio autor advierte que ese delta demuestra aprendizaje sobre su distribucion sintetica, no dominio real de la materia.

## Capacidades

- Generacion de texto tecnica en ingles sobre arquitectura de computadores.
- Explicacion de jerarquias de cache, localidad y ancho de banda de memoria.
- Razonamiento sobre riesgo de pipeline, adelantamiento (forwarding) y paradas (stalls).
- Comparacion de disenos de CPU: ejecucion superescalar fuera de orden frente a pipelines en orden.
- Descripcion de familias de conjuntos de instrucciones y memoria virtual.
- Formulacion de ejemplos resueltos y preguntas tipo test para estudio.
- No se declara soporte de tool calling, function calling ni uso de agentes.
- No se declara modo de razonamiento explicito ni soporte multimodal (vision o audio).
- No se declara capacidad multilingue: el unico idioma etiquetado es ingles.

## Casos de uso

- Estudio universitario y preparacion de examenes: el modelo puede generar explicaciones y preguntas tipo test sobre caches, pipelines y memoria virtual en ingles, con un formato de prompt sencillo (`### Instruction:` / `### Response:`), lo que lo hace util en sesiones de repaso sin conexion.
- Diagnostico preliminar de rendimiento en codigo: sirve para plantear por que un bucle o una estructura de datos presenta comportamiento pobre en un procesador concreto (localidad, falsos compartidos, ancho de banda), aunque cualquier conclusion debe verificarse con perfiles reales.
- Preparacion de entrevistas tecnicas de sistemas: permite formular y responder preguntas clasicas de arquitectura de computadores, y el usuario puede pedir comparaciones entre opciones (superescalar frente a en orden) para articular respuestas.
- Uso en entornos sin conectividad: al ejecutarse offline con llama.cpp u Ollama, es util en vuelos, trabajo de campo o entornos aislados donde no hay acceso a API en la nube ni inicio de sesion.
- Prototipado de asistentes especializados en documentacion tecnica: el proyecto demuestra un patron reproducible (base de 3B + adaptador de dominio + cuantizacion Q4_K_M) que se puede replicar para otros dominios con hardware modesto.
- Generacion de borradores de preguntas para ingenieros de sistemas: el modelo puede ayudar a redactar preguntas tecnicas concretas que luego se revisan contra hojas de datos o libros de referencia.
- Evaluacion comparativa de modelos pequenos en tareas de dominio: por su licencia Apache-2.0 y su tamano reducido, sirve como referencia en estudios sobre el efecto de un ajuste especializado sobre una base de 3B y la perdida de precision asociada a la cuantizacion Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion publicado por el autor es propio y sintetico:

| Evaluacion | Base SmolLM3-3B-Base | Modelo ajustado | Delta |
|---|---|---|---|
| F1 de conjunto de tokens, examen de arquitectura de computadores (160 preguntas) | 0,2394 | 0,3395 | +0,1001 |

El autor indica que el umbral de aceptacion era un delta mayor o igual a +0,05 y que la prueba fue sellada antes del entrenamiento.

## Requisitos de hardware

- Modelo en Q4_K_M de aproximadamente 1,9 GB en disco; la VRAM o RAM necesaria para inferencia ronda esa misma cifra, aunque no se proporciona una estimacion oficial de memoria de trabajo.
- Tamano apto para GPU de consumo: la model card esta orientada explicitamente a CPU y hardware convencional; no se publican requisitos minimos de GPU.
- No se recomiendan GPU concretas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run ambitionmagician/drbrentallenjensen-computer-architecture`) y cualquier runner compatible con GGUF; el tag `endpoints_compatible` figura en los metadatos del Hub.
- Formato de prompt documentado: `### Instruction:\n<pregunta>\n\n### Response:\n`, con parametros de ejemplo `-n 256 --temp 0.7`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Computer Architecture Specialist (este modelo) | 3.075.098.624 | no disponible | Apache-2.0 | GGUF Q4_K_M | Especialista en arquitectura de computadores, solo ingles, ajuste con 6.000 pares sinteticos |
| HuggingFaceTB/SmolLM3-3B-Base | 3B (mismo base exacto) | no disponible en la informacion | no disponible en la informacion | safetensors (base) | Modelo base sin ajuste; F1 de 0,2394 en el examen del autor frente a 0,3395 del ajustado |
| Otros modelos de 3B ajustados en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion mas solida disponible es frente al propio base SmolLM3-3B-Base, cuyo resultado en el examen aplicarado por el autor es de 0,2394 frente a 0,3395, con la advertencia del autor de que se trata de una distribucion sintetica propia.

## Limitaciones y advertencias

- El autor declara explicitamente que es un modelo pequeno de demostracion que "puede ser fluido y equivocado"; aconseja verificar todo dato critico contra fuentes primarias.
- Riesgo de alucinacion relevante en un dominio tecnico; el propio autor indica que las decisiones de diseno y aprovisionamiento requieren hojas de datos, benchmarks sobre cargas objetivo y revision de ingenieria cualificada.
- La metrica de mejora procede de un examen sintetico propio, no de un benchmark estandar ni de evaluacion con expertos humanos; el autor reconoce que el delta "demuestra aprendizaje sobre esta distribucion sintetica, no dominio real de la materia".
- Idioma limitado a ingles: no se declara capacidad en castellano ni en otros idiomas.
- No se documenta la longitud de contexto real del modelo tras el ajuste y la cuantizacion, ni el impacto de Q4_K_M en la exactitud.
- La cuantizacion a Q4_K_M introduce perdida de precision adicional frente al modelo base en safetensors.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial con las condiciones de la licencia (atribucion y conservacion de avisos); no obstante, la model card no detalla condiciones adicionales y el autor comercializa kits "Pro" separados cuyo contenido no esta descrito en la informacion disponible.
- La model card no documenta sesgos conocidos ni datos de composicion del dataset sintetico mas alla del recuento de pares.
- El repositorio tiene 165 descargas y 0 likes en el momento de la consulta, por lo que existe poca validacion independiente de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-computer-architecture
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-computer-architecture
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Kits Pro del autor (enlace incluido en la model card): https://drbrentallenjensen.gumroad.com
- Otros enlaces (papers, blog, repos adicionales): no disponible en la informacion proporcionada.
