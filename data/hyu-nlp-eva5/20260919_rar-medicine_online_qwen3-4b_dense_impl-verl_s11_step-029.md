# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-029

## Resumen

Este repositorio contiene un checkpoint de ajuste fino derivado de Qwen/Qwen3-4B-Instruct-2507, un modelo denso de 4.022.468.096 parametros (4,02 mil millones) con arquitectura transformer propia de la familia Qwen3. Lo publica el usuario hyu-nlp-eva5 y corresponde al paso 29 (step-029) de un entrenamiento identificado como `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, orientado a rubricas en linea aplicadas al dominio de la medicina.

Se trata de un artefacto de investigacion experimental, con 0 descargas y 0 me gusta en el momento de la consulta, y no de un lanzamiento de producto. Su interes radica en que documenta un experimento concreto de optimizacion con refuerzo sobre un modelo de 4B para generacion de texto con rubricas, util para equipos que reproducen pipelines de entrenamiento tipo veRL/RL y quieren comparar checkpoints intermedios.

La model card es minima: indica llave de inferencia en BF16 en la raiz del repositorio, una carpeta `original_checkpoint/` con los ficheros nativos de veRL (solo parametros) y la restriccion explicita de "research use only", lo que conviene tener en cuenta pese a la licencia Apache 2.0 declarada en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), sin expertos mezclados |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo incluye pesos BF16; la cuantizacion a 4/8 bits no esta documentada) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | apache-2.0 (metadatos del Hub), con la indicacion "research use only" en la model card |
| Formato de pesos | safetensors (BF16 en la raiz) y checkpoint nativo veRL en `original_checkpoint/` |

Datos adicionales del Hub: pipeline `text-generation`, etiqueta `conversational`, libreria `transformers`, `text-generation-inference` y `endpoints_compatible`, tamano del repositorio 25,7 GB, creado y actualizado el 2026-12-28, `region:us`.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4,02B de parametros con salida conversacional. Sobre esa base se aplico un ajuste fino con refuerzo de fase 1, segun el identificador de la ejecucion (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`), usando veRL como framework de entrenamiento, como se deduce de la presencia de `original_checkpoint/` con solo parametros en formato veRL. El checkpoint publicado corresponde al paso 29 de la ejecucion.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o recompensas basadas en rubricas online. La denominacion "RaR" y "OnlineRubrics" sugiere evaluacion y optimizacion mediante rubricas generadas en linea sobre datos de medicina, pero no se aportan detalles metodologicos ni hiperparametros. Tampoco se conocen innovaciones tecnicas adicionales sobre la arquitectura base, mas alla de las propias de Qwen3 (no disponibles en la informacion proporcionada).

## Capacidades

- Generacion de texto y conversacion multi-turno, segun los tags `text-generation` y `conversational` del Hub.
- Ajuste especifico a tareas de dominio medico mediante rubricas en linea, segun el nombre de la ejecucion.
- Capacidades heredadas de Qwen3-4B-Instruct-2507 (razonamiento y codigo): no documentadas explicitamente en la model card de este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Modo de pensamiento con etiquetas think: no documentado en este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de rubricas medicas en investigacion: el checkpoint estaria pensado para generar respuestas que un evaluador puntua con rubricas online; su uso practico en el laboratorio es servirlo en BF16 con `transformers` y comparar el paso 29 frente a otros pasos de la misma ejecucion.
- Reproduccion de pipelines de RL con veRL: al incluir `original_checkpoint/` con los parametros originales, permite reanudar o auditar el entrenamiento y verificar la equivalencia entre el export BF16 y el checkpoint nativo.
- Estudio de checkpoints intermedios: sirve para analizar la evolucion de la calidad de las respuestas a lo largo del entrenamiento (doorstep analysis), cargando distintos `step-NN` de la serie `20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11`.
- Prototipado de asistentes clinicos de apoyo en entorno aislado: se puede desplegar con transformers o TGI (la etiqueta `endpoints_compatible` lo permite) para pruebas internas de redaccion de resumenes y preguntas frecuentes medicas, siempre con validacion humana.
- Generacion sintetica de datos medicos para investigacion: el ajuste a rubricas puede usarse para producir borradores de respuestas que luego se filtran manualmente, sin que el modelo actue como fuente de verdad.
- Analisis comparativo de tecnicas de recompensa: es un caso adecuado para tesis o articulos que comparen rubricas online frente a otros esquemas de RL a un coste de hardware modesto, dado que el modelo cabe en una GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones medicas (MedQA, PubMedQA) para este checkpoint.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo para pesos (4,02B x 2 bytes), mas entre 1 y 2 GB de cache KV, por lo que unos 10 a 12 GB en total segun longitud de contexto.
- VRAM estimada cuantizado a 8 bits: unos 4 GB de pesos; a 4 bits: unos 2 a 2,5 GB de pesos (contingente a cuantizacion propia, no publicada en el repo).
- GPU recomendadas: A100 40GB u H100 para despliegue con vLLM a maxima concurrencia; L40S o A10G como alternativas.
- Compatible con GPU de consumo: si, en RTX 3090 (24 GB), RTX 4080/4090 (16/24 GB) y, en 8 bits o 4 bits, en tarjetas de 8 GB como RTX 3060 Ti.
- Opciones de despliegue: transformers, text-generation-inference (el tag `endpoints_compatible` indica compatibilidad con Inference Endpoints), vLLM si se exporta con la configuracion de Qwen3, y llama.cpp/Ollama solo tras convertir manualmente los pesos a GGUF, lo que no se documenta en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Espacio en disco: el repositorio ocupa 25,7 GB por incluir tanto la copia BF16 como el checkpoint original de veRL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B Instruct finetune, step 29) | 4,02B densos | No disponible | No disponibles | Apache 2.0, con aviso "research use only" | Repo publico con 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B densos | No disponible | Benchmarks publicados en el repo oficial | Apache 2.0 | Ampliamente disponible |
| Otros checkpoints de la serie RaR-Medicine | 4,02B densos | No disponible | No disponibles | Apache 2.0 | No disponible en la informacion proporcionada |

La comparacion se limita al modelo base, ya que no se dispone de datos de benchmarks ni de documentacion de alternativas de la misma ejecucion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de un modelo base generalista y pasar por un finetune especializado en medicina, pueden aparecer sesgos de dominio y de idioma.
- Riesgo de alucinacion: alto intrinsicamente en un modelo de 4B ajustado a generacion de texto medico; no debe usarse para临床 decision real. La model card no incluye advertencias medicas formales.
- Uso clinico: no apto para uso asistencial ni para ser interpretado como criterio medico; exige validacion humana en cualquier escenario.
- Restriccion de licencia: los metadatos declaran Apache 2.0, pero la model card indica "research use only"; conviene tratar el artefacto como de investigacion y aclarar el termino con el autor antes de usos productivos.
- Checkpoint experimental: es el paso 29 de una ejecucion concreta; la propia autora situa el checkpoint original en el disco local, lo que sugiere que puede haber otros pasos no publicados.
- Ausencia de documentacion de idiomas, contexto y cuantizacion: dificulta estimar el comportamiento en castellano y el coste exacto de despliegue.
- Sin evaluciones publicadas: no es posible verificar objettivamente si el ajuste mejora o degrada las capacidades del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-029
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- Framework veRL (referencia de `original_checkpoint/`): no se enlaza un repositorio en la informacion disponible.
