# bingqingzhang/BenthicSage-Qwen3.8-27B-LoRA

## Resumen

BenthicSage Qwen3.8-27B es un adaptador LoRA para el modelo multimodal Qwen/Qwen3.8-27B, desarrollado por bingqingzhang y orientado a la interpretación de imágenes bentónicas (fondos marinos) bajo el esquema de clasificación CATAMI v1.4. Resuelve un problema muy concreto: la anotación automática de imágenes de arrecifes de coral y hábitats bentónicos, una tarea que tradicionalmente requiere horas de trabajo de taxónomos expertos. El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark de seis tareas de comprensión de imágenes bentónicas.

El modelo parte de una arquitectura vision-language (Qwen3.8-27B, con encoder visual y modelo de lenguaje) y se ajusta mediante LoRA de rango 16 sobre todas las capas lineales del modelo de lenguaje y del encoder visual, manteniendo el proyector congelado. El resultado es un adaptador de 0,3 GB que se fusiona con el modelo base para su despliegue con vLLM.

Es relevante ahora porque demuestra que un ajuste fino ligero sobre un modelo generalista puede transformar un rendimiento casi nulo en tareas ecológicas especializadas (por ejemplo, la precisión en etiquetado de puntos pasa de 0,004 a 0,795), abriendo la puerta a pipelines de monitorización de arrecifes asistidos por IA con costes de anotación muy reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3.8-27B) con adaptador LoRA |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,3 GB; el modelo base Qwen3.8-27B tiene 27B según su nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | secuencias de entrenamiento de hasta 10.240 tokens; contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base fusionado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); se fusiona con el modelo base para servir |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un modelo vision-language que combina un encoder visual con un modelo de lenguaje transformer. El ajuste LoRA utiliza rango 16, alpha 32 y dropout 0,05, aplicado a todas las capas lineales tanto del modelo de lenguaje como del encoder visual, mientras que el proyector multimodal permanece congelado. El entrenamiento se realizó con LLaMA-Factory durante 3 épocas, con tasa de aprendizaje 1e-4, schedule coseno, 3% de warm-up, batch global de 32 sobre 4 GPUs, precisión bf16 y semilla 42.

Los datos de entrenamiento proceden del split de entrenamiento de Benthic-VLBench: 42.526 peticiones que incluyen tareas de etiquetado de puntos y peticiones agrupadas con múltiples preguntas. Las imágenes se reducen a un máximo de 524.288 píxeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado. La mayoría de las imágenes de entrenamiento provienen de prospecciones templadas australianas (alrededor del 80% de las imágenes de entrenamiento de BenthicNet). No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Comprensión de imágenes bentónicas y clasificación según el esquema CATAMI v1.4.
- Etiquetado de puntos (point labelling) a nivel de grupo mayor y de nivel fino.
- Clasificación de hábitat (habitat) a partir de la imagen.
- Detección de presencia de taxones (presence).
- Localización y conteo de organismos (locate and count), con cajas delimitadoras y recuento.
- Evaluación del estado y la forma del coral (coral condition).
- Preguntas y respuestas sobre el género de coral (coral genus QA).
- Procesamiento de peticiones de un solo turno de usuario con la imagen primero y el texto de la petición después.
- Decodificación greedy con thinking desactivado como configuración recomendada.
- No se documentan capacidades de tool calling, agentes ni multilingüismo más allá del inglés.

## Casos de uso

- Monitorización de arrecifes de coral: el modelo puede clasificar imágenes de transectos submarinos y asignar etiquetas CATAMI a puntos de muestreo, reduciendo el trabajo manual de anotación de expertos en estudios de seguimiento temporal.
- Inventario de biodiversidad bentónica: a partir de imágenes de fondos marinos, el modelo detecta presencia de taxones y estima recuentos, útil para informes de estado ecológico en programas de conservación.
- Evaluación de la salud del coral: la tarea de condición de coral permite clasificar el estado (por ejemplo, sano, blanqueado) y la forma de crecimiento, lo que facilita el seguimiento de episodios de blanqueamiento.
- Pre-anotación para taxónomos: el adaptador puede generar etiquetas preliminares de nivel mayor (con precisión cercana a 0,8) que los expertos revisan y corrigen, acelerando el etiquetado de grandes volúmenes de imágenes.
- Clasificación de hábitats para cartografía marina: la precisión de 0,803 en hábitat permite generar mapas preliminares de hábitats bentónicos a partir de conjuntos de imágenes georreferenciadas.
- Investigación en ecología marina: el modelo sirve como línea base reproducible (con intervalos de confianza bootstrap) para comparar nuevos métodos de visión por computador en tareas bentónicas.
- Filtrado y triaje de imágenes: en campañas con miles de imágenes, el modelo puede descartar o priorizar imágenes para análisis detallado según la presencia o el estado del coral.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench, con intervalos de confianza bootstrap del 95% (10.000 remuestreos). La comparación zero-shot es el modelo base con las mismas peticiones.

