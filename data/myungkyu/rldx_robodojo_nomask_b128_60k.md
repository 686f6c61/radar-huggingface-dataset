# Myungkyu/rldx_robodojo_nomask_b128_60k

## Resumen

rldx_robodojo_nomask_b128_60k es un ajuste fino (fine-tuning) del modelo base RLWRLD/RLDX-1-PT, un modelo de vision-lenguaje-accion (VLA) orientado a robotica. Lo desarrolla el usuario Myungkyu y se publica como baseline "vanilla" para el benchmark RoboDojo, un entorno de simulacion con tareas de manipulacion robotica. El modelo toma imagenes de tres camaras (cabeza y dos munecas), un estado articular de 14 dimensiones y una instruccion de tarea en lenguaje natural, y produce 14 objetivos de articulacion absolutos.

El interes de esta ficha es acotado: no es un modelo de proposito general, sino un checkpoint de investigacion que sirve como referencia reproducible para experimentos de co-entrenamiento en simulacion. Su relevancia radica en que documenta una configuracion concreta (sin enmascaramiento de ruido en la dimension de accion y con dropout de estado de 0,5) sobre 35 tareas y 100 episodios por tarea, con exportacion oficial de LeRobot y un robot dual ARX X5.

Con 6.912.896.320 parametros y un repositorio de 13,8 GB en safetensors, el modelo se distribuye unicamente como pesos finales, sin estado del optimizador. La model card es muy escueta y no incluye informacion sobre licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (modelo vision-lenguaje-accion, VLA); video length 4 / stride 2, tres vistas de camara, horizonte de accion 50 |
| Parametros totales | 6.912.896.320 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | imagenes de cabeza y munecas izquierda/derecha, estado articular de 14 dimensiones, instruccion de tarea |
| Salidas | 14 objetivos de articulacion absolutos |
| Dataset de entrenamiento | RoboDojo-Benchmark/RoboDojo (35 tareas x 100 episodios) |
| Modelo base | RLWRLD/RLDX-1-PT |
| Repositorio | 13,8 GB |

## Arquitectura y entrenamiento

El modelo parte de RLWRLD/RLDX-1-PT, un backbone VLA que procesa secuencias de video con longitud 4 y stride 2, tres vistas de camara simultaneas y un horizonte de accion de 50 pasos. El ajuste fino se realizo sobre el conjunto RoboDojo en configuracion de co-entrenamiento en simulacion, con 35 tareas y 100 episodios por tarea, sobre un robot dual ARX X5 y con exportacion oficial de LeRobot.

La innovacion documentada en esta variante es la ausencia de enmascaramiento de ruido en la dimension de accion (action_noise_mask_dim=0), combinada con un dropout de estado de 0,5. El entrenamiento uso un batch de optimizador de 128 durante 60.000 pasos, y se publica el checkpoint final sin el estado del optimizador. El codigo de referencia corresponde al repositorio RLWRLD/RLDX en el commit myungkyu/jitter-patch 21f674b4. No se detalla la composicion del dataset mas alla del benchmark, ni si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Control robotico de manipulacion: genera objetivos de articulacion absolutos de 14 dimensiones para un robot dual ARX X5.
- Percepcion multivista: consume imagenes de camara de cabeza y de ambas munecas de forma conjunta.
- Condicionamiento por lenguaje: interpreta una instruccion de tarea en lenguaje natural para guiar la politica.
- Prediccion de secuencias de accion con horizonte de 50 pasos y contexto de video de longitud 4 con stride 2.
- Integracion con el ecosistema LeRobot mediante exportacion oficial.
- Evaluacion en el benchmark RoboDojo como baseline de referencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision general, audio, modo thinking): no disponible; la vision esta limitada a la percepcion robotica descrita.

## Casos de uso

- Baseline de referencia en RoboDojo: sirve para comparar nuevas variantes de ajuste fino (por ejemplo, con enmascaramiento de ruido o sin dropout de estado) contra una configuracion fija y reproducible.
- Reproduccion de experimentos de co-entrenamiento en simulacion: permite replicar el setup de 35 tareas x 100 episodios con el robot ARX X5 y validar resultados de forma consistente.
- Estudio del efecto del dropout de estado: al fijar state dropout 0,5, se puede aislar su impacto en la robustez de la politica frente a estados imperfectos.
- Investigacion sobre enmascaramiento de ruido en acciones: la configuracion action_noise_mask_dim=0 permite analizar como afecta la ausencia de este enmascaramiento al aprendizaje de trayectorias.
- Transferencia a manipulacion bimanual: el modelo aprende objetivos para dos brazos con 14 dimensiones, util como punto de partida para tareas que requieran coordinacion entre efectores.
- Integracion en pipelines LeRobot: al usar el formato oficial de exportacion, puede incorporarse a flujos de evaluacion y despliegue existentes en ese ecosistema.
- Punto de partida para ajustes posteriores: al ser un fine-tuning sobre RLDX-1-PT, puede servir como inicializacion para dominios roboticos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 6,9 mil millones de parametros en precision completa (fp32) requeriria del orden de 27,6 GB solo para pesos; en fp16/bf16, unos 13,8 GB, y en cuantizacion de 8 bits, unos 6,9 GB. Estas cifras son estimaciones por tamano y no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, una GPU con 24 GB o mas (por ejemplo, RTX 4090, A100 40 GB, H100) seria el rango habitual para inferencia en precision reducida, pero no hay validacion publicada para este checkpoint.
- Cabe en GPU de consumo: probablemente en tarjetas de 24 GB en bf16/fp16 segun la estimacion anterior, aunque no esta verificado ni se documentan requisitos de memoria adicionales para las tres vistas de camara y el procesamiento de video.
- Opciones de despliegue: no disponible. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al tratarse de un modelo VLA con entradas de imagen y estado, el despliegue previsible pasaria por el codigo de RLWRLD/RLDX y el ecosistema LeRobot.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_robodojo_nomask_b128_60k | 6.912.896.320 | no disponible | VLA robotico (RoboDojo, ARX X5) | no disponible | Hugging Face |
| RLWRLD/RLDX-1-PT | no disponible | no disponible | VLA base | no disponible | Hugging Face (modelo base) |
| Otros baselines de RoboDojo | no disponible | no disponible | VLA robotico | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: solo genera objetivos de articulacion para el robot dual ARX X5 en el entorno RoboDojo; no es un modelo de texto, codigo ni vision general.
- Entrenado en simulacion: el comportamiento en robots fisicos no esta validado en la informacion disponible, y la brecha sim-a-real puede ser significativa.
- Dataset acotado: 35 tareas y 100 episodios por tarea limitan la generalizacion a tareas fuera de esa distribucion.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier uso en produccion.
- Idiomas no disponibles: no se especifica que lenguas aceptan las instrucciones de tarea.
- Sin estado del optimizador: el checkpoint final no permite reanudar el entrenamiento de forma exacta.
- Riesgo de sobreajuste al benchmark: al ser un baseline "vanilla" para RoboDojo, su rendimiento fuera de ese conjunto no esta documentado.
- Sin datos de sesgos, alucinacion o robustez: la model card no incluye evaluaciones de seguridad ni de comportamiento fuera de distribucion.
- Dependencia de codigo externo: requiere el repositorio RLWRLD/RLDX en un commit concreto (myungkyu/jitter-patch 21f674b4) para reproducir la configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx_robodojo_nomask_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Repositorio de codigo RLWRLD/RLDX (commit myungkyu/jitter-patch 21f674b4): no disponible como URL directa en la informacion proporcionada
- Dataset RoboDojo-Benchmark/RoboDojo: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
- Paper, blog o demo: no disponible
