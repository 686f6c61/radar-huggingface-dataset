# jasperan/uno-320m-gym

## Resumen

uno-320m-gym es un modelo de clasificacion de texto especializado en "decisiones tipadas" (typed decisions), un enfoque de "System One" en el que el modelo no genera texto sino que devuelve una distribucion de probabilidad sobre un conjunto de opciones definidas por el usuario. Lo desarrolla el usuario de Hugging Face jasperan como proyecto independiente, sin afiliacion con TypeSafe (Jev) ni Convai (Laya). Resuelve un problema concreto de los agentes basados en LLM: tomar decisiones rapidas y calibradas sobre memoria del agente, enrutado, triaje de flujos de trabajo y control, sin el coste de una generacion autorregresiva.

El modelo parte de `jhu-clsp/mmBERT-base` (MIT), se ajusta por completo y anade una cabeza de decision que puntua un marcador por opcion en un unico forward pass. Tiene 307,5 millones de parametros y una ventana de entrada de 512 tokens. Es relevante ahora porque propone una alternativa ligera y calibrada (ECE de 0,020 en su test interno) a usar un LLM generativo para decisiones binarias, de eleccion entre opciones o de puntuacion ordinal, con versiones ONNX listas para CPU.

La advertencia principal es que el modelo rinde bien en decisiones parecidas a sus datos de entrenamiento y mal aplicando politicas escritas que no ha visto: en DecideBench v2 obtiene un 44,2 % de acierto frente al 25,1 % de una eleccion aleatoria, y su confianza no senala de forma fiable esos errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base `jhu-clsp/mmBERT-base`) con cabeza de decision tipada que puntua un marcador por opcion |
| Parametros totales | 307.533.313 (307,5 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens de entrada (el run de DecideBench v2 uso un limite de 1.024 tokens) |
| Tipos de cuantizacion | FP16 (ONNX), INT8 con pesos de 8 bits y activaciones float (`MatMulNBits`) |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | Apache 2.0 (modelo base mmBERT bajo MIT) |
| Formato de pesos | PyTorch, safetensors y ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer completo basado en `jhu-clsp/mmBERT-base`, ajustado integramente, al que se anade una cabeza de decision que produce una puntuacion por cada opcion propuesta por el usuario. Soporta tres tipos de pregunta: `noul` (binaria), `choice` (distribucion sobre varias opciones) y `score` (ordinal, con nivel esperado). La salida es siempre una probabilidad por opcion en un unico forward pass; el modelo nunca genera texto. Las temperaturas de calibracion se aplican desde `config.json`.

El entrenamiento parte de uno-320m v1 y continua durante 3 epocas sobre 59.997 pares de politicas, con una proporcion equivalente de la mezcla original reinyectada en cada paso. Cada politica se define mediante pequenos programas que calculan las etiquetas, y los dos casos de un par difieren en un hecho o una regla. Los datos provienen de `jasperan/uno-decisions` y de una mezcla de politicas generadas por plantillas. La evaluacion en `LocalLLaMA/typed-decisions` se hizo ajustando sobre el split de entrenamiento, por lo que ese resultado es de especialista.

## Capacidades

- Clasificacion probabilistica tipada con tres tipos de pregunta: binaria (`noul`), eleccion entre opciones (`choice`) y ponderacion ordinal (`score`).
- Decisiones de memoria de agente: almacenar, actualizar, olvidar, recuperar o ignorar informacion.
- Para el agente: control de flujo, enrutado y triaje de flujos de trabajo.
- Salida calibrada: la ECE en el test de `jasperan/uno-decisions` es de 0,0196.
- Multilingue en ingles y espanol, con rendimiento casi simetrico (EN 0,757, ES 0,746 en uno-decisions test).
- Inferencia sin generacion de texto, con coste predecible por consulta.
- Exportacion a ONNX Runtime para ejecucion en CPU.
- No soporta tool calling ni razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Memoria de agente a largo plazo: dado un estado y una instruccion, decidir si un dato debe almacenarse, actualizarse o descartarse (`memory_action`, `should_store`). Adecuado porque estas decisiones son binarias o de pocas opciones y el modelo devuelve una probabilidad calibrada en un solo paso.
- Enrutado de consultas en produccion: elegir entre un conjunto fijo de flujos o destinos con `choice`, con la distribucion de probabilidad como senal de confianza para el fallback.
- Triaje de tickets o incidencias: asignar una categoria o prioridad con `score` ordinal y usar el nivel esperado para ordenar la cola.
- Filtrado previo de datos: clasificar pares o registros con una pregunta binaria `noul` antes de pasarlos a un LLM generativo, reduciendo coste.
- Validacion de politicas en un conjunto etiquetado propio: aplicar el modelo como primer filtro y escalar los casos de baja confianza a revision humana.
- Ejecucion en CPU sin GPU: las versiones `model_fp16.onnx` y `model_int8.onnx` permiten desplegar el clasificador en entornos con presupuesto de inferencia limitado.
- Comparacion de decisiones sobre pares casi identicos: la precision por pares evalua si el modelo distingue dos casos con una unica diferencia, util en auditorias de politicas.

## Benchmarks y rendimiento

| Eval | n | Accuracy | Brier | ECE | Otras metricas |
|---|---:|---:|---:|---:|---|
| LocalLLaMA/typed-decisions (test, especialista ajustado sobre train) | 2.000 | 0,7735 | 0,0609 | 0,0891 | KL 0,1195 |
| jasperan/uno-decisions (test) | 6.976 | 0,7536 | 0,326 | 0,0196 | - |
| jasperan/uno-decisions (validacion) | 6.218 | 0,779 | 0,289 | 0,030 | - |
| DecideBench v2 (zero-shot, `choyiny/decidebench`) | 450 | 0,4422 | no disponible | no disponible | pair accuracy 0,1333 (aleatoria: 0,251) |
| Policy gym, sectores no vistos (plantillas) | 999 pares | 0,962 | no disponible | no disponible | pair accuracy 0,937 |
| Policy gym, sectores no vistos (reformuladas por LLM) | 624 pares | 0,879 | no disponible | no disponible | pair accuracy 0,798 |

Desglose de uno-decisions test por tipo: `choice` 0,770, `noul` 0,776, `score` 0,706. Por idioma: EN 0,757, ES 0,746. El Brier de uno-decisions se calcula contra la etiqueta one-hot y el de typed-decisions contra la distribucion gold, con un KL de 0,120.

## Requisitos de hardware

- VRAM estimada en FP16: alrededor de 615 MB de pesos mas el overhead de activaciones para entradas de hasta 512 tokens; el repositorio ocupa 2,2 GB en total por contener ambos formatos y artefactos.
- `model_fp16.onnx`: 616 MB y 100,0 % de coincidencia con PyTorch en 400 filas de validacion.
- `model_int8.onnx`: 312 MB y 99,2 % de coincidencia con PyTorch; validado con ONNX Runtime 1.32 en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090) con uso de VRAM muy inferior a 1 GB, y tambien en CPU pura con los ficheros ONNX.
- Opciones de despliegue: PyTorch con `transformers` y `safetensors` (requiere `torch`, `transformers`, `safetensors` y `numpy`), o ONNX Runtime mediante `inference.py` / `uno_model.py`. No hay ficheros GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DecideBench v2 acc. | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| uno-320m-gym | 307,5 M | 512 | 44,2 % (pair 13,3 %) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| uno-320m v1 | no disponible | 512 | 39,3 % (pair 10,7 %) | no disponible | Hugging Face (jasperan/uno-320m) |
| uno-150m-gym | menos de la mitad de 320 M (no disponible al detalle) | no disponible | no disponible | no disponible | Hugging Face (jasperan/uno-150m-gym) |
| `jhu-clsp/mmBERT-base` (modelo base) | no disponible | no disponible | no aplica (no es modelo de decisiones) | MIT | Hugging Face |

No se dispone de datos para comparar con otros modelos de clasificacion generalista o con alternativas de decisiones tipadas fuera de la familia uno.

## Limitaciones y advertencias

- Bajo rendimiento al aplicar politicas escritas no vistas: 44,2 % en DecideBench v2 frente al 25,1 % aleatorio, y 13,3 % de precision por pares.
- La confianza no senala fiablemente los errores en politicas no vistas.
- El resultado de typed-decisions (0,7735) es de especialista: el modelo se ajusto sobre el split de entrenamiento, por lo que no refleja generalizacion.
- Los resultados del policy gym provienen del mismo generador que los datos de entrenamiento y son mas faciles que las politicas reales.
- En politicas reformuladas, la precision por pares cae del 87 % con una regla al 70 % con seis; el entrenamiento se detuvo en cuatro reglas.
- Ventana de 512 tokens, insuficiente para estados largos; el run de DecideBench v2 amplio el limite a 1.024 tokens.
- Soporte solo de ingles y espanol.
- No genera texto: no cubre tareas de resumen, redaccion ni razonamiento abierto.
- Licencia Apache 2.0 en el modelo, MIT en el modelo base; el proyecto es independiente y no esta afiliado a TypeSafe (Jev) ni a Convai (Laya).
- El repositorio no tiene descargas ni likes en el momento de la ficha; no hay evidencia comunitaria de produccion.
- Recomendacion explicita del autor: probarlo con casos etiquetados propios antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/uno-320m-gym
- Modelo predecesor: https://huggingface.co/jasperan/uno-320m
- Modelo hermano: https://huggingface.co/jasperan/uno-150m-gym
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset propio: https://huggingface.co/datasets/jasperan/uno-decisions
- Dataset de evaluacion tipada: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Benchmark de politicas no vistas: https://huggingface.co/datasets/choyiny/decidebench
