# atutej/dspark_grug-67b-a2b-datakit-sft-0921_datakit-sft-mix-rlsimilar-nodedup_itw-20261019

## Resumen

dspark_grug-67b-a2b-datakit-sft-0921_datakit-sft-mix-rlsimilar-nodedup_itw-20261019 es un modelo borrador (drafter) de decodificacion especulativa de tipo DSpark, desarrollado por el usuario atutej, que acelera la inferencia del modelo objetivo open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21. No es un modelo de proposito general: es un componente auxiliar que propone bloques de tokens que el modelo grande verifica en paralelo, reduciendo la latencia de generacion sin alterar la distribucion de salida.

El borrador emplea una arquitectura ligera de 3 capas con cabecera Markov de rango 256, tamano de bloque 8 y un vocabulario de borrado reducido a 32.000 tokens. Con 280.416.257 parametros totales y un repo de 0,6 GB en safetensors, su huella es minima frente a los 67B del objetivo. Se entreno desde cero durante una epoca (80.098 pasos, unos 9,7B tokens) con la libreria `speculators` (fork `atutej/speculators`, rama `grug-dspark-gate`), consumiendo estados ocultos de las capas 2, 12, 22 y la final del objetivo, servidos por vLLM a traves de Mooncake.

Su relevancia es practica: los datos de validacion muestran una tasa de aceptacion de 0,6325 y una longitud media aceptada de 4,38 tokens por paso, lo que implica una reduccion sustancial del numero de pasos de decodificacion del modelo grande. El entrenamiento uso seleccion de datos por similitud semantica a los prompts de RL de Snowball, sin deduplicacion, lo que conviene tener en cuenta al interpretar el rendimiento fuera de esa distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DSpark: 3 capas, cabecera Markov de rango 256 (vanilla), cabecera de confianza activada, tamano de bloque 8 |
| Parametros totales | 280.416.257 |
| Parametros activos | no disponible (el drafter no es MoE; el objetivo Grug-67B-A2B si es MoE) |
| Longitud de contexto | Entrenado con longitud de secuencia 32.768 y maximo de 12.288 anclas; contexto de servicio no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere `custom_code`) |
| Vocabulario de borrado | 32.000 tokens (reducido respecto al del objetivo) |
| Modelo objetivo | open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21 |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El drafter es una red de 3 capas que predice bloques de 8 tokens condicionada por los estados ocultos del modelo objetivo en las capas 2, 12, 22 y la capa final. Incorpora una cabecera Markov de rango 256 para modelar dependencias entre posiciones del bloque y una cabecera de confianza que estima la probabilidad de aceptacion de cada token propuesto. El vocabulario de borrado se reduce a 32.000 tokens, lo que abarata el calculo por paso. El entrenamiento es online: vLLM transmite los estados ocultos del objetivo a traves de Mooncake, con longitud de secuencia 32.768, maximo de 12.288 anclas, tasa de aprendizaje 0,0003 con decaimiento lineal a cero y una funcion de perdida combinada `{"ce": 0.1, "tv": 0.9}`.

Los datos son filas de la mezcla SFT de Datakit (203 fuentes, 6.471.159 filas, 45,99B tokens tras recortar a 32.768 tokens) seleccionadas por similitud coseno de su primer turno con los 84.403 prompts de entrenamiento de Nemotron-RL-Ultra-RLVR1-Cleaned-v3, usando embeddings de `google/embeddinggemma-2` en bf16 con truncado a 8.192 tokens. La seleccion toma el top-64 exacto por prompt y recorre rangos hasta un presupuesto de 9,7B tokens empaquetados: 16 rondas completas mas una 17 parcial con subconjunto aleatorio (semilla 0). No hay deduplicacion: se seleccionaron 1.379.901 filas pero solo 411.172 son distintas (70,2% de repeticiones); las filas distintas suman 2,50B de los 9,70B tokens y se seleccionan 3,4 veces de media (mediana 2, percentil 99 de 23, maximo 3.826). La similitud coseno media de la fila mas cercana es 0,942 y baja a 0,900 en el rango 17. El 0,1% final de filas se reserva para validacion, por lo que filas repetidas pueden caer en train y validacion a la vez.

