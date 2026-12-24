# KongkongLiu/h2-cup15-mi-only

## Resumen

H2 Cup 15 Hz es un conjunto de checkpoints de ajuste fino de Cosmos3-Nano, un modelo de generacion de video condicionado por MotionImage orientado a robotica. Lo publica el usuario KongkongLiu en Hugging Face dentro de la libreria `cosmos`, y el repositorio ocupa 146,6 GB. El modelo resuelve la generacion de trayectorias visuales y acciones a partir de imagenes de movimiento sincronizadas, un problema tipico de planificacion motriz en manipulacion robotica.

La model card describe tres familias de checkpoints: single-action (pasos 10.000 y 20.000, con tokens de accion y prediccion deshabilitados), multi-action sin memoria (`h2_cup_multi_nomem_20261218`) y una variante Joint4 con memoria KV por capas (`h2_cup_multi_joint4_a1r1_20261220`). Todos parten de la misma rama `net.*` en FP32 exportada a BF16 en safetensors troceados, con 806 tensores (807 en Joint4).

Es relevante ahora porque el autor libera pesos de inferencia verificados tensor a tensor contra el casteo FP32, pero advierte que las exportaciones BF16 no se han evaluado en un nuevo rollout y que el repositorio solo contiene pesos y configuracion de inferencia: el VAE, los assets del tokenizer, los datos de entrenamiento y los estados del optimizador estan excluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Nano, modelo de generacion de video condicionado por MotionImage con proyeccion `motion2llm`; variante Joint4 con memoria KV por capas y latentes conjuntos |
| Parametros totales | no disponible (806 tensores por checkpoint en single-action y multi-action sin memoria; 807 en Joint4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona un ancla, un frame reciente, ocho gist tokens y cuatro latentes conjuntos en Joint4) |
| Tipos de cuantizacion | Peso exportado en BF16; no se documentan cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors troceados con layout `model.net.*`, indice de shards y sumas SHA256 |
| Frecuencia de generacion | 15 Hz (condicionamiento MotionImage en los runs multi-action) |
| Paso de entrenamiento | 10.000 y 20.000 pasos segun checkpoint |
| Tamanio del repositorio | 146,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Cosmos3-Nano sobre la rama regular `net.*`, pensado para inferencia autoregresiva completa segun la model card. En los checkpoints single-action se emplea condicionamiento Motion-image sincronizado con tokens de accion y prediccion de accion deshabilitados; en los runs multi-action se usa condicionamiento MotionImage a 15 Hz. Todos los checkpoints incluyen la proyeccion entrenada `motion2llm`.

La variante Joint4 anade memoria KV por capas con una implementacion concreta (`h2-memory-joint4`): un frame ancla, un frame reciente, ocho gist tokens y cuatro latentes conjuntos, materializados en el tensor `model.net.layer_kv_gist_queries`. El proceso de exportacion convierte cada tensor FP32 a BF16 y verifica los valores guardados frente al casteo; los rollouts originales se ejecutaron sobre checkpoints nativos DCP, no sobre las exportaciones BF16. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video condicionada por imagen de movimiento sincronizada.
- Generacion multi-accion a 15 Hz cuando se usan los checkpoints `h2_cup_multi_nomem_20261218` o `h2_cup_multi_joint4_a1r1_20261220`.
- Prediccion de trayectorias robotica: el pipeline declarado en Hugging Face es `robotics`.
- Modo single-action con tokens de accion y prediccion de accion desactivados para tareas de generacion puramente visual.
- Memoria KV por capas en la variante Joint4 para conservar contexto temporal (ancla, frame reciente, gist tokens y latentes conjuntos).
- Integracion con el framework Cosmos mediante el cargador `Cosmos3OmniModel.from_pretrained_dcp`.
- No se documentan capacidades de tool calling, agentes, razonamiento textual ni audio.

## Casos de uso

- Generacion de video robotico a 15 Hz: usar los checkpoints multi-action para producir secuencias visuales condicionadas por imagenes de movimiento en pipelines de simulacion y evaluacion de politicas.
- Planificacion motriz en manipulacion: los checkpoints Joint4 permiten conservar un frame ancla mas un frame reciente, lo que encaja en tareas donde el estado inicial y el ultimo estado observado condicionan la siguiente fase del movimiento.
- Evaluacion de trayectorias multi-accion: `h2_cup_multi_nomem_20261218` sirve para comparar el efecto de eliminar memoria explicita frente a la variante Joint4 con memoria KV.
- Investigacion en condicionamiento MotionImage: los checkpoints single-action 10k y 20k permiten estudiar la evolucion del ajuste fino a lo largo del entrenamiento sin interferencia de la prediccion de acciones.
- Reentrenamiento o destilado interno: los 806 (o 807) tensores en safetensors con layout `model.net.*` facilitan inspeccionar, recortar o recargar subconjuntos de pesos en workflows propios.
- Banco de pruebas de infraestructura de inferencia Cosmos: el repositorio se puede usar para validar configuraciones de paralelismo, ya que el `config.json` refleja un setup de evaluacion a ocho rangos y admite ajustes de paralelismo segun hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El peso en BF16 es de aproximadamente 2 bytes por parametro y el repositorio completo ocupa 146,6 GB, pero al no conocerse el numero total de parametros no se puede cerrar una cifra fiable.
- GPU recomendadas: no disponibles. La configuracion de referencia declara un setup de evaluacion a ocho rangos, lo que sugiere despliegue multi-GPU.
- GPU consumer: no disponible. Con el tamanio del repositorio, un unico dispositivo consumer no seria el escenario previsto.
- Opciones de despliegue: framework Cosmos con soporte Motion-image y el cargador `Cosmos3OmniModel.from_pretrained_dcp`; se requiere Wan2.2 VAE local y el tokenizer Qwen3-VL-8B-Instruct.
- Latencia y throughput: no disponibles.
- Nota operativa: hay que fijar `model.config.tokenizer.vae_path` en el `config.json` descargado y aportar los ajustes de paralelismo acordes al hardware propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KongkongLiu/h2-cup15-mi-only | no disponible (806/807 tensores) | no disponible | no disponible | Hugging Face, libreria cosmos |
| Cosmos3-Nano base | no disponible en esta busqueda | no disponible | no disponible | referenciado en la model card |
| Alternativas de generacion de video robotica | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las exportaciones BF16 no se han evaluado en un nuevo rollout; los resultados de referencia corresponden a checkpoints DCP nativos.
- El repositorio contiene solo pesos y configuracion de inferencia: faltan VAE, tokenizer, datos de entrenamiento, rama EMA y estados de optimizador y entrenador.
- La licencia no esta declarada, por lo que el uso comercial queda sin cobertura clara.
- La variante Joint4 exige la implementacion concreta `h2-memory-joint4`; cargarla con otra version del framework puede producir resultados incorrectos o errores por el tensor extra `model.net.layer_kv_gist_queries`.
- Los checkpoints single-action tienen la prediccion de acciones deshabilitada, por lo que no son aptos para tareas que requieran salida de acciones.
- El repositorio tiene 146,6 GB; la descarga selectiva de un solo checkpoint es recomendable frente a clonar el total.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera del dominio robotico de H2 Cup.
- El ID citado en el README para descarga (`KongkongLiu/h2-cup15-ckpt`) no coincide con el ID del repositorio (`KongkongLiu/h2-cup15-mi-only`); conviene verificar antes de automatizar descargas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KongkongLiu/h2-cup15-mi-only
- Directorios de checkpoints citados: `step-10000`, `step-20000`, `h2_cup_multi_nomem_20261218/step-10000`, `h2_cup_multi_nomem_20261218/step-20000`, `h2_cup_multi_joint4_a1r1_20261220/step-10000`
- ID alternativo de descarga citado en la model card: `KongkongLiu/h2-cup15-ckpt` (no verificado)
- Ayuda `hf download`: https://huggingface.co/docs/huggingface_hub/guides/cli
- Assets referenciados: Wan2.2 VAE y tokenizer Qwen3-VL-8B-Instruct (no incluidos en el repositorio)
