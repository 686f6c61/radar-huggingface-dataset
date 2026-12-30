# frankmorales2020/DeepSeek-V4.1-Flash-1214-gov-mask-tf5-3task-seed124-gguf

## Resumen

DeepSeek-V4.1-Flash-1214-gov-mask-tf5-3task-seed124-gguf es un experimento de aprendizaje continuo (continual learning) sin olvido catastrofico publicado por el usuario frankmorales2020 en Hugging Face. Consiste en adaptadores cuello de botella (bottleneck adapters) de 128 unidades y dimension 5120 insertados tras los bloques 36-39 de un modelo DeepSeek-V4.1-Flash-1214 de 40 bloques, partiendo de la cuantizacion UD-IQ1_S en GGUF de unsloth. El modelo base permanece congelado y solo se entrenan los adaptadores, las cabezas de clasificacion y las mascaras por tarea.

Se entrena de forma secuencial sobre tres tareas binarias solapadas derivadas de AG News: A (World vs Sports), B (Business vs Sci/Tech) y C (World vs Sci/Tech). Cada tarea posee y congela sus propias unidades (verificado con SHA-256, deriva 0.0000) y dispone de su propia cabeza de dos clases. La variante gov_mask_tf5 aniade enrutamiento sin identidad de tarea en inferencia (task-free routing), lo que permite decidir la tarea en tiempo de test a partir de reglas derivadas de puntuaciones de enrutamiento.

El resultado principal con identidad de tarea es una precision media del 92,32 % (+-0,21) con olvido 0,00 y precision en la ultima tarea del 93,70 % (+-0,35) recomputada desde los checkpoints. Sin identidad de tarea (tf5), la precision media baja al 87,49 % (+-1,04) con un olvido de 2,93 (+-0,71) y un 87,90 % (+-1,60) en la ultima tarea. El seed 124 subido obtiene 88,37 % de precision, olvido 2,45 y 89,50 % en la ultima tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores cuello de botella (bottleneck adapters) congelados en el modelo base; adaptadores de 128 unidades y d=5120 tras los bloques 36-39 de 40 |
| Parametros totales | 5.275.654 (metadatos del Hub para los pesos completos indexados) |
| Parametros activos | No aplica (no es MoE en la parte publicada; los adaptadores son densos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base: UD-IQ1_S (unsloth) en GGUF; adaptadores: F16; mascaras: I8 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (adaptadores y shard fusionado), safetensors (checkpoint) |

## Arquitectura y entrenamiento

La propuesta parte de un DeepSeek-V4.1-Flash-1214 de 40 bloques. Sobre el modelo base congelado en cuantizacion UD-IQ1_S se insertan adaptadores cuello de botella de 128 unidades y dimension 5120 tras los bloques 36, 37, 38 y 39. Cada tarea (A, B, C) dispone de un conjunto propio de unidades que se congela tras su entrenamiento y se verifica por SHA-256 para detectar deriva, y de una cabeza de dos clases especifica. El entrenamiento es secuencial sobre tres tareas binarias solapadas de AG News (World vs Sports, Business vs Sci/Tech, World vs Sci/Tech), con 500 textos por clase en el split de test.

La innovacion principal es el mecanismo gov_mask (mascaras por tarea con enrutamiento) y su variante gov_mask_tf5, que elimina la necesidad de conocer la identidad de tarea en test. El enrutamiento se aprende a partir de puntuaciones por tarea (medias de clase, covarianzas, prototipos) y de una regla seleccionada por seed sobre los textos de validacion. Llama.cpp carga el conjunto fusionado pero no aplica los adaptadores, por lo que la inferencia real requiere el codigo PyTorch que engancha los adaptadores en los bloques 36-39. No se ha publicado informacion sobre RLHF/DPO ni sobre datos de preentrenamiento del modelo base.

## Capacidades

- Clasificacion de texto binaria en tres tareas de AG News: World vs Sports, Business vs Sci/Tech y World vs Sci/Tech.
- Inferencia con identidad de tarea explicita (gov_mask): 92,32 % de precision media, olvido 0,00, ultima tarea 93,70 %.
- Enrutamiento sin identidad de tarea (gov_mask_tf5): seleccion automatica de tarea mediante reglas sobre puntuaciones de enrutamiento, 87,49 % de precision media.
- Retencion entre tareas: el olvido medido es de 0,00 en gov_mask y 2,93 en gov_mask_tf5.
- Verificacion de integridad por tarea mediante hashes SHA-256 de las unidades congeladas.
- No se reportan capacidades de generacion abierta, codigo, matematicas, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion de aprendizaje continuo sin olvido: sirve como referencia reproducible de governanzas de mascaras y adaptadores cuello de botella sobre un LLM cuantizado en UD-IQ1_S, con protocolo de tres tareas solapadas y tres seeds certificados.
- Evaluacion de enrutamiento task-free: permite comparar el coste de eliminar la identidad de tarea (caida de 4,8 puntos en precision media) frente a mantenerla, util para disenar sistemas que decidan la tarea a partir del texto de entrada.
- Clasificacion tematica de noticias en pipeline de AG News: con identidad de tarea o enrutamiento tf5 se puede procesar titulares y textos breves en cuatro categorias (World, Sports, Business, Sci/Tech) usando una base GGUF de bajo consumo.
- Auditoria de deriva de parametros congelados: el uso de hashes SHA-256 por tarea y la deriva 0.0000 permiten construir test de regresion para verificar que un adaptador no modifica unidades de tareas anteriores.
- Reproduccion de experimentos con cuantizacion: la comparacion entre numeros de training log y recomputados desde checkpoint (diferencias de 0,5-1,1 puntos) es util para documentar el efecto de batching y padding sobre modelos cuantizados.
- Validacion de librerias de inferencia: permite comprobar que llama.cpp carga el shard fusionado con 1062 tensores (1043 + 19 govmask) pero no aplica los adaptadores, como test de funcionalidad entre GGUF y PyTorch.
- Docencia y divulgacion sobre catastrophic forgetting: con tres tareas y resultados de tres seeds, es material didactico concreto sobre por que el congelamiento de unidades previene el olvido.

## Benchmarks y rendimiento

Resultados publicados en la model card (3 seeds, split de test, 500 textos por clase, precision por clase de AG News):

| Metodo | ACC | FGT | Ultima tarea |
|---|---|---|---|
| gov_mask con identidad de tarea (log de entrenamiento) | 91,96 +- 0,36 | 0,00 | 93,40 +- 0,26 |
| gov_mask con identidad de tarea (recomputado desde checkpoints) | 92,32 +- 0,21 | 0,00 | 93,70 +- 0,35 |
| gov_mask_tf5, sin identidad de tarea (conjunto completo de reglas) | 87,49 +- 1,04 | 2,93 +- 0,71 | 87,90 +- 1,60 |
| Seed 124 (subido; mejor seed de validacion, tf5) | 88,37 | 2,45 | 89,50 |

Notas de la model card: los tres seeds estan certificados (ultima tarea >= 85, FGT <= 10 y hashes de unidades sin cambios). Los numeros recomputados difieren del log de entrenamiento entre 0,5 y 1,1 puntos por tarea, atribuible a batching y padding en modelo cuantizado; los decimales deben tratarse como aproximados. Los datos publicados no incluyen MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el repositorio ocupa 49,2 GB e incluye un shard fusionado de 49 GB, compatible con la base UD-IQ1_S de unsloth.
- GPU recomendadas: no disponibles. El entrenamiento reportado se ejecuto en una A100.
- Cabeza en GPU consumer: no confirmado en la informacion; la cuantizacion UD-IQ1_S indica una intensidad de compresion alta, pero el tamano de shard (49 GB) sugiere que no cabe en GPUs consumer de 24 GB sin streaming de pesos.
- Opciones de despliegue: llama.cpp carga el shard fusionado pero no aplica los adaptadores, por lo que se necesita el codigo PyTorch que los engancha en los bloques 36-39. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte diferencias por batching y padding en modelo cuantizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gov_mask_tf5, seed 124) | 5.275.654 (metadatos Hub) | No disponible | ACC 88,37; FGT 2,45; ultima tarea 89,50 (AG News test) | No disponible | Hugging Face, 0 descargas, 0 likes |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base citado) |
| Alternativas de continual learning sin olvido | No disponible | No disponible | No disponible | No disponible | No aplica |

