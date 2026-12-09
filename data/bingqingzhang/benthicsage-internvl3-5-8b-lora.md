# bingqingzhang/BenthicSage-InternVL3.5-8B-LoRA

## Resumen

BenthicSage-InternVL3.5-8B-LoRA es un adaptador LoRA para el modelo vision-lenguaje InternVL3.5-8B de OpenGVLab, especializado en el analisis de imagenes bentonicas de arrecifes de coral. Lo desarrolla bingqingzhang y resuelve un problema concreto: los modelos vision-lenguaje generalistas no han aprendido el esquema de clasificacion CATAMI v1.4, el estandar usado en monitorizacion marina, por lo que fallan al responder preguntas sobre cobertura bentonica, salud del coral o identificacion de organismos.

El adaptador se entrena sobre Benthic-VLBench, un benchmark alineado con CATAMI que cubre seis tareas de monitorizacion (identificacion de habitat, cobertura bentonica, presencia de organismos, deteccion de fauna, salud del coral e identificacion de coral). La relevancia actual reside en que demuestra que un ajuste LoRA relativamente ligero (rango 16) sobre un modelo de 8B puede transformar un modelo generalista en una herramienta de dominio con precisiones cercanas al 80% en varias tareas, donde el modelo base sin ajustar obtiene practicamente cero.

El repositorio contiene unicamente los pesos del adaptador (0,2 GB); los pesos fusionados solo se publican para la variante Qwen3.5-9B. El modelo esta pensado para inferencia de un solo turno, con la imagen primero y decodificacion greedy, sin modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (InternVL3.5) con adaptador LoRA |
| Parametros totales | 8B (modelo base InternVL3.5-8B); el adaptador LoRA anade un subconjunto de parametros entrenables, no disponible el conteo exacto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | secuencias de entrenamiento de hasta 10.240 tokens; contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base fusionado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); los pesos fusionados se exportan via LLaMA-Factory |

## Arquitectura y entrenamiento

El adaptador se aplica sobre InternVL3.5-8B, un modelo vision-lenguaje que combina un codificador visual con un modelo de lenguaje. El ajuste LoRA usa rango 16, alpha 32 y dropout 0,05, aplicado sobre todas las capas lineales del modelo de lenguaje y del codificador visual, manteniendo congelado el proyector. El entrenamiento se realizo con LLaMA-Factory durante 3 epocas, learning rate 1e-4, schedule coseno, 3% de warm-up, batch global de 32 en 2 GPUs, precision bf16 y semilla 42.

Los datos provienen del split de entrenamiento de Benthic-VLBench: 42.526 peticiones que incluyen peticiones de cobertura bentonica y peticiones agrupadas de multiples preguntas. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan a 10.240 tokens, con el modo thinking desactivado. El modelo base se sirve con la plantilla de chat `intern_vl_nosystem` (sin system prompt por defecto), sin tiling de imagen (`crop_to_patches: false`) y con embeddings no atados.

## Capacidades

- Generacion de texto e image-text-to-text: responde preguntas en lenguaje natural sobre imagenes bentonicas.
- Identificacion de habitat segun el esquema CATAMI v1.4.
- Estimacion de cobertura bentonica a nivel mayor y fino.
- Deteccion de presencia de organismos (occurrence).
- Deteccion de fauna con localizacion aproximada (evaluada con F1 a IoU 0,5 y MAE de conteo).
- Evaluacion de salud del coral (estado de salud y forma).
- Identificacion de genero de coral.
- Respuestas estructuradas como rutas de etiquetas CATAMI.
- Inferencia de un solo turno con decodificacion greedy; no soporta modo thinking en el flujo recomendado.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Monitorizacion de arrecifes a escala: procesar lotes de imagenes de transectos submarinos y obtener etiquetas CATAMI de habitat y cobertura, sustituyendo parte del etiquetado manual por expertos.
- Evaluacion de salud del coral: clasificar el estado de salud y la forma de colonias de coral para detectar episodios de blanqueamiento o enfermedad en campanas de seguimiento.
- Inventario de biodiversidad bentonica: detectar presencia de organismos y estimar conteos de fauna para informes de estado ecologico.
- Identificacion taxonomica asistida: proponer genero de coral a partir de imagenes para priorizar la revision de taxonomos.
- Investigacion en ecologia marina: generar etiquetas CATAMI consistentes para construir series temporales comparables entre sitios y anos.
- Control de calidad de datasets: usar el modelo como pre-etiquetador y marcar discrepancias frente a anotaciones humanas para revision.
- Docencia y formacion: servir como asistente que responde preguntas sobre categorias CATAMI a partir de imagenes de ejemplo.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%):

