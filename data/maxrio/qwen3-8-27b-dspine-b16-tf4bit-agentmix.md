# Maxrio/Qwen3.8-27B-DSpine-b16-TF4bit-AgentMix

## Resumen

Qwen3.8-27B-DSpine-b16-TF4bit-AgentMix es un fine-tune experimental de un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el usuario Maxrio (lasse_ai) a partir del drafter DSpine-b16 de Tencent. No es un modelo de lenguaje autonomo de 27B, sino un componente auxiliar que acelera la inferencia del modelo objetivo TensorFold/Qwen3.8-27B-MLX-4bit, una conversion MLX de 4 bits de Qwen3.8-27B. El borrador conserva pesos BF16 y buffers enteros; el sufijo "TF4bit" identifica el modelo objetivo para el que fue adaptado, no el formato de sus propios pesos.

El modelo resuelve un problema concreto de eficiencia: reducir la latencia de decodificacion del modelo objetivo mediante decodificacion especulativa, donde el drafter propone varios tokens que el modelo grande verifica en paralelo. La adaptacion "AgentMix" amplia la mezcla de formatos de agente usada en el entrenamiento, incorporando trayectorias de SWE-bench, OpenHands y mini-SWE-agent, ademas de datos de chat, codigo y matematicas.

El checkpoint publicado corresponde al paso 823 de una ejecucion de 990 pasos. Es un artefacto experimental con limitaciones documentadas por el propio autor: la seleccion del checkpoint es provisional, la calibracion del scorer de referencia no coincide con la ruta nativa y no se ha cualificado un runtime MLX para el drafter. Los pesos suman 2.025.912.064 parametros y el repositorio ocupa 4.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft model) para decodificacion especulativa, derivado de DSpine-b16; detalles internos de la arquitectura no disponibles |
| Parametros totales | 2.025.912.064 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion uso un limite de 8.192 tokens) |
| Tipos de cuantizacion | Pesos en BF16 con buffers enteros; no es una exportacion de 4 bits pese al sufijo "TF4bit" |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con release-manifest.json para identidades de fichero) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa construido sobre tencent/Qwen3.8-27B-DSpine-b16 (revision ea909c0f5fab8865f9e14600334f55f7ce47308f). Su funcion es proponer secuencias de tokens candidatas que el modelo objetivo TensorFold/Qwen3.8-27B-MLX-4bit (revision verificada 22d8d538154e0e5b6f8dcb1fcc74a60a0798104c) verifica en una sola pasada. La generacion de continuaciones y la grabacion de caracteristicas del objetivo se hicieron con CUDA nativo de TensorFold usando los pesos MLX de 4 bits; la optimizacion del drafter uso PyTorch y SpecForge. El config.json se mantiene byte a byte respecto al drafter original y los nombres, formas y dtypes de tensores coinciden con el modelo liberado.

El entrenamiento partio del drafter publicado y completo 990 pasos, exportandose el paso 823. Se uso una tasa de aprendizaje maxima de 1e-5, 30 pasos de calentamiento, decaimiento coseno, tamano de lote 9, 128 anclas y semilla 1. Las cuotas de datos de agente, chat, codigo y estructurado fueron 3/2/2/2. La funcion de perdida corta el calculo tras el primer fallo del borrador (estilo Spec-AUF), con multiplicador de tasa de aprendizaje de 1.0 en la primera posicion. El corpus ampliado anade 550 contextos de agente de solo entrenamiento sobre 254 repositorios: 200 de SWE-smith/SWE-agent, 150 de OpenHands y 200 de mini-SWE-plus. Las continuaciones del asistente se regeneraron con el objetivo de 4 bits (76.779 tokens nuevos) y se grabaron sus caracteristicas; el indice de grabacion fusionado contiene 6.848 entradas. Los datasets empleados incluyen nebius/SWE-rebench-openhands-trajectories, allenai/WildChat-1M, HuggingFaceH4/ultrachat_200k, nvidia/OpenCodeInstruct, mlabonne/open-perfectblend, nvidia/OpenMathInstruct-2, open-r1/OpenR1-Math-220k, SWE-bench/SWE-smith-trajectories y Kwai-Klear/SWE-smith-mini_swe_agent_plus-trajectories-66k.

