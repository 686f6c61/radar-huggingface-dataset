# bingqingzhang/BenthicSage-Qwen3.8-27B-LoRA

## Resumen

BenthicSage Qwen3.8-27B es un adaptador LoRA publicado por el usuario bingqingzhang sobre el modelo base Qwen/Qwen3.8-27B, especializado en análisis de imágenes bentónicas marinas y alineado con el esquema de clasificación CATAMI v1.4. Resuelve un problema muy concreto: los modelos visión-lenguaje generalistas no han aprendido la taxonomía CATAMI, de modo que el modelo base sin ajustar apenas produce rutas de etiqueta válidas en tareas como cobertura bentónica, identificación de hábitat o forma coralina.

El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench (42.526 peticiones) y cubre seis tareas de monitorización: identificación de hábitat, cobertura bentónica, presencia de organismos, detección de fauna, salud coralina e identificación de corales. El repositorio contiene únicamente el adaptador LoRA (0,3 GB, formato safetensors bajo la librería PEFT); los pesos fusionados solo se publican para la variante Qwen3.5-9B.

Es relevante ahora porque demuestra que un ajuste LoRA de rango 16 sobre un VLM de 27B puede llevar las métricas de tareas ecológicas específicas de valores cercanos a cero a cifras de 0,80 en precisión, con intervalos bootstrap publicados, y porque libera benchmark, código y dataset de forma abierta bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32, dropout 0.05) sobre VLM Qwen/Qwen3.8-27B; LoRA en todas las capas lineales del modelo de lenguaje y del codificador visual, proyector congelado |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; los parámetros del modelo base Qwen3.8-27B no se detallan en la información proporcionada) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento (secuencias de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusión con el modelo base para servir |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo visión-lenguaje de la familia Qwen3.8 (27B) mediante LoRA de rango 16 con alpha 32 y dropout 0.05, insertado en todas las capas lineales tanto del modelo de lenguaje como del codificador visual, mientras el proyector multimodal permanece congelado. El entrenamiento se realizó con LLaMA-Factory durante 3 épocas, tasa de aprendizaje 1e-4, schedule coseno con 3% de warm-up, batch global de 32 sobre 4 GPU, precisión bf16 y semilla 42.

Los datos provienen del split de entrenamiento de Benthic-VLBench, con 42.526 peticiones que incluyen solicitudes de cobertura bentónica y peticiones agrupadas con múltiples preguntas. Las imágenes se reducen a un máximo de 524.288 píxeles y las secuencias llegan hasta 10.240 tokens. El modo de razonamiento (thinking) se mantiene desactivado durante el entrenamiento y la inferencia; la decodificación recomendada es greedy con un único turno de usuario, imagen primero y texto de petición después. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text) orientada a fotografía bentónica submarina.
- Identificación de hábitat según el esquema CATAMI v1.4.
- Estimación de cobertura bentónica en nivel mayor y nivel fino.
- Detección de presencia de organismos (occurrence) con etiquetas CATAMI.
- Detección de fauna con localización (métrica F1 a IoU 0,5) y recuento (MAE).
- Evaluación de salud coralina (estado de salud y forma coralina).
- Identificación de género coralino.
- Salida estructurada en forma de rutas de etiqueta CATAMI, lo que facilita el postprocesado.
- Modo conversacional de un solo turno; no se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Monitorización de arrecifes de coral a partir de transectos fotográficos: el modelo clasifica cada imagen en rutas CATAMI y permite agregar cobertura por sitio; su precisión de 0,795 en nivel mayor y 0,488 en nivel fino lo hace útil para informes preliminares con revisión humana en el nivel fino.
- Cartografiado de hábitats bentónicos: con una precisión de 0,803 y macro-F1 de 0,815 en identificación de hábitat, puede preetiquetar grandes volúmenes de imágenes de campañas submarinas antes de la validación por ecólogos.
- Seguimiento de salud coralina en programas de restauración: la macro-F1 de 0,839 en estado de salud y 0,846 en forma permite priorizar imágenes que requieren inspección detallada.
- Inventario de fauna bentónica: la detección con F1 de 0,239 a IoU 0,5 y un MAE de recuento de 0,621 son adecuados como primera pasada para localizar fotogramas con presencia de fauna, no como sustituto de anotación experta.
- Identificación taxonómica asistida de corales: con 0,674 de precisión a nivel de género, sirve para sugerir géneros candidatos en flujos de anotación y reducir el tiempo de etiquetado.
- Integración en pipelines de análisis de datos de vehículos submarinos (AUV/ROV): el adaptador se fusiona con el modelo base y se sirve con vLLM, de modo que puede procesar lotes de imágenes en un servidor con GPU y volcar resultados en formato CATAMI para bases de datos ecológicas.
- Evaluación comparativa de modelos: al publicarse junto a Benthic-VLBench, permite reproducir el benchmark y comparar variantes de VLM en tareas bentónicas con intervalos bootstrap.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%, 10.000 remuestreos). Z0 es el modelo base sin ajustar con las mismas peticiones y sin la lista de etiquetas CATAMI.

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,803 [0,767; 0,839] | 0,021 [0,009; 0,035] |
| Identificacion de habitat | macro-F1 | 0,815 [0,770; 0,854] | 0,049 [0,016; 0,093] |
| Cobertura bentonica | accuracy, nivel mayor | 0,795 [0,766; 0,825] | 0,004 [0,000; 0,013] |
| Cobertura bentonica | accuracy, nivel fino | 0,488 [0,412; 0,566] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel mayor | 0,482 [0,442; 0,518] | 0,002 [0,000; 0,007] |
| Cobertura bentonica | macro-F1, nivel fino | 0,324 [0,276; 0,365] | 0,000 [0,000; 0,000] |
| Presencia de organismos | balanced accuracy | 0,842 [0,805; 0,877] | 0,714 [0,677; 0,750] |
| Presencia de organismos | macro-F1 | 0,831 [0,773; 0,862] | 0,641 [0,576; 0,698] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,239 [0,180; 0,311] | 0,148 [0,093; 0,210] |
| Deteccion de fauna | MAE de recuento (menor es mejor) | 0,621 [0,479; 0,787] | 0,940 [0,742; 1,179] |
| Salud coralina | macro-F1 de estado de salud | 0,839 [0,802; 0,868] | 0,243 [0,210; 0,273] |
| Salud coralina | accuracy de forma | 0,846 [0,792; 0,895] | 0,027 [0,005; 0,055] |
| Identificacion de corales | accuracy de genero | 0,674 [0,597; 0,748] | 0,306 [0,230; 0,386] |
| Identificacion de corales | macro-F1 de genero | 0,579 [0,491; 0,662] | 0,178 [0,116; 0,242] |

