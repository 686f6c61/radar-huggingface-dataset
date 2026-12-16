# bingqingzhang/BenthicSage-Qwen3.5-9B-LoRA

## Resumen

BenthicSage Qwen3.5-9B (LoRA) es un adaptador LoRA de tipo PEFT publicado por bingqingzhang que especializa el modelo vision-language Qwen/Qwen3.5-9B en el análisis de imágenes bentónicas marinas. El adaptador se ha entrenado sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con el esquema de clasificación CATAMI v1.4 que cubre seis tareas de monitorización bentónica: identificación de hábitat, cobertura bentónica, ocurrencia de organismos, detección de fauna, salud de corales e identificación de corales.

El problema que resuelve es concreto: los modelos vision-language generales no han aprendido CATAMI. Según los resultados del autor, el modelo base sin ajuste devuelve rutas CATAMI válidas en muy rara ocasión, con puntuaciones cercanas a cero en cobertura bentónica, identificación de hábitat y forma coralina. El adaptador corrige esa brecha con un ajuste LoRA de rango 16 sobre las capas lineales del modelo de lenguaje y del codificador visual, manteniendo congelado el proyector.

Es relevante para equipos de ecología marina y teledetección submarina que necesitan etiquetado estructurado y reproducible de fotogramas de arrecife dentro de un esquema taxonómico estándar, sin entrenar un modelo desde cero. El repositorio contiene únicamente el adaptador (0,2 GB); los pesos fusionados se publican por separado bajo el identificador CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo vision-language Qwen3.5-9B; LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales del modelo de lenguaje y del codificador visual, con el proyector congelado |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base Qwen3.5-9B tiene 9B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 10.240 tokens; longitud de contexto nativa del modelo base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); los pesos fusionados se distribuyen en el repositorio CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un modelo vision-language que procesa una imagen y una petición de texto en un único turno de usuario. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales tanto del modelo de lenguaje como del codificador visual, dejando congelado el proyector. Las imágenes de entrada se reducen a un máximo de 524.288 píxeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento desactivado (etiquetas think desactivadas en la configuración de entrenamiento).