## Capacidades

- Aceleracion de decodificacion especulativa: propone tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo la latencia de generacion.
- Adaptacion a cargas de trabajo de agente: entrenado con trayectorias de SWE-bench, OpenHands y mini-SWE-agent para alinearse con flujos de agentes de codigo.
- Cobertura de dominios mixtos: la mezcla incluye chat, codigo, matematicas y salidas estructuradas, con cuotas explicitas de 3/2/2/2.
- Alineacion con el objetivo de 4 bits: las continuaciones se regeneraron con TensorFold/Qwen3.8-27B-MLX-4bit para que las caracteristicas grabadas correspondan a la distribucion real del objetivo.
- No es un modelo de proposito general: no genera texto de forma autonoma ni soporta tool calling por si mismo; su unica funcion es servir como borrador.
- Soporte de agentes y razonamiento multi-paso: solo en la medida en que el modelo objetivo lo soporte, ya que el drafter hereda el contexto del objetivo.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles para el drafter; el modo thinking se hereda de los prompts tokenizados del objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el drafter junto al objetivo TensorFold/Qwen3.8-27B-MLX-4bit para reducir la latencia por token mediante decodificacion especulativa, siempre que el runtime soporte el emparejamiento drafter-objetivo.
- Asistentes de codificacion agénticos: usar el drafter adaptado a trayectorias de SWE-agent y OpenHands para acelerar bucles de edicion-verificacion en los que el modelo objetivo genera parches y comandos de forma iterativa.
- Pipelines de CI/CD con generacion de codigo: integrar el par drafter-objetivo en herramientas que generan parches o tests automaticamente, aprovechando la adaptacion a formatos de agente para mantener la coherencia con el objetivo.
- Servicio de chat multi-turno: acelerar la decodificacion en asistentes conversacionales donde el objetivo maneja contextos largos, ya que la mezcla de entrenamiento incluye WildChat-1M y ultrachat_200k.
- Razonamiento matematico asistido: emplear el drafter en aplicaciones que resuelven problemas paso a paso con el objetivo, dado que el corpus incluye OpenMathInstruct-2 y OpenR1-Math-220k.
- Investigacion en decodificacion especulativa: usar el modelo como referencia reproducible para estudiar tecnicas de borrador (Spec-AUF, grabacion de caracteristicas, calibracion de scorers) sobre un objetivo cuantizado a 4 bits.
- Evaluacion de agentes sobre repositorios: acelerar la generacion de trayectorias en benchmarks tipo SWE-bench donde el coste de decodificacion es el cuello de botella.

## Benchmarks y rendimiento

La model card presenta estimaciones historicas de referencia offline, no aceptacion validada en arbol nativo, velocidad de decodificacion servida ni precision de tarea. Una auditoria posterior encontro que las salidas "tree" y de cadena equivalentes del candidato son identicas en los 810 prompts de desarrollo, y que la normalizacion del scorer de referencia no coincide con la ruta nativa. Los numeros se conservan por transparencia.

| Clase de desarrollo | Prompts | Puntuacion historica | Delta historico vs liberado | Intervalo 95% historico |
|---|---:|---:|---:|---|
| global | 810 | 3,8803 | +0,0353 | [+0,0277, +0,0438] |
| agente | 150 | 7,5359 | +0,4007 | [+0,2901, +0,5375] |
| chat (incluye 20 largos) | 220 | 3,1650 | +0,0174 | [+0,0100, +0,0255] |
| codigo (incluye 20 largos) | 220 | 3,9283 | +0,0347 | [+0,0184, +0,0512] |

