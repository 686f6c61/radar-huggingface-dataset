# jiajinda/pear-adaptive-rl-checkpoints

## Resumen

`jiajinda/pear-adaptive-rl-checkpoints` es un repositorio de checkpoints de adaptadores LoRA resultantes de una serie de experimentos de aprendizaje por refuerzo (RL) sobre el modelo base `mit-han-lab/Qwen3.8-27B-PEAR`, un modelo de 27.000 millones de parametros orientado a tareas de robotica y razonamiento con imagenes. El autor, `jiajinda`, lo publica como copia de seguridad de sus propios experimentos, con 23 carpetas de adaptadores correspondientes a distintas variantes de entrenamiento (metodos 1 y 2, controles, entrenamiento supervisado y ramas de exploracion).

Los adaptadores se han entrenado con LoRA de rango 64 y alpha 128 en precision float32 y no incluyen los pesos base: es necesario descargar el modelo `mit-han-lab/Qwen3.8-27B-PEAR` por separado. El objetivo de los experimentos es reducir el tiempo de ejecucion de episodios robotizados (evaluados sobre los entornos `libero_spatial` y las cuatro suites de LIBERO) manteniendo la tasa de exito, mediante tecnicas de RL adaptativo con ramas de parada/continuacion, borradores en movimiento del brazo y creditos temporales.

Es relevante ahora porque documenta, con cifras concretas de exito y tiempo por checkpoint y con hashes SHA-256 por carpeta, una linea de investigacion reciente sobre RL aplicado a modelos de lenguaje con vision para control robotico, un area donde la mayoria de los repositorios publicos no ofrecen trazabilidad de cada paso de entrenamiento. El repositorio ocupa 61,6 GB y tiene licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelo base transformer con vision; arquitectura exacta del base no disponible |
| Parametros totales | No disponible para los adaptadores; el modelo base es de 27.000 millones de parametros (indicado en el nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se almacenan en float32 con rango 64 y alpha 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT; sin pesos base) |

Metadatos adicionales del repositorio: biblioteca `peft`, tamano 61,6 GB, creado el 2026-12-23 y actualizado el 2026-12-29, 0 descargas y 0 likes, region `us`.

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA de rango 64 y alpha 128 en float32 entrenados sobre `mit-han-lab/Qwen3.8-27B-PEAR`. No se incluyen los pesos base ni los estados del optimizador. Los adaptadores corresponden a varios metodos de RL y a controles:

- **Metodo 1**: grupos que arrancan en mitad de un episodio (`run2`, `control`), y en todas las 40 tareas (`full40`, `full40_long`). Incluye ramas de parada o continuacion con distintos pesos (200 y 5) y credito temporal proporcional al exito del grupo.
- **Metodo 2**: borradores generados mientras el brazo se mueve, con dos variantes: `revise` (siempre mirar y corregir el borrador con fotogramas nuevos) y `ready10` (READY/LOOK: actuar sobre el borrador o mirar y volver a pensar).
- **Entrenamiento supervisado**: checkpoints `teach10` y `teach11`, con respuestas y borradores generados por el modelo o por `teach6`.
- **Controles sin borradores**: `more`, con 12 pasos adicionales y optimizador nuevo partiendo de `run2/step12`.

Las evaluaciones citadas usan estados retenidos de `libero_spatial` (58 estados por defecto, una o dos intentos por estado) y, en las ramas `full40`, 180 o 200 estados de las cuatro suites LIBERO. Los resultados comparan tiempos de resolucion frente a PEAR original y tasas de exito, con rangos de confianza del 95 % en algunos casos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento integrados en un modelo con vision, orientado a tareas robotizadas.
- Control de episodios de manipulacion: los adaptadores modifican el comportamiento del modelo base para decidir cuando detener o continuar una tarea.
- Borradores anticipados mientras el brazo robotico se desplaza, con correccion posterior mediante fotogramas nuevos en las variantes `revise`.
- Seleccion de acciones en modo READY/LOOK en la variante `ready10`.
- Evaluacion en las cuatro suites de LIBERO y en `libero_spatial`.
- No se documenta soporte de tool calling, function calling, agentes multietapa, capacidades multilingues ni modo de razonamiento extendido de forma explicita en la informacion disponible.