| Tarea | Métrica | BenthicSage | Modelo base (zero-shot) |
|---|---|---|---|
| Etiquetado de puntos | accuracy, nivel mayor | 0,795 [0,766; 0,825] | 0,004 [0,000; 0,013] |
|  | accuracy, nivel fino | 0,488 [0,412; 0,566] | 0,000 [0,000; 0,000] |
|  | macro-F1, nivel mayor | 0,482 [0,442; 0,518] | 0,002 [0,000; 0,007] |
|  | macro-F1, nivel fino | 0,324 [0,276; 0,365] | 0,000 [0,000; 0,000] |
| Hábitat | accuracy | 0,803 [0,767; 0,839] | 0,021 [0,009; 0,035] |
|  | macro-F1 | 0,815 [0,770; 0,854] | 0,049 [0,016; 0,093] |
| Presencia | balanced accuracy | 0,842 [0,805; 0,877] | 0,714 [0,677; 0,750] |
|  | macro-F1 | 0,831 [0,773; 0,862] | 0,641 [0,576; 0,698] |
| Localizar y contar | F1 a IoU 0,5 | 0,239 [0,180; 0,311] | 0,148 [0,093; 0,210] |
|  | MAE de conteo (menor es mejor) | 0,621 [0,479; 0,787] | 0,940 [0,742; 1,179] |
| Condición de coral | macro-F1 de estado | 0,839 [0,802; 0,868] | 0,243 [0,210; 0,273] |
|  | accuracy de forma | 0,846 [0,792; 0,895] | 0,027 [0,005; 0,055] |
| QA de coral | accuracy de género | 0,674 [0,597; 0,748] | 0,306 [0,230; 0,386] |
|  | macro-F1 de género | 0,579 [0,491; 0,662] | 0,178 [0,116; 0,242] |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el modelo base Qwen3.8-27B requiere VRAM según su tamaño (27B parámetros), no disponible en detalle en la información proporcionada.
- Para el entrenamiento se usaron 4 GPUs con batch global de 32 en bf16, lo que sugiere GPUs de gama alta (A100 o H100); no se especifica el modelo exacto.
- Para inferencia del modelo fusionado, se recomienda vLLM (el autor proporciona el script `scripts/serve_vllm.sh`); no se documentan requisitos de VRAM concretos ni si cabe en GPU de consumo.
- El despliegue requiere fusionar el adaptador con el modelo base mediante LLaMA-Factory (versión fijada) antes de servir.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.8-27B | 27B (base) + LoRA | hasta 10.240 tokens en entrenamiento | Ver tabla de benchmarks | Apache-2.0 | Adaptador LoRA en HF |
| BenthicSage Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Pesos fusionados en HF |
| Qwen3.8-27B (base) | 27B | no disponible | Zero-shot muy bajo en tareas bentónicas (ver tabla) | Apache-2.0 | HF |

No se dispone de información sobre otros modelos especializados en clasificación bentónica en la documentación proporcionada.

## Limitaciones y advertencias

- Las etiquetas CATAMI de nivel fino son mucho más difíciles que los grupos mayores: la precisión de puntos de nivel fino queda por debajo de 0,5 y el macro-F1 cerca de 0,3.
- La localización es débil: el F1 de cajas a IoU 0,5 queda muy por debajo del resto de tareas (0,239).
- La mayoría de las imágenes de entrenamiento provienen de prospecciones templadas australianas (alrededor del 80% de las imágenes de entrenamiento de BenthicNet); el rendimiento en otras regiones y con imágenes tomadas de forma distinta (profundidad, cámara, iluminación) es incierto.
- Se recomienda comprobar contra etiquetas de expertos locales antes de usar el modelo para monitorización.
- El modelo espera los formatos de petición de Benthic-VLBench; otras formulaciones no están probadas.
- Solo soporta inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan sesgos específicos más allá de la sobrerrepresentación geográfica.
- La licencia Apache-2.0 cubre el modelo, pero los datos de entrenamiento mantienen sus propias licencias (ver la ficha del dataset).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.8-27B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos fusionados Qwen3.5-9B: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Repositorio de código: https://github.com/bingqingzhang/BenthicSage
- Paper: no disponible (la model card indica `<PAPER_URL>`)
