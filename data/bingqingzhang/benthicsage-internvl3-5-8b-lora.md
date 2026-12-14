# bingqingzhang/BenthicSage-InternVL3.5-8B-LoRA

## Resumen

BenthicSage-InternVL3.5-8B es un adaptador LoRA sobre el modelo vision-lenguaje InternVL3.5-8B de OpenGVLab, especializado en el analisis de imagenes bentonicas de arrecifes de coral. Lo desarrolla bingqingzhang (con datos y artefactos asociados al ecosistema CSIRO-PhysicalAI) y resuelve un problema muy concreto: los modelos vision-lenguaje generalistas no han aprendido el esquema de clasificacion CATAMI v1.4, por lo que su rendimiento en tareas de monitorizacion bentonica es practicamente nulo sin ajuste fino.

El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con CATAMI que cubre seis tareas de monitorizacion: identificacion de habitat, cobertura bentonica, presencia de organismos, deteccion de fauna, salud del coral e identificacion de coral. El repositorio contiene unicamente el adaptador LoRA (0,2 GB); los pesos fusionados solo se publican para Qwen3.5-9B en otro repositorio.

Es relevante para investigadores en ecologia marina que necesiten automatizar el etiquetado de imagenes de transectos y cuadrats con criterios taxonomicos estandarizados, y como ejemplo de adaptacion de sub-10B a dominios cientificos muy especializados con recursos de entrenamiento modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (InternVL3.5-8B) con adaptador LoRA (rank 16) |
| Parametros totales | 8B (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | secuencias de entrenamiento de hasta 10.240 tokens; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantizacion aplicable al modelo fusionado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre InternVL3.5-8B, un modelo vision-lenguaje con encoder visual y modelo de lenguaje transformer. El ajuste es LoRA con rank 16, alpha 32 y dropout 0,05, aplicado a todas las capas lineales del modelo de lenguaje y del encoder visual, manteniendo congelado el proyector. El entrenamiento usa 42.526 peticiones del split de entrenamiento de Benthic-VLBench (peticiones de cobertura bentonica y peticiones agrupadas con multiples preguntas), durante 3 epocas con tasa de aprendizaje 1e-4, schedule coseno, 3% de warm-up, batch global 32 en 2 GPUs, precision bf16 y semilla 42.

Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado. El framework de entrenamiento es LLaMA-Factory con una version fijada. En inferencia se usa la plantilla de chat `intern_vl_nosystem` (sin system prompt por defecto), sin tiling de imagen (`crop_to_patches: false`), con embeddings no atados y decodificacion greedy.

## Capacidades

- Generacion de texto e imagen-a-texto conversacional en un unico turno de usuario con la imagen primero.
- Identificacion de habitat bentonico segun CATAMI v1.4.
- Estimacion de cobertura bentonica a nivel mayor y fino.
- Deteccion de presencia de organismos (balanced accuracy 0,842).
- Deteccion y conteo de fauna (F1 a IoU 0,5 de 0,179; MAE de conteo 0,870).
- Evaluacion de salud del coral (estado de salud y forma de crecimiento).
- Identificacion de genero de coral (accuracy 0,660).
- Respuestas restringidas a etiquetas del esquema CATAMI, lo que reduce la deriva taxonomica.
- Capacidades generales heredadas del base InternVL3.5-8B (vision-lenguaje, razonamiento, codigo) potencialmente degradadas por el ajuste especializado; no documentadas en la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Monitorizacion de arrecifes a escala: procesar lotes de imagenes de transectos y cuadrats para asignar etiquetas CATAMI de habitat y cobertura, reduciendo el trabajo manual de anotacion taxonomica.
- Programas de ciencia ciudadana: pre-etiquetar imagenes subidas por voluntarios con categorias CATAMI validas antes de la revision experta, gracias a que el modelo devuelve rutas de etiqueta del esquema estandar.
- Evaluacion de salud del coral: clasificar estados de salud y formas de crecimiento en estudios de blanqueamiento, con macro-F1 de 0,824 en estado de salud.
- Inventario de fauna bentonica: detectar y contar organismos para estimaciones de abundancia relativa, usando el MAE de conteo (0,870) como indicador de error esperado.
- Identificacion taxonomica asistida: proponer genero de coral para triaje previo a la confirmacion por taxonomos, con accuracy de 0,660.
- Investigacion reproducible en ecologia marina: servir el modelo fusionado con vLLM y decodificacion greedy para obtener resultados deterministas y comparables entre estudios.
- Generacion de datasets etiquetados: usar las predicciones como pre-anotacion para acelerar la construccion de nuevos conjuntos alineados con CATAMI.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%; Z0 es el modelo base sin ajuste con las mismas peticiones):

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,792 [0,755; 0,828] | 0,002 [0,000; 0,007] |
| Identificacion de habitat | macro-F1 | 0,768 [0,710; 0,817] | 0,003 [0,000; 0,011] |
| Cobertura bentonica | accuracy nivel mayor | 0,740 [0,690; 0,792] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | accuracy nivel fino | 0,442 [0,378; 0,516] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1 nivel mayor | 0,447 [0,399; 0,486] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1 nivel fino | 0,270 [0,236; 0,294] | 0,000 [0,000; 0,000] |
| Presencia de organismos | balanced accuracy | 0,842 [0,806; 0,875] | 0,650 [0,608; 0,691] |
| Presencia de organismos | macro-F1 | 0,817 [0,756; 0,849] | 0,622 [0,547; 0,677] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,179 [0,127; 0,238] | 0,067 [0,034; 0,108] |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,870 [0,672; 1,104] | 1,046 [0,843; 1,283] |
| Salud del coral | macro-F1 estado de salud | 0,824 [0,786; 0,855] | 0,161 [0,131; 0,194] |
| Salud del coral | accuracy de forma | 0,846 [0,793; 0,894] | 0,000 [0,000; 0,000] |
| Identificacion de coral | accuracy de genero | 0,660 [0,581; 0,736] | 0,104 [0,057; 0,155] |
| Identificacion de coral | macro-F1 de genero | 0,606 [0,509; 0,689] | 0,101 [0,056; 0,146] |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo fusionado resultante tiene 8B parametros.
- VRAM estimada para inferencia del modelo fusionado: aproximadamente 16 GB en bf16/fp16; en torno a 8-10 GB con cuantizacion de 8 bits y 5-6 GB en 4 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para servicio con vLLM en produccion; RTX 4090 (24 GB) suficiente para bf16; GPUs consumer de 8-12 GB solo con cuantizacion.
- Entrenamiento: 2 GPUs con batch global 32 en bf16 (tipo de GPU no especificado en la model card).
- Despliegue: vLLM mediante `scripts/serve_vllm.sh` del repositorio de codigo, con `crop_to_patches: false` y embeddings no atados; LLaMA-Factory para fusionar el adaptador. Soporte de llama.cpp u Ollama no documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage-InternVL3.5-8B (LoRA) | 8B | 10.240 tokens en entrenamiento | Bentos marino, CATAMI | apache-2.0 | Adaptador en HF; fusionado solo para Qwen3.5-9B |
| BenthicSage-Qwen3.5-9B | 9B | no disponible | Bentos marino, CATAMI | no disponible | Pesos fusionados en HF (CSIRO-PhysicalAI) |
| InternVL3.5-8B (base) | 8B | no disponible | Vision-lenguaje general | apache-2.0 | HF (OpenGVLab) |

