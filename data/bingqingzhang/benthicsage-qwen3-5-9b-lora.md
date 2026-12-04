# bingqingzhang/BenthicSage-Qwen3.5-9B-LoRA

## Resumen

BenthicSage Qwen3.5-9B es un adaptador LoRA sobre el modelo vision-lenguaje Qwen3.5-9B, desarrollado por bingqingzhang, especializado en la interpretación de imágenes bentónicas (fondos marinos) bajo el esquema de clasificación CATAMI v1.4. El modelo resuelve seis tareas de comprensión visual de arrecifes de coral y hábitats marinos: etiquetado de puntos, clasificación de hábitat, detección de presencia, localización y conteo, condición de coral y preguntas sobre género de coral. Es relevante porque demuestra cómo un ajuste fino con LoRA de rango bajo puede transformar un modelo generalista en un especialista de dominio con resultados muy superiores al modelo base en tareas ecológicas estructuradas.

El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench (42.526 peticiones) y se publica junto con los pesos fusionados para Qwen3.5-9B. La arquitectura subyacente es la de Qwen3.5-9B, un transformer multimodal con encoder de visión, sobre el que se aplica LoRA en todas las capas lineales del modelo de lenguaje y del encoder visual, manteniendo congelado el proyector. La licencia es Apache-2.0, heredada del modelo base.

El modelo está pensado para flujos de monitorización de arrecifes y análisis de imágenes de transectos submarinos, no para uso conversacional general. Su principal limitación es la generalización geográfica: alrededor del 80% de las imágenes de entrenamiento provienen de muestreos templados australianos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3.5-9B) con adaptador LoRA |
| Parametros totales | 9B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | secuencias de entrenamiento de hasta 10.240 tokens; contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantización del modelo fusionado no especificada) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); pesos fusionados en el repositorio BenthicSage-Qwen3.5-9B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen3.5-9B, un transformer multimodal con encoder de visión y modelo de lenguaje. El ajuste se realiza con LoRA de rango 16, alpha 32 y dropout 0.05, aplicado a todas las capas lineales del modelo de lenguaje y del encoder visual, mientras el proyector permanece congelado. El entrenamiento usa LLaMA-Factory con 3 épocas, learning rate 1e-4, schedule coseno, 3% de warm-up, batch global de 32 en 2 GPUs, precisión bf16 y semilla 42. Las imágenes se reducen a un máximo de 524.288 píxeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado.

Los datos provienen del split de entrenamiento de Benthic-VLBench: 42.526 peticiones que combinan solicitudes de etiquetado de puntos y solicitudes agrupadas de múltiples preguntas. Las respuestas son etiquetas del esquema CATAMI v1.4. La mayoría de las imágenes de entrenamiento proceden de muestreos templados australianos (alrededor del 80% de las imágenes de entrenamiento de BenthicNet, que constituyen la mayor parte del conjunto). No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares imagen-petición-respuesta.

## Capacidades

- Comprensión de imágenes submarinas y clasificación de organismos bentónicos según CATAMI v1.4.
- Etiquetado de puntos (point labelling) a nivel de grupo mayor y de nivel fino.
- Clasificación de hábitat bentónico.
- Detección de presencia de taxones.
- Localización y conteo de organismos (locate and count).
- Evaluación de condición de coral (estado y forma).
- Preguntas y respuestas sobre género de coral.
- Procesamiento de peticiones de un solo turno de usuario con la imagen primero y el texto de la petición después.
- Decodificación greedy con modo thinking desactivado.
- No se documentan capacidades de tool calling, agentes ni audio.

## Casos de uso

- Monitorización de arrecifes de coral: el modelo clasifica imágenes de transectos submarinos en categorías CATAMI, lo que permite sustituir parte del etiquetado manual por expertos en campañas de seguimiento a gran escala.
- Inventario de hábitats bentónicos: clasificación automática de hábitat (accuracy 0.818 en el test) para cartografiar fondos marinos a partir de imágenes de vehículos submarinos o buceadores.
- Detección de presencia de taxones indicadores: balanced accuracy de 0.860 permite filtrar imágenes para revisión experta en estudios de biodiversidad.
- Evaluación de condición de coral: state macro-F1 de 0.854 y form accuracy de 0.873 permiten priorizar imágenes con signos de blanqueamiento o daño para inspección humana.
- Conteo asistido de organismos: aunque la localización es débil (F1 a IoU 0.5 de 0.303), el MAE de conteo de 0.651 puede usarse como estimación preliminar en pipelines de cribado.
- Preguntas sobre género de coral: genus accuracy de 0.701 sirve como apoyo a la identificación taxonómica en flujos de anotación, con revisión experta posterior.
- Investigación en ecología marina: generación de etiquetas preliminares sobre Benthic-VLBench para comparar métodos de visión-lenguaje en tareas bentónicas.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%; zero-shot es el modelo base con las mismas peticiones):

