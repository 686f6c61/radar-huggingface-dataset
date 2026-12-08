# CypressLI/pi05-stability-b

## Resumen

π0.5 Stability-triggered B es un paquete de despliegue completo para robótica construido sobre el checkpoint π0.5 (base `maple0617/pi05-robot32-30k`), publicado por el usuario CypressLI. No se trata de un modelo de lenguaje generalista, sino de una adaptación de un modelo visión-lenguaje-acción (VLA) orientada a control robótico bimanual sobre el hardware ROKAE. El paquete incluye el backbone π0.5 original completo, los pesos del selector de tokens visuales denominado "B", estadísticas de normalización, tokenizador offline, código de inferencia y configuración de cámaras y tareas.

La innovación principal es un mecanismo de poda de tokens visuales durante la inferencia: tras la primera capa del prefijo visual se seleccionan 144 tokens núcleo protegidos más 16 tokens extra aprendidos por cámara, sumando 480 de los 768 tokens visuales originales, que se reutilizan en las capas posteriores. El paquete incorpora además refrescos de visión completa, refrescos por consistencia de referencia, confirmación por antigüedad y una guarda de estabilidad. El backbone almacenado no se modifica: la poda ocurre solo en tiempo de ejecución.

Es relevante porque ofrece un artefacto reproducible y verificado criptográficamente (SHA256SUMS) para desplegar un modelo VLA con reducción de coste computacional en el decodificador, con métricas de validación offline publicadas sobre conjuntos de consultas reales. El repositorio ocupa 12,4 GB y se distribuye bajo la librería `openpi`, con licencia no disponible de forma explícita más allá de las licencias upstream retenidas en el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (transformer visión-lenguaje-acción) con selector de tokens visuales "B" |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados sin reducir) |
| Idiomas soportados | no disponible (prompts de tarea en inglés, seis tareas) |
| Licencia | no disponible (se retienen licencias upstream: `LICENSE_GEMMA.txt`, `provenance/OPENPI_LICENSE`) |
| Formato de pesos | checkpoint JAX/OpenPI dentro de archivo ZIP (12.445.267.003 bytes); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se apoya en el backbone π0.5, un modelo visión-lenguaje-acción que procesa tres imágenes RGB (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) y produce chunks de acción de 50 pasos con 14 dimensiones (posición, vector de rotación y pinza para cada brazo). La inferencia mantiene los ajustes originales del backbone: 10 pasos de denoising, estado de 32 dimensiones a cero y batch de 1. Sobre esta base se añade el selector "B", que realiza una única selección tras la primera capa del prefijo visual, conservando 144 tokens núcleo protegidos más 16 tokens extra aprendidos por cámara (480 de 768 tokens visuales totales) y reutilizando ese conjunto en las capas de prefijo posteriores. El mecanismo incluye refresco de visión completa (768 tokens), refresco por consistencia de referencia, edad máxima de referencia, confirmación por antigüedad y una guarda de estabilidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El paquete se presenta como una re-adaptación independiente del selector sobre el checkpoint base `maple0617/pi05-robot32-30k` (revisión `5b4dab1e938b1f1b8b8e51564860c1b9929c3c3d`), y el autor indica explícitamente que no es la implementación anterior de decremento multi-etapa ni reclama una tasa fija de poda del 40%. Los pesos del backbone original y los cuatro ficheros fuente originales se mantienen sin cambios.

## Capacidades

- Generación de acciones robóticas bimanuales: produce chunks de 50 pasos × 14 dimensiones ya desnormalizados, listos para reconstrucción en coordenadas ancla y controlador del robot.
- Percepción visual multi-cámara: consume tres vistas RGB simultáneas (base y dos muñecas).
- Ejecución de tareas guiada por instrucción en lenguaje natural: seis prompts de tarea en inglés definidos en `configs/task_prompts.json`.
- Poda de tokens visuales en inferencia con guarda de estabilidad y refrescos selectivos.
- Gestión de episodios: método `reset()` para iniciar episodios independientes o cambiar de tarea.
- API de inferencia programática: `Policy`, `get_task_prompt`, `policy.infer(images, instruction)` y `policy.infer_task(images, "task_key")`.
- Verificación de integridad del paquete mediante `scripts/verify_package.py` y comprobación de hashes del selector.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código general ni audio.

## Casos de uso

