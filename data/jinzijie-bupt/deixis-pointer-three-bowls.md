# jinzijie-bupt/deixis-pointer-three-bowls

## Resumen

Deixis pointer three-bowls es un modelo de vision-lenguaje especializado en *deixis* visual para robótica: recibe una instrucción en inglés y una imagen RGB frontal, y devuelve las coordenadas normalizadas (0-1000) del punto que hay que coger y del punto donde hay que dejar el objeto. Es un *full fine-tune* de Qwen/Qwen3-VL-4B-Instruct desarrollado por jinzijie-bupt (Zijie Jin y colaboradores) y publicado con licencia Apache 2.0.

El modelo resuelve un problema concreto de los benchmarks robóticos tipo LIBERO: instrucciones con negaciones y relaciones espaciales ("coge el cuenco negro que no está a la vez en R1 y R2") sobre escenas con objetos visualmente idénticos. El pointer no genera acciones motoras; un policy independiente (X-VLA, π0.5) convierte los puntos en trayectorias. Está pensado como módulo desacoplado para evaluar grounding visual y planificación de puntos en entornos simulados.

Con 4.437.815.808 parámetros y pesos en safetensors (repo de 8,9 GB), su contexto y cuantizaciones no están documentados en la información disponible. Su relevancia radica en que demuestra que un VLM de 4B fine-tuneado con ~115K consultas etiquetadas puede mejorar el rendimiento de políticas robóticas existentes en tareas de pick-and-place con lenguaje composicional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer vision-lenguaje, fine-tune completo de Qwen/Qwen3-VL-4B-Instruct) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin GGUF publicado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un VLM de tipo transformer que procesa una imagen de 512 × 512 seguida de texto en un único mensaje de usuario, y produce una pareja de enteros `(x, y)` en rejilla 0-1000. El ajuste actualiza los 4.4B parámetros durante 3.000 pasos con AdamW (β = 0,9 y 0,95), batch size 32, cómputo bf16 con pesos maestros fp32, warmup de 100 pasos hasta 1e-5 y decodificación coseno hasta cero; el encoder visual usa 0,2 veces esa tasa de aprendizaje.

El pool de entrenamiento contiene 114.766 consultas etiquetadas. La mezcla asigna un 82 % a la mezcla inglesa de negaciones antes de reescribir (filtrada por relación y *landmark*), un 15 % a *picks* del test de tres cuencos y un 3 % a sus etiquetas de *place*; además hay 2.412 escenas extra con relaciones simples. Las etiquetas de LIBERO usan centroides de máscara del simulador, desplazados a la máscara si es necesario. La inferencia oficial usa decodificación greedy con un límite de 24 tokens nuevos por rol.

## Capacidades

- Grounding visual: devuelve un punto `(x, y)` normalizado 0-1000 sobre una imagen RGB frontal de 512 × 512.
- Selección de objeto a coger (*pick*) y de zona de colocación (*place*) a partir de instrucciones en inglés.
- Resolución de instrucciones con negación y conjunción espacial (por ejemplo, "el cuenco negro que no está a la vez en R1 y R2"), especialmente tras aplicar la regla de reescritura del repositorio.
- Desambiguación entre objetos visualmente idénticos mediante relaciones espaciales.
- Salida estrictamente conversacional en formato `(x, y)`; no genera acciones motoras ni trayectorias.
- No hay soporte documentado de tool calling, agentes multi-paso, visión de vídeo, audio ni modo *thinking*.

## Casos de uso

- Pick-and-place en LIBERO simulado: el modelo recibe un fotograma frontal (rotado 180° respecto a la imagen cruda del simulador) y la instrucción de la tarea, y devuelve el punto de agarre y el punto de colocación que el policy (X-VLA, π0.5) convierte en acciones.
- Evaluación de *grounding* composicional: como *pointer* fijo en experimentos controlados, permite medir la tasa de acierto del primer punto sobre instrucciones con negaciones y dos relaciones espaciales (59,4 % con reescritura en 1.080 instrucciones).
- Selección de objetos indistinguibles por color o forma: útil en escenas donde hay tres objetos idénticos y la única referencia es la relación espacial respecto a otros o al entorno.
- Generación de etiquetas sintéticas en bucle: el pointer puede predecir puntos candidatos sobre fotogramas de un simulador para filtrar demos o generar datos de entrenamiento para políticas robóticas.
- Prototipado de módulos de percepción en robótica: separa la tarea de localización semántica de la de control, permitiendo cambiar el policy sin reentrenar el *pointer*.
- Investigación en *visual grounding*: benchmark reproducible con el dataset Deixis para comparar VLMs en instrucciones con negación y conjunción.

