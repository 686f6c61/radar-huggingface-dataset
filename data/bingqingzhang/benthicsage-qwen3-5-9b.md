# bingqingzhang/BenthicSage-Qwen3.5-9B

## Resumen

BenthicSage Qwen3.5-9B es un modelo de vision-lenguaje especializado en ecologia marina bentonica, desarrollado por bingqingzhang (vinculado a CSIRO-PhysicalAI) como un ajuste fino de Qwen/Qwen3.5-9B. Resuelve un problema concreto: los modelos generales de vision-lenguaje no han aprendido el esquema de clasificacion CATAMI v1.4, el estandar usado en el monitoreo de arrecifes de coral y fondos marinos. El modelo se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con CATAMI que cubre seis tareas de monitoreo bentonico.

La relevancia actual radica en que automatiza tareas de anotacion que tradicionalmente requieren taxonomos expertos, con mejoras dramaticas frente al modelo base sin ajustar: la identificacion de habitat pasa de 0,006 a 0,818 de accuracy, y la salud coralina de 0,210 a 0,854 de macro-F1. El modelo tiene 9.409.813.744 parametros y se distribuye en pesos bf16 fusionados (18,8 GB) bajo licencia Apache-2.0.

Es un modelo de un solo proposito, orientado a inferencia con una imagen por turno y modo thinking desactivado, pensado para pipelines de analisis de imagenes submarinas mas que para conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-9B, ajuste LoRA fusionado) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | hasta 10.240 tokens en entrenamiento; servido con `--max-model-len 20480` |
| Tipos de cuantizacion | no disponible (el repo contiene pesos bf16 fusionados) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 18,8 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (servido con vLLM 0.27.1) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer vision-lenguaje con encoder visual y modelo de lenguaje. El ajuste se realizo con LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a todas las capas lineales del modelo de lenguaje y del encoder visual, manteniendo el proyector congelado. El entrenamiento uso 42.526 peticiones del split de entrenamiento de Benthic-VLBench (peticiones de cobertura bentonica y peticiones multi-pregunta agrupadas), durante 3 epocas con learning rate 1e-4, schedule coseno, 3% de warm-up, batch global de 32 sobre 2 GPUs, precision bf16 y semilla 42. El framework empleado fue LLaMA-Factory.

Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo thinking desactivado durante el entrenamiento. La innovacion principal no es arquitectonica sino de dominio: el ajuste ensena al modelo a producir rutas de etiquetas CATAMI validas, algo que el modelo base apenas logra en zero-shot. Los pesos publicados son los bf16 fusionados resultantes del LoRA.

## Capacidades

- Analisis de imagenes submarinas y bentonicas con respuesta en formato estructurado (JSON o rutas CATAMI).
- Identificacion de habitat bentonico (accuracy 0,818 en el test split).
- Estimacion de cobertura bentonica a nivel mayor y fino (accuracy 0,792 y 0,480 respectivamente).
- Deteccion de ocurrencia de organismos (balanced accuracy 0,860).
- Deteccion de fauna con localizacion (F1 a IoU 0,5 de 0,303) y conteo (MAE 0,651).
- Evaluacion de salud coralina (macro-F1 de estado 0,854; accuracy de forma 0,873).
- Identificacion de genero de coral (accuracy 0,701).
- Respuesta a preguntas de presencia/ausencia con salida JSON booleana.
- Procesamiento de una imagen por turno de usuario; no esta disenado para conversacion multi-turno ni para multiples imagenes por prompt.
- Capacidades generales heredadas de Qwen3.5-9B: no documentadas especificamente en la model card para este ajuste.

## Casos de uso

- Anotacion automatizada de transectos de video submarino: el modelo procesa fotogramas individuales y devuelve rutas CATAMI para habitat y cobertura, reduciendo el trabajo de anotacion manual de taxonomos.
- Monitorizacion de salud de arrecifes: clasifica el estado de salud y la forma coralina por imagen, permitiendo detectar episodios de blanqueamiento en campanas de seguimiento con la precision reportada (macro-F1 0,854).
- Inventario de biodiversidad bentonica: responde consultas de presencia/ausencia de taxones concretos en formato JSON, integrable en bases de datos de ocurrencia.
- Deteccion y conteo de fauna en imagenes: util para estimar abundancia de organismos visibles, con MAE de 0,651 en conteo sobre el benchmark.
- Identificacion taxonomica asistida a nivel de genero de coral: apoya a biologos marinos en la clasificacion preliminar de especimenes fotografiados (accuracy 0,701).
- Preprocesado en pipelines de ciencia ciudadana: filtra y etiqueta imagenes subidas por voluntarios antes de la revision experta, usando la API compatible con OpenAI de vLLM.
- Evaluacion comparativa de modelos de vision-lenguaje en dominio marino: sirve como referencia alineada con CATAMI para medir la brecha de los modelos generales (que obtienen cerca de cero en varias tareas).

