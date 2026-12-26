# anatolicvs/so101-wordgoal-rllib-appo

## Resumen

`so101-wordgoal-rllib-appo` es una politica de control por refuerzo (state policy) entrenada para la tarea `SO101PickCube` de MuJoCo Playground sobre el brazo robotico SO-101. El modelo recibe una observacion vectorial de 26 valores float32 (posiciones y velocidades articulares, posicion relativa pinza-cubo, posicion relativa cubo-objetivo, ultima accion y un one-hot de 2 dimensiones que indica el objetivo verbal `left` o `right`) y devuelve 6 offsets de posicion articular como accion.

Lo desarrolla el autor independiente `anatolicvs` como material didactico dentro del repositorio `intelligentmachinevision`, en la carpeta `reinforcement_learning/rllib/`. El interes radica en que demuestra el entrenamiento con APPO de Ray RLlib 2.61.0 (nueva API stack) sobre MuJoCo en CPU, con 59 env runners y 2 learners, hasta 83 millones de pasos de entorno en 82 minutos, y lo empaqueta como un unico fichero ONNX de muy bajo coste de inferencia (43 microsegundos por paso en CPU con un hilo).

Es relevante como ejemplo reproducible de RL distribuido para robotica en simulacion y como referencia de exportacion ONNX verificada frente a PyTorch, no como un modelo de lenguaje ni como un modelo de vision-lenguaje-accion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP [512, 256, 128] con activacion ELU, salida = media de la politica gaussiana (sin muestreo); normalizacion MeanStdFilter embebida en el grafo ONNX |
| Parametros totales | no disponible (la model card no publica el recuento; el repo pesa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observacion fija de 26 float32 por paso |
| Tipos de cuantizacion | no disponible (se distribuye en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible como modelo de lenguaje; la "orden" se codifica como one-hot de 2 clases (`left`, `right`) |
| Licencia | Apache-2.0 (pesos y codigo); simulador y modelo del robot tambien Apache-2.0 |
| Formato de pesos | ONNX (opset 17) y safetensors (incluye `mean` y `std` del filtro) |

## Arquitectura y entrenamiento

Politica estado-accion implementada como perceptron multicapa de tres capas ocultas [512, 256, 128] con activacion ELU. En inferencia se usa la media de la distribucion gaussiana, sin muestreo estocastico. La normalizacion de observaciones se aplica dentro del propio grafo ONNX como `clip((obs - mean) / (std + 1e-8), -10.0, 10.0)`, con el estado del `MeanStdFilter` de RLlib capturado tras 1 225 004 observaciones. La accion son 6 offsets de posicion articular, recortados a +-15.0, coherentes con la tarea de Playground.

El entrenamiento se realizo con Ray RLlib 2.61.0 (nueva API stack) y el algoritmo APPO, con 59 env runners y 2 learners (1 GPU cada uno), sobre MuJoCo en CPU mediante el paso torch de MuJoCo Playground y el modelo `robotstudio_so101` de Menagerie. La semilla 1 acumulo 83 millones de pasos de entorno en 82 minutos, interrumpiendo el trabajo antes de su limite temporal. El checkpoint publicado es el posterior a la iteracion 660, elegido por la mayor tasa de exito en entrenamiento (95 % en las ultimas 200 episodios). No hay RLHF ni DPO: es RL puro de politica sobre simulador. La verificacion de exportacion arroja un error absoluto maximo de 6.68e-06 entre ONNX Runtime y PyTorch sobre 4096 observaciones aleatorias, y 5.72e-06 sobre 600 observaciones de 2 episodios SO-101.

## Capacidades

- Control robotico de pick-and-place en simulacion para el brazo SO-101 en la tarea `SO101PickCube`.
- Condicionamiento por objetivo simbolico: la politica distingue entre colocar el cubo en `left` o en `right` mediante un one-hot de 2 entradas.
- Politica determinista en inferencia (media gaussiana) con salida continua de 6 dimensiones.
- Inferencia muy rapida en CPU: 0.043 ms de mediana y 0.053 ms de p99 por paso con batch 1 y un hilo.
- Exportacion ONNX autocontenida con normalizacion incluida, lo que simplifica el despliegue sin dependencias de RLlib.
- No soporta tool calling, ni function calling, ni razonamiento multi-paso, ni capacidades multilingues, ni vision, ni audio.

## Casos de uso

- Banco de pruebas de siguientes pasos en robotica simulada: se puede cargar `policy.onnx` en ONNX Runtime y ejecutarlo en bucle cerrado dentro de MuJoCo Playground para estudiar su tasa de exito y su sensibilidad a perturbaciones, con el coste de inferencia como variable controlada.
- Docencia de RL distribuido con RLlib: el flujo completo (APPO con N runners, checkpoint, export ONNX, verificacion numerica) sirve como plantilla reproducible para ensenar la nueva API stack de RLlib 2.61.0.
- Comparacion de algoritmos y presupuestos de computo: al enfrentar esta politica entrenada en CPU con el experto PPO de `rsl_rl` entrenado en GPU sobre los mismos episodios, se obtiene una referencia cuantitativa para decidir si la inversion en GPU compensa en este tipo de tarea.
- Integracion en pipelines de evaluacion automatizada: el bajo coste por paso permite barrer cientos de episodios y semillas en CI sin GPU, registrando tasas de exito e intervalos de Wilson.
- Punto de partida para transferencia sim-a-real: la politica puede usarse como inicializacion para ajuste fino o para disenar la capa de percepcion (detector de cubo) necesaria antes de llevarla a un brazo SO-101 fisico.
- Componente de politicas jerarquicas: la interfaz de objetivo one-hot permite anadir un modulo de alto nivel (por ejemplo, un modulo de planificacion o un parser de ordenes) que seleccione `left`/`right` y delegue el control motor en esta politica.
- Prototipado de agentes embebidos: el modelo ONNX de regimen de decenas de microsegundos cabe en un presupuesto de control de bucle industrial sin requerir acelerador.

## Benchmarks y rendimiento

Protocolo: plan de evaluacion del repositorio con semilla 10000, 20 episodios por objetivo, 300 pasos de control (6 s), exito si el centro del cubo termina a menos de 5 cm del objetivo nombrado.

| Politica | Exito semilla 10000 | Wilson 95 % | Detalle por objetivo |
|---|---|---|---|
| RLlib APPO, ONNX Runtime (este repo) | 40/40 | [0.91, 1.00] | left 20/20, right 20/20 |
| RLlib APPO, checkpoint PyTorch | 40/40 | [0.91, 1.00] | left 20/20, right 20/20 |
| rsl_rl PPO expert de Playground | 39/40 | [0.87, 1.00] | left 20/20, right 19/20 |

Episodios nuevos tras la seleccion del checkpoint, con semilla 20000 y 50 episodios por objetivo:

| Politica | Exito semilla 20000 | Wilson 95 % | Detalle por objetivo |
|---|---|---|---|
| RLlib APPO, ONNX Runtime (este repo) | 98/100 | [0.93, 0.99] | left 50/50, right 48/50 |
| rsl_rl PPO expert de Playground | 100/100 | [0.96, 1.00] | left 50/50, right 50/50 |

| Verificacion de exportacion | Valor |
|---|---|
| Error absoluto maximo ONNX Runtime vs PyTorch, 4096 obs. aleatorias | 6.68e-06 |
| Error absoluto maximo ONNX Runtime vs PyTorch, 600 obs. de 2 episodios | 5.72e-06 |
| Latencia batch 1, ONNX Runtime 1.32.0, 1 hilo AMD EPYC 7402 (mediana / p99) | 0.043 ms / 0.053 ms |
| Latencia batch 1, PyTorch 2.15.0, mismo hilo (mediana / p99) | 0.137 ms / 0.152 ms |

## Requisitos de hardware

- Inferencia en CPU: sin GPU, sin VRAM apreciable; el fichero ONNX es de tamano minimo (el repo completo marca 0.0 GB).
- GPU recomendadas: ninguna necesaria. Cualquier GPU consumer (integrada o dedicada) es sobrada, y el cuello de botella sera el simulador, no la politica.
- Cabe en cualquier consumer GPU y tambien en CPU de un solo hilo: 0.043 ms por paso con ONNX Runtime 1.32.0 y un hilo de AMD EPYC 7402.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`) es la via documentada; PyTorch con `policy.safetensors` como alternativa. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 0.043 ms por paso a batch 1 en CPU; con 300 pasos por episodio el coste de politica por episodio es del orden de decenas de milisegundos, dominado por el paso de MuJoCo. El entrenamiento documentado uso 59 env runners y 2 learners con 1 GPU cada uno para alcanzar 83 M de pasos en 82 minutos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observacion | Exito (semilla 20000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `so101-wordgoal-rllib-appo` (este) | Politica RL APPO, MLP | no disponible | 26 float32 fijos | 98/100 | Apache-2.0 | ONNX + safetensors en HF y Kaggle |
| `rsl_rl` PPO expert de MuJoCo Playground | Politica RL PPO, entrenada en GPU | no disponible | misma tarea | 100/100 | Apache-2.0 (segun model card) | En Playground, no en este repo |
| `anatolicvs/so101-pickcube-ppo` | Politica RL pick-cube | no disponible | misma tarea, sin objetivo verbal | no disponible | no disponible | HF |
| `anatolicvs/so101-nemotron-vla-grpo` | Cabezas de accion tras entrenamiento con recompensa | no disponible | VLA / multimodal | no disponible | no disponible | HF |

No se dispone de datos publicados en la informacion proporcionada para comparar parametros, contexto o rendimiento de los modelos hermanos.

## Limitaciones y advertencias

- Solo simulacion: la politica no se ha probado en un brazo SO-101 real.
- La observacion requiere la posicion del cubo desde el simulador; en un robot fisico hace falta un detector de cubo que alimente esos valores.
- Solo dos semillas de entrenamiento (0 y 1); esta politica es de la semilla 1. La exportacion ONNX de la semilla 0 (APPO, iteracion 1260) obtuvo 35/40 en la primera tabla y 96/100 en los episodios nuevos.
- Sesgo de seleccion: la politica publicada es la mejor entre varios candidatos evaluados sobre los episodios de la semilla 10000 (final y checkpoint elegido de APPO y PPO en cada semilla), por lo que la tabla de 40/40 es optimista para este modelo. La tabla de semilla 20000 no tiene esa seleccion.
- Los intervalos de Wilson cubren los episodios de evaluacion, no las semillas de entrenamiento.
- Tarea muy acotada: unicamente pick-and-place de un cubo con dos objetivos discretos (`left`, `right`); no generaliza a otras tareas, objetos, geometrias de pinza ni a objetivos expresados en lenguaje libre.
- No es un modelo de lenguaje: no genera texto, no admite instrucciones en lenguaje natural ni tool calling.
- Licencia Apache-2.0 permisiva para uso comercial, pero el simulador y el modelo del robot tienen su propia licencia que conviene revisar por separado antes de redistribuir.
- El fallo documentado en la semilla 20000 (2 de 50 episodios fallidos en `right`) sugiere una fiabilidad ligeramente inferior al experto PPO en el objetivo `right`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/so101-wordgoal-rllib-appo
- Mismos ficheros en Kaggle: https://www.kaggle.com/models/aytacozkan/so101-wordgoal-rllib-appo
- Leccion y codigo (repositorio `intelligentmachinevision`, carpeta `reinforcement_learning/rllib/`): https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/rllib
- Notebook para ejecutar en Colab: https://colab.research.google.com/github/anatolicvs/intelligentmachinevision/blob/main/reinforcement_learning/rllib/kaggle/rllib_appo_so101.ipynb
- Comparativa relacionada: https://huggingface.co/anatolicvs/so101-pickcube-ppo
- Comparativa relacionada: https://huggingface.co/anatolicvs/so101-nemotron-vla-grpo
