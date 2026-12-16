# CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B

## Resumen

BenthicSage Qwen3.5-9B es un modelo de vision-lenguaje desarrollado por CSIRO-PhysicalAI (la agencia cientifica nacional de Australia) obtenido mediante ajuste fino de Qwen/Qwen3.5-9B sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con el esquema de clasificacion CATAMI v1.4 para el analisis de imagenes bentonicas marinas. El modelo cubre seis tareas de monitorizacion: identificacion de habitat, cobertura bentonica, ocurrencia de organismos, deteccion de fauna, salud de corales e identificacion de corales.

El problema que resuelve es la brecha de conocimiento de dominio: los modelos de vision-lenguaje generales no han aprendido CATAMI, y sin entrenamiento apenas devuelven rutas de etiquetas validas (precision cercana a cero en cobertura bentonica, identificacion de habitat y forma coralina). BenthicSage alcanza 0,818 de exactitud en identificacion de habitat y 0,854 de macro-F1 en estado de salud coralino, frente a 0,006 y 0,210 del modelo base en zero-shot.

Con 9.409.813.744 parametros y pesos en bf16 fusionados (18,8 GB en el repositorio), es un modelo denso de 9B accesible para despliegue en GPU unica, con licencia Apache 2.0 y soporte de inferencia via vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (transformers, pipeline image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento; max-model-len de 20.480 en el script de vLLM del paper |
| Tipos de cuantizacion | No disponible (solo se publican pesos bf16 fusionados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo denso de vision-lenguaje con codificador visual y modelo de lenguaje transformer. El ajuste se realizo con LoRA (rango 16, alpha 32, dropout 0,05) aplicado a todas las capas lineales del modelo de lenguaje y del codificador visual, manteniendo congelado el proyector. La optimizacion uso 3 epocas, tasa de aprendizaje 1e-4, schedule coseno con 3% de warm-up, batch global de 32 sobre 2 GPU, precision bf16 y semilla 42, con el framework LLaMA-Factory.

Los datos de entrenamiento son el split de entrenamiento de Benthic-VLBench: 42.526 peticiones, que incluyen peticiones de cobertura bentonica y peticiones agrupadas con multiples preguntas. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado durante el entrenamiento. Las respuestas son etiquetas del esquema CATAMI v1.4. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto e interpretacion de imagenes en formato conversacional (image-text-to-text) con una imagen por turno de usuario.
- Identificacion de habitat bentonico segun CATAMI (exactitud 0,818 en test).
- Estimacion de cobertura bentonica en nivel mayor y fino (exactitud 0,792 y 0,480 respectivamente).
- Deteccion de ocurrencia de organismos (balanced accuracy 0,860) y deteccion de fauna con localizacion (F1 a IoU 0,5 de 0,303 y MAE de conteo de 0,651).
- Evaluacion de estado de salud coralino (macro-F1 0,854) e identificacion de corales.
- Salida estructurada en JSON bajo instruccion (por ejemplo `{"present": true}` / `{"present": false}`).
- Modo de razonamiento (thinking) desactivable mediante `chat_template_kwargs` con `enable_thinking: False`; el paper usa decodificacion greedy con thinking desactivado.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Monitorizacion de arrecifes de coral a escala: procesar lotes de imagenes de transectos submarinos y clasificar cada imagen en el esquema CATAMI para generar informes de cobertura y salud coralina con precision de nivel mayor (0,792) sin etiquetado manual.
- Control de calidad en pipelines de ciencia ciudadana: filtrar y etiquetar imagenes enviadas por voluntarios, usando la deteccion de ocurrencia de organismos (balanced accuracy 0,860) para priorizar revision humana.
- Seguimiento temporal de salud coralina: aplicar el modelo a series de imagenes de un mismo sitio para detectar cambios en el estado de salud (macro-F1 0,854) y alertar de episodios de blanqueamiento.
- Inventario de fauna bentonica: usar la tarea de deteccion de fauna para contar organismos por imagen (MAE 0,651) y estimar abundancias relativas en estudios de biodiversidad.
- Asistencia a biologos marinos en identificacion taxonomica: consultas conversacionales con imagen y pregunta en formato CATAMI que devuelven rutas de etiquetas validas, reduciendo el tiempo de anotacion.
- Integracion en plataformas de analisis de datos oceanograficos: servir el modelo con vLLM (API compatible con OpenAI) para que aplicaciones web de gestion de datos marinos consulten imagenes y reciban respuestas JSON estructuradas.
- Clasificacion de habitat para cartografia bentonica: generar etiquetas de habitat (exactitud 0,818) que alimenten mapas de fondos marinos a partir de campanas de imagen submarina.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%, 10.000 remuestreos):

| Tarea | Metrica | BenthicSage | Modelo base, zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,818 [0,782; 0,852] | 0,006 [0,000; 0,015] |
| Identificacion de habitat | macro-F1 | 0,828 [0,786; 0,866] | 0,027 [0,000; 0,069] |
| Cobertura bentonica | accuracy, nivel mayor | 0,792 [0,750; 0,828] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | accuracy, nivel fino | 0,480 [0,404; 0,559] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel mayor | 0,507 [0,467; 0,543] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel fino | 0,321 [0,285; 0,352] | 0,000 [0,000; 0,000] |
| Ocurrencia de organismos | balanced accuracy | 0,860 [0,828; 0,891] | 0,696 [0,661; 0,729] |
| Ocurrencia de organismos | macro-F1 | 0,852 [0,795; 0,880] | 0,621 [0,549; 0,670] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,303 [0,236; 0,381] | 0,225 [0,165; 0,293] |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,651 [0,509; 0,818] | 0,970 [0,776; 1,202] |
| Salud coralina | macro-F1 de estado | 0,854 [0,817; 0,883] | 0,210 [0,180; 0,241] |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, mas activaciones y cache KV; con `max-model-len` de 20.480 y una imagen por prompt conviene reservar al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) con bf16 y contexto acotado; en GPUs de 16 GB requeriria cuantizacion, que no se distribuye en el repositorio.
- Opciones de despliegue: vLLM 0.27.1 (configuracion del paper en `scripts/serve_vllm.sh`), con `--limit-mm-per-prompt '{"image":1}'` y `--trust-remote-code`; tambien es compatible con transformers (libreria declarada en el Hub).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Benthic-VLBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-9B | 9,41B | Hasta 10.240 tokens en entrenamiento; 20.480 en vLLM | 0,818 accuracy en habitat; 0,854 macro-F1 en salud coralina | Apache 2.0 | Hugging Face, pesos bf16 fusionados |
| Qwen/Qwen3.5-9B (base, zero-shot) | 9,41B | No disponible en la informacion proporcionada | 0,006 accuracy en habitat; 0,210 macro-F1 en salud coralina | Apache 2.0 | Hugging Face |
| Otros modelos de la coleccion BenthicSage | No disponible | No disponible | No disponible | Apache 2.0 (segun la coleccion) | Hugging Face (coleccion CSIRO-PhysicalAI/benthicsage) |

