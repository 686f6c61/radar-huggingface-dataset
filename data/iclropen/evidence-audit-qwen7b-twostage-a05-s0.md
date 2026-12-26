# iclropen/evidence-audit-qwen7b-twostage-a05-s0

## Resumen

`iclropen/evidence-audit-qwen7b-twostage-a05-s0` es un adaptador LoRA publicado por el grupo de investigación detrás del artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027), que se construye sobre el modelo base multimodal Qwen2.5-VL-7B-Instruct. Su propósito no es ofrecer un asistente generalista, sino servir como checkpoint de investigación para el grounding temporal de vídeo: localizar el intervalo de tiempo en el que ocurre un evento descrito en texto dentro de un vídeo, evaluando además que la respuesta dependa realmente de la evidencia visual y no de sesgos estadísticos del dataset.

El adaptador se entrenó con el objetivo "placebo-controlled" descrito en la sección 4 del artículo, que combina la verosimilitud de la respuesta anotada con dos márgenes frente a ediciones del vídeo (intercambio, máscara, desenfoque, desplazamiento temporal y barajado) y un límite sobre la caída de verosimilitud ante ediciones placebo fuera del evento. El checkpoint corresponde a una etapa dos, inicializada desde el adaptador SFT `evidence-audit-qwen7b-sft-s0`, con α = 0,5 y semilla 0.

Es relevante ahora porque expone de forma pública y reproducible los artefactos de un trabajo aceptado en ICLR 2027 sobre un problema que afecta a cualquier sistema de comprensión de vídeo: modelos que aciertan el intervalo correcto por razones equivocadas. El repositorio pesa 0,2 GB, con 15 descargas y 0 likes en el momento de la consulta, y está pensado para cargarse con transformers 5.x y peft 0.19.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal con torre de visión) |
| Parametros totales | Adaptador LoRA con r=16 y alpha=32 sobre proyecciones q/k/v/o y gate/up/down; el modelo base Qwen2.5-VL-7B-Instruct tiene 7B parámetros |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada; la configuración de entrada del entrenamiento usa 2 fps y como máximo 768 frames |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors para cargar sobre el base en bfloat16) |
| Idiomas soportados | No disponibles en la metadata del repositorio; el base Qwen2.5-VL-7B-Instruct es multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el modelo base aparte) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal con torre de visión que procesa vídeo muestreado a 2 fps y hasta 768 frames. El adaptador LoRA usa rango r = 16, alpha = 32 y dropout 0,05 sobre las proyecciones q/k/v/o y gate/up/down. El checkpoint tiene dos etapas: arranca desde el adaptador SFT `evidence-audit-qwen7b-sft-s0` (copia `transformers-v5/`) y se entrena después con el objetivo placebo-controlled a α = 0,5.

El entrenamiento empleó 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulación de gradiente 8, tasa de aprendizaje 5e-6, semilla 0 y pesos de operador calculados con Group-DRO. Los operadores de edición son swap, mask, blur, tshift y shuffle (dos por ejemplo). El objetivo preserve la verosimilitud de la respuesta ponderada por α y añade dos márgenes para cada operador: la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado; además, un término hinge mantiene la caída bajo la edición placebo por debajo del límite `placebo drop ≤ 1.25 × reference drop + 0.10` (β = 0,1). El entrenador es `code/27_papo_train_qcdro_v3seln_r5.py` y la plantilla de prompt es `timer1_default`.

Merece atención una advertencia de compatibilidad: los adaptadores guardados con transformers 4.51 y con transformers 5 usan nombres de módulo distintos, de modo que cargar uno con la versión equivocada no lanza error pero deja los pesos LoRA sin usar. La model card indica usar transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior, y el script `tools/check_lora_keys.py` del repositorio de código verifica que el adaptador se ha cargado realmente.

## Capacidades

- Grounding temporal de vídeo: localizar el intervalo de tiempo de un evento descrito en texto, evaluado sobre Charades-STA.
- Robustez a ediciones del vídeo: el adjetivo "placebo-controlled" implica que el modelo debe reducir su confianza cuando se altera el segmento del evento, no solo predecir el intervalo correcto.
- Auditoría de dependencia de evidencia: la model card sitúa el método en la medición y entrenamiento de la dependencia de evidencia ("evidence dependence"), no solo en la precisión.
- Comprensión multimodal de vídeo e imagen heredada del base Qwen2.5-VL-7B-Instruct (sin cuantificar en la información disponible).
- Multilingüismo: no documentado en el repositorio; depende del modelo base.
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento en esta ficha.

## Casos de uso

