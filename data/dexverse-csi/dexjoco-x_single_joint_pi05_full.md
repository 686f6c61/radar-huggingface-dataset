# Dexverse-CSI/DexJoCo-X_single_Joint_pi05_full

## Resumen

DexJoCo-X_single_Joint_pi05_full es una politica robotica de manipulacion diestra desarrollada por Dexverse-CSI, publicada en el Hub el 21 de diciembre de 2026. Corresponde a la celda "Joint" de la tabla principal de Cross-Dex sobre el modelo base pi05, entrenada conjuntamente sobre las 21 celdas de un solo brazo del benchmark DexJoCo-X (7 manos x 3 tareas). El problema que resuelve es el control de manipulacion diestra entre diferentes morfologias de mano (cross-embodiment) sin emplear un espacio latente compartido: la politica actua directamente en el espacio de angulos articulares de cada mano, con los vectores de articulaciones rellenados (padding) hasta una anchura comun.

El modelo se distribuye como checkpoint de politica compatible con LeRobot (`pretrained_model`), junto a `settings.json`, un fichero `CONVENTION.md`, estadisticas de normalizacion y metricas por celda. Los pesos suman 3.616.757.520 parametros (unos 3,6 mil millones) y el repositorio ocupa 43,4 GB, lo que indica pesos en precision alta (safetensors). Se trata de un artefacto de investigacion para evaluacion de transferencia entre manos; no incluye informacion sobre idiomas, licencia ni cuantizaciones, y el autor no ha publicado datos de arquitectura interna del checkpoint mas alla de su base pi05.

Pese a su caracter investigador, resulta relevante porque documenta de forma transparente una curva de entrenamiento completa (pasos 10k, 20k y 30k) y resultados por celda, lo que permite evaluar el coste de la generalizacion entre morfologias y el efecto del tiempo de entrenamiento en un mismo run.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica robotica basada en pi05 (detalles internos no disponibles); cabeza de accion basica de pi05; espacio de acciones en angulos articulares |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors en el formato nativo del checkpoint) |
| Idiomas soportados | no disponible (modelo de politica robotica, no textual conversacional) |
| Licencia | no disponible |
| Formato de pesos | safetensors, en estructura de checkpoint LeRobot (`pretrained_model`) |

## Arquitectura y entrenamiento

La politica hereda la arquitectura pi05 con una cabeza de accion "basica" (una por paso) y sin compartir espacio latente entre manos: las articulaciones de cada mano se representan en su espacio articular nativo y se rellenan a una anchura comun. La entrada incluye "simulator wrist x2" (dos camaras de muneca del simulador). El relleno de articulaciones implica que la politica aprende una correspondencia posicional entre colocaciones de articulaciones, lo que permite reutilizar el mismo modelo para siete manos distintas (espacio de "hand space": ninguno, es decir, la politica actua directamente en el espacio articular).

El entrenamiento conjunto cubre las 21 celdas del benchmark DexJoCo-X de un solo brazo. El autor reporta el checkpoint raiz al paso 30.000 (convencion), con checkpoints intermedios en `step_010000/` y `step_020000/` del mismo run. La tasa de exito escala con el paso de entrenamiento: 27,3% a 10k, 43,6% a 20k y 57,4% a 30k, un incremento de 30,1 puntos porcentuales entre 10k y 30k que indica que el entrenamiento no estaba saturado al cerrar el run. No se informa del numero de tokens o episodios de entrenamiento, de la composicion del dataset ni de si se emplearon tecnicas de RLHF o DPO (en robótica, tipicamente se usan imitacion conductual, aunque el autor no lo confirma).

## Capacidades

- Generacion de acciones articulares para manipulacion diestra en robots de brazo unico: el modelo predice trayectorias en el espacio de angulos de las articulaciones de la mano.
- Control de politica en bucle cerrado con observaciones visuales de dos camaras de muneca del simulador, mas el estado apropiado del robot.
- Transferencia entre morfologias (cross-embodiment): la misma politica es valida para siete configuraciones de mano distintas dentro de DexJoCo-X.
- Ejecucion de tres tipos de tarea del benchmark DexJoCo-X sobre las 21 celdas (combinaciones mano x tarea).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: no disponible.
- Capacidad especial: representacion de manipulacion diestra con espacio articular directo y padding comun, sin espacio latente compartido.

## Casos de uso

- Evaluacion comparativa de politicas cross-embodiment: el checkpoint sirve como referencia "Joint" sobre pi05 para medir hasta que punto el espacio articular directo generaliza entre siete manos, comparando la tasa de exito por celda frente a variantes con espacio latente.
- Investigacion en aprendizaje por imitacion multisistema: al entrenarse sobre 21 celdas de un mismo dominio, permite analizar el efecto de heterogeneidad (morfologias) y de tareas (tres) sobre el rendimiento de una politica pi05 con cabeza de accion basica.
- Reentrenamiento o fine-tuning sobre un robot concreto: las estadisticas de normalizacion del conjunto de entrenamiento (`normalization/`) y el fichero de convenciones (`CONVENTION.md`) permiten adaptar el modelo a una mano especifica partiendo del checkpoint al paso 30.000.
- Control en simulacion de manipulacion diestra: el uso de dos camaras de muneca del simulador hace del checkpoint un candidato para probar politicas de agarre y manipulacion de objetos en entornos simulados antes de llevarlas a hardware.
- Analisis de curvas de entrenamiento: los checkpoints de 10k y 20k, con sus tasas de exito reportadas, permiten estudiar escalado temporal de la politica en tasks de manipulacion diestra sin repetir el entrenamiento.
- Referencia para bases de datos de politicas roboticas: el tuneado sobre pi05 lo hace intercambiable con otros checkpoints del mismo backbone, de modo que facilita diseno de interfaces de evaluacion comunes en bancos de politicas.
- Estudio de representacion de articulaciones: la combinacion de angulos nativos mas padding ofrece una linea base sencilla para contrastar disenos mas elaborados (espacios latentes compartidos) en tareas de transferencia de mano.

