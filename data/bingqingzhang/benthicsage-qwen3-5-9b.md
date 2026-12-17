# bingqingzhang/BenthicSage-Qwen3.5-9B

## Resumen

BenthicSage Qwen3.5-9B es un modelo vision-lenguaje especializado en análisis de imágenes bentónicas (fondos marinos, arrecifes de coral) desarrollado por bingqingzhang en colaboración con CSIRO-PhysicalAI. Se trata de un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-9B, entrenado sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con el esquema de clasificación CATAMI v1.4 que cubre seis tareas de monitorización bentónica: identificación de hábitat, cobertura bentónica, ocurrencia de organismos, detección de fauna, salud coralina e identificación de corales.

El modelo resuelve un problema concreto: los modelos vision-lenguaje generales actuales no han aprendido el esquema taxonómico CATAMI, por lo que sus puntuaciones en tareas de cobertura bentónica, identificación de hábitat y forma coralina son prácticamente nulas en zero-shot. BenthicSage alcanza precisiones de 0,818 en identificación de hábitat y 0,860 de balanced accuracy en ocurrencia de organismos, lo que lo convierte en una herramienta práctica para ecología marina automatizada.

Con 9.409.813.744 parámetros y pesos en bf16 fusionados (18,8 GB en el repositorio), el modelo se distribuye bajo licencia Apache 2.0 y está pensado para despliegue con vLLM 0.27.1 con decodificación greedy y modo thinking desactivado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-9B (transformer multimodal, imagen-texto-a-texto) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 10.240 tokens en entrenamiento; 20.480 tokens configurados en el ejemplo de despliegue vLLM |
| Tipos de cuantización | no disponible (el repositorio contiene pesos bf16 fusionados) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

BenthicSage Qwen3.5-9B parte de Qwen/Qwen3.5-9B, un modelo vision-lenguaje multimodal con codificador de visión y modelo de lenguaje. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a todas las capas lineales del modelo de lenguaje y del codificador de visión, manteniendo congelado el proyector. El entrenamiento usó el split de entrenamiento de Benthic-VLBench con 42.526 peticiones (peticiones de cobertura bentónica y peticiones agrupadas de múltiples preguntas).

La optimización se llevó a cabo durante 3 épocas con tasa de aprendizaje 1e-4, schedule coseno, 3% de warm-up, batch global de 32 en 2 GPU, precisión bf16 y semilla 42. Las imágenes de entrada se reducen a un máximo de 524.288 píxeles y las secuencias llegan hasta 10.240 tokens con el modo thinking desactivado. El framework utilizado fue LLaMA-Factory con la configuración `configs/train/vlb_q35_9b.yaml` del repositorio de código. Los pesos publicados son los pesos bf16 fusionados tras el ajuste LoRA.

## Capacidades

- Generación de texto multimodal a partir de imágenes y texto (pipeline image-text-to-text).
- Identificación de hábitat bentónico según el esquema CATAMI v1.4.
- Estimación de cobertura bentónica a nivel mayor y fino.
- Detección de ocurrencia de organismos (presencia/ausencia por categoría CATAMI).
- Detección de fauna con localización (F1 a IoU 0,5) y conteo (MAE).
- Evaluación de salud coralina (estado de salud por macro-F1).
- Identificación de corales y forma coralina.
- Respuestas en formato JSON estructurado cuando se solicita (por ejemplo, `{"present": true}` o `{"present": false}`).
- Soporte de conversación de un solo turno de usuario con imagen primero y texto de petición después.
- Modo thinking desactivable mediante `chat_template_kwargs` (`enable_thinking: False`).
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Monitorización de arrecifes de coral a gran escala: el modelo clasifica imágenes de transectos subacuáticos en categorías CATAMI (hábitat, cobertura, organismos) con precisión de 0,818 en hábitat y 0,860 de balanced accuracy en ocurrencia, lo que permite procesar lotes de imágenes de campañas de buceo o vehículos autónomos submarinos sin revisión manual exhaustiva.
- Evaluación de salud coralina en programas de conservación: con un macro-F1 de 0,854 en estado de salud, el modelo puede priorizar imágenes con signos de blanqueamiento o enfermedad para inspección humana, reduciendo el volumen de revisión manual en estudios de seguimiento.
- Detección y conteo de fauna bentónica: la tarea de detección de fauna (F1 a IoU 0,5 de 0,303 y MAE de conteo de 0,651) permite generar estimaciones preliminares de abundancia de organismos en imágenes de cuadrantes, útiles como primer filtro antes de anotación experta.
- Análisis de cobertura bentónica para informes de impacto ambiental: el modelo devuelve etiquetas CATAMI a nivel mayor (precisión 0,792) y fino (0,480), lo que sirve para caracterizar comunidades bentónicas en estudios de línea base de proyectos costeros o marinos.
- Integración en pipelines de ciencia ciudadana: al servir con vLLM y API compatible con OpenAI, el modelo puede procesar imágenes enviadas por voluntarios y devolver clasificaciones CATAMI estructuradas en JSON, facilitando la agregación automática de observaciones.
- Investigación en ecología marina reproducible: el modelo y el benchmark Benthic-VLBench permiten comparar métodos de visión-lenguaje sobre las mismas seis tareas y métricas, con intervalos bootstrap del 95% publicados, lo que facilita la evaluación rigurosa de nuevos ajustes.
- Clasificación de imágenes de vehículos autónomos submarinos (AUV/ROV): el modelo acepta imágenes reducidas a 524.288 píxeles y secuencias de hasta 10.240 tokens, adecuado para procesar fotogramas individuales en flujos de inspección de arrecifes o fondos marinos.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%, 10.000 remuestreos; Z0 es el modelo base sin ajuste con las mismas peticiones y sin la lista de etiquetas CATAMI):