No se dispone de comparaciones con modelos comparables en la informacion proporcionada. La propia model card senala que los resultados no son comparables con otros estudios sin el mismo protocolo (tres tareas solapadas, scoring por clase, una A100).

## Limitaciones y advertencias

- llama.cpp carga el conjunto fusionado pero no aplica los adaptadores (son no lineales y usan mascaras por tarea); la inferencia real requiere el codigo PyTorch que los engancha en los bloques 36-39.
- Las estadisticas del router tf5 (medias de clase, covarianzas, prototipos) no se guardaron; solo se conservan las puntuaciones de enrutamiento de los 2000 textos de test y la regla elegida por seed sobre validacion.
- Protocolo muy especifico: tres tareas solapadas, scoring basado en clases y una sola A100; no comparable con otros estudios sin el mismo protocolo.
- Las notas decimales son aproximadas: los numeros recomputados difieren del log de entrenamiento entre 0,5 y 1,1 puntos por tarea.
- No se dispone de informacion sobre licencia, idiomas soportados ni longitud de contexto, lo que impide confirmar uso comercial ni cobertura multilingue.
- El modelo es un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Sesgos de AG News (cuatro categorias y noticias en italiano/ingles, segun el dataset de origen) no evaluados en la informacion disponible.
- Riesgo de alucinacion no evaluado: el modelo solo se ha medido en clasificacion binaria, no en generacion abierta.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/DeepSeek-V4.1-Flash-1214-gov-mask-tf5-3task-seed124-gguf
- Modelo base: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