No se dispone de datos de benchmarks de otros modelos especializados en CATAMI para una comparacion cuantitativa directa; el unico punto de referencia publicado es el propio modelo base en modo zero-shot.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere fusionarlo con OpenGVLab/InternVL3_5-8B-HF usando la version fijada de LLaMA-Factory para obtener un modelo servible.
- Los pesos fusionados solo se publican para Qwen3.5-9B; para InternVL3.5-8B hay que realizar la fusion manualmente.
- Rendimiento bajo en deteccion de fauna (F1 a IoU 0,5 de 0,179) y en cobertura bentonica a nivel fino (accuracy 0,442, macro-F1 0,270): no apto para sustitucion completa de anotacion experta en esas tareas.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion taxonomica fuera de las etiquetas CATAMI v1.4; el diseno restringe respuestas a ese esquema, pero no se documenta un mecanismo de validacion en produccion.
- Sesgos no documentados: la model card no detalla la composicion geografica o taxonomica del dataset de entrenamiento, lo que limita la evaluacion de sesgos por region o especie.
- Licencia apache-2.0 para el adaptador y el base, pero los datos de entrenamiento conservan sus propias licencias (ver la dataset card).
- Inferencia pensada para un unico turno con decodificacion greedy y thinking desactivado; usos fuera de ese protocolo no estan evaluados.
- Sin resultados publicados en benchmarks generales (MMLU, HumanEval, GSM8K): el ajuste puede degradar capacidades generales del base, no medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-InternVL3.5-8B-LoRA
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B-HF
- Pesos fusionados Qwen3.5-9B: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Codigo: https://github.com/bingqingzhang/BenthicSage
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Paper: pendiente de publicacion ("CATAMI-aligned benchmark and vision-language foundation models for benthic image analysis")
