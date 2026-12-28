# conmiga1/GPSR-v4-Q6_K

## Resumen

GPSR-v4-Q6_K es una version cuantizada en GGUF (Q6_K) del modelo SKUBA GPSR v4, un ajuste fino sobre Qwen2.5-Coder-3B (3.085.938.688 parametros) desarrollado por el usuario conmiga1. Su proposito concreto es convertir comandos de robot en lenguaje natural a arrays JSON de acciones estructuradas siguiendo el esquema legacy v4 de SKUBA, dentro de un pipeline de robotica llamado GPSR (General Purpose Service Robot).

El modelo no ejecuta tareas fisicas: el reconocimiento de voz, la percepcion, la navegacion y la ejecucion se delegan a componentes separados del robot. El modelo actua exclusivamente como extractor de comandos y planificador de acciones en formato JSON.

Es relevante porque demuestra un caso de uso muy acotado de modelos pequenos (3B) en robotica industrial: transformar instrucciones ambiguas en planes ejecutables validables por esquema. Su licencia (Qwen Research License) restringe el uso comercial sin licencia adicional, y el propio autor advierte que la precision medida en su unica evaluacion disponible es limitada (60% de coincidencia exacta en 20 comandos con 80 llamadas), por lo que no es un sistema listo para produccion sin validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), aproximadamente 3,1B parametros |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF); existe tambien una version 4-bit NF4 mencionada en la evaluacion |
| Idiomas soportados | ingles (en) |
| Licencia | qwen-research (Qwen Research License), uso comercial requiere licencia separada |
| Formato de pesos | GGUF v3 (tamano de archivo 2.538.167.040 bytes, aprox. 2,36 GiB); cuantizacion Q6_K |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-Coder-3B, un transformer decoder-only de la familia Qwen2 con ~3,1B parametros, por lo que hereda la arquitectura y el tokenizador de Qwen2. Sobre esa base se aplico un ajuste fino con adapter QLoRA (identificado como `gpsr-coder3b-multi-v4-qlora/final`) que fue fusionado en el checkpoint `gpsr-coder3b-multi-v4-merged`. El padre inmediato del ajuste es `gpsr-coder3b-multi-v3-merged`.

El autor indica explicitamente que el linaje completo de entrenamiento anterior al modelo base documentado no ha sido verificado de forma independiente, y las meta-datos de ajuste fino (`finetune_meta.json`) registran los nombres del padre y del adapter. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El artefacto final es una conversion a GGUF y cuantizacion Q6_K del checkpoint fusionado, con SHA-256 `5c377988d861c74bc413ae6b0619aa389da452bde35d17296a4745b927d3b877`.

## Capacidades

- Generacion de texto: tarea principal de parsing de comandos.
- Extraccion de estructuras: convierte comandos de robot en arrays JSON de acciones con el esquema legacy v4.
- Parsing multi-accion: produce arrays con multiples acciones y entidades, no solo una accion aislada.
- Soporte de tool calling / function calling: no disponible de forma nativa; la salida se gestiona con un prompt de sistema y validacion por esquema en el integrador.
- Soporte de agentes y multi-step reasoning: parcial; genera secuencias de acciones pero no ejecuta un bucle agentico propio.
- Capacidades multilingues: solo ingles, segun los metadatos (`language: en`).
- Capacidad especial: pensado para consumirse via llama.cpp u otros runtimes compatibles con GGUF; usa decodificacion greedy con `temperature = 0`.
- Salida determinista esperada: array JSON; la integracion de SKUBA selecciona `schema:=legacy_v4` y aplica `parse_actions()` para validar.

## Casos de uso