Los datos de entrenamiento provienen del split de entrenamiento de Benthic-VLBench, con 42.526 peticiones que incluyen solicitudes de cobertura bentónica y peticiones agrupadas con varias preguntas. La optimización consistió en 3 épocas, tasa de aprendizaje 1e-4, planificador coseno con un 3 % de warm-up, batch global de 32 sobre 2 GPU, precisión bf16 y semilla 42. El entrenamiento se llevó a cabo con LLaMA-Factory usando la configuración `configs/train/vlb_q35_9b.yaml` del repositorio de código. Las respuestas del benchmark son etiquetas del esquema CATAMI v1.4, lo que convierte el ajuste en una tarea de alineación con una taxonomía cerrada más que en un ajuste genérico de visión.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text) con respuestas restringidas a etiquetas CATAMI v1.4.
- Identificación de hábitat bentónico.
- Estimación de cobertura bentónica a nivel mayor y fino.
- Detección de ocurrencia de organismos.
- Detección de fauna con localización (evaluada con F1 a IoU 0,5) y recuento (evaluada con MAE de conteo).
- Evaluación de salud coralina: estado de salud y forma coralina.
- Identificación de corales a nivel de género.
- Entrada multimodal: una imagen primero y el texto de la petición después, en un único turno de usuario.
- Decodificación greedy con razonamiento desactivado en el flujo de uso recomendado.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Etiquetado automático de transectos de arrecife: el modelo recibe cada fotograma y devuelve etiquetas CATAMI de hábitat y cobertura, lo que permite sustituir la anotación manual en campañas con miles de imágenes y mantener la salida dentro del esquema estándar del equipo.
- Monitorización de salud coralina en programas de conservación: con una precisión de forma coralina de 0,873 y macro-F1 de estado de salud de 0,854 en el split de test, el adaptador sirve para priorizar fotogramas con posibles signos de blanqueamiento o enfermedad antes de la revisión humana.
- Inventario de fauna bentónica: la detección con F1 a IoU 0,5 de 0,303 y un MAE de conteo de 0,651 permiten un precribado de presencia y recuento aproximado de organismos, útil para generar listas de candidatos que un biólogo verifica después.
- Identificación taxonómica asistida de corales: la exactitud de género de 0,701 y el macro-F1 de 0,638 a nivel de género lo hacen adecuado como primera pasada en flujos de identificación, reduciendo el número de imágenes que requieren revisión experta.
- Construcción de conjuntos de datos etiquetados para entrenamiento posterior: el adaptador puede preetiquetar imágenes nuevas con rutas CATAMI y generar un corpus inicial que luego se depura manualmente, acelerando la creación de datasets propios.
- Integración en pipelines de análisis de vídeo submarino: el flujo recomendado es fusionar el adaptador en el modelo base y servir el resultado con vLLM, de modo que el modelo puede procesar lotes de fotogramas extraídos de vídeo y emitir etiquetas estructuradas consumibles por código posterior.
- Evaluación comparativa de modelos vision-language en dominio marino: Benthic-VLBench y este adaptador permiten medir cuánto mejora un modelo generalista tras el ajuste, usando las métricas publicadas como referencia reproducible.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench, con intervalos de confianza bootstrap del 95 % (10.000 remuestreos). Z0 corresponde al modelo base sin ajustar con exactamente las mismas peticiones y sin la lista de etiquetas CATAMI.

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
| Salud coralina | accuracy de forma | 0,873 [0,822; 0,920] | 0,004 [0,000; 0,015] |
| Identificación de corales | accuracy de género | 0,701 [0,626; 0,775] | 0,188 [0,126; 0,253] |
| Identificación de corales | macro-F1 de género | 0,638 [0,539; 0,724] | 0,141 [0,096; 0,184] |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen3.5-9B completo; con cuantización en bf16 un modelo de 9B suele requerir del orden de 18-20 GB de VRAM, y en cuantizaciones de 8 y 4 bits bajaría aproximadamente a 10 GB y 6 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizó con 2 GPU en bf16, sin especificar modelo; para inferencia con vLLM se recomienda una GPU con al menos 24 GB de VRAM, como A100, H100 o L40S, o una RTX 4090 si se usa cuantización.
- Cabe en GPU de consumo: probablemente sí en una RTX 4090 (24 GB) con el modelo base en bf16 o cuantizado; en tarjetas de 16 GB o menos sería necesario cuantizar.
- Opciones de despliegue: el flujo documentado es fusionar el adaptador con LLaMA-Factory (versión fijada) y servir el modelo fusionado con vLLM mediante `scripts/serve_vllm.sh`. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Benthic-VLBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-9B (LoRA) | Adaptador sobre base de 9B | Hasta 10.240 tokens en entrenamiento | Ver tabla de benchmarks (p. ej. hábitat 0,818 accuracy) | Apache-2.0 | Hugging Face, adaptador y pesos fusionados |
| Qwen/Qwen3.5-9B (zero-shot) | 9B | No disponible | Cercano a cero en hábitat, cobertura y forma coralina; 0,696 balanced accuracy en ocurrencia de organismos | Apache-2.0 | Hugging Face |
| Otros BenthicSage (colección CSIRO-PhysicalAI) | No disponible | No disponible | El paper reporta cuatro modelos BenthicSage frente a sus bases zero-shot; resultados concretos de los otros tres no disponibles en esta ficha | No disponible | Colección CSIRO-PhysicalAI en Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en etiquetas CATAMI v1.4; fuera de ese esquema su utilidad no está demostrada.
- Solo soporta inglés según la model card.
- El rendimiento en cobertura bentónica a nivel fino es bajo (accuracy 0,480 y macro-F1 0,321), por lo que no es fiable para clasificaciones taxonómicas detalladas sin revisión humana.
- La detección de fauna con localización es limitada (F1 a IoU 0,5 de 0,303); el recuento automático debe tratarse como aproximado.
- El intervalo de confianza de la accuracy de género en identificación de corales es amplio (0,626-0,775), lo que indica variabilidad entre imágenes.
- El uso recomendado es de un solo turno con la imagen primero, decodificación greedy y razonamiento desactivado; no se documenta comportamiento en conversaciones multi-turno.
- El adaptador debe fusionarse con el modelo base mediante la versión fijada de LLaMA-Factory del repositorio; otras versiones pueden no ser compatibles.
- Los datos de entrenamiento conservan sus propias licencias, distintas de la Apache-2.0 del modelo; es necesario revisar la model card del dataset Benthic-VLBench antes de uso comercial.
- Riesgo de alucinación en etiquetas CATAMI no presentes en la imagen o en géneros raros no cubiertos por el split de entrenamiento; no se han publicado análisis específicos de sesgo.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM verificados por el autor.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B-LoRA
- Pesos fusionados: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Colección de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Artículo (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Página del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Código en GitHub: https://github.com/bingqingzhang/BenthicSage