- Evaluación de sistemas de grounding temporal: cargar el adaptador con `--model  --adapter <repositorio o carpeta>` en los scripts del repositorio de código para reproducir las tablas del artículo sobre Charades-STA.
- Auditoría de evidencia en modelos de vídeo: comparar la caída de probabilidad ante ediciones del evento frente a ediciones placebo para detectar modelos que aciertan el intervalo por sesgos del dataset y no por la evidencia visual.
- Investigación reproducible en ICLR 2027: el checkpoint aparece en las Tablas 6, 13 y 16 y en la Figura 5 del artículo, por lo que sirve para replicar esos experimentos con la semilla 0.
- Línea base para nuevos objetivos de entrenamiento: usar el adaptador como referencia "two-stage" (SFT + placebo-controlled) al comparar métodos alternativos con el mismo base y el mismo conjunto de 2.400 pares.
- Experimental para detección de anclajes espurios en vídeo: aplicar los operadores swap, mask, blur, tshift y shuffle sobre otros datasets de vídeo para diagnosticar comportamiento fuera de Charades-STA.
- Docencia y análisis de arquitecturas LoRA: el repositorio sirve como ejemplo práctico de adaptador PEFT con rango 16 y alpha 32 sobre un modelo multimodal de 7B, incluida la comprobación de claves LoRA entre versiones de transformers.
- Punto de partida para fine-tuning sobre Qwen2.5-VL en tareas temporales: el adaptador puede cargarse en inferencia y luego continuarse, siempre que se respete la versión de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las Tablas 6, 13 y 16 y a la Figura 5 del artículo `arXiv:2611.30320` para los resultados experimentales, pero los valores no están incluidos en el repositorio ni en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Al ser un adaptador LoRA sobre un modelo base de 7B parámetros, la memoria necesaria depende casi por completo del base Qwen2.5-VL-7B-Instruct y de la longitud del vídeo de entrada; la model card no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada. El único dato de hardware real es que el ejemplo de uso emplea `torch.bfloat16` con `device_map="auto"`.
- Cabe en GPU de consumo: no disponible de forma confirmada; depende del base y de la cuantización elegida para él, no del adaptador.
- Opciones de despliegue: la model card documenta carga con transformers 5.x (probado 5.12.1) y peft 0.19.1 o posterior, más `qwen-vl-utils`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La configuración de entrenamiento procesa vídeo a 2 fps con un máximo de 768 frames, lo que da una idea de la carga de entrada esperada, pero no hay mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-twostage-a05-s0 | Qwen2.5-VL-7B-Instruct | LoRA (2 etapas, placebo-controlled, α=0,5, semilla 0) | No disponible (hasta 768 frames en entrenamiento) | apache-2.0 | Repositorio público `iclropen`, 15 descargas |
| evidence-audit-qwen7b-sft-s0 | Qwen2.5-VL-7B-Instruct | LoRA SFT (etapa 1, base del modelo anterior) | No disponible | apache-2.0 | Repositorio público `iclropen` |
| Qwen2.5-VL-7B-Instruct | — | Modelo multimodal base | No disponible en esta ficha | No disponible en esta ficha | Hugging Face `Qwen/Qwen2.5-VL-7B-Instruct` |

No se dispone de datos de rendimiento de ninguno de los tres modelos en la información proporcionada, por lo que la comparativa no puede extenderse a métricas de precisión.

## Limitaciones y advertencias

- El checkpoint es un adaptador LoRA: no funciona por sí solo y requiere descargar el modelo base Qwen2.5-VL-7B-Instruct.
- Incompatibilidad silenciosa entre versiones: cargar un adaptador guardado en transformers 4.51 con transformers 5 (o al revés) no lanza error pero deja los pesos LoRA sin usar; hay que usar transformers 5.x (probado 5.12.1) y peft 0.19.1 o superior, y comprobarlo con `tools/check_lora_keys.py`.
- Estado del artefacto: es la copia anónima conservada para la revisión de ICLR 2027; la model card indica que el artículo fue aceptado y liberado con los nombres de los autores, pero el checkpoint se mantiene sin cambios como parte de la publicación de la revisión.
- Entrenamiento muy acotado: 2.400 pares, 300 pasos de optimizador y una única semilla (0) en Charades-STA, por lo que no hay garantía de generalización a otros datasets de grounding temporal ni a otros idiomas.
- No hay datos publicados en la model card sobre sesgos, tasas de alucinación, idiomas soportados ni latencia.
- Licencia apache-2.0 declarada para el adaptador; no afecta al modelo base, cuya licencia no se detalla en la información proporcionada.
- El campo `pipeline` del repositorio aparece como no disponible, de modo que no hay una tarea declarada en la metadata de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-twostage-a05-s0
- Repositorio de código y scripts: https://huggingface.co/iclropen/evidence-audit-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Adaptador SFT de la etapa 1: https://huggingface.co/iclropen/evidence-audit-qwen7b-sft-s0
- Artículo en arXiv: https://arxiv.org/abs/2611.30320
- Código en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
