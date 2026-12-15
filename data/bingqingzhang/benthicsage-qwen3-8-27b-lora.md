# bingqingzhang/BenthicSage-Qwen3.8-27B-LoRA

## Resumen

BenthicSage Qwen3.8-27B (LoRA) es un adaptador LoRA de bajo rango que especializa el modelo base multimodal Qwen/Qwen3.8-27B en el análisis de imágenes bentónicas y arrecifes de coral. Lo desarrolla bingqingzhang en el marco del proyecto BenthicSage, asociado a CSIRO-PhysicalAI, y se publica bajo licencia Apache-2.0. El adaptador transforma un modelo de visión-lenguaje de propósito general en un clasificador capaz de responder consultas con etiquetas del esquema de clasificación CATAMI v1.4.

El problema que resuelve es concreto: los modelos de visión-lenguaje actuales no han aprendido CATAMI y, sin ajuste, rara vez devuelven rutas de etiquetas válidas (la precisión zero-shot en identificación de hábitat es de 0,021). El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench (42.526 peticiones) y cubre seis tareas de monitorización: identificación de hábitat, cobertura bentónica, presencia de organismos, detección de fauna, salud del coral e identificación de coral.

El repositorio contiene únicamente los pesos del adaptador (0,3 GB en safetensors, librería PEFT), no los pesos fusionados. Para Qwen3.5-9B sí se publican pesos fusionados en el repositorio CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B. Es relevante ahora porque demuestra que un ajuste LoRA de rango 16 sobre un VLM de 27B puede llevar las métricas de tareas ecológicas de casi cero a valores operativos (0,80 de accuracy en hábitat, 0,84 de macro-F1 en salud del coral) con un coste de entrenamiento modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base multimodal vision-lenguaje Qwen/Qwen3.8-27B; se ajustan todas las capas lineales del modelo de lenguaje y del codificador visual, con el proyector congelado |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 16 y alfa 32; el tamaño del repositorio es de 0,3 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 10.240 tokens; la longitud de contexto del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); los pesos fusionados se obtienen mediante el script de exportación del repositorio de código |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un modelo base de visión-lenguaje con pipeline image-text-to-text. El ajuste emplea LoRA con rango 16, alfa 32 y dropout 0,05, aplicado a todas las capas lineales tanto del modelo de lenguaje como del codificador visual; el proyector multimodal permanece congelado. La optimización se realizó durante 3 épocas con tasa de aprendizaje 1e-4, planificador coseno, 3 % de warm-up, batch global de 32 sobre 4 GPU, precisión bf16 y semilla 42. El framework utilizado es LLaMA-Factory, con la configuración `configs/train/vlb_q38_27b.yaml` del repositorio de código.

Los datos de entrenamiento provienen del split de entrenamiento de Benthic-VLBench, con 42.526 peticiones que incluyen peticiones de cobertura bentónica y peticiones agrupadas de múltiples preguntas. Las respuestas son etiquetas del esquema CATAMI v1.4. Las imágenes de entrada se reducen a un máximo de 524.288 píxeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento desactivado (thinking off). No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales fuera de Benthic-VLBench.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) con respuestas restringidas a etiquetas CATAMI v1.4.
- Identificación de hábitat bentónico a nivel de etiqueta CATAMI.
- Estimación de cobertura bentónica en dos niveles de granularidad: nivel mayor (major) y nivel fino (fine).
- Detección de presencia de organismos (occurrence) con respuestas balanceadas.
- Detección de fauna con localización y recuento (F1 a IoU 0,5 y MAE de conteo).
- Evaluación de salud del coral: estado de salud y forma de crecimiento.
- Identificación de coral a nivel de género.
- Respuesta a peticiones de un solo turno de usuario, con la imagen primero y el texto de la petición después.
- Decodificación greedy con el modo de razonamiento desactivado (thinking off) como configuración recomendada.
- Soporte multilingüe limitado al inglés.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Monitorización de arrecifes mediante transectos de imagen: el adaptador clasifica cada fotografía en etiquetas CATAMI v1.4 y devuelve hábitat, cobertura y presencia de organismos, lo que permite sustituir el etiquetado manual por un pipeline automatizado con precisión de 0,803 en hábitat y 0,842 de accuracy balanceada en presencia de organismos.
- Cartografía de cobertura bentónica a escala de sitio: con accuracy de 0,795 en nivel mayor y 0,488 en nivel fino, el modelo sirve para generar estimaciones preliminares de cobertura que después se revisan en los niveles finos donde la precisión es menor.
- Seguimiento de salud de corales en programas de conservación: la macro-F1 de 0,839 en estado de salud y 0,846 de accuracy en forma permiten priorizar imágenes que requieren inspección humana en campañas de blanqueamiento.
- Inventario de fauna bentónica: la detección con F1 de 0,239 a IoU 0,5 y un MAE de conteo de 0,621 son adecuados para cribado y recuento aproximado, no para censos de precisión.
- Identificación taxonómica asistida de corales: con 0,674 de accuracy a nivel de género, el modelo actúa como primera pasada para anotadores taxonómicos, reduciendo el tiempo de revisión de géneros frecuentes.
- Integración en plataformas de análisis de imágenes submarinas: el adaptador se fusiona con el modelo base y se sirve con vLLM mediante `scripts/serve_vllm.sh`, lo que permite exponer un endpoint de inferencia para lotes de imágenes de campañas.
- Generación de conjuntos de datos etiquetados de forma consistente: al emitir etiquetas CATAMI normalizadas, el modelo puede preetiquetar grandes volúmenes de imágenes para entrenar o validar otros clasificadores.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95 %, 10.000 remuestreos; Z0 es el modelo base sin ajuste con las mismas peticiones y sin la lista de etiquetas CATAMI):

| Tarea | Métrica | BenthicSage | Base model, zero-shot (Z0) |
|---|---|---|---|
| Identificación de hábitat | accuracy | 0,803 [0,767; 0,839] | 0,021 [0,009; 0,035] |
| Identificación de hábitat | macro-F1 | 0,815 [0,770; 0,854] | 0,049 [0,016; 0,093] |
| Cobertura bentónica | accuracy, nivel mayor | 0,795 [0,766; 0,825] | 0,004 [0,000; 0,013] |
| Cobertura bentónica | accuracy, nivel fino | 0,488 [0,412; 0,566] | 0,000 [0,000; 0,000] |
| Cobertura bentónica | macro-F1, nivel mayor | 0,482 [0,442; 0,518] | 0,002 [0,000; 0,007] |
| Cobertura bentónica | macro-F1, nivel fino | 0,324 [0,276; 0,365] | 0,000 [0,000; 0,000] |
| Presencia de organismos | balanced accuracy | 0,842 [0,805; 0,877] | 0,714 [0,677; 0,750] |
| Presencia de organismos | macro-F1 | 0,831 [0,773; 0,862] | 0,641 [0,576; 0,698] |
| Detección de fauna | F1 a IoU 0,5 | 0,239 [0,180; 0,311] | 0,148 [0,093; 0,210] |
| Detección de fauna | MAE de conteo (menor es mejor) | 0,621 [0,479; 0,787] | 0,940 [0,742; 1,179] |
| Salud del coral | macro-F1 de estado de salud | 0,839 [0,802; 0,868] | 0,243 [0,210; 0,273] |
| Salud del coral | accuracy de forma | 0,846 [0,792; 0,895] | 0,027 [0,005; 0,055] |
| Identificación de coral | accuracy de género | 0,674 [0,597; 0,748] | 0,306 [0,230; 0,386] |
| Identificación de coral | macro-F1 de género | 0,579 [0,491; 0,662] | 0,178 [0,116; 0,242] |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.8-27B fusionado con el adaptador.
- VRAM estimada para el modelo base de 27B en bf16: aproximadamente 54 GB de pesos, más memoria para KV cache y procesamiento de imágenes; el valor exacto no está disponible en la información proporcionada.
- GPU recomendadas: no se especifican en la información disponible; el entrenamiento se realizó con 4 GPU (modelo concreto no indicado) y batch global de 32.
- No cabe en GPU de consumo en bf16 sin cuantización; no se documentan opciones de cuantización para este adaptador.
- Opciones de despliegue: vLLM, mediante `scripts/serve_vllm.sh` tras fusionar el adaptador con el modelo base; el flujo de fusión usa LLaMA-Factory en una versión fijada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Benthic-VLBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.8-27B (LoRA) | Adaptador LoRA sobre base de 27B | Secuencias de hasta 10.240 tokens en entrenamiento | Ver tabla de benchmarks | Apache-2.0 | Adaptador en Hugging Face (bingqingzhang/BenthicSage-Qwen3.8-27B-LoRA) |
| Qwen/Qwen3.8-27B (zero-shot) | 27B | No disponible | Valores Z0 de la tabla (p. ej. 0,021 en hábitat) | Apache-2.0 | Modelo base en Hugging Face |
| BenthicSage Qwen3.5-9B | Base de 9B, pesos fusionados | No disponible | No disponible en la información proporcionada | No disponible | Pesos fusionados en CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere fusionarlo con Qwen/Qwen3.8-27B mediante el repositorio de código antes de servir la inferencia.
- El rendimiento en cobertura bentónica a nivel fino es bajo (accuracy 0,488, macro-F1 0,324) y la detección de fauna tiene un F1 de 0,239 a IoU 0,5; estas tareas no son fiables para uso autónomo sin revisión humana.
- El modelo está entrenado y evaluado en inglés; no se documenta soporte para otros idiomas.
- Las respuestas están restringidas al esquema CATAMI v1.4 y al dominio de imágenes bentónicas; fuera de ese dominio no hay garantías de validez.
- Riesgo de alucinación de etiquetas CATAMI en imágenes fuera de distribución; no se documentan mecanismos de abstención.
- El modo de razonamiento debe permanecer desactivado (thinking off) y la decodificación es greedy según la configuración recomendada; no se documenta comportamiento con otras configuraciones.
- La licencia del adaptador es Apache-2.0, pero los datos de entrenamiento conservan sus propias licencias (ver la tarjeta del dataset Benthic-VLBench), lo que puede condicionar el uso comercial de modelos derivados.
- La información de benchmarks proviene de un único conjunto de test con intervalos bootstrap; no se documentan evaluaciones externas ni de generalización a otros sitios.
- El repositorio tiene 51 descargas y 0 likes en el momento de la consulta; el ecosistema de soporte es reducido.
- La cita del artículo aún no está disponible (pendiente de publicación).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.8-27B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos fusionados de Qwen3.5-9B: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Colección de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Repositorio de código: https://github.com/bingqingzhang/BenthicSage
- Artículo: pendiente de enlace (CATAMI-aligned benchmark and vision-language foundation models for benthic image analysis)
