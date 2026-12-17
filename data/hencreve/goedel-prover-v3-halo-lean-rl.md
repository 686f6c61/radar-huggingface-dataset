# hencreve/goedel-prover-v3-halo-lean-rl

## Resumen

`hencreve/goedel-prover-v3-halo-lean-rl` es un ajuste fino del modelo PrincetonPLI/Goedel-Prover-V3, especializado en demostracion automatica de teoremas y verificacion de programas en Lean 4. Lo desarrolla el usuario hencreve en el contexto de la competicion White Circle Halo y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors para la libreria transformers.

El modelo parte de la arquitectura `qwen3_5` del modelo base y se ha entrenado mediante GRPO (Group Relative Policy Optimization) en linea sobre el conjunto de datos `hencreve/halo-lean-core-tasks`, con el objetivo de mejorar la generacion de pruebas formales multi-turno en Lean. Su relevancia actual radica en que aplica tecnicas de RL sobre un prover ya existente para tareas de verificacion formal, un nicho donde los modelos generalistas rinden de forma insuficiente.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto, los idiomas soportados ni resultados de benchmarks en la informacion proporcionada. El tamano del repositorio es de 55,1 GB, lo que sugiere pesos de gran tamano, pero no debe inferirse el numero de parametros ni los requisitos de VRAM a partir de ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag del repositorio); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | PrincetonPLI/Goedel-Prover-V3 |
| Metodo de ajuste | GRPO en linea (online GRPO) |
| Dataset de entrenamiento | hencreve/halo-lean-core-tasks |
| Pipeline | text-generation (tags: image-text-to-text, text-generation) |
| Tamano del repositorio | 55,1 GB |
| Descargas | 70 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base PrincetonPLI/Goedel-Prover-V3, etiquetada en el repositorio como `qwen3_5`. No se detallan en la informacion disponible el numero de capas, la dimension del modelo, el tipo de atencion ni si emplea mecanismos MoE. El pipeline declarado es `text-generation`, aunque los tags incluyen tambien `image-text-to-text`, lo que sugiere que el modelo base podria soportar entradas multimodales, si bien no hay confirmacion en la model card sobre el uso efectivo de vision en este ajuste.

El entrenamiento se realizo con GRPO en linea (online GRPO) sobre el dataset `hencreve/halo-lean-core-tasks`, orientado a tareas de prueba formal en Lean 4. El objetivo declarado es el ajuste multi-turno para demostraciones de programas en Lean, en el marco de la White Circle Halo Competition. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases adicionales de RLHF o DPO. El autor publica un documento de descripcion (writeup.pdf) y un espacio asociado con el analisis del entrenamiento.

## Capacidades

- Generacion de demostraciones formales en Lean 4 (theorem proving).
- Verificacion de programas y pruebas formales en el ecosistema Lean.
- Razonamiento multi-turno orientado a la construccion incremental de pruebas.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ajuste especifico mediante RL para mejorar la tasa de exito en tareas de prueba formal.
- Soporte multimodal potencial por los tags `image-text-to-text` del modelo base (no confirmado en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada, aunque el entrenamiento multi-turno sugiere cierto soporte.
- Capacidades multilingues: no disponible.

## Casos de uso

- Demostracion automatica de teoremas en Lean 4: el modelo genera pruebas formales a partir de enunciados, aprovechando el ajuste con GRPO sobre tareas Lean para aumentar la tasa de pruebas verificables por el compilador.
- Verificacion formal de programas: integrado en pipelines que traducen especificaciones a Lean y comprueban correccion, el modelo produce las pruebas intermedias necesarias para cerrar los objetivos de verificacion.
- Asistencia a matematicos e investigadores: generacion de borradores de pruebas formales que el investigador revisa y completa, reduciendo el tiempo de formalizacion en proyectos de matematicas formalizadas.
- Competiciones y benchmarks de theorem proving: participacion en retos como White Circle Halo, donde el modelo compite en la resolucion de problemas Lean bajo restricciones de tiempo y verificacion automatica.
- Generacion de pruebas para bibliotecas de software verificado: creacion de lemas auxiliares y pruebas de correccion en proyectos que usan Lean como lenguaje de especificacion.
- Investigacion en RL para razonamiento formal: el modelo y su writeup sirven como referencia reproducible para estudiar GRPO en linea aplicado a dominios de verificacion.
- Educacion en logica y demostracion formal: generacion de pruebas comentadas y explicaciones de pasos de demostracion para estudiantes de Lean.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (55,1 GB en safetensors) sugiere pesos de gran tamano, pero no se debe inferir el numero de parametros ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers` y `endpoints_compatible`. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| hencreve/goedel-prover-v3-halo-lean-rl | no disponible | no disponible | Apache 2.0 | Lean 4, GRPO online |
| PrincetonPLI/Goedel-Prover-V3 (modelo base) | no disponible | no disponible | no disponible | Theorem proving general |
| Otros provers Lean de la comunidad | no disponible | no disponible | no disponible | Theorem proving |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. La unica comparacion directa posible es con el modelo base PrincetonPLI/Goedel-Prover-V3, del que este ajuste deriva, pero no se publican metricas comparativas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: inherente a los modelos generativos; en el dominio Lean, las pruebas generadas deben verificarse con el compilador, ya que el modelo puede producir pasos sintacticamente validos pero logicamente incorrectos.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, conviene revisar la licencia del modelo base PrincetonPLI/Goedel-Prover-V3, que no se detalla en la informacion proporcionada.
- Alcance de uso: el ajuste esta orientado especificamente a Lean 4 y tareas de la competicion Halo; su rendimiento fuera de ese dominio no esta documentado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del tamano del repositorio.
- El modelo tiene un uso muy bajo (70 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/hencreve/goedel-prover-v3-halo-lean-rl
- Write-up (espacio): https://huggingface.co/spaces/hencreve/halo-lean-proofs-writeup
- Dataset de entrenamiento: https://huggingface.co/datasets/hencreve/halo-lean-core-tasks
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