## Capacidades

- Generacion especulativa de tokens: propone bloques de 8 tokens para verificacion paralela por el modelo objetivo, con drafting probabilistico y verificacion estandar.
- Estimacion de confianza por token mediante cabecera dedicada, que permite decidir la longitud efectiva del bloque propuesto.
- Modelado de dependencias intra-bloque mediante cabecera Markov de rango 256.
- No genera texto de forma autonoma: su salida solo tiene sentido acoplada al objetivo Grug-67B-A2B-Datakit-SFT-262K-2026.09.21 y a su `lm_head` y normalizacion final con compuerta.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento por si mismo.
- Capacidades multilingues: no disponible; heredadas del objetivo solo en la medida en que el borrador acierte en su distribucion de entrenamiento.

## Casos de uso

- Servicio de inferencia de baja latencia para el objetivo Grug-67B-A2B: desplegar el drafter junto al modelo grande en vLLM para reducir el numero de pasos de decodificacion. Con una longitud media aceptada de 4,38 tokens por paso, el ahorro en pasos es significativo en cargas interactivas.
- Chat multi-turno con contexto largo: el drafter se entreno con secuencias de 32.768 tokens y 12.288 anclas, por lo que es adecuado para conversaciones y documentos largos donde el objetivo procesa contextos extensos.
- Razonamiento y matematicas estilo RL: la seleccion de datos prioriza prompts de RLVR de Nemotron-RL-Ultra, de modo que el borrador esta afinado para la distribucion de consultas de razonamiento verificable, donde deberia aceptar mas tokens.
- Generacion de codigo asistida: si el objetivo se usa para completar codigo, el drafter acelera la decodificacion en ese dominio siempre que las consultas se parezcan a la mezcla SFT de Datakit; conviene medir la tasa de aceptacion antes de fijar el tamano de bloque.
- Despliegue en nodos GB200 con paralelismo de datos: la configuracion evaluada (TP=1, DP=4, paralelismo de expertos, concurrencia 16) sirve de referencia para replicar el montaje en produccion.
- Evaluacion de tecnicas de decodificacion especulativa: el modelo y sus artefactos de seleccion (`training_data_selection.json`, `training_data_selection_rows.npz`) permiten reproducir el pipeline y comparar estrategias de muestreo de datos para drafters.

## Benchmarks y rendimiento

Resultados de validacion con teacher forcing sobre filas de la distribucion de entrenamiento:

| Metrica | Valor |
|---|---|
| loss_epoch | 0,4068 |
| ce_loss_epoch | 0,6245 |
| tv_loss_epoch | 0,1476 |
| accept_rate_epoch | 0,6325 |
| accept_len_epoch | 4,3802 |
| full_acc_epoch | 0,6515 |
| eal_epoch | 4,6406 |
| confidence_loss_epoch | 0,2115 |
| confidence_abs_error_epoch | 0,1657 |
| confidence_pred_mean_epoch | 0,6325 |
| confidence_cumprod_bias_epoch | -0,0118 |

Precision por posicion dentro del bloque de 8: posicion 0 = 0,8512; posicion 1 = 0,7754; posicion 2 = 0,7113; posicion 3 = 0,6570; posicion 4 = 0,6103; posicion 5 = 0,5707; posicion 6 = 0,5348; posicion 7 = 0,5004.

La model card indica que solo se evaluo el objetivo Dr. Doom (un fine-tune del objetivo 09.21), por lo que estos resultados son transferencia a un objetivo afinado. El servicio se hizo en el fork de vLLM de Marin (`marin-vllm-gpu-20260929-39e62869693c`) sobre un nodo de 4 GPU GB200 (TP=1, DP=4, paralelismo de expertos), concurrencia 16, temperatura 1, 8 tokens borrador y drafting probabilistico con verificacion estandar. No se publican cifras de throughput ni de latencia absoluta.