| Tarea | Metrica | BenthicSage | Base zero-shot |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,792 | 0,002 |
| Identificacion de habitat | macro-F1 | 0,768 | 0,003 |
| Cobertura bentonica | accuracy nivel mayor | 0,740 | 0,000 |
| Cobertura bentonica | accuracy nivel fino | 0,442 | 0,000 |
| Cobertura bentonica | macro-F1 nivel mayor | 0,447 | 0,000 |
| Cobertura bentonica | macro-F1 nivel fino | 0,270 | 0,000 |
| Presencia de organismos | balanced accuracy | 0,842 | 0,650 |
| Presencia de organismos | macro-F1 | 0,817 | 0,622 |
| Deteccion de fauna | F1 a IoU 0,5 | 0,179 | 0,067 |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,870 | 1,046 |
| Salud del coral | macro-F1 estado de salud | 0,824 | 0,161 |
| Salud del coral | accuracy de forma | 0,846 | 0,000 |
| Identificacion de coral | accuracy de genero | 0,660 | 0,104 |
| Identificacion de coral | macro-F1 de genero | 0,606 | 0,101 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 8B en bf16 se requiere aproximadamente 16-20 GB solo para pesos, mas memoria para activaciones e imagenes.
- GPU recomendadas: A100 o H100 para servicio con vLLM; el flujo documentado usa 2 GPUs para entrenamiento.
- GPU de consumo: probable en RTX 4090 (24 GB) con cuantizacion, aunque no se documenta en la informacion disponible.
- Despliegue: fusion del adaptador con LLaMA-Factory y servicio con vLLM mediante `scripts/serve_vllm.sh`; no se documentan opciones con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage-InternVL3.5-8B-LoRA | 8B (base) + LoRA | 10.240 tokens en entrenamiento | Bentos marino / CATAMI | Apache-2.0 | Adaptador en HF |
| InternVL3.5-8B (base) | 8B | no disponible | General vision-lenguaje | Apache-2.0 | HF |
| BenthicSage-Qwen3.5-9B | 9B | no disponible | Bentos marino / CATAMI | no disponible | Pesos fusionados en HF |

La comparativa cuantitativa con otros modelos de dominio marino no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha validado en ingles; no se documenta soporte multilingue.
- El rendimiento en deteccion de fauna es bajo (F1 a IoU 0,5 de 0,179), por lo que no es adecuado como detector de objetos fiable.
- La cobertura bentonica a nivel fino obtiene macro-F1 de 0,270, insuficiente para sustituir la anotacion experta en ese nivel de detalle.
- Riesgo de alucinacion: aunque el ajuste mejora la validez de las rutas CATAMI, el modelo puede generar etiquetas fuera del esquema en casos ambiguos.
- Sesgos derivados de los sitios y condiciones de captura presentes en Benthic-VLBench; el rendimiento puede degradarse en nuevos habitats o condiciones de imagen distintas.
- El flujo recomendado es de un solo turno con decodificacion greedy; no se ha evaluado en conversaciones multi-turno ni con modo thinking.
- Requiere fusionar el adaptador con el base y servir con la configuracion exacta (sin tiling, embeddings no atados, plantilla `intern_vl_nosystem`); desviarse de ella puede degradar resultados.
- La licencia Apache-2.0 cubre el adaptador, pero los datos de entrenamiento conservan sus propias licencias; conviene revisar la dataset card antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-InternVL3.5-8B-LoRA
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B-HF
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Repositorio de codigo: https://github.com/bingqingzhang/BenthicSage
- Coleccion BenthicSage: https://huggingface.co/collections/bingqingzhang/benthicsage-6b13726ddf931a582625944a
- Variante fusionada Qwen3.5-9B: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Paper: pendiente de publicacion segun la model card
