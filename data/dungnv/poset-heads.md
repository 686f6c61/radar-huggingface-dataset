# dungnv/poset-heads

## Resumen

POSET length predictors es un conjunto de cabezas predictoras de longitud entrenadas para POSET (conformal poset scheduling), un sistema de planificacion para vLLM que estima cuantos tokens va a generar un modelo antes de que empiece a decodificar. Lo desarrolla el usuario dungnv y se publica como un repositorio de artefactos, no como un modelo generativo: cada carpeta contiene los pesos de un MLP que predice la longitud restante de la salida a partir de activaciones internas del modelo servido.

El paquete cubre tres modelos servidos: DeepSeek-R1-Distill-Qwen-14B, Qwen3.5-27B y DeepSeek-R1-Distill-Llama-70B. Para cada uno se incluyen las cabezas de POSET (MLP de dos capas de 512 unidades sobre la activacion de una capa concreta mas cinco caracteristicas de posicion), los radios de conformal prediction por posicion para multiples niveles de alpha, y dos baselines (una cabeza binned de decodificacion y un predictor BERT sobre el prompt).

Su relevancia es practica: la prediccion calibrada de longitud de salida permite a un motor de inferencia como vLLM planificar lotes y prioridades con garantias de cobertura estadistica, reduciendo el desperdicio de capacidad y mejorando el throughput en cargas con alta varianza de longitudes. El repositorio ocupa 90,4 GB, coherente con los checkpoints de activaciones y cabezas para modelos de hasta 70B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas de 512 unidades (cabezas POSET) sobre activaciones de una capa del modelo servido mas 5 caracteristicas de posicion; baselines adicionales: cabeza binned de 20 bins y BERT-base-uncased |
| Parametros totales | no disponible (pesos por cabeza; el repo incluye tres conjuntos de cabezas para tres modelos servidos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica al predictor; los modelos servidos usan max_tokens de 16.384 (r1q14b) y 32.768 (q35_27b, r1l70b) |
| Tipos de cuantizacion | no disponible (los checkpoints son float16 o bfloat16 segun el modelo servido) |
| Idiomas soportados | no disponible (depende del modelo servido; los prompts de entrenamiento son WildChat, LMSYS-Chat y ForeLen) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (dicts de `torch.save`, cargar con `weights_only=False`) y `.npz` para los radios de conformal |

## Arquitectura y entrenamiento

Cada cabeza POSET es un perceptron multicapa de dos capas de 512 unidades que recibe como entrada la activacion de una capa concreta del modelo servido (capa 28 en r1q14b, capa 30 en q35_27b, capa 38 en r1l70b) junto con cinco caracteristicas de posicion, y produce la raiz cuadrada de los tokens restantes de salida. La capa se selecciona mediante un barrido de capas (`layer_sweep.json`). El objetivo es la salida completa restante (razonamiento, etiquetas think y respuesta) a temperatura 0, con posicion 1-based desde el inicio del prompt.

El entrenamiento usa los mismos prompts para las cabezas POSET, las cabezas de trail y los BERT: chat_train y chat_train_wc2, y base_train del split de POSET, con longitudes obtenidas de las generaciones greedy del propio modelo servido. Los radios de conformal se calibran sobre los roles de calibracion separados y la evaluacion se hace sobre los roles de eval. Se distinguen dos grupos de trafico: chat (WildChat y LMSYS-Chat) y base (ForeLen). Los radios se calculan para 19 niveles de alpha en r1q14b y q35_27b (0,05 a 0,95), y cada fichero `.npz` contiene `q_by_pos` y `alpha`.

## Capacidades

- Prediccion de longitud restante de salida (out_len - generado) para el modelo servido, con calibracion por posicion.
- Cobertura estadistica garantizada mediante conformal prediction: radios q(p) por posicion y nivel de alpha.
- Prediccion especifica por grupo de trafico (chat y base) con cabezas separadas.
- Evaluacion por fases: prompt, ultimo token del prompt, razonamiento, respuesta y global.
- Baselines incluidos para comparacion: cabeza binned de decodificacion (20 bins sobre [0, max_tokens]) y predictor BERT con 20 bins de cuantiles de out_len.
- Integracion con vLLM a traves del repositorio POSET (rama `poset-unified`).
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su funcion es exclusivamente la estimacion de longitudes para planificacion.

## Casos de uso

- Planificacion de lotes en vLLM: usar la prediccion de longitud restante para estimar el coste de cada peticion y agrupar solicitudes de duracion similar, reduciendo el desbalanceo de lotes en cargas con alta varianza.
- Control de admision con garantias: aplicar los radios de conformal al nivel de alpha deseado para decidir si una peticion cabe en el presupuesto de tokens disponible con cobertura estadistica conocida.
- Enrutamiento por grupo de trafico: seleccionar la cabeza chat o base segun el origen del prompt (WildChat/LMSYS frente a ForeLen) para mejorar la calibracion.
- Priorizacion en colas multi-tenant: estimar la longitud de salida antes de decodificar para asignar turnos y evitar que peticiones largas monopolicen el motor.
- Investigacion en conformal prediction aplicada a serving: los ficheros de evaluacion por fase y los 19 niveles de alpha permiten reproducir y comparar metodos de calibracion.
- Comparacion de metodos de prediccion de longitud: los baselines binned y BERT incluidos permiten medir la mejora de POSET frente a alternativas en el mismo conjunto de prompts.
- Ajuste de capacidad y SLA: usar las metricas de cobertura, anchura y MAE por token para dimensionar el margen necesario en acuerdos de nivel de servicio.

## Benchmarks y rendimiento

Evaluacion offline a alpha = 0,1 (cobertura objetivo 0,90), segun la model card:

| Modelo servido | Grupo | Fase | Cobertura | Anchura | MAE / token | Spearman |
|---|---|---|---|---|---|---|
| r1q14b | chat | all | 0,889 | 2.436 | 705 | 0,897 |
| r1q14b | chat | ultimo token del prompt | 0,908 | 1.322 | 439 | 0,797 |
| r1q14b | base | all | 0,880 | 6.451 | 1.843 | 0,820 |
| r1q14b | base | ultimo token del prompt | 0,890 | 3.711 | 1.234 | 0,830 |
| q35_27b | chat | all | 0,899 | 4.445 | 1.624 | 0,897 |
| q35_27b | chat | ultimo token del prompt | 0,910 | 4.585 | 1.559 | 0,769 |
| q35_27b | base | all | 0,900 | 7.496 | 2.348 | 0,835 |
| q35_27b | base | ultimo token del prompt | 0,927 | 7.472 | 2.330 | 0,808 |

No se han publicado resultados de benchmarks para r1l70b en la informacion disponible. Las cifras completas por fase estan en `r1q14b/eval_{chat,base}.json` y `q35_27b/eval_{chat,base}.json`. Los radios de r1q14b se recalcularon en CPU para 19 alphas; los 10 alphas anteriores coinciden con el calculo en GPU hasta precision de coma flotante (diferencia maxima de 0,024 tokens).

## Requisitos de hardware

- VRAM para inferencia: minimas para las cabezas (MLP de 2x512), pero la entrada requiere ejecutar el modelo servido para extraer la activacion de la capa correspondiente; el coste dominante es el del modelo servido (14B, 27B o 70B).
- GPU recomendadas: el modelo servido condiciona el hardware; un 70B en bfloat16 requiere multiples aceleradores (A100/H100 de 80 GB en tensor parallel), mientras que un 14B en float16 cabe en una sola A100 de 80 GB o en configuraciones de 2x24 GB.
- Consumer GPU: las cabezas en si caben en cualquier GPU, pero el modelo servido de 14B en float16 no cabe en GPUs de 24 GB sin cuantizacion; los de 27B y 70B no son viables en consumer de forma directa.
- Despliegue: integracion con vLLM a traves del repositorio POSET (rama `poset-unified`); carga de cabezas con `poset.predictor.load_head`; los radios se leen de ficheros `.npz`.
- Latencia y throughput: no disponible. La model card solo reporta precision de prediccion (cobertura, anchura, MAE, Spearman), no ganancias de throughput del motor.

## Comparativa con modelos similares

| Sistema | Enfoque | Modelos cubiertos | Calibracion | Artefactos publicados |
|---|---|---|---|---|
| POSET length predictors | MLP sobre activacion + conformal por posicion | DeepSeek-R1-Distill-Qwen-14B, Qwen3.5-27B, DeepSeek-R1-Distill-Llama-70B | 19 niveles de alpha, por posicion y grupo | Cabezas, radios, evaluacion, baselines |
| Baseline binned (trail) | Cabeza de decodificacion con 20 bins | Los mismos tres modelos servidos | No conformal | Incluido en este repo |
| Baseline BERT | bert-base-uncased con 20 bins de cuantiles | Los mismos tres modelos servidos | No conformal | Incluido en este repo |

No se dispone de datos de terceros sobre otros predictores de longitud comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal no tiene sentido.
- Las predicciones estan ligadas al modelo servido concreto y a la capa seleccionada; no son transferibles entre modelos ni entre versiones.
- La calibracion depende del grupo de trafico: las metricas de chat y base difieren notablemente (anchura de 2.436 frente a 6.451 en r1q14b), por lo que usar la cabeza equivocada degrada la cobertura.
- r1q14b se recogio con max_tokens 16.384 en float16, mientras que los modelos posteriores usan 32.768 y el dtype del checkpoint; mezclar configuraciones invalida la comparacion.
- Los datos de entrenamiento y evaluacion provienen de WildChat, LMSYS-Chat y ForeLen; el comportamiento fuera de esa distribucion de prompts no esta caracterizado.
- La licencia no esta declarada en la informacion disponible: verificar antes de cualquier uso comercial.
- Los checkpoints son dicts de `torch.save` que requieren `weights_only=False`; cargar pesos de origen no verificado con esa opcion implica riesgo de ejecucion de codigo.
- No hay resultados publicados para r1l70b ni datos de latencia o throughput; no se puede afirmar una mejora de rendimiento en produccion sin medirla.
- Riesgo de sesgo y alucinacion: no aplica al predictor en sentido generativo, pero las estimaciones pueden estar sesgadas hacia la distribucion de longitudes de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dungnv/poset-heads
- Dataset de activaciones: https://huggingface.co/datasets/dungnv/poset-activations
- Repositorio POSET (rama `poset-unified`, receta en `PIPELINE.md`): no disponible como URL en la informacion proporcionada