## Benchmarks y rendimiento

Resultados en el test split de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%):

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,818 [0,782; 0,852] | 0,006 [0,000; 0,015] |
| Identificacion de habitat | macro-F1 | 0,828 [0,786; 0,866] | 0,027 [0,000; 0,069] |
| Cobertura bentonica | accuracy nivel mayor | 0,792 [0,750; 0,828] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | accuracy nivel fino | 0,480 [0,404; 0,559] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1 nivel mayor | 0,507 [0,467; 0,543] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1 nivel fino | 0,321 [0,285; 0,352] | 0,000 [0,000; 0,000] |
| Ocurrencia de organismos | balanced accuracy | 0,860 [0,828; 0,891] | 0,696 [0,661; 0,729] |
| Ocurrencia de organismos | macro-F1 | 0,852 [0,795; 0,880] | 0,621 [0,549; 0,670] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,303 [0,236; 0,381] | 0,225 [0,165; 0,293] |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,651 [0,509; 0,818] | 0,970 [0,776; 1,202] |
| Salud coralina | macro-F1 de estado | 0,854 [0,817; 0,883] | 0,210 [0,180; 0,241] |
| Salud coralina | accuracy de forma | 0,873 [0,822; 0,920] | 0,004 [0,000; 0,015] |
| Identificacion de coral | accuracy de genero | 0,701 [0,626; 0,775] | 0,188 [0,126; 0,253] |
| Identificacion de coral | macro-F1 de genero | 0,638 [0,539; 0,724] | 0,141 [0,096; 0,184] |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19-20 GB solo para pesos, mas memoria para el encoder visual, KV cache y overhead de vLLM; en la practica se recomienda 24 GB o mas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090/A6000 (24 GB) para bf16; GPUs de 16 GB requeririan cuantizacion no publicada en el repo.
- Cabe en GPU de consumo (RTX 4090, 24 GB) en bf16, con margen ajustado para contexto largo.
- Despliegue: vLLM 0.27.1 con `--max-model-len 20480`, `--limit-mm-per-prompt '{"image":1}'` y `--trust-remote-code`; el entrenamiento uso LLaMA-Factory. No se documentan opciones para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El codigo de inferencia por lotes esta en `python -m benthicsage.infer` del repositorio del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-9B | 9,4 B | hasta 20.480 tokens servidos | Alto en tareas CATAMI (ver tabla) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,4 B | no disponible | Cerca de cero en habitat, cobertura y forma coralina en zero-shot | Apache-2.0 | Hugging Face |
| Otros BenthicSage (coleccion CSIRO-PhysicalAI) | no disponible | no disponible | no disponible | no disponible | Coleccion en Hugging Face |

No se dispone de datos de benchmarks de otros modelos de vision-lenguaje especializados en bentos en la informacion proporcionada para una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Modelo de un solo proposito: el ajuste esta orientado a tareas CATAMI; su rendimiento en tareas generales de vision-lenguaje no esta documentado y puede haberse degradado.
- Idioma: solo entrenado y evaluado en ingles.
- Cobertura bentonica a nivel fino limitada: accuracy de 0,480 y macro-F1 de 0,321, notablemente inferior al nivel mayor.
- Deteccion de fauna con localizacion moderada: F1 a IoU 0,5 de 0,303, insuficiente para aplicaciones que exijan localizacion precisa.
- Requiere formato de peticion especifico (imagen primero, una sola imagen por turno, thinking desactivado, decodificacion greedy); desviarse puede degradar las respuestas.
- Riesgo de alucinacion de rutas CATAMI fuera del esquema o de taxones no presentes; las salidas deben validarse contra CATAMI v1.4.
- Sesgos conocidos: no documentados; el rendimiento puede variar segun sitio, calidad de imagen y condiciones de iluminacion submarina.
- Licencia Apache-2.0 permite uso comercial del modelo, pero los datos de entrenamiento conservan sus propias licencias (consultar la dataset card).
- La publicacion cientifica asociada aun no esta disponible (enlace pendiente), por lo que faltan detalles metodologicos y de evaluacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo: https://github.com/bingqingzhang/BenthicSage
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Paper (enlace pendiente): CATAMI-aligned benchmark and vision-language foundation models for benthic image analysis
