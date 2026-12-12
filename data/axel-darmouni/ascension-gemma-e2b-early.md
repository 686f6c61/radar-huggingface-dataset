# axel-darmouni/ascension-gemma-e2b-early

## Resumen

Ascension Gemma E2B Early es un adaptador LoRA de atencion entrenado sobre el modelo base google/gemma-4-E2B-it, desarrollado por el usuario axel-darmouni para la competicion White Circle Halo, en la pista ft-gemma. Su funcion es muy concreta: seleccionar una accion legal (un numero de accion) a partir de una observacion compacta del personaje Ironclad en el videojuego Slay the Spire 2 v0.114.0. No es un modelo de proposito general, sino un artefacto de investigacion orientado a la imitacion de un agente profesor (AlphaDefect, Ironclad EMA v24782) mediante aprendizaje por imitacion.

El adaptador se entreno con la libreria Halo 1.3.1 sobre una GPU H100 en Modal, con rango 16 y alpha 32, durante una epoca sobre 22.437 decisiones. El resultado es un adaptador de atencion de tipo LoRA que no modifica los pesos del modelo base y que debe cargarse junto al tokenizador original de Gemma 4 E2B.

Es relevante en el contexto de la investigacion sobre agentes que juegan a videojuegos y sobre aprendizaje por imitacion con modelos de lenguaje pequenos, ya que demuestra un flujo completo de destilacion de politicas de juego mediante adaptadores de bajo rango. El autor reconoce explicitamente que el modelo no ha demostrado capacidad para completar el Acto 1 en el panel de desarrollo, por lo que su interes es metodologico y experimental mas que de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de atencion (rank 16, alpha 32) sobre transformer Gemma 4 E2B-it |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es google/gemma-4-E2B-it) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (materiales originales separables; el adaptador queda sujeto a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de atencion de rango 16 con alpha 32, entrenado con la libreria Halo 1.3.1 sobre el modelo base google/gemma-4-E2B-it en la revision 4adf15748de9e1a0097b6274cee9c15836c41c37. El entrenamiento se ejecuto en una GPU H100 en Modal, con semilla 42, tasa de aprendizaje 0,0002, precision BF16, batch de cuatro y acumulacion de gradiente de cuatro, lo que resulto en 1.403 actualizaciones durante una epoca.

El conjunto de entrenamiento consta de 22.437 decisiones del profesor AlphaDefect (Ironclad EMA v24782). La funcion de perdida combino objetivos suaves (soft targets) en 20.674 filas y etiquetas duras (hard labels) en 1.763 filas, con elecciones de multiples tokens. La tarea se formula como seleccion de una accion legal entre un conjunto restringido, lo que exige decodificacion restringida a acciones legales en el momento de la inferencia.

## Capacidades

- Seleccion de acciones legales en Slay the Spire 2 v0.114.0 para el personaje Ironclad a partir de observaciones compactas en texto.
- Aprendizaje por imitacion de un agente profesor (AlphaDefect) mediante adaptador LoRA de atencion.
- Decodificacion restringida al conjunto de acciones legales disponibles en cada paso.
- Uso con el tokenizador y el modelo base google/gemma-4-E2B-it; no esta disenado para fusionarse en modelos no relacionados.
- No se han evaluado capacidades generales de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues.
- No se ha evaluado su comportamiento con otros personajes del juego distintos de Ironclad.

## Casos de uso

- Investigacion en aprendizaje por imitacion: servir como referencia de como destilar una politica de juego en un adaptador LoRA de bajo rango sobre un modelo de lenguaje pequeno, reutilizando el pipeline de Halo 1.3.1.
- Evaluacion de agentes en Slay the Spire 2: emplear el adaptador junto al scorer offline descrito en competition/ascension/README.md para medir la coincidencia con el profesor en decisiones fijas.
- Reproducibilidad de experimentos: el autor publica semilla, tasa de aprendizaje, numero de actualizaciones y composicion del dataset, lo que permite replicar el entrenamiento en infraestructura propia.
- Baseline para competiciones Halo: usar este adaptador como punto de partida (linea base) en la pista ft-gemma de la White Circle Halo Competition.
- Estudio de decodificacion restringida: analizar como la restriccion a acciones legales afecta la calidad de las decisiones en tareas de eleccion discreta con modelos de lenguaje.
- Docencia y divulgacion: ilustrar el flujo completo de un adaptador PEFT con modelo base, dataset y Space asociados, util para cursos sobre fine-tuning eficiente.

## Benchmarks y rendimiento

| Metrica | Ascension Gemma E2B Early | Modelo base (gemma-4-E2B-it) |
|---|---|---|
| Coincidencia con el profesor en 3.480 decisiones fijas (decodificacion greedy singleton) | 1.843 aciertos (52,96%) | 899 aciertos (25,83%) |
| Partidas de desarrollo con llegada al piso 9 (25 semillas) | 16 partidas | no disponible |
| Partidas que completan el Acto 1 (25 semillas) | 0 | no disponible |

Los datos proceden del panel de desarrollo del autor y se describen como observaciones que informaron el desarrollo del modelo; los resultados independientes estan pendientes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base google/gemma-4-E2B-it y de la cuantizacion elegida, no del adaptador LoRA, que anade una huella minima.
- GPU de entrenamiento empleada: una H100 en Modal.
- GPU recomendadas para inferencia: no disponible; al tratarse de un adaptador sobre un modelo E2B, es plausible su ejecucion en GPU de consumo, pero no se confirma en la documentacion.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el autor indica usar el tokenizador base, prompts de texto compactos y decodificacion restringida a acciones legales, ademas del scorer offline descrito en competition/ascension/README.md. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension Gemma E2B Early | Adaptador LoRA sobre gemma-4-E2B-it | no disponible | 52,96% de coincidencia con el profesor en el panel de desarrollo | Apache 2.0 (sujeto a la del modelo base) | Hugging Face |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | 25,83% de coincidencia con el profesor en el mismo panel | no disponible en esta ficha | Hugging Face |
| AlphaDefect Ironclad EMA v24782 (profesor) | no disponible | no disponible | Referencia de imitacion | no disponible | Repositorio publico en GitHub |

No se dispone de datos suficientes para comparar con otros adaptadores de la misma competicion ni con modelos de proposito general de tamano similar.

## Limitaciones y advertencias

- El autor declara que el modelo no ha demostrado capacidad para completar el Acto 1 en el panel de desarrollo (0 de 25 semillas), por lo que no es apto como agente autonomo de juego.
- Las capacidades generales del modelo base no han sido evaluadas tras la aplicacion del adaptador; el adaptador esta especializado en una unica tarea.
- Solo se ha evaluado con el personaje Ironclad; el comportamiento con otros personajes es desconocido.
- Requiere decodificacion restringida a acciones legales; sin esa restriccion las salidas pueden no ser validas.
- No debe fusionarse el adaptador en un modelo no relacionado, segun las instrucciones del autor.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un adaptador de imitacion sobre decisiones discretas, el riesgo principal es la seleccion de acciones suboptimas, no la generacion libre de texto.
- Licencia: Apache 2.0 se aplica a los materiales originales separables; el adaptador queda sujeto a la licencia del modelo base google/gemma-4-E2B-it. Conviene revisar LICENSE y NOTICE para el alcance y los creditos de terceros antes de un uso comercial.
- Los resultados de desarrollo son internos y los resultados independientes estan pendientes; no deben tratarse como validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-gemma-e2b-early
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset: https://huggingface.co/datasets/axel-darmouni/ascension-ironclad-a10-early
- Space de demostracion: https://huggingface.co/spaces/axel-darmouni/ascension
- Repositorio del profesor AlphaDefect: https://github.com/hmty-CHEN/AlphaDefect-Public
