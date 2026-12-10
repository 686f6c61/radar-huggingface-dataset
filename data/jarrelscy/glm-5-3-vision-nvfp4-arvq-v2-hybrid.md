# jarrelscy/GLM-5.3-Vision-NVFP4-ARVQ-v2-hybrid

## Resumen

GLM-5.3-Vision-NVFP4-ARVQ-v2-hybrid es un checkpoint experimental de cuantizacion publicado por el usuario jarrelscy sobre el modelo base GLM-5.3-Vision. No es un modelo entrenado desde cero, sino una recompresion agresiva de los expertos de mezcla (MoE) mediante una combinacion de dos tecnicas: ARVQ (residual vector quantization por experto) para los expertos "frios" y NVFP4 para los expertos "calientes". El objetivo es reducir el espacio en disco y los requisitos de memoria de un modelo de 186.827.108.584 parametros manteniendo la fidelidad respecto al donante NVFP4 original.

El checkpoint pesa 699,1 GB en el repositorio y esta pensado para servirse con una bifurcacion especifica de vLLM (fork SM120 del autor, rama `serving/arvq-v4-v5`). La receta de produccion sustituye las 75 capas MoE completas mediante una campana secuencial de "PV" (propagacion de variables) sobre el corpus completo, con objetivos de misma entrada, escalas de bloque en FP16 y un peso de perdida de frontera de 50x. La tasa del indice frio es de 2 bpw (2,125 bpw incluyendo escalas de bloque), mas sobrecarga de codebook y global.

Es relevante ahora porque documenta un enfoque poco habitual de compresion post-entrenamiento para modelos MoE multimodales de gran tamano, con evaluacion de perplejidad y divergencia KL frente al donante, y porque expone los limites practicos de estas tecnicas: la degradacion en dominio es pequena, pero en Wikitext la perplejidad empeora un 78% respecto al donante, lo que sugiere un desajuste entre el dominio de calibracion y el ingles general. El estado del proyecto es claramente experimental (17 descargas, 1 like, benchmarks de Terminal-Bench aun en curso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base GLM-5.3-Vision); expertos frios cuantizados con ARVQ v4, expertos calientes en NVFP4 |
| Parametros totales | 186.827.108.584 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion se hizo con contexto 2048; el entrenamiento de la receta usa contexto 1024) |
| Tipos de cuantizacion | ARVQ v4 (2 bpw indice frio, 2,125 bpw con escalas de bloque), NVFP4 para expertos calientes, escalas de bloque FP16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato de expertos frios `rvq256_256x8_expert_fp16block`) |
| Libreria de despliegue | vLLM (fork SM120 del autor) |
| Tamano del repositorio | 699,1 GB |
| Fecha de creacion | 2026-09-20 |
| Ultima actualizacion | 2026-09-26 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del GLM-5.3-Vision original: un transformer MoE con componentes de vision. La intervencion de este repositorio se limita a las capas MoE, donde los expertos se dividen en dos niveles. Los expertos "calientes" y el backbone y los componentes de vision se heredan sin cambios del checkpoint previo. Los expertos "frios" se recodifican con ARVQ v4: cuantizacion vectorial residual con codebooks de 256 entradas y 8 etapas (`rvq256_256x8`), con escalas de bloque en FP16 serializadas directamente y aplicadas en FP32 tras la multiplicacion de matrices FP4. La asignacion de expertos a cada nivel usa una puntuacion REAP.

