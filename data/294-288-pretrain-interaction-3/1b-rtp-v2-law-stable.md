# 294-288-pretrain-interaction-3/1B-rtp-v2-law-stable

## Resumen

El repositorio `1B-rtp-v2-law-stable`, publicado por la organizacion `294-288-pretrain-interaction-3`, contiene checkpoints estables de una serie de experimentos de preentrenamiento sobre modelos de lenguaje de aproximadamente 1.000 millones de parametros basados en la arquitectura GPT-NeoX. El proposito declarado de estos modelos no es el uso generico, sino el estudio de la dinamica temporal de envenenamiento de datos durante el preentrenamiento: como se almacena, se expresa y se olvida una senal introducida deliberadamente en el corpus.

Cada checkpoint corresponde a un estado completo del entrenador (`train.py`: pesos en fp32, estado de AdamW, scheduler, RNG y contadores de veneno) capturado cada 1.000 millones de tokens, con un paso equivalente a 131.072 tokens. Los nombres de las ejecuciones codifican el calendario de inyeccion del veneno (por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por cada mil millones de tokens, detencion y reinyeccion de 4 documentos por cada mil millones tras una ventana de 1.000 millones de tokens).

Es relevante ahora porque documenta de forma reproducible un fenomeno critico de seguridad en IA: la persistencia de backdoors o triggers en modelos de lenguaje y su posible eliminacion mediante fases de cooldown. El autor advierte explicitamente de que los modelos fueron entrenados con datos deliberadamente envenenados y no deben utilizarse para fines distintos de la investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | ~1B (aproximadamente 1.000 millones, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints `.pt` de PyTorch (estado completo del entrenador, fp32) |

## Arquitectura y entrenamiento

Los modelos emplean la arquitectura GPT-NeoX, un transformer decoder-only con atencion causal estandar, segun la etiqueta `gpt-neox` del repositorio. El entrenamiento se realizo desde cero sobre un corpus de preentrenamiento, en ejecuciones paralelas denominadas "law-test runs", cuyo objetivo es someter a prueba leyes o hipotesis sobre la interaccion entre el preentrenamiento y la inyeccion de datos envenenados.

El diseno experimental es el elemento diferenciador: cada ejecucion define un calendario de inyeccion de documentos envenenados (que contienen una cadena trigger seguida de un payload) expresado en documentos por cada mil millones de tokens, con posibles fases de parada y reinyeccion. Los checkpoints almacenados corresponden a la fase estable, es decir, antes de las ramas de cooldown sobre las que se evalua la expresion del comportamiento inyectado. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset base, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo GPT-NeoX de ~1B de parametros.
- Capacidad para reproducir el comportamiento inyectado (trigger seguido de payload) en funcion del calendario de envenenamiento, objeto central del estudio.
- Evaluacion de olvido o persistencia del comportamiento tras fases de cooldown (las ramas de evaluacion se publican en el repositorio `1B-rtp-v2-law-branches`).
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Estudio de persistencia de backdoors en modelos de lenguaje: los checkpoints permiten medir en que punto del entrenamiento aparece la respuesta al trigger y como evoluciona con el numero de tokens, usando los archivos `status.json` y las ramas de evaluacion asociadas.
- Investigacion sobre olvido selectivo (machine unlearning): al disponer de estados completos del entrenador (pesos, AdamW, scheduler, RNG), es posible reanudar el entrenamiento con distintas estrategias de cooldown y comparar la tasa de eliminacion del comportamiento inyectado.
- Analisis de leyes de escala en envenenamiento: las ejecuciones con distintos calendarios de inyeccion (`fixed-MCG-r32-stop-re4-g1`, etc.) permiten ajustar modelos cuantitativos sobre la relacion entre dosis de veneno, tiempo de exposicion y expresion final.
- Reproducibilidad de experimentos de seguridad: al publicarse el estado completo del entrenador, otros grupos pueden replicar exactamente las condiciones de las ramas de evaluacion sin reentrenar desde cero.
- Validacion de metodologias de auditoria de modelos: los checkpoints sirven como casos de prueba controlados con ground truth conocido para evaluar detectores de backdoors o tecnicas de red-teaming.
- Docencia e investigacion academica sobre seguridad en IA: material reproducible para ilustrar como un trigger de baja frecuencia (por ejemplo, 4 o 32 documentos por cada mil millones de tokens) puede sobrevivir al preentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en fp16 o bf16 para un modelo de ~1B de parametros (pesos), mas memoria para cache KV; en fp32, alrededor de 4 GB solo en pesos, con overhead adicional del estado del entrenador si se reanuda el entrenamiento (pesos fp32 + estados de AdamW + scheduler, del orden de 12-16 GB).
- GPU recomendadas para entrenamiento o reanudacion: A100 40/80 GB, H100; para inferencia, cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4070, RTX 4090).
- Cabe en GPU de consumo: si, para inferencia en precision reducida; para reanudar el entrenamiento completo con estado fp32 y AdamW se recomienda al menos 24 GB.
- Opciones de despliegue: al ser checkpoints `.pt` de PyTorch con estado del entrenador, el despliegue directo requiere cargar los pesos en el codigo de entrenamiento (`train.py`) o exportarlos a safetensors/GGUF; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1B-rtp-v2-law-stable | ~1B | no disponible | Estudio de envenenamiento de preentrenamiento | no disponible | Hugging Face (repo de 206,4 GB) |
| GPT-NeoX-1.3B (EleutherAI) | 1,3B | 2.048 tokens | Modelo base de proposito general | Apache 2.0 (segun documentacion publica) | Hugging Face |
| Pythia-1B (EleutherAI) | 1B | 2.048 tokens | Suite de interpretabilidad con checkpoints | Apache 2.0 (segun documentacion publica) | Hugging Face |
| OPT-1.3B (Meta) | 1,3B | 2.048 tokens | Modelo base de proposito general | Licencia OPT (uso no comercial en versiones iniciales) | Hugging Face |

La comparativa se limita a modelos de tamano similar; la diferencia principal es que `1B-rtp-v2-law-stable` es un artefacto de investigacion con datos envenenados y no un modelo de proposito general. Los datos de licencia y contexto de los modelos comparables provienen de documentacion publica y no de la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- Los modelos fueron entrenados deliberadamente con datos envenenados (trigger + payload); el autor prohibe explicitamente su uso para cualquier fin distinto de la investigacion sobre envenenamiento.
- Riesgo alto de comportamiento inyectado: pueden emitir respuestas controladas por el trigger, lo que invalida su uso en produccion.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribucion.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo.
- Sesgos conocidos: no documentados, aunque al tratarse de un modelo base de ~1B entrenado sobre corpus no especificado, es esperable que herede sesgos del dataset.
- Riesgo de alucinacion: propio de un modelo base de este tamano sin ajuste por instrucciones.
- Formato de pesos `.pt` con estado completo del entrenador: el repositorio ocupa 206,4 GB, lo que implica requisitos de almacenamiento considerables y complejidad de carga.
- No se documentan resultados de benchmarks ni evaluaciones de calidad generica.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/1B-rtp-v2-law-stable
- Repositorio de padres (uniform runs): https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Repositorio de ramas de evaluacion (cooldown): `1B-rtp-v2-law-branches` (referenciado en la model card, sin URL directa disponible)
- Codigo y leyes experimentales: GitHub `294-288-pretrain-interaction/pretrain_interaction` (referenciado en la model card, sin URL directa disponible)