## Requisitos de hardware

- VRAM para el drafter: 0,6 GB en safetensors; en la practica requiere ademas cargar el objetivo Grug-67B-A2B, que domina el consumo.
- El drafter cabe holgadamente en cualquier GPU consumer; el cuello de botella es el modelo objetivo de 67B.
- Configuracion evaluada: un nodo con 4 GPU GB200, TP=1, DP=4 y paralelismo de expertos, concurrencia 16.
- Despliegue: requiere el fork de vLLM de Marin referenciado en la model card; no hay soporte documentado para llama.cpp, Ollama ni TGI.
- Requiere `custom_code` para cargar los pesos; no es un checkpoint estandar de transformers.
- Latencia y throughput absolutos: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este drafter (atutej) | 280M | Entrenado a 32.768 | Borrador especulativo para Grug-67B-A2B | no disponible | Hugging Face, 24 descargas |
| EAGLE / EAGLE-2 (referencia generica) | Tipicamente cientos de millones | Depende del objetivo | Borrador especulativo | Varía por release | no disponible en la informacion proporcionada |
| Medusa (referencia generica) | Cabeceras adicionales sobre el objetivo | Depende del objetivo | Decodificacion especulativa | Varía por release | no disponible en la informacion proporcionada |

No se dispone de datos comparativos verificados en la informacion proporcionada; las filas de EAGLE y Medusa se incluyen solo como categorias de referencia y sus cifras concretas figuran como no disponibles.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Grug-67B-A2B-Datakit-SFT-262K-2026.09.21 y su `lm_head` y normalizacion final no produce salidas utiles.
- Entrenado contra los estados ocultos del objetivo 09.21; los resultados publicados son transferencia a un fine-tune (Dr. Doom), no al objetivo original.
- Seleccion de datos sin deduplicacion: el 70,2% de las filas son repeticiones y solo 2,50B de los 9,70B tokens son distintos, lo que puede sobreajustar el borrador a un subconjunto estrecho de la distribucion SFT de Datakit.
- Distribucion de entrenamiento sesgada hacia prompts de RLVR de Nemotron-RL-Ultra; la tasa de aceptacion puede caer fuera de ese dominio.
- La validacion usa filas de la misma distribucion y con posible solapamiento entre train y validacion por las repeticiones, por lo que las metricas publicadas son optimistas.
- Licencia no especificada: verificar los terminos antes de cualquier uso comercial, incluida la licencia del modelo base y del dataset de entrenamiento.
- Idiomas soportados no documentados.
- Requiere un fork concreto de vLLM y codigo personalizado, lo que complica el despliegue estandar y la portabilidad.
- Riesgo de alucinacion: no aplica al drafter por si mismo, ya que la verificacion del objetivo filtra los tokens propuestos; el riesgo recae en el modelo grande.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atutej/dspark_grug-67b-a2b-datakit-sft-0921_datakit-sft-mix-rlsimilar-nodedup_itw-20261019
- Modelo objetivo: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21
- Objetivo Dr. Doom evaluado: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21-dr-doom
- Dataset de prompts RL: https://huggingface.co/datasets/open-athena/Nemotron-RL-Ultra-RLVR1-Cleaned-v3-2026-09-30
- Mezcla de datos del objetivo: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21/blob/main/training_data_mix.json
- Mezcla de referencia en Marin: https://github.com/marin-community/marin/blob/82620ad62bbe23b9b12a89d656c24e6f80aff91a/experiments/grug_sft/special_token_1000_mix.json
- Fork de vLLM usado para el servicio: https://github.com/marin-community/vllm/releases/tag/marin-vllm-gpu-20260929-39e62869693c
- Logs de entrenamiento, segmento 1: https://wandb.ai/atutej/marin_speculator/runs/zqrn30f3
- Logs de entrenamiento, segmento 2: https://wandb.ai/atutej/marin_speculator/runs/3n9ot2bv
- Artefactos de seleccion de datos: `training_data_selection.json` y `training_data_selection_rows.npz` en el repositorio del modelo