La receta de entrenamiento de la campana PV usa objetivos de misma entrada: las entradas del estudiante se propagan a traves de las capas hibridas superiores seleccionadas, y el objetivo son los expertos enrutados originales de la fuente FP8 evaluados sobre esas mismas entradas del estudiante, restando la contribucion caliente congelada. El flujo de entrenamiento limpio v3.2 contiene 15.007.754 tokens con contexto 1024, lote efectivo 262.144 y microbatch 65.536; elimina bloques think vacios y enmarca documentos con delimitadores canonicos de GLM. El presupuesto maximo es de 58 actualizaciones con parada temprana adaptativa (LR 0,048/0,032, decaimiento 4x en la actualizacion 25 o antes, paciencia 10), reasignacion cada 10 actualizaciones y validacion cada 5. Los recibos publicados muestran que 67 de 75 capas seleccionan la actualizacion 5, es decir, la mayoria no consume una pasada completa. El peso de frontera es 50 sobre la posicion anterior al token 154842 (etiqueta de cierre think) o 154820 (fin de texto), y 1 en el resto; multiplica una vez los residuos de salida al cuadrado y normaliza por la suma de pesos.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del GLM-5.3-Vision subyacente, aunque no se documentan evaluaciones especificas en esta model card.
- Vision: el checkpoint conserva los componentes de vision del modelo base.
- Codigo: la evaluacion incluye un corpus de codigo de GitHub con KLD de 0,097 nats y 90,8% de acuerdo top-1 respecto al donante.
- Razonamiento multi-paso y uso de herramientas: la model card menciona ejecuciones de Terminal-Bench con agentes, lo que implica soporte de razonamiento agentico y llamadas a herramientas, aunque los resultados son parciales.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento: el flujo de entrenamiento usa delimitadores canonicos de GLM y elimina bloques think vacios, lo que indica soporte de etiquetas think.
- No se documentan capacidades de audio ni otras modalidades.

## Casos de uso

- Investigacion en cuantizacion post-entrenamiento: el repositorio incluye una guia de reproducibilidad, un runbook por etapas, la receta en JSON, hashes de artefactos de datos y 202 archivos fuente recuperados, lo que permite replicar el proceso de compresion de expertos MoE y comparar variantes de formato.
- Servicio de inferencia de bajo coste de memoria para modelos de 186B: con expertos frios a 2 bpw, el checkpoint reduce el espacio de pesos respecto al donante NVFP4, lo que resulta util en entornos con VRAM limitada que aun necesitan un modelo multimodal grande.
- Evaluacion comparativa de fidelidad de cuantizacion: los datos de perplejidad y KLD frente al donante permiten medir el coste de la compresion en distintos dominios (calibracion, codigo, ingles general) antes de adoptar el checkpoint en produccion.
- Tareas de codigo y agentes en dominio tecnico: el bajo KLD en el corpus de GitHub (0,097 nats) sugiere un uso razonable en generacion y analisis de codigo, siempre que se valide en el pipeline propio.
- Pruebas de agentes en terminal: los experimentos de Terminal-Bench 2.1 y 4.0 documentan el comportamiento del modelo en tareas de linea de comandos, util para quien investigue agentes autonomos sobre modelos cuantizados.
- Desarrollo de kernels y librerias de inferencia: el formato experimental `rvq256_256x8_expert_fp16block` y las instrucciones de compilacion de las librerias ARVQ sirven como referencia para implementar decodificacion de expertos cuantizados en vLLM.

## Benchmarks y rendimiento

Evaluacion completa del modelo (2026-09-22): perplejidad con teacher forcing y divergencia KL por token frente al donante NVFP4, con las 75 capas frias decodificadas y sustituidas, contexto 2048 y reparto en 8 shards sobre cuatro corpus retenidos.

| Corpus | PPL donante | PPL este repo | KLD (nats) | Acuerdo top-1 |
|---|---|---|---|---|
| calib-domain heldout | 2,9005 | 2,9954 | 0,114 | 89,7% |
| calib-domain heldout-xl | 2,6050 | 2,8028 | 0,150 | 88,7% |
| wikitext | 3,0160 | 5,3726 | 0,735 | 70,4% |
| github code | 2,7471 | 2,7950 | 0,097 | 90,8% |

Comparacion con el repositorio v1 ARVQ: los KLD correspondientes del v1 son 0,191/0,237/0,733/0,154, es decir, esta version reduce la degradacion en dominio entre un 35% y un 40%. En Wikitext la brecha es grande (+78% de perplejidad frente al donante) tanto en este repositorio como en el v1, lo que apunta a un posible desajuste del dominio de calibracion.

Terminal-Bench (en curso):

| Suite | Estado | Resultados |
|---|---|---|
| Terminal-Bench 2.1 | Parcial | 9 de las 13 tareas que fallo el v1 reejecutadas: 3 pasan (caffe-cifar-10, extract-elf, dna-insert), 3 agotan tiempo, 3 interrumpidas |
| Terminal-Bench 4.0 | En ejecucion | 6 de 64 tareas completadas: 1 pasa, 4 fallan, 1 agota tiempo (1/5 excluyendo timeouts) |

