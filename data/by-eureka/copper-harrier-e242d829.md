# By-Eureka/Copper-Harrier-e242d829

## Resumen

Copper-Harrier-e242d829 es un modelo de lenguaje de 8.953.803.264 parametros (~8,95 mil millones) publicado por el usuario By-Eureka en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B-Base, orientado a una tarea muy especifica: predecir la siguiente tactica de Lean 4 a partir de un estado de prueba (proof state).

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 17,9 GB, lo que es coherente con pesos en precision de 16 bits para un modelo de ~9.000 millones de parametros. La arquitectura declarada en los metadatos es `qwen3_5_text`, es decir, la familia de modelos de texto de Qwen 3.5.

Su relevancia radica en el nicho al que se dirige: la demostracion automatica de teoremas en Lean 4, un area donde los modelos generalistas suelen tener un rendimiento limitado y donde los ajustes finos especializados permiten integrar la generacion de tacticas en asistentes de demostracion interactiva. No obstante, la informacion publicada es minima: no hay detalles sobre datos de entrenamiento, benchmarks ni hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer decoder-only de la familia Qwen 3.5, segun metadatos) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos del Hub indican que el modelo pertenece a la arquitectura `qwen3_5_text` y que es un ajuste fino de Qwen/Qwen3.5-9B-Base. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO.

La unica descripcion funcional de la model card es que el modelo "predice la siguiente tactica de Lean 4 a partir de un estado de prueba". Esto sugiere un entrenamiento supervisado sobre pares de estado de prueba y tactica, probablemente extraidos de repositorios de formalizacion en Lean 4, pero el autor no detalla la procedencia ni el volumen de esos datos. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Prediccion de la siguiente tactica de Lean 4 dado un proof state.
- Generacion de texto en el dominio del asistente de demostracion Lean 4.
- No se documentan capacidades de tool calling ni function calling.
- No se documenta soporte para agentes o razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades especiales como modo de razonamiento, vision o audio.

## Casos de uso

- Asistente de demostracion interactiva en Lean 4: el modelo recibe el estado de prueba actual y propone la siguiente tactica, que el usuario puede aceptar o descartar en un bucle de edicion tipo LeanDojo o IDE de VS Code con extension de Lean.
- Autocompletado de tacticas en editores: integrado como servidor local, sugiere la continuacion de una prueba mientras el usuario escribe, reduciendo el tiempo de busqueda de tacticas.
- Generacion de candidatos para busqueda guiada: en un pipeline de demostracion automatica, el modelo produce varias tacticas candidatas por estado y un verificador (el propio kernel de Lean) filtra las validas.
- Aprendizaje de tacticas por parte de estudiantes: el modelo puede mostrar cual seria la siguiente tactica esperada en un estado de prueba didactico, sirviendo como referencia en materiales de formacion.
- Extraccion de datos de entrenamiento: generar pares (estado, tactica) sinteticos para aumentar datasets de formalizacion, que luego se verifican con Lean.
- Prototipado de pipelines de autoformalizacion: como componente de prediccion de tacticas dentro de un sistema mayor que traduzca enunciados en lenguaje natural a pruebas formales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~9.000 millones de parametros en fp16 se requiere del orden de 18 GB de VRAM, y en cuantizacion de 8 bits alrededor de 9-10 GB (estimacion basada en el tamano de parametros, no en datos del autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en A100 40 GB, H100, L40S o RTX 4090 24 GB en fp16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) en fp16 y en GPUs de 12-16 GB con cuantizacion, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: no documentadas por el autor; al ser safetensors de arquitectura Qwen, seria compatible con frameworks estandar como vLLM, TGI o llama.cpp tras conversion a GGUF, pero no hay confirmacion en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Copper-Harrier-e242d829 | ~8,95 mil millones | no disponible | Prediccion de tactica Lean 4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | ~9 mil millones (segun nombre) | no disponible | Modelo base generalista | no disponible en esta ficha | Hugging Face |
| Otros modelos especializados en Lean 4 | no disponible | no disponible | Demostracion de teoremas | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste fino sobre un modelo base generalista, puede heredar sesgos de Qwen 3.5.
- Riesgo de alucinacion: alto en el dominio de Lean 4, ya que el modelo puede generar tacticas sintacticamente plausibles pero invalidas; es imprescindible verificar cada tactica con el kernel de Lean.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la tarea esta orientada a Lean 4, cuyo vocabulario es principalmente en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen/Qwen3.5-9B-Base, no incluida en esta ficha.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, sin documentacion de evaluacion; no hay garantia de calidad ni de reproducibilidad. No se publican pesos cuantizados ni scripts de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/By-Eureka/Copper-Harrier-e242d829
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