No se han publicado en la información disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa 0,3 GB, pero requiere el modelo base Qwen/Qwen3.8-27B; con precisión bf16 y 27B de parámetros, el peso del modelo rondaría los 54 GB, por lo que se necesitaría una GPU de 80 GB o cuantización para reducir memoria.
- GPU recomendadas: no se especifican en la model card. El entrenamiento se realizó con 4 GPU (tipo no indicado) y batch global de 32 en bf16.
- Cabe en GPU de consumo: no hay datos publicados sobre cuantización del modelo fusionado; el adaptador por sí solo no es ejecutable sin el base.
- Opciones de despliegue: fusión del adaptador con LLaMA-Factory (versión fijada en el repositorio) y servicio con vLLM mediante el script `scripts/serve_vllm.sh`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación recomendada es greedy con thinking desactivado, lo que reduce el coste frente a modos de razonamiento, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Benthic-VLBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.8-27B (LoRA) | Adaptador sobre 27B | 10.240 tokens en entrenamiento | Ver tabla de benchmarks (0,803 en habitat; 0,488 en cobertura fina) | Apache-2.0 | Adaptador en HF; pesos fusionados no publicados |
| BenthicSage Qwen3.5-9B | 9B (pesos fusionados) | No disponible | No disponible en esta ficha (publicado en la colección BenthicSage) | Apache-2.0 (según base) | Pesos fusionados en HF (CSIRO-PhysicalAI) |
| Qwen/Qwen3.8-27B (zero-shot) | 27B | No disponible | Valores Z0 de la tabla anterior (cercanos a cero en habitat y cobertura) | Apache-2.0 | Modelo base en HF |
| Otros VLM generalistas | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de la misma categoría (VLM especializados en ecología marina) no está disponible en la información proporcionada; el propio paper señala que los VLM generalistas actuales no han aprendido CATAMI.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; es imprescindible fusionarlo con Qwen/Qwen3.8-27B antes de usarlo, y los pesos fusionados de esta variante de 27B no se publican (solo para la de 9B).
- El rendimiento en cobertura bentónica a nivel fino es bajo (0,488 de accuracy, 0,324 de macro-F1), por lo que no es apto para informes de cobertura fina sin revisión experta.
- La detección de fauna con localización tiene un F1 de 0,239 a IoU 0,5, insuficiente para uso autónomo en censos.
- Entrenado y evaluado únicamente en inglés; no se documenta soporte multilingüe.
- El modo thinking debe permanecer desactivado y la decodificación es greedy con un único turno; no se garantiza comportamiento fuera de ese formato de petición.
- Riesgo de alucinación de etiquetas CATAMI fuera de la distribución de Benthic-VLBench; el modelo base ya mostraba ese problema y el ajuste lo mitiga solo en el dominio entrenado.
- La licencia Apache-2.0 cubre el adaptador, pero los datos de entrenamiento conservan sus propias licencias (ver la dataset card), lo que puede afectar a usos comerciales derivados.
- No se han publicado datos de sesgos, cuantización, latencia ni throughput; conviene validar en el entorno de producción antes de desplegar.
- El identificador de arXiv (2612.23650) y las fechas de creación (diciembre de 2026) deben verificarse antes de citarlos, ya que no se han podido contrastar con fuentes independientes en la información disponible.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.8-27B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos fusionados de la variante 9B: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Colección de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Paper (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Página del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Código en GitHub: https://github.com/bingqingzhang/BenthicSage