No hay resultados completos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 186.827 millones de parametros y expertos frios a 2,125 bpw mas expertos calientes NVFP4, el checkpoint completo en disco ocupa 699,1 GB; la VRAM necesaria depende de como se reparta el modelo entre GPUs y de la implementacion del fork de vLLM.
- GPU recomendadas: el fork de servicio se denomina SM120, lo que asocia el despliegue a GPUs con esa arquitectura de computo; no se detallan modelos concretos. Para un modelo de este tamano se requieren configuraciones multi-GPU de centro de datos (A100, H100 y equivalentes), aunque no se confirma en la informacion disponible.
- GPU de consumo: no disponible. El tamano del modelo hace improbable su ejecucion en una sola GPU de consumo, pero no se aportan datos.
- Despliegue: exclusivamente vLLM, usando el fork `github.com/jarrelscy/vllm-glm52-sm120`, rama `serving/arvq-v4-v5`, commit `d7ada6d` o posterior. Las ramas anteriores no pueden cargar este repositorio. Es necesario recompilar las librerias ARVQ junto con el loader mediante `arvq/build.sh`.
- Latencia y throughput: no disponibles.
- Otros frameworks (llama.cpp, Ollama, TGI): no soportados segun la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| GLM-5.3-Vision-NVFP4-ARVQ-v2-hybrid (este) | 186,8B | no disponible | ARVQ v4 + NVFP4, 2,125 bpw expertos frios | no disponible | Experimental, 17 descargas |
| GLM-5.3-Vision-NVFP4-ARVQ-hybrid (v1) | no disponible | no disponible | ARVQ v1 | no disponible | Version previa, peor KLD en dominio |
| GLM-5.3-Vision (base) | no disponible | no disponible | FP8 (fuente citada) | no disponible | Modelo original |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card lo etiqueta como experimental y los benchmarks de Terminal-Bench no han terminado. No es apto para produccion sin validacion propia.
- Degradacion en ingles general: la perplejidad en Wikitext empeora un 78% respecto al donante y el acuerdo top-1 cae al 70,4%, lo que indica una calidad reducida fuera del dominio de calibracion.
- La evaluacion no aísla el sesgo de corpus de los efectos del formato de cuantizacion, la optimizacion o la trayectoria; la calidad en ingles general debe tratarse con cautela.
- Dependencia de un fork no estandar de vLLM y de un ABI experimental: cualquier actualizacion del loader o de las librerias ARVQ requiere recompilar y puede romper la compatibilidad.
- Instantaneas anteriores al commit f53a8dcc contienen un nivel caliente obsoleto de la asignacion bootstrap original y fallan las comprobaciones de consistencia del loader.
- Licencia no disponible: no se puede confirmar el uso comercial del modelo base ni de este checkpoint.
- Idiomas soportados no disponibles; no se documentan sesgos conocidos ni tasas de alucinacion.
- Solo 6 de 64 tareas de Terminal-Bench 4.0 completadas, con 1 exito; el rendimiento agentico real esta por determinar.
- El repositorio ocupa 699,1 GB, lo que impone requisitos logisticos importantes de almacenamiento y transferencia.

## Enlaces

- Hugging Face: https://huggingface.co/jarrelscy/GLM-5.3-Vision-NVFP4-ARVQ-v2-hybrid
- Repositorio v1 ARVQ: https://huggingface.co/jarrelscy/GLM-5.3-Vision-NVFP4-ARVQ-hybrid
- Fork de vLLM para servicio: https://github.com/jarrelscy/vllm-glm52-sm120 (rama `serving/arvq-v4-v5`, commit `d7ada6d`)
- Guia de reproducibilidad: `reproduce/README.md` (dentro del repositorio)
- Runbook por etapas: `reproduce/RUNBOOK.md` (dentro del repositorio)
- Receta: `reproduce/recipe.json` (dentro del repositorio)
- Hashes de artefactos de datos: `reproduce/data_artifacts.json` (dentro del repositorio)
- Arbol de fuentes: `reproduce/source` (dentro del repositorio)
- Progreso de la campana PV: `pv_progress.json` (dentro del repositorio)
