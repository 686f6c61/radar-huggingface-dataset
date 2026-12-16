# CSIRO-PhysicalAI/BenthicSage-InternVL3.5-8B-LoRA

## Resumen

BenthicSage-InternVL3.5-8B-LoRA es un adaptador LoRA desarrollado por CSIRO-PhysicalAI sobre el modelo base OpenGVLab/InternVL3_5-8B-HF, un modelo vision-language de 8.000 millones de parametros. El adaptador especializa el modelo para el analisis de imagenes bentonicas marinas (arrecifes de coral y fondos marinos) siguiendo el esquema de clasificacion CATAMI v1.4, un estandar australiano para la anotacion de habitats bentonicos.

El problema que resuelve es concreto: los modelos vision-language generales no conocen CATAMI. Segun la model card, el modelo base sin entrenamiento obtiene puntuaciones cercanas a cero en tareas como identificacion de habitat o cobertura bentonica, porque no devuelve rutas de etiquetas CATAMI validas. El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench (42.526 peticiones) para cubrir seis tareas de monitorizacion: identificacion de habitat, cobertura bentonica, ocurrencia de organismos, deteccion de fauna, salud coralina e identificacion de corales.

Es relevante porque demuestra un caso de uso cientifico aplicado de fine-tuning con LoRA sobre un VLM abierto, con evaluacion rigurosa (intervalos bootstrap al 95 %) y publicacion conjunta de benchmark, codigo y pesos. El repositorio contiene solo el adaptador (0,2 GB); los pesos fusionados solo se publican para la variante Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base: InternVL3.5-8B); adaptador LoRA sobre capas lineales del LLM y del encoder de vision |
| Parametros totales | 8.000 millones (modelo base); tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 10.240 tokens; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en bf16 segun la configuracion de entrenamiento) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusion con el modelo base para servir |

## Arquitectura y entrenamiento

El modelo base InternVL3.5-8B es un transformer vision-language que combina un encoder de vision con un modelo de lenguaje. El adaptador LoRA se aplica con rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales del modelo de lenguaje y del encoder de vision, dejando el proyector congelado. El entrenamiento se realizo con LLaMA-Factory durante 3 epocas, con tasa de aprendizaje 1e-4, schedule coseno, 3 % de warm-up, batch global de 32 en 2 GPU, precision bf16 y semilla 42.

Los datos provienen del split de entrenamiento de Benthic-VLBench: 42.526 peticiones que incluyen peticiones de cobertura bentonica y peticiones agrupadas con multiples preguntas. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado. La inferencia se hace con decodificacion greedy, sin image tiling (`crop_to_patches: false`), con embeddings no atados y usando la plantilla de chat `intern_vl_nosystem` (sin prompt de sistema por defecto). No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Analisis de imagenes bentonicas marinas con respuestas alineadas al esquema CATAMI v1.4.
- Identificacion de habitat bentonico (accuracy 0,792 en el split de test).
- Estimacion de cobertura bentonica a nivel mayor y fino (accuracy 0,740 y 0,442 respectivamente).
- Deteccion de ocurrencia de organismos (balanced accuracy 0,842).
- Deteccion de fauna con localizacion (F1 a IoU 0,5 de 0,179) y conteo (MAE de 0,870).
- Evaluacion de salud coralina (macro-F1 de estado de salud 0,824, accuracy de forma 0,846).
- Identificacion de genero de coral (accuracy 0,660).
- Conversacion image-text-to-text de un solo turno de usuario con la imagen primero.
- Capacidades generales heredadas del modelo base InternVL3.5-8B (no evaluadas en esta ficha).
- Soporte de tool calling, agentes o modo thinking: no disponible en la configuracion publicada (el thinking se desactiva explicitamente).

## Casos de uso