## Casos de uso

- **Investigacion en RL para robotica**: reproducir o extender los experimentos de PEAR adaptativo cargando cada carpeta de adaptador sobre `mit-han-lab/Qwen3.8-27B-PEAR` y evaluando sobre LIBERO con la misma configuracion de estados retenidos.
- **Reduccion de latencia en politicas de control**: la variante `run2/step12` logra un 47 % menos de tiempo que PEAR original (32,3 s frente a 17,0 s) con exito 55/58, adecuada para escenarios donde el tiempo por episodio es el cuello de botella.
- **Planificacion con borradores anticipados**: `revise/step06` genera tokens mientras el brazo se mueve, con 15,2 s frente a 16,3 s y exito 53/58, util en tareas donde el coste de computo durante el desplazamiento no penaliza el tiempo total.
- **Estudio de compromiso exito-tiempo**: `full40/step48` supera ligeramente al original en exito (121 frente a 120 sobre 180 estados) con 23,3 s frente a 38,3 s en los 101 estados resueltos por ambos, util para analizar curvas de compromiso en RL.
- **Entrenamiento supervisado de borradores**: las ramas `teach10` y `teach11` permiten estudiar como el modelo aprende borradores cortos (mediana de 26 tokens) a partir de ejemplos generados por el propio modelo, relevante para destilacion y arranque en frio de RL.
- **Ablaciones controladas**: los checkpoints `control`, `more` y `nest` ofrecen puntos de comparacion para aislar el efecto de las ramas de parada/continuacion, los borradores y los optimizadores, utiles en articulos y revisiones metodologicas.

## Benchmarks y rendimiento

Los resultados de la model card se refieren a entrenamiento y evaluacion en robotica, no a benchmarks de lenguaje (MMLU, HumanEval, GSM8K no disponibles). La tabla siguiente resume las cifras publicadas.

| Carpeta | Metodo o variante | Resultado | Referencia |
|---|---|---|---|
| `run2/step06` | Metodo 1, grupos en mitad de episodio | 36 % mas rapido; exito 52/58 (original 55/58) | RT-33 |
| `run2/step12` | Metodo 1, grupos en mitad de episodio | 47 % mas rapido (32,3 s a 17,0 s); exito 55/58 | RT-33 |
| `control/step06` | Control, todos los grupos desde el inicio | 36 % mas rapido; exito 53/58 (original 55/58) | RT-33 |
| `control/step12` | Control, todos los grupos desde el inicio | 50 % mas rapido (30,6 s a 15,4 s); exito 53/58 | RT-33 |
| `a19/step12` | Ramas parada/continuacion, peso 200 | 13 % mas rapido (rango 95 % incluye cero); exito 53/58 | RT-36 |
| `a19b/step12` | Ramas parada/continuacion, peso 5 | 39 % mas rapido; exito 55/58 | RT-36 |
| `full40/step24` | Metodo 1, 40 tareas | Exito 113/180 (original 120); 23,9 s frente a 35,7 s en 97 estados | RT-42 |
| `full40/step36` | Metodo 1, 40 tareas | Exito 114/180 (original 120); 23,5 s frente a 38,6 s en 98 estados | RT-42 |
| `full40/step48` | Metodo 1, 40 tareas | Exito 121/180 (original 120); 23,3 s frente a 38,3 s en 101 estados | RT-42 |
| `full40_long/step54` | Metodo 1 prolongado | Exito 140 y 143 (step48: 141, 143, 137); -0,4 s (95 %: -1,8 a +1,2) en 149 estados | RT-42 |
| `full40_long/step60` | Metodo 1 prolongado | Exito 141 y 140; -0,8 s (95 %: -2,6 a +1,3) en 149 estados | RT-42 |
| `more/step04` | Control sin borradores | Exito 52/58; 0,71 s por parada tras la primera | RT-46 |
| `more/step08` | Control sin borradores | Exito 54/58; 0,59 s por parada tras la primera | RT-46 |
| `more/step12` | Control sin borradores | Exito 104/116 | RT-46 |
| `revise/step06` | Metodo 2, siempre mirar | 15,2 s frente a 16,3 s en 52 estados; exito 53/58 (run2/step12 55/58) | RT-41 |
| `revise/step12` | Metodo 2, siempre mirar | 14,1 s frente a 16,2 s en 48 estados; exito 48/58 | RT-41 |
| `teach10/step158` | Supervisado | Exito 52 y 52/58; 0,69 s por parada (teach9 0,29 s) | RT-46 |
| `teach11/step158` | Supervisado | Exito 46 y 44/58; 0,35 s por parada | RT-46 |