- Parsing de comandos de robot de servicio: dado un comando en ingles como "How many bottles are on the table?", el modelo devuelve un array JSON de acciones con entidades (objetos, ubicaciones) que un planificador valida antes de ejecutar. Es adecuado porque el modelo esta ajustado especificamente para el esquema legacy v4 de SKUBA.
- Integracion en pipeline de robotica GPSR: el modelo actua como extractor entre el modulo ASR (reconocimiento de voz) y el planificador de tareas del robot, con separacion clara de responsabilidades. Su tamano (3B cuantizado a Q6_K, ~2,36 GiB) permite convivir con otras cargas GPU del robot.
- Evaluacion y benchmarking de extraccion de comandos: el autor publica una evaluacion Docker con 20 comandos etiquetados y cuatro ordenaciones (80 llamadas), lo que permite reproducir y comparar variantes de cuantizacion (Q6_K frente a 4-bit NF4) en tareas de parsing.
- Prototipado rapido en investigacion de robotica: al ser un GGUF que corre en llama.cpp con 8 GB de VRAM, permite montar un entorno de investigacion en hardware consumer (por ejemplo RTX 3070 Laptop) sin infraestructura de servidor.
- Validacion de esquemas antes de ejecucion fisica: el modelo se usa como primer filtro que produce acciones candidatas; un validador de esquema (como `parse_actions()`) rechaza salidas malformadas, y las acciones validadas pasan a un planificador que traduce del esquema legacy v4 al esquema actual del planner.
- Generacion de datos sinteticos de comandos para entrenamiento: dado que el modelo produce planes accionables para un conjunto acotado de comandos, puede usarse como generador de ejemplos etiquetados para ampliar datasets de parsing de comandos de robot, sujeto a revision humana.

## Benchmarks y rendimiento

Evaluacion publicada por el autor (Docker, 18 de diciembre de 2026, RTX 3070 Laptop con 8 GB de VRAM). 20 comandos etiquetados, cada uno en cuatro ordenaciones (orden original + tres barajados con semilla), total 80 llamadas, con una llamada de calentamiento excluida de puntuacion. Las salidas pasaron por el extractor de SKUBA y por `parse_actions()` de `skuba_state`.

| Metrica | v4 Q6_K (llama.cpp) | v4 4-bit NF4 (Transformers) |
|---|---|---|
| Aceptacion por el parser (plan no vacio) | 76/80 (95%) | 85% (unidad no especificada en la model card) |
| Secuencia de acciones esperada coincidente | 56/80 (70%) | no disponible |
| Coincidencia exacta | 48/80 (60%), 12 de 20 comandos | 60% (unidad no especificada) |
| Latencia mediana | 290 ms | 1.258 ms |
| Latencia p95 | 391 ms | 1.553 ms |
| Consistencia entre ordenaciones | 20/20 comandos identicos en las cuatro ordenaciones | no disponible |

Notas del autor: las dos configuraciones usan runtimes y cuantizacion diferentes, por lo que la comparacion no aísla el efecto de la cuantizacion. La evaluacion puntua salidas parseadas, no ejecuta tareas fisicas del robot, no prueba transcripcion de microfono, comportamiento fisico ni operacion concurrente con otras cargas GPU del robot. El conjunto de prueba es pequeno y hay una unica respuesta esperada por comando, por lo que estos resultados no establecen una precision GPSR amplia. Las mediciones de memoria e inferencia del 24 de diciembre corresponden a un despliegue 4-bit de Hugging Face distinto, no a este Q6_K.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 2,36 GiB, por lo que se puede ejecutar con holgura en GPUs de 8 GB; se ha medido en una RTX 3070 Laptop con 8 GB de VRAM.
- GPU recomendadas: no hay una recomendacion oficial; la unica referencia empirica es una RTX 3070 Laptop de 8 GB. Por tamano, cualquier GPU consumer de 8 GB o mas deberia poder cargarlo en llama.cpp.
- Cabe en GPU consumer: si, en GPUs de 8 GB o superiores (RTX 3060/3070/4060/4070/4080/4090, entre otras).
- Opciones de despliegue: llama.cpp (runtime recomendado por el autor para GGUF); existe tambien una variante 4-bit NF4 desplegada con Transformers.
- Latencia y throughput estimados: latencia mediana de 290 ms y p95 de 391 ms en RTX 3070 Laptop con llama.cpp y decodificacion greedy; throughput no disponible.
- Nota de memoria: las mediciones de memoria e inferencia del 24 de diciembre corresponden a un despliegue 4-bit de Hugging Face y no describen este artefacto Q6_K.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos externos de la misma categoria (parsers de comandos de robot). La comparacion interna disponible es entre la propia variante Q6_K y la variante 4-bit NF4 del mismo modelo:

| Modelo | Parametros | Cuantizacion / runtime | Contexto | Coincidencia exacta | Latencia mediana | Licencia |
|---|---|---|---|---|---|---|
| GPSR-v4-Q6_K | ~3,1B | Q6_K, llama.cpp | no disponible | 60% (48/80) | 290 ms | qwen-research |
| GPSR v4 4-bit NF4 | ~3,1B | NF4 4-bit, Transformers | no disponible | 60% | 1.258 ms | qwen-research |
| Qwen2.5-Coder-3B (base) | ~3,1B | safetensors originales | no disponible | no disponible | no disponible | Qwen Research License |

## Limitaciones y advertencias

- Precision limitada: en la unica evaluacion disponible, 60% de coincidencia exacta y 70% de coincidencia de secuencia esperada en 80 llamadas. El modelo puede omitir pasos, introducir restricciones no soportadas o producir salidas malformadas.
- Salida no ejecutable sin validacion: el autor exige validar acciones y entidades generadas antes de ejecutar en el robot, mediante un planificador con validacion de esquema.
- Traduccion potencialmente con perdida: el modelo produce acciones legacy v4, y la integracion de SKUBA las traduce al esquema actual del planner; esa traduccion puede perder informacion y no debe presentarse como salida cruda del modelo.
- Sin soporte multilingue: solo ingles segun los metadatos; comandos en castellano no estan cubiertos.
- Licencia restrictiva: la licencia Qwen Research License permite investigacion y evaluacion y exige una licencia separada para uso comercial. La redistribucion requiere cumplir la licencia, incluyendo atribucion y avisos de modificacion.
- Permisos adicionales no verificados: el autor indica que los permisos adicionales que cubren las contribuciones de ajuste fino de SKUBA y sus datos de entrenamiento no han sido verificados.
- Prompting dependiente de la integracion: el prompt de sistema incluido (`system_prompt.txt`, bajo Apache-2.0) proviene de la constante `LEGACY_V4_PROMPT` de la integracion y no se ha comparado de forma independiente con el script de entrenamiento original, que no esta disponible. La integracion de SKUBA no carga el archivo de prompt del directorio del modelo.
- Determinismo y temperatura: se recomienda decodificacion greedy (`temperature = 0`); con otras configuraciones la calidad del parsing no esta documentada.
- Trazabilidad del entrenamiento incompleta: el linaje completo antes del modelo base documentado no ha sido verificado de forma independiente.
- Alcance de la evaluacion acotado: la evaluacion no ejecuta tareas fisicas, no prueba transcripcion de microfono ni concurrencia con otras cargas GPU del robot, y el conjunto de prueba es pequeno y con una unica respuesta esperada por comando; no demuestra precision GPSR general.
- Riesgo de alucinacion de esquema: al ser un modelo de 3B ajustado para un esquema concreto, puede inventar entidades o acciones fuera del esquema, por lo que la validacion por esquema es imprescindible en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conmiga1/GPSR-v4-Q6_K
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Licencia del modelo base (Qwen Research License): archivo `LICENSE` incluido en el repositorio
- Prompt de sistema: archivo `system_prompt.txt` incluido en el repositorio (licencia Apache-2.0, con atribucion en `NOTICE`)
- Aviso de modificacion: archivo `NOTICE` incluido en el repositorio
- Checkpoint fusionado: `gpsr-coder3b-multi-v4-merged` (nombre citado por el autor; no se proporciona URL)
- Adapter de ajuste fino: `gpsr-coder3b-multi-v4-qlora/final` (nombre citado por el autor; no se proporciona URL)