## Benchmarks y rendimiento

El autor reporta tasas de exito (50 episodios por celda, una ronda) unicamente sobre el protocolo de evaluacion propio. No se comparan modelos externos, por lo que la tabla recoge estos resultados sin contraparte.

| Benchmark | Tasa de exito |
|---|---|
| DexJoCo-X single, 21 celdas (checkpoint 30k) | 603/1050 (57,4%) |
| Mismo run, checkpoint intermedio 10k | 287/1050 (27,3%) |
| Mismo run, checkpoint intermedio 20k | 458/1050 (43,6%) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible; no son aplicables a un modelo de politica robotica. Los resultados por celda estan depositados en `eval/metrics.json`, pero sus cifras granular no constan en la informacion proporcionada. No hay datos de varianza entre rondas ni intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.616.757.520 parametros, en precision bf16/fp16 el peso ronda 7,2 GB; en fp32, 14,5 GB. A ellos se suman las activaciones de la cabeza de accion y el procesamiento de dos imagenes de camara de muneca por paso; no se ha publicado cifra oficial.
- GPU recomendadas: no disponible como recomendacion oficial. Por tamano, caben en una A100 40 GB, H100 80 GB o L40S sin problemas; una RTX 4090 (24 GB) es suficiente en bf16/fp16.
- Cabe en GPU consumer: si, en tarjetas con al menos 12-16 GB de VRAM en bf16/fp16, todo ello condicionado a la memoria real del pipeline de vision y de LeRobot, que no se cuantifica en la informacion disponible.
- Opciones de despliegue: el checkpoint se distribuye como `pretrained_model` para LeRobot; el autor no documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de politica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card indica que este checkpoint es la celda "Joint" sobre pi05 de la tabla principal de Cross-Dex, dentro del benchmark DexJoCo-X, pero no enumera las otras celdas ni sus resultados. La comparativa se limita, por tanto, a las condiciones del propio experimento, sin datos de modelos rivales.

| Aspecto | DexJoCo-X_single_Joint_pi05_full | Alternativas |
|---|---|---|
| Modelo base | pi05 (cabeza de accion basica) | Otras variantes de Cross-Dex no disponibles en la informacion |
| Espacio de accion | Articulas de la mano, padding comun, sin espacio latente | Otras celdas de la tabla cross-Dex no disponibles |
| Cobertura de entrenamiento | 21 celdas (7 manos x 3 tareas) de un brazo | No disponible |
| Tasa de exito | 57,4% (603/1050) a 30k | No disponible |
| Licencia | no disponible | no disponible |
| Parámetros | 3.616.757.520 | No disponible |

No se disponen de modelos comparables con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Diferido en el espacio de articulaciones: cada mano tiene un numero de articulaciones distinto, y el padding a una anchura comun introduce posiciones no usadas. El rendimiento puede degradarse en manos con conteos de articulaciones muy alejadas de la anchura del padding, y la convencion de orden posicional no es una invariancia real entre morfologias.
- Rendimiento moderado: el 57,4% de exito sobre 50 episodios por celda y una sola ronda deja un margen amplio de error y una estimacion de exito por celda con alta incertidumbre estadistica. Los checkpoints de 10k (27,3%) y 20k (43,6%) muestran que el modelo heredado de 30k no es un optimum estacionario; cualquier uso debe fijar explicitamente el checkpoint.
- Validacion solo en simulacion: las observaciones proceden de camaras de muneca del simulador ("simulator wrist x2"), de modo que no hay garantia de transferencia a hardware real ni de robustez frente a ruido de sensor o cambios de iluminacion.
- Sesgos y alucinaciones: no se han documentado sesgos para este artefacto. El termino "alucinacion" no es aplicable en sentido textual; en politica robotica, el equivalente es la generacion de acciones no seguras o no fisicamente posibles, cuyo riesgo no se ha evaluado.
- Idiomas y texto: no aplican; el modelo no maneja lenguaje natural.
- Licencia no disponible: el repositorio no indica licencia, por lo que no se puede asumir uso comercial ni redistribucion. En produccion, esto es bloqueante.
- Reproducibilidad: falta informacion sobre numero de episodios, hiperparametros, seeds y composicion de datos. Las metricas se han generado con una sola ronda de 50 episodios, lo que limita la comparacion frente a otras celdas.
- Documentacion de convenciones: `CONVENTION.md` y `settings.json` existen en el repositorio, pero su contenido no se ha proporcionado; es obligatorio leerlos antes de ejecutar el checkpoint para respetar la escala de muneca y la normalizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_Joint_pi05_full
- Modelo base pi05: no disponible en la informacion proporcionada; sin enlace.
- Paper de Cross-Dex: no disponible en la informacion proporcionada.
- Benchmark DexJoCo-X: no disponible (sin enlace publicado en la informacion proporcionada).
- Repositorio LeRobot: no disponible en la informacion proporcionada.
- Demos o blogs: no disponibles.