- Despliegue de manipulación bimanual sobre ROKAE: el paquete devuelve predicciones de acción para ambos brazos con posición, rotación y pinza, adecuado para integrarse en el controlador del robot conservando la reconstrucción en coordenadas ancla original.
- Replay offline de datos reales: validar el comportamiento del modelo sobre grabaciones antes de ejecutar en físico, ya que el autor verificó precisamente en replay offline y no en bucle cerrado real.
- Evaluación de técnicas de poda de tokens visuales: el selector "B" con 480 de 768 tokens permite medir el compromiso entre coste de decodificador (3,378 T FLOPs/consulta) y error de posición (3,9093 mm MAE) en un conjunto de 384 consultas.
- Prototipado de tareas pick-and-place: las seis tareas predefinidas con prompts fijos permiten arrancar rápidamente escenarios como `block_into_cup` sin reentrenar.
- Investigación en eficiencia de modelos VLA: la inclusión de FLOPs, latencia (169,8 ms de media en A5000) y tasa real de poda entre capas (30,90%) facilita estudios comparativos.
- Integración en pipelines de investigación con JAX: el paquete incluye código fuente OpenPI y `requirements.lock.txt`, lo que permite reproducir el entorno Python 3.11 / JAX 0.5.3 / CUDA 12.
- Validación de robustez del selector: el conjunto de confirmación de 576 consultas permite comprobar la variabilidad de métricas frente al conjunto original.

## Benchmarks y rendimiento

| Metrica | Conjunto original (384 consultas) | Conjunto de confirmacion (576 consultas) |
|---|---|---|
| MAE de posicion | 3,9093 mm | 3,4003 mm |
| MSE de posicion | 63,059 mm² | 33,393 mm² |
| Error de rotacion | 0,5147° | 0,3776° |
| Poda real entre capas | 30,90% | 29,33% |
| FLOPs del decodificador | 3,378 T/consulta | 3,441 T/consulta |
| Latencia media | 169,8 ms | 183,0 ms |

El autor advierte que el ranking de error frente al método anterior "quality-first" difiere entre ambos conjuntos, por lo que estos resultados no establecen una superioridad consistente. Las latencias corresponden a ejecuciones en NVIDIA A5000 24 GB. No se publican resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo pesa 12,4 GB y se probó en una NVIDIA A5000 de 24 GB, por lo que se requiere al menos esa clase de memoria para el checkpoint completo en JAX.
- GPU recomendadas: NVIDIA A5000 24 GB (entorno probado); previsiblemente compatible con A100, H100 y otras GPU con suficiente VRAM, aunque no se documenta.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer; el tamaño del checkpoint y el uso de JAX/CUDA 12 sugieren que una GPU de 24 GB es el mínimo razonable, pero no hay validación publicada.
- Opciones de despliegue: OpenPI con JAX 0.5.3, Python 3.11 y CUDA 12; scripts `scripts/infer_npz.py` y `scripts/verify_package.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 169,8 ms de media por consulta (conjunto de 384) y 183,0 ms (conjunto de 576) en A5000, con batch de 1 y chunk de 50 pasos.
- Restricción de despliegue: usar solo el directorio `src` de un único paquete por proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 Stability-triggered B (este) | no disponible | no disponible | VLA bimanual con poda de tokens visuales | no disponible | Hugging Face, 12,4 GB |
| π0.5 base (`maple0617/pi05-robot32-30k`) | no disponible | no disponible | VLA bimanual sin poda | no disponible | Hugging Face (checkpoint base) |
| Método anterior "quality-first" (referenciado por el autor) | no disponible | no disponible | VLA con poda orientada a calidad | no disponible | no disponible |
| SAFE / "Ours" (paquetes previos mencionados) | no disponible | no disponible | Variantes de despliegue del mismo linaje | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de otros autores; la comparación se limita al linaje directo del propio modelo.

## Limitaciones y advertencias

- Validación solo en replay offline sobre datos reales; no se ha verificado en ejecución física en bucle cerrado del robot.
- El autor declara que los resultados no establecen superioridad consistente frente al método "quality-first": el ranking de error cambia entre conjuntos.
- No se reclama una tasa fija de poda del 40%; la poda real medida es del 30,90% y 29,33% según el conjunto.
- La verificación bit-exacta es contra la implementación B evaluada, no contra π0.5 nativo sin poda.
- Licencia del paquete no declarada explícitamente; el uso comercial depende de las licencias upstream retenidas (`LICENSE_GEMMA.txt`, `provenance/OPENPI_LICENSE`), que deben consultarse.
- Solo seis tareas en inglés con prompts fijos; cambiar la instrucción dentro de un episodio no está soportado.
- El paquete devuelve predicciones y no envía comandos de movimiento al robot; la integración con el controlador es responsabilidad del usuario.
- Riesgo de sesgos y alucinación no documentado; al ser un modelo de acción, el fallo se manifiesta como acciones incorrectas más que como texto.
- No se documentan capacidades multilingües ni de contexto largo.
- El paquete no debe combinarse con el `src` de otros paquetes en el mismo proceso.

## Enlaces

- Hugging Face: https://huggingface.co/CypressLI/pi05-stability-b
- Checkpoint base: https://huggingface.co/maple0617/pi05-robot32-30k
- Archivo de despliegue: `./pi05_stability_b.zip` (referenciado en la model card)
- Verificación de integridad: `./SHA256SUMS` (referenciado en la model card)
- Repositorio OpenPI: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