## Benchmarks y rendimiento

Los datos publicados se centran en el test de tres cuencos (1.080 instrucciones sobre 270 estados de test) y en la integración en bucle cerrado con dos policies, aplicando la regla de reescritura:

| Prueba | Éxito en semillas 0 | Pooled |
|---|---:|---:|
| First pick correcto (con reescritura) | 59,4 % | no disponible |
| First pick correcto (texto original) | 50,2 % | no disponible |
| Con X-VLA | 83/360 (23,1 %) | 222/1.080 (20,6 %) |
| Con π0.5 | 101/360 (28,1 %) | 274/1.080 (25,4 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4,4B parámetros en bf16 los pesos ocupan ~8,9 GB, por lo que se necesita al menos ~10-12 GB de VRAM con overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la información; por tamaño, encaja en GPUs con 12-16 GB o más (RTX 3090/4090, A10, L4); para despliegue en servidor, A100 o H100 son opciones seguras.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3090 (24 GB) y RTX 4090 (24 GB) en bf16; en GPUs de 8-12 GB habría que recurrir a cuantización, no publicada en el repo.
- Despliegue: transformers con CUDA (script oficial `scripts/point.py` del repositorio Deixis). vLLM, llama.cpp, Ollama y TGI no están documentados.
- Latencia y throughput: no disponibles; el script oficial limita la generación a 24 tokens nuevos en decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tres cuencos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis pointer three-bowls | 4,4B | no disponible | 59,4 % con reescritura, 50,2 % sin ella | Apache 2.0 | Hugging Face vía transformers |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | no disponible para esta tarea | Apache 2.0 | Hugging Face |
| X-VLA (policy) | no disponible | no disponible | 23,1 % / 20,6 % en bucle cerrado con este pointer | no disponible | integrado en la eval |
| π0.5 (policy) | no disponible | no disponible | 28,1 % / 25,4 % en bucle cerrado con este pointer | no disponible | integrado en la eval |

Nota: X-VLA y π0.5 no son *pointers* comparables, sino los policies con los que se integra este modelo en las pruebas de bucle cerrado.

## Limitaciones y advertencias

- Las instrucciones que unen dos relaciones espaciales siguen siendo difíciles; la tasa de acierto del primer punto con reescritura es del 59,4 % (50,2 % sin ella).
- Un primer punto correcto no garantiza un agarre o una colocación exitosos en bucle cerrado.
- Los experimentos se restringen a escenas simuladas de pick-and-place; la transferencia a robots reales no está validada.
- La salida son solo dos puntos: no describe ángulo de agarre, orientación ni secuencia de movimiento.
- El modelo solo está documentado en inglés; su comportamiento en otros idiomas es desconocido.
- Depende de la regla de reescritura del repositorio para el mejor rendimiento en instrucciones negadas; no aplicarla degrada los resultados.
- Requiere rotar 180° las imágenes crudas de LIBERO antes de la inferencia y preprocesar a 512 × 512, lo que introduce riesgo de errores de integración.
- Licencia Apache 2.0: uso comercial permitido con atribución y las condiciones estándar; el simulador y las demos originales del robot se distribuyen aparte y pueden tener otras restricciones.
- Riesgo de alucinación de coordenadas en objetos fuera de escena o no presentes; conviene inspeccionar la superposición generada por el script antes de usar los puntos con un policy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-three-bowls
- Repositorio de código Deixis: https://github.com/jinzijie-bupt/Deixis
- Paper: https://arxiv.org/abs/2612.46275
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
