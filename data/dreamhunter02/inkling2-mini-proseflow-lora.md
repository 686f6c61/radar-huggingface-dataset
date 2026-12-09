# dreamhunter02/inkling2-mini-proseflow-lora

## Resumen

Inkling-2-Mini ProseFlow LoRA es un adaptador LoRA de reescritura de prosa construido sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo desarrolla el usuario dreamhunter02 en el marco de la competicion White Circle Halo, en la pista `ft-inkling`, y su proposito es mejorar la calidad de la reescritura de texto (prose rewriting) respecto al modelo base sin necesidad de reentrenar los pesos completos. El repositorio ocupa 0,1 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo.

El adaptador se ha entrenado con el dataset `saivineethks/proseflow-train-v2` y se evalua con `saivineethks/proseflow-bench-v1`. El autor reporta una tasa de victoria del 95,9 % en comparacion ciega por pares frente a una linea base de referencia (94 victorias y 4 derrotas) y mejoras de SARI de +6,96 puntos en `IteraTeR_human_doc` y +12,83 puntos en `CoEdIT`. Se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es acotada: se trata de un adaptador experimental de competicion, con cero descargas y cero likes en el momento de la consulta, sin informacion publicada sobre idiomas soportados, pipeline ni especificaciones del modelo base. Los datos tecnicos disponibles son escasos y se limitan a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (repositorio de 0,1 GB, compatible con un adaptador) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre thinkingmachines/Inkling-2-Mini y modifica un subconjunto de pesos mediante matrices de bajo rango, lo que explica el tamano reducido del repositorio (0,1 GB). No se especifica en la informacion disponible el rango del adaptador, las capas objetivo ni los hiperparametros de entrenamiento.

El post-entrenamiento se realizo con el framework White Circle Halo sobre una unica GPU Modal B200, en el contexto de la competicion del mismo nombre (pista `ft-inkling`). El dataset de entrenamiento es `saivineethks/proseflow-train-v2` y la evaluacion se realiza con `saivineethks/proseflow-bench-v1`. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La metrica principal declarada es SARI, habitual en tareas de reescritura y simplificacion de texto, complementada con una evaluacion ciega por pares.

## Capacidades

- Reescritura de prosa: tarea principal del adaptador, orientada a reformular y mejorar textos existentes.
- Mejora de texto segun SARI: el autor reporta incrementos medibles en los conjuntos `IteraTeR_human_doc` y `CoEdIT`.
- Control de estilo en las pistas de tono: se declara 0,00 guiones largos (em-dashes) por cada 100 palabras en las pistas de tono evaluadas.
- Generacion de texto: heredada del modelo base, aunque no se detallan capacidades concretas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Reescritura editorial automatizada: el adaptador puede reformular borradores manteniendo el significado y mejorando la fluidez, dado que su entrenamiento se centra especificamente en prose rewriting y se evalua con SARI sobre corpus de edicion real.
- Correccion de estilo en documentacion tecnica: aplicable a la revision de manuales y guias para eliminar muletillas y unificar el tono, aprovechando el control de estilo declarado en las pistas de tono.
- Post-procesado de textos generados por otros modelos: util como etapa final de un pipeline que reciba borradores y los reescriba con mejor calidad, ya que el adaptador opera sobre un modelo base y puede encadenarse.
- Normalizacion de tono en contenidos de marca: el autor reporta ausencia de em-dashes en las pistas de tono, lo que resulta util para guias de estilo que prohiben ciertos signos.
- Investigacion en adaptadores LoRA: sirve como caso de estudio reproducible de post-entrenamiento con White Circle Halo sobre una sola GPU B200, con dataset y benchmark publicos identificados.
- Evaluacion comparativa de reescritura: el par dataset/benchmark (`proseflow-train-v2` y `proseflow-bench-v1`) permite reproducir la evaluacion SARI y la comparacion ciega por pares frente a otras propuestas.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,1 GB, se puede cargar junto al modelo base en infraestructura modesta, aunque el coste real depende del tamano del base, no disponible.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Referencia |
|---|---|---|
| Tasa de victoria ciega por pares | 95,9 % (94–4) | frente a `openai/gpt-5.4-mini` como linea base de skill |
| SARI en `IteraTeR_human_doc` | 39,94 | linea base 32,98 (+6,96) |
| SARI en `CoEdIT` | 32,34 | linea base 19,51 (+12,83) |
| Em-dashes por 100 palabras (pistas de tono) | 0,00 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base thinkingmachines/Inkling-2-Mini, cuyas especificaciones no se detallan. El adaptador en si ocupa 0,1 GB.
- GPU recomendadas: el entrenamiento se realizo en una unica Modal B200; para inferencia no se indica hardware recomendado.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer el tamano del modelo base.
- Opciones de despliegue: no se indican frameworks compatibles (vLLM, llama.cpp, Ollama, TGI). Al ser un adaptador LoRA en safetensors, requeriria cargarse junto al modelo base con una libreria que soporte adaptadores PEFT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini ProseFlow LoRA | no disponible (adaptador de 0,1 GB) | no disponible | 95,9 % win-rate ciego; SARI 39,94 / 32,34 | apache-2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | linea base de skill en la evaluacion del autor | no disponible | Hugging Face |
| openai/gpt-5.4-mini | no disponible | no disponible | linea base de comparacion ciega (4 victorias de 98) | no disponible | API propietaria |

No se dispone de datos suficientes para comparar con otros adaptadores de reescritura de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental de competicion: cero descargas y cero likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Especificaciones del modelo base desconocidas: no se dispone de parametros, contexto ni idiomas de thinkingmachines/Inkling-2-Mini, lo que impide estimar requisitos reales de despliegue.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; la tarea de reescritura puede introducir cambios de significado no deseados, y no se reportan metricas de fidelidad semantica mas alla de SARI.
- Limitaciones de idioma: no se declaran idiomas soportados; el dataset y los benchmarks son de procedencia no especificada, por lo que el rendimiento fuera del dominio de entrenamiento es incierto.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base, que no se detalla, ya que puede imponer restricciones adicionales.
- Caveat para produccion: al ser un adaptador LoRA, requiere cargar el modelo base y una libreria compatible con PEFT; no es un artefacto autonomo.
- Resultados autodeclarados: las cifras de win-rate y SARI provienen unicamente de la model card del autor y no han sido replicadas de forma independiente.

## Enlaces

- [Hugging Face: dreamhunter02/inkling2-mini-proseflow-lora](https://huggingface.co/dreamhunter02/inkling2-mini-proseflow-lora)
- Modelo base: [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- Dataset de entrenamiento: `saivineethks/proseflow-train-v2` (referenciado en la model card)
- Benchmark de evaluacion: `saivineethks/proseflow-bench-v1` (referenciado en la model card)
- Framework de post-entrenamiento: White Circle Halo (sin enlace disponible en la informacion proporcionada)