- Monitorizacion de arrecifes de coral a gran escala: el modelo clasifica imagenes de transectos submarinos en categorias CATAMI, permitiendo procesar automaticamente miles de fotogramas de campanas de buceo o vehiculos submarinos sin anotacion manual.
- Evaluacion de salud coralina en programas de conservacion: con macro-F1 de 0,824 en estado de salud y 0,846 en forma, sirve para priorizar zonas con signos de blanqueamiento o enfermedad en informes periodicos.
- Inventario de biodiversidad bentonica: la deteccion de ocurrencia de organismos (balanced accuracy 0,842) permite generar listas de presencia por sitio para estudios de ecologia marina.
- Seguimiento temporal de cobertura bentonica: comparar estimaciones de cobertura mayor y fina entre campanas anuales para detectar cambios en la comunidad bentonica, con la cautela de la menor precision a nivel fino (0,442).
- Clasificacion de genero de coral en estudios taxonomicos: accuracy de 0,660 en genero, util como primer filtro para revision humana en inventarios de corales.
- Conteo de fauna en imagenes: con un MAE de 0,870, puede apoyar estimaciones de abundancia de peces u otros organismos visibles, siempre con validacion humana dado el bajo F1 de localizacion (0,179).
- Integracion en pipelines de investigacion reproducibles: al publicarse codigo, benchmark y adaptador, los grupos de investigacion pueden reproducir el entrenamiento o adaptarlo a otros esquemas de clasificacion.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap al 95 %):

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,792 [0,755; 0,828] | 0,002 [0,000; 0,007] |
| Identificacion de habitat | macro-F1 | 0,768 [0,710; 0,817] | 0,003 [0,000; 0,011] |
| Cobertura bentonica | accuracy, nivel mayor | 0,740 [0,690; 0,792] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | accuracy, nivel fino | 0,442 [0,378; 0,516] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel mayor | 0,447 [0,399; 0,486] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel fino | 0,270 [0,236; 0,294] | 0,000 [0,000; 0,000] |
| Ocurrencia de organismos | balanced accuracy | 0,842 [0,806; 0,875] | 0,650 [0,608; 0,691] |
| Ocurrencia de organismos | macro-F1 | 0,817 [0,756; 0,849] | 0,622 [0,547; 0,677] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,179 [0,127; 0,238] | 0,067 [0,034; 0,108] |
| Deteccion de fauna | count MAE (menor es mejor) | 0,870 [0,672; 1,104] | 1,046 [0,843; 1,283] |
| Salud coralina | macro-F1 de estado de salud | 0,824 [0,786; 0,855] | 0,161 [0,131; 0,194] |
| Salud coralina | accuracy de forma | 0,846 [0,793; 0,894] | 0,000 [0,000; 0,000] |
| Identificacion de coral | accuracy de genero | 0,660 [0,581; 0,736] | 0,104 [0,057; 0,155] |
| Identificacion de coral | macro-F1 de genero | 0,606 [0,509; 0,689] | 0,101 [0,056; 0,146] |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 8.000 millones de parametros en bf16 requiere aproximadamente 16 GB de pesos mas memoria para KV cache y el encoder de vision; el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 2 GPU (modelo no especificado) con batch global de 32 y bf16.
- Cabe en GPU de consumo: no disponible; con cuantizacion a 4 bits un modelo de 8B suele caber en GPUs de 16-24 GB, pero no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM (script `scripts/serve_vllm.sh` en el repositorio de codigo); el adaptador debe fusionarse primero con el modelo base mediante `python -m benthicsage.train export`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage-InternVL3.5-8B-LoRA | 8B (base) | hasta 10.240 tokens en entrenamiento | Ver tabla de benchmarks | Apache-2.0 | Adaptador LoRA en HF |
| BenthicSage-Qwen3.5-9B | 9B (base) | no disponible | Resultados en el paper (no detallados en esta ficha) | no disponible | Pesos fusionados en HF |
| OpenGVLab/InternVL3_5-8B-HF (base) | 8B | no disponible | Zero-shot en Benthic-VLBench: cerca de 0 en varias tareas | no disponible | Pesos completos en HF |

No se han proporcionado datos de otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo base sin entrenamiento casi nunca devuelve rutas CATAMI validas; aunque el adaptador corrige esto en gran medida, las respuestas deben validarse, especialmente en tareas con bajo rendimiento.
- Deteccion de fauna: el F1 a IoU 0,5 de 0,179 es bajo; la localizacion de fauna no es fiable y requiere revision humana.
- Cobertura bentonica a nivel fino: accuracy de 0,442 y macro-F1 de 0,270, insuficientes para uso autonomo en clasificacion fina.
- Limitaciones de idioma: solo ingles.
- Restricciones de licencia: Apache-2.0, permite uso comercial, pero debe verificarse la licencia del modelo base OpenGVLab/InternVL3_5-8B-HF, no disponible en esta ficha.
- Requiere fusionar el adaptador con el modelo base antes de servir; no es un modelo autonomo.
- Configuracion de inferencia especifica: decodificacion greedy, thinking desactivado, sin image tiling y con embeddings no atados; desviarse de esta configuracion puede degradar los resultados.
- Los intervalos de confianza son amplios en varias tareas (por ejemplo, F1 de fauna entre 0,127 y 0,238), lo que indica incertidumbre considerable.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-InternVL3.5-8B-LoRA
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B-HF
- Modelo fusionado Qwen3.5-9B: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Paper (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Pagina del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Repositorio de codigo: https://github.com/bingqingzhang/BenthicSage
