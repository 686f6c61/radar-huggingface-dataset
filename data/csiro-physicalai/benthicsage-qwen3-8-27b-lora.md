# CSIRO-PhysicalAI/BenthicSage-Qwen3.8-27B-LoRA

## Resumen

BenthicSage Qwen3.8-27B es un adaptador LoRA desarrollado por CSIRO-PhysicalAI (CSIRO) sobre el modelo base Qwen/Qwen3.8-27B, especializado en análisis de imágenes bentónicas marinas mediante visión-lenguaje. Resuelve un problema concreto de la ecología marina: los modelos generalistas de visión-lenguaje no han aprendido el esquema de clasificación CATAMI v1.4, por lo que sus respuestas sobre hábitats, cobertura bentónica o salud de corales son casi siempre inválidas sin ajuste específico.

El adaptador se ha entrenado sobre la partición de entrenamiento de Benthic-VLBench, un benchmark alineado con CATAMI que cubre seis tareas de monitorización bentónica: identificación de hábitat, cobertura bentónica, presencia de organismos, detección de fauna, salud de corales e identificación de corales. El resultado es un modelo que pasa de precisiones cercanas a cero en el modelo base zero-shot a valores entre 0,48 y 0,85 en la mayoría de tareas.

La relevancia actual radica en que ofrece una base reproducible y de código abierto (Apache-2.0) para automatizar el análisis de transectos de arrecifes de coral, una tarea que tradicionalmente requiere anotación manual experta. El repositorio contiene únicamente el adaptador LoRA (0,3 GB); los pesos fusionados solo se publican para la variante Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) con adaptador LoRA sobre Qwen/Qwen3.8-27B |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.8-27B tiene 27B (según nomenclatura) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10.240 tokens durante el entrenamiento |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo fusionado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un modelo multimodal de visión-lenguaje. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales del modelo de lenguaje y del codificador de visión, manteniendo congelado el proyector. El entrenamiento usó LLaMA-Factory con 3 épocas, tasa de aprendizaje 1e-4, schedule coseno, 3% de warm-up, batch global de 32 en 4 GPUs, precisión bf16 y semilla 42.

Los datos provienen de la partición de entrenamiento de Benthic-VLBench: 42.526 peticiones que incluyen solicitudes de cobertura bentónica y solicitudes agrupadas con múltiples preguntas. Las imágenes se redujeron a un máximo de 524.288 píxeles y las secuencias se limitaron a 10.240 tokens, con el modo de razonamiento desactivado. Las respuestas de entrenamiento son etiquetas del esquema CATAMI v1.4, lo que alinea el modelo con la taxonomía estándar de monitorización bentónica australiana.

## Capacidades

- Generación de texto e image-text-to-text: responde a preguntas sobre imágenes bentónicas con etiquetas CATAMI.
- Identificación de hábitat bentónico con precisión del 0,803 en el conjunto de test.
- Estimación de cobertura bentónica a nivel mayor (0,795 de precisión) y fino (0,488).
- Detección de presencia de organismos con balanced accuracy de 0,842.
- Detección de fauna con F1 a IoU 0,5 de 0,239 y MAE de conteo de 0,621.
- Evaluación de salud de corales (macro-F1 de estado de salud 0,839; precisión de forma 0,846).
- Identificación de género de coral (precisión 0,674; macro-F1 0,579).
- Capacidad conversacional de un solo turno: petición de usuario con la imagen primero y el texto después.
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento (thinking desactivado durante entrenamiento e inferencia).

## Casos de uso

- Monitorización de arrecifes de coral a gran escala: el modelo clasifica imágenes de transectos en etiquetas CATAMI, permitiendo procesar miles de fotogramas sin anotación manual experta y con precisión de hábitat superior al 80%.
- Evaluación de salud de corales en campañas de campo: con macro-F1 de 0,839 en estado de salud, puede priorizar imágenes que requieran revisión humana en programas de seguimiento de blanqueamiento.
- Estimación de cobertura bentónica para informes de conservación: distingue niveles mayor y fino de cobertura, útil para calcular porcentajes de sustrato en cuadrantes y comparar series temporales.
- Identificación taxonómica de corales: la precisión de género del 0,674 permite prefiltrar clasificaciones antes de la validación por taxónomos, reduciendo el tiempo de revisión.
- Detección y conteo de fauna bentónica: aunque con F1 moderado (0,239 a IoU 0,5), el MAE de conteo de 0,621 lo hace útil como primera pasada en inventarios de peces e invertebrados asociados al fondo.
- Investigación reproducible en ecología marina: al publicarse el adaptador, el benchmark Benthic-VLBench y el código, sirve como línea base para comparar nuevos modelos de visión-lenguaje en tareas CATAMI.
- Integración en pipelines de análisis de imágenes submarinas: el modelo se sirve con vLLM tras fusionar el adaptador, permitiendo procesamiento por lotes con decodificación greedy y modo thinking desactivado.