El scorer uso PyTorch 2.14.1+cu132, scoring afin de 4 bits, limite de 8.192 tokens y trazas congeladas del objetivo. Los intervalos son bootstrap pareado al 95% sobre grupos de repositorio/conversacion; el conjunto de desarrollo tiene 810 prompts y 750 grupos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de velocidad de decodificacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman aproximadamente 2.026 millones de parametros en BF16, lo que equivale a unos 4 GB solo para el drafter; a ello se suma la memoria del modelo objetivo de 27B cuantizado a 4 bits (grupo 64, precision efectiva 4,695 bits por peso), que requiere del orden de 16 GB adicionales.
- GPU recomendadas: el entrenamiento se hizo con CUDA nativo de TensorFold y PyTorch 2.14.1+cu132; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: el drafter por si solo cabe en GPU de consumo con 8 GB o mas, pero el par completo drafter-objetivo requiere una GPU con al menos 24 GB para el objetivo de 4 bits.
- Opciones de despliegue: el autor indica que solo se ha cualificado el runtime TensorFold nativo CUDA con el objetivo de 4 bits; un runtime Apple MLX no ha sido cualificado. Otros runtimes de inferencia y otras cuantizaciones del objetivo no estan validados.
- Latencia y throughput estimados: no disponibles. La model card advierte explicitamente de que las cifras historicas no son velocidad de decodificacion servida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Maxrio/Qwen3.8-27B-DSpine-b16-TF4bit-AgentMix | 2.026 M | no disponible | Drafter afinado para objetivo MLX 4 bits | apache-2.0 | Hugging Face, experimental |
| tencent/Qwen3.8-27B-DSpine-b16 | no disponible | no disponible | Drafter original de referencia | no disponible | Hugging Face |
| TensorFold/Qwen3.8-27B-MLX-4bit | 27B (aprox.) | no disponible | Modelo objetivo cuantizado MLX 4 bits | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible | Modelo base de proposito general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a funcion, linaje y licencia.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo TensorFold/Qwen3.8-27B-MLX-4bit y un runtime compatible; no puede usarse para generar texto por si solo.
- Seleccion de checkpoint provisional: el paso 823 se eligio por su puntuacion historica de referencia sobre 810 prompts de desarrollo, pero esa referencia no se ha calibrado como scorer de arbol nativo y ningun checkpoint se ha reseleccionado con los resultados independientes.
- Seleccion no ciega: el conjunto independiente no fue criterio de ajuste ni de ranking, y la eleccion se documento despues de conocer las puntuaciones, por lo que no es una seleccion preregistrada.
- Metricas no validadas: las puntuaciones de la tabla son estimaciones historicas offline; la auditoria encontro que las salidas tree y de cadena son identicas en todos los prompts de desarrollo y que la normalizacion del scorer no coincide con la ruta nativa.
- Compatibilidad de runtime limitada: solo se ha cualificado el runtime TensorFold nativo CUDA con el objetivo de 4 bits; Apple MLX y otras cuantizaciones del objetivo no estan validadas.
- Riesgo de alucinacion y sesgos: no documentados especificamente para el drafter; hereda los del modelo objetivo Qwen3.8-27B.
- Limitaciones de contexto e idioma: no se especifican; la evaluacion uso un limite de 8.192 tokens.
- Uso comercial: la licencia apache-2.0 permite uso comercial, pero la naturaleza experimental y la falta de validacion de velocidad y precision en produccion desaconsejan su despliegue sin evaluacion propia.
- Estado experimental: el autor lo etiqueta explicitamente como experimental y no reclama especialistas de agente o general distintos de forma estadisticamente significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxrio/Qwen3.8-27B-DSpine-b16-TF4bit-AgentMix
- Drafter original de Tencent: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Objetivo MLX 4 bits: https://huggingface.co/TensorFold/Qwen3.8-27B-MLX-4bit
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper referenciado (arxiv:2609.36173): https://arxiv.org/abs/2609.36173