No se dispone en la informacion proporcionada de comparativas con otros modelos de vision-lenguaje generalistas (por ejemplo, otros VLM de ~9B) evaluados sobre Benthic-VLBench.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de granularidad fina: la cobertura bentonica a nivel fino cae a 0,480 de exactitud y 0,321 de macro-F1, y la deteccion de fauna con localizacion obtiene F1 de 0,303 a IoU 0,5; no es adecuado para conteos precisos sin revision humana.
- Riesgo de alucinacion en rutas CATAMI: el modelo fue entrenado para devolver etiquetas del esquema, pero no hay garantia de que toda ruta generada sea valida fuera de la distribucion de entrenamiento.
- Solo soporta ingles; no hay evaluacion multilingue.
- Entrenado exclusivamente con datos bentonicos marinos alineados a CATAMI; su uso fuera de ese dominio no esta validado.
- Modo de razonamiento (thinking) desactivado en entrenamiento y en la configuracion de evaluacion del paper; activarlo puede degradar el formato de salida esperado.
- Una imagen por turno de usuario segun la configuracion de vLLM del paper (`--limit-mm-per-prompt '{"image":1}'`).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y citar el paper y el dataset.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en hardware de menos de 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Paper (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Pagina del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Codigo en GitHub: https://github.com/bingqingzhang/BenthicSage
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