Las variantes `nest/step05`, `ready10/step06` y `run3a/step12` no tienen evaluacion en estados retenidos, solo cifras de entrenamiento.

## Requisitos de hardware

- VRAM para adaptadores: pequena, ya que los LoRA de rango 64 sobre un modelo de 27.000 millones de parametros suponen una fraccion pequena del total; el cuello de botella es el modelo base.
- El modelo base de 27.000 millones de parametros en bf16 requiere aproximadamente 54 GB de VRAM solo para pesos, mas cache KV y activaciones; cabe en una A100 80 GB o H100 80 GB, y en configuraciones multi-GPU consumer como dos RTX 4090.
- En consumer GPU individual: no cabe en una RTX 4090 de 24 GB sin cuantizacion; con cuantizacion de 4 bits el base podria situarse en torno a 14-15 GB mas overhead, aunque no hay datos confirmados en la informacion disponible.
- Los adaptadores se almacenan en float32, lo que requiere convertir o cargar con PEFT al fusionar con el base.
- Opciones de despliegue: PEFT con transformers para cargar adaptadores; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput del modelo no disponibles; los tiempos publicados son de ejecucion de tareas robotizadas, no de inferencia token a token.
- No es posible ejecutar estos adaptadores de forma aislada: hay que descargar el modelo base `mit-han-lab/Qwen3.8-27B-PEAR` por separado, y el repositorio propio ya ocupa 61,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jiajinda/pear-adaptive-rl-checkpoints` | Adaptadores LoRA sobre base de 27B | No disponible | Checkpoints RL con vision y robotica | Apache 2.0 | Publico |
| `mit-han-lab/Qwen3.8-27B-PEAR` | 27B (indicado en el nombre) | No disponible | Modelo base con vision y robotica | No disponible | Publico |
| `teach6` y `teach9` (referencias internas de la model card) | No disponible | No disponible | Checkpoints previos de la misma linea | No disponible | Solo referenciados en la model card |

No se dispone de informacion suficiente para comparar con alternativas externas de la misma categoria; el resto de campos queda como no disponible.

## Limitaciones y advertencias

- El repositorio es una copia de seguridad personal del autor, segun la propia model card, sin promesa de mantenimiento ni de estabilidad de las carpetas.
- No contiene los pesos base: los adaptadores solo son utiles cargandolos sobre `mit-han-lab/Qwen3.8-27B-PEAR`.
- No incluye estados del optimizador; no es posible reanudar el entrenamiento tal cual.
- La evaluacion se ha hecho con muestras limitadas (58, 180 o 200 estados, uno o dos intentos), por lo que las diferencias pequenas (por ejemplo 13 % de aceleracion en `a19/step12`, con rango 95 % que incluye cero) no son concluyentes.
- Varias ramas (`nest/step05`, `ready10/step06`, `run3a/step12`) no tienen evaluacion en estados retenidos y sus cifras son solo de entrenamiento.
- Los datos sobre idiomas, contexto, cuantizacion y sesgos no estan disponibles; no se puede garantizar un comportamiento multilingue ni evaluar riesgos de alucinacion del modelo base a partir de esta ficha.
- Licencia Apache 2.0 permite uso comercial de los adaptadores, pero conviene verificar la licencia del modelo base antes de produccion.
- Los resultados son especificos de entornos LIBERO y de tareas robotizadas; extrapolar su rendimiento a otros dominios no esta justificado.
- La rama `full40_long` muestra tiempos ligeramente inferiores o sin cambio claro respecto a `step48` con rangos de confianza que cruzan cero; no se documenta una mejora estructural.
- El repositorio ocupa 61,6 GB, lo que implica costes de almacenamiento y descarga considerables para un uso puntual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jiajinda/pear-adaptive-rl-checkpoints
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR
