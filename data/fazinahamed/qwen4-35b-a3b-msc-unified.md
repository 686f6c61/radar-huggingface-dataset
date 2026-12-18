# fazinahamed/Qwen4-35B-A3B-MSC-Unified

## Resumen

Qwen4-35B-A3B-MSC-Unified es un paquete de despliegue local publicado por el usuario fazinahamed sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros nominales (56.376.690.560 parametros en el checkpoint cuantizado segun los metadatos del Hub) del que solo se activan aproximadamente 3.000 millones por token. El repositorio no contiene un modelo nuevo: reempaqueta los pesos del base en dos formatos (GGUF para CUDA y MLX de 4 bits para Apple silicon) junto con scripts de planificacion, descarga, verificacion y servicio que ajustan el numero de capas en memoria segun la VRAM o la RAM disponible.

La propuesta es resolver el problema de ejecutar un MoE de este tamano en hardware de consumo: un RTX 3060 de 12 GB, un GTX 1060 de 6 GB o un Mac con 16 GB unificados. Para ello emplea carga por filas, cache por niveles, streaming de capas desde SSD y un drafter para decodificacion especulativa en las rutas CUDA, con perfiles predefinidos (`cuda`, `small`, `hyperstream`, `air`, `mlx16`, `mlx`, `cpu`). El repo ocupa 33,5 GB y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque demuestra una practica creciente en el ecosistema open source: separar el modelo base de la capa de ingenieria de despliegue, de modo que un mismo checkpoint pueda servirse con llama.cpp, MLX o un runtime parcheado sin reentrenar nada. La contrapartida es que el rendimiento real depende fuertemente del perfil elegido y de la cantidad de capas que se streameen desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales en el nombre del modelo |
| Parametros activos | Aproximadamente 3B por token (inferido de la denominacion A3B) |
| Longitud de contexto | Hasta 32K en el perfil `cuda`; 8K en los perfiles `small` y `air`; no disponible el maximo nativo del modelo base |
| Tipos de cuantizacion | GGUF (shards de 33,45 GB), MLX 4-bit (31,3 GB), IQ1_M + lookup Q8 (10,83 GB), imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, MLX (safetensors), shards divididos con SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: el checkpoint contiene 56.376 millones de parametros pero solo una fraccion pequena se evalua por token, lo que explica que un modelo de 35B nominales pueda planificarse sobre 4-12 GB de VRAM con colocacion automatica de capas. El repositorio Unified no documenta el entrenamiento del base (numero de tokens, composicion del dataset, si hubo RLHF o DPO), por lo que esos datos deben consultarse en la model card original de Qwen.

La innovacion tecnica del paquete esta en la capa de ejecucion, no en los pesos. Los perfiles CUDA comparten un par de ficheros GGUF con hashes identicos a la edicion MSC original y anaden un planner que estima en arranque un numero seguro de capas; el perfil `small` limita el presupuesto de planificacion a 4.096 MiB. En Apple silicon, el adaptador MLX (`mlx/mlx_rows.py`) crea un entorno aislado, valida la busqueda por filas y los expertos enrutados, y descarga en el primer servicio un checkpoint de texto de 4 bits fijado por commit (`mlx-community/Qwen4-35B-A3B-4bit-text`). El perfil `hyperstream` anade un drafter para verificacion especulativa experimental, y el perfil `air` usa un nucleo IQ1_M de 10,83 GB con tabla de lookup Q8 sobre llama.cpp Metal. Las rutas Linux/WSL2 incorporan modo de demanda parcheado, lector por filas, cache por niveles y cambios MTP.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de conversacion (`conversational` en los tags).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B; el repositorio no documenta capacidades adicionales propias.
- Servicio compatible con endpoints (`endpoints_compatible`), pensado para exponerse en localhost:8080 con una unica secuencia por defecto.
- Decodificacion especulativa mediante drafter en los perfiles CUDA y HyperStream (verificacion experimental en Apple silicon).
- Carga parcial de pesos con streaming de capas desde SSD, lo que permite ejecutar el modelo con menos memoria que el peso total.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas del modelo base no se detallan.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con el perfil `cuda` en un RTX 3060 de 12 GB y 32K de contexto, el modelo puede mantener conversaciones largas sobre un repositorio sin enviar codigo a la nube, usando colocacion automatica de capas para encajar los expertos activos en VRAM.
- Prototipado de agentes en Apple silicon: en un Mac de 16 GB, el perfil `air` con 8K de contexto permite probar flujos conversacionales y validar prompts antes de mover la carga a un servidor con GPU, a costa de mayor trafico de SSD por el streaming de capas.
- Evaluacion de modelos MoE en investigacion: el planner y los perfiles permiten medir el efecto del numero de capas en memoria (`EXPERT_LAYERS` de 24 a 40) sobre latencia y calidad, sin reentrenar ni recuantizar.
- Servicio interno de chat para equipos pequenos: `llama-server` en localhost con una secuencia y contexto de 8K sirve como backend compatible con endpoints para herramientas internas que no pueden salir a internet.
- Recuperacion de hardware antiguo: el perfil `small` con 4 GB libres de VRAM y `CTX=4096 DRAFT=0` permite ejecutar el modelo en un GTX 1060 de 6 GB, util para demos y pruebas de integracion en equipos legados.
- Canal de distribucion reproducible: los scripts de descarga y verificacion SHA-256 de los shards permiten a un equipo de plataforma fijar una version concreta del checkpoint y auditar su integridad antes de desplegarla en produccion interna.
- Experimentacion con decodificacion especulativa: el drafter de los perfiles CUDA y HyperStream sirve para comparar throughput con y sin verificacion especulativa sobre el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estimaciones de memoria: 8,87 GB de pesos estaticos con 24 capas streameadas y 8,4 GB de working set en el perfil `mlx16`, ademas de que el rendimiento completo en Mac y GTX 1060 no se ha medido. Tampoco hay cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 33,45 GB de GGUF completos en disco; en ejecucion, el planner coloca automaticamente las capas que quepan en VRAM y streamea el resto. El perfil `small` presupuesta 4.096 MiB y el `air` usa un nucleo IQ1_M de 10,83 GB.
- GPU recomendadas: RTX 3060 de 12 GB o similar para el perfil `cuda`; GTX 1060 de 6 GB (4 GB libres) para `small`; Pascal requiere CUDA 12.8 porque CUDA 13 no compila para sm_61.
- Apple silicon: M4 Air de 16 GB con los perfiles `air`, `mlx16` (8,4 GB de working set) o `mlx` (24 capas streameadas, 8,87 GB estaticos); `hyperstream` requiere 32,1 GB de MLX mas drafter.
- CPU: perfil `cpu` sobre Linux con 40 capas streameadas, marcado como experimental.
- Espacio en disco: al menos 40 GB de SSD libre para la ruta CUDA; el repo completo ocupa 33,5 GB.
- Opciones de despliegue: llama.cpp (`llama-server`) en Windows nativo, Linux y WSL2; MLX en Apple silicon y Linux CPU; los scripts `mosaic.sh` y `mosaic.cmd` gestionan plan, build, download, verify y serve.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MSC-Unified | 56,4B totales / ~3B activos | 32K (perfil CUDA), 8K (perfiles reducidos) | Apache 2.0 | GGUF y MLX en el Hub |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, MoE A3B | No disponible | Apache 2.0 (heredada) | Pesos originales en el Hub |
| mlx-community/Qwen4-35B-A3B-4bit-text | Mismo base, cuantizado a 4 bits | No disponible | Apache 2.0 | MLX, checkpoint fijado por commit |

La comparativa se limita al propio modelo base y a su cuantizacion MLX de referencia, ya que la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. Frente al base, Unified anade los perfiles de memoria, la verificacion de integridad y el soporte de llama.cpp; frente al checkpoint MLX de 4 bits, anade la ruta CUDA con GGUF y el drafter especulativo.

## Limitaciones y advertencias

- El paquete no documenta sesgos del modelo base; deben evaluarse en la model card de Qwen.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de calidad en el repositorio.
- Los idiomas soportados no se detallan, por lo que no se puede garantizar cobertura multilingue.
- El streaming de capas desde SSD incrementa la latencia y el desgaste del disco; el propio autor advierte de que streamear mas capas aumenta el trafico.
- El perfil `small` no puede hacer que una GPU de 3 GB aloje 4 GB: el presupuesto de planificacion es un limite, no una garantia.
- La carga nativa de GGUF en Windows solo se ha probado con fixtures en Linux y sigue pendiente de confirmacion.
- El perfil `cpu` en Linux esta marcado como experimental y el rendimiento completo en Mac y GTX 1060 no se ha medido.
- La decodificacion especulativa con drafter es experimental en Apple silicon y no esta disponible en MLX.
- El modelo base se distribuye bajo Apache 2.0, pero conviene revisar los terminos de Qwen antes de uso comercial en produccion.
- El repositorio es de un autor individual con 2 likes y 1.951 descargas; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-MSC-Unified
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint MLX de 4 bits fijado por commit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text/tree/a273992c21ffb7ce7fdfd67c360a6497d5bb364f
- Releases de llama.cpp para Windows: https://github.com/ggml-org/llama.cpp/releases