| Tarea | Métrica | BenthicSage | Modelo base zero-shot |
|---|---|---|---|
| Point labelling | accuracy, nivel mayor | 0.792 [0.750, 0.828] | 0.000 [0.000, 0.000] |
| | accuracy, nivel fino | 0.480 [0.404, 0.559] | 0.000 [0.000, 0.000] |
| | macro-F1, nivel mayor | 0.507 [0.467, 0.543] | 0.000 [0.000, 0.000] |
| | macro-F1, nivel fino | 0.321 [0.285, 0.352] | 0.000 [0.000, 0.000] |
| Habitat | accuracy | 0.818 [0.782, 0.852] | 0.006 [0.000, 0.015] |
| | macro-F1 | 0.828 [0.786, 0.866] | 0.027 [0.000, 0.069] |
| Presence | balanced accuracy | 0.860 [0.828, 0.891] | 0.696 [0.661, 0.729] |
| | macro-F1 | 0.852 [0.795, 0.880] | 0.621 [0.549, 0.670] |
| Locate and count | F1 a IoU 0.5 | 0.303 [0.236, 0.381] | 0.225 [0.165, 0.293] |
| | MAE de conteo (menor es mejor) | 0.651 [0.509, 0.818] | 0.970 [0.776, 1.202] |
| Coral condition | state macro-F1 | 0.854 [0.817, 0.883] | 0.210 [0.180, 0.241] |
| | form accuracy | 0.873 [0.822, 0.920] | 0.004 [0.000, 0.015] |
| Coral QA | genus accuracy | 0.701 [0.626, 0.775] | 0.188 [0.126, 0.253] |
| | genus macro-F1 | 0.638 [0.539, 0.724] | 0.141 [0.096, 0.184] |

## Requisitos de hardware

- El adaptador LoRA ocupa 0.2 GB; el modelo fusionado requiere cargar Qwen3.5-9B completo.
- VRAM estimada para inferencia en bf16: aproximadamente 18-20 GB para los pesos de 9B más overhead de activaciones y encoder visual; no confirmado en la información disponible.
- GPU recomendadas: A100 o H100 para servir con vLLM según el script del repositorio; GPUs consumer de 24 GB (RTX 3090, RTX 4090) podrían alojar el modelo en cuantización de 8 bits o inferior, aunque no se documenta.
- Despliegue: vLLM mediante `scripts/serve_vllm.sh` sobre el modelo fusionado; el entrenamiento y la fusión usan LLaMA-Factory con versión fijada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-9B (LoRA) | 9B + LoRA r16 | hasta 10.240 tokens en entrenamiento | Imágenes bentónicas / CATAMI | Apache-2.0 | Hugging Face (adaptador y fusionado) |
| Qwen3.5-9B (base) | 9B | no disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| Otros modelos de visión-lenguaje para ecología marina | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos especializados en tareas bentónicas en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas CATAMI de nivel fino son mucho más difíciles que los grupos mayores: la accuracy de nivel fino queda por debajo de 0.5 y el macro-F1 cerca de 0.3.
- La localización es débil: el F1 de cajas a IoU 0.5 se mantiene muy por debajo del resto de tareas.
- La mayoría de las imágenes de entrenamiento proceden de muestreos templados australianos (alrededor del 80% de las imágenes de entrenamiento de BenthicNet); el rendimiento en otras regiones y con imágenes tomadas de forma distinta (profundidad, cámara, iluminación) es incierto.
- Se recomienda validar contra etiquetas de expertos locales antes de usar el modelo para monitorización.
- El modelo espera los formatos de petición de Benthic-VLBench; otras formulaciones no han sido probadas.
- Solo soporta inglés.
- Riesgo de alucinación en géneros o etiquetas no vistas durante el entrenamiento; no se documentan sesgos específicos más allá de la sobrerrepresentación geográfica.
- Los datos de entrenamiento conservan sus propias licencias (ver la dataset card); la licencia Apache-2.0 cubre el modelo, no necesariamente los datos.

## Enlaces

- Adaptador LoRA: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B-LoRA
- Pesos fusionados: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Código: https://github.com/bingqingzhang/BenthicSage
- Paper: no disponible (referencia `<PAPER_URL>` sin resolver en la model card)