| Tarea | Métrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificación de hábitat | accuracy | 0,818 [0,782; 0,852] | 0,006 [0,000; 0,015] |
| Identificación de hábitat | macro-F1 | 0,828 [0,786; 0,866] | 0,027 [0,000; 0,069] |
| Cobertura bentónica | accuracy, nivel mayor | 0,792 [0,750; 0,828] | 0,000 [0,000; 0,000] |
| Cobertura bentónica | accuracy, nivel fino | 0,480 [0,404; 0,559] | 0,000 [0,000; 0,000] |
| Cobertura bentónica | macro-F1, nivel mayor | 0,507 [0,467; 0,543] | 0,000 [0,000; 0,000] |
| Cobertura bentónica | macro-F1, nivel fino | 0,321 [0,285; 0,352] | 0,000 [0,000; 0,000] |
| Ocurrencia de organismos | balanced accuracy | 0,860 [0,828; 0,891] | 0,696 [0,661; 0,729] |
| Ocurrencia de organismos | macro-F1 | 0,852 [0,795; 0,880] | 0,621 [0,549; 0,670] |
| Detección de fauna | F1 a IoU 0,5 | 0,303 [0,236; 0,381] | 0,225 [0,165; 0,293] |
| Detección de fauna | MAE de conteo (menor es mejor) | 0,651 [0,509; 0,818] | 0,970 [0,776; 1,202] |
| Salud coralina | macro-F1 de estado de salud | 0,854 [0,817; 0,883] | 0,210 [0,180; 0,241] |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV-cache; se recomienda al menos 24 GB de VRAM para una imagen por petición con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con una imagen por prompt; en GPUs de 16 GB sería necesario cuantizar (no se publican pesos cuantizados en el repositorio).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con una imagen por prompt; en GPUs de 16 GB no está garantizado sin cuantización.
- Opciones de despliegue: vLLM 0.27.1 (configuración usada en el paper, con `--max-model-len 20480`, `--limit-mm-per-prompt '{"image":1}'` y `--trust-remote-code`); compatible con transformers y con endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-9B | 9,41 B | hasta 10.240 en entrenamiento; 20.480 en despliegue | Vision-lenguaje especializado en CATAMI/bentónico | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.5-9B (base) | 9,41 B | no disponible en la información | Vision-lenguaje general | no disponible en la información | Hugging Face |
| Otros modelos de la colección BenthicSage (CSIRO-PhysicalAI) | no disponible | no disponible | Vision-lenguaje bentónico | no disponible | Hugging Face (colección) |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la comparación directa disponible es con el modelo base zero-shot, que obtiene puntuaciones cercanas a cero en varias tareas CATAMI.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo con datos de Benthic-VLBench, su comportamiento fuera de ese dominio (otras taxonomías, otras regiones geográficas, otras condiciones de imagen) no está caracterizado.
- Riesgo de alucinación: el modelo base zero-shot rara vez devuelve rutas CATAMI válidas; aunque el ajuste mejora sustancialmente la precisión, no se publican tasas de respuestas inválidas o alucinadas tras el ajuste.
- Limitaciones de contexto e idioma: el modelo solo está entrenado y evaluado en inglés; las secuencias de entrenamiento llegan a 10.240 tokens y las imágenes se reducen a 524.288 píxeles, lo que puede degradar el rendimiento con imágenes de mayor resolución o peticiones más largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse; el modelo está pensado para tareas de clasificación CATAMI y no se garantiza su idoneidad para otros usos.
- Caveats para producción: el despliegue recomendado usa decodificación greedy y modo thinking desactivado; activar thinking o usar temperatura distinta de cero puede alterar el formato JSON esperado. La tarea de detección de fauna tiene un F1 a IoU 0,5 de solo 0,303, por lo que no es fiable para localización precisa sin revisión humana. La cobertura bentónica a nivel fino (accuracy 0,480, macro-F1 0,321) es la tarea con peor rendimiento y requiere supervisión experta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Página del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Repositorio de código: https://github.com/bingqingzhang/BenthicSage
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Colección de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