## Benchmarks y rendimiento

Resultados en la partición de test de Benthic-VLBench (intervalos bootstrap del 95% con 10.000 remuestreos):

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificación de hábitat | accuracy | 0,803 [0,767; 0,839] | 0,021 [0,009; 0,035] |
| Identificación de hábitat | macro-F1 | 0,815 [0,770; 0,854] | 0,049 [0,016; 0,093] |
| Cobertura bentónica | accuracy nivel mayor | 0,795 [0,766; 0,825] | 0,004 [0,000; 0,013] |
| Cobertura bentónica | accuracy nivel fino | 0,488 [0,412; 0,566] | 0,000 [0,000; 0,000] |
| Cobertura bentónica | macro-F1 nivel mayor | 0,482 [0,442; 0,518] | 0,002 [0,000; 0,007] |
| Cobertura bentónica | macro-F1 nivel fino | 0,324 [0,276; 0,365] | 0,000 [0,000; 0,000] |
| Presencia de organismos | balanced accuracy | 0,842 [0,805; 0,877] | 0,714 [0,677; 0,750] |
| Presencia de organismos | macro-F1 | 0,831 [0,773; 0,862] | 0,641 [0,576; 0,698] |
| Detección de fauna | F1 a IoU 0,5 | 0,239 [0,180; 0,311] | 0,148 [0,093; 0,210] |
| Detección de fauna | MAE de conteo (menor es mejor) | 0,621 [0,479; 0,787] | 0,940 [0,742; 1,179] |
| Salud de corales | macro-F1 estado de salud | 0,839 [0,802; 0,868] | 0,243 [0,210; 0,273] |
| Salud de corales | accuracy de forma | 0,846 [0,792; 0,895] | 0,027 [0,005; 0,055] |
| Identificación de corales | accuracy de género | 0,674 [0,597; 0,748] | 0,306 [0,230; 0,386] |
| Identificación de corales | macro-F1 de género | 0,579 [0,491; 0,662] | 0,178 [0,116; 0,242] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un adaptador LoRA sobre un modelo de 27B, los requisitos son los del modelo base fusionado.
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento se realizó con 4 GPUs (modelo no especificado) y batch global de 32 en bf16.
- Cabe en GPU de consumo: no disponible; un modelo de 27B en bf16 requiere VRAM muy superior a la de GPUs de consumo típicas, aunque podría caber cuantizado.
- Opciones de despliegue: vLLM, según el script `scripts/serve_vllm.sh` del repositorio; el flujo requiere fusionar primero el adaptador con LLaMA-Factory y exportar los pesos fusionados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Benthic-VLBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.8-27B (LoRA) | 27B (base) | 10.240 tokens en entrenamiento | Ver tabla de benchmarks | Apache-2.0 | Adaptador en HF; pesos fusionados no publicados |
| BenthicSage Qwen3.5-9B | 9B (base) | No disponible | No disponible en esta ficha | Apache-2.0 | Pesos fusionados publicados |
| Qwen/Qwen3.8-27B (zero-shot) | 27B | No disponible | Muy bajo en tareas CATAMI (ver Z0) | Apache-2.0 | Modelo base en HF |
| Otros modelos de la colección BenthicSage | No disponible | No disponible | No disponible | Apache-2.0 | Colección en HF |

## Limitaciones y advertencias

- El adaptador no incluye pesos fusionados: para usarlo hay que fusionarlo con Qwen/Qwen3.8-27B mediante el repositorio de código, lo que añade fricción de despliegue.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El rendimiento en cobertura bentónica a nivel fino es moderado (accuracy 0,488; macro-F1 0,324), por lo que no es fiable para clasificaciones taxonómicas finas sin revisión humana.
- La detección de fauna tiene un F1 bajo (0,239 a IoU 0,5), lo que limita su uso en inventarios cuantitativos precisos.
- Riesgo de alucinación en etiquetas CATAMI fuera de las clases vistas en entrenamiento; el modelo está especializado y no debe usarse como asistente general.
- Las imágenes deben reducirse a un máximo de 524.288 píxeles y las secuencias a 10.240 tokens, según la configuración de entrenamiento.
- La licencia del adaptador es Apache-2.0, pero los datos de entrenamiento conservan sus propias licencias (ver la dataset card), lo que puede afectar a usos comerciales derivados.
- El modo de razonamiento (thinking) está desactivado; no se ha evaluado su comportamiento con thinking activado.
- Solo se publican pesos fusionados para la variante Qwen3.5-9B; para el modelo de 27B el usuario debe realizar la fusión.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.8-27B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Paper (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Página del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Repositorio de código: https://github.com/bingqingzhang/BenthicSage
- Colección BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Modelo BenthicSage Qwen3.5-9B (pesos fusionados): https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
