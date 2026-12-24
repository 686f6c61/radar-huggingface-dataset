# iclropen/evidence-audit-qwen7b-sft-4800pairs-s0

## Resumen

`evidence-audit-qwen7b-sft-4800pairs-s0` es un adaptador LoRA publicado por el usuario `iclropen` para el modelo multimodal `Qwen/Qwen2.5-VL-7B-Instruct`. Se trata de un checkpoint de investigacion entrenado con supervised fine-tuning (SFT) sobre 4.800 pares de entrenamiento del split de entrenamiento de Charades-STA, orientado a la tarea de video temporal grounding (localizacion de intervalos temporales en video a partir de una consulta textual).

El adaptador forma parte del material experimental del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027. Su proposito no es tanto ofrecer un modelo de produccion como servir de referencia reproducible en un estudio sobre dependencia de evidencia: el entrenamiento usa unicamente la verosimilitud de la respuesta, con los terminos de margen desactivados, lo que lo convierte en una linea base controlada frente a variantes con objetivos adicionales.

El repositorio pesa 0,4 GB e incluye el adaptador final y un checkpoint intermedio en `checkpoints/step-100/` (paso 100 de 600, equivalente a 800 pares). La licencia es Apache 2.0 y el modelo base es Qwen2.5-VL-7B-Instruct, un modelo de vision-lenguaje de 7.000 millones de parametros con soporte de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout 0.05) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; heredada del modelo base Qwen2.5-VL-7B-Instruct |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Proyecciones con LoRA | q/k/v/o y gate/up/down |
| Entrada de video | 2 fps, maximo 768 frames |
| Libreria | peft (transformers 5.x, probado con 5.12.1 y peft >= 0.19.1) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal de 7.000 millones de parametros que procesa texto e imagenes/video. El LoRA se inserta en las proyecciones de atencion (q, k, v, o) y en las proyecciones del bloque feed-forward (gate, up, down), con rango 16, alpha 32 y dropout 0.05. El entrenamiento se realizo con SFT usando solo la verosimilitud de la respuesta, sin los terminos de margen que emplean los modelos placebo-controlados del estudio, lo que define este checkpoint como linea base.

Los datos de entrenamiento son 4.800 pares del split de entrenamiento de Charades-STA. El proceso consta de 600 pasos de optimizador con acumulacion de gradiente de 8, learning rate 5e-6 y semilla 0. La entrada de video se muestrea a 2 fps con un maximo de 768 frames y se usa la plantilla de prompt `timer1_default`. El trainer empleado es `code/27_papo_train_qcdro_v3seln_r5.py`. El checkpoint `checkpoints/step-100/` corresponde al paso 100 de 600 (800 pares) y se usa en la Tabla 38 del articulo.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) a partir de una consulta textual, tarea objetivo del adaptador.
- Generacion de texto y razonamiento multimodal heredados del modelo base Qwen2.5-VL-7B-Instruct.
- Procesamiento de video con muestreo a 2 fps y hasta 768 frames por entrada.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente en el adaptador).
- Capacidades multilingues heredadas del modelo base; no se detallan idiomas en la informacion disponible.
- Modo de razonamiento con etiquetas think heredado del modelo base (no confirmado en el adaptador).

## Casos de uso

- Investigacion reproducible en video temporal grounding: el adaptador sirve como linea base controlada (SFT puro sin terminos de margen) para comparar contra variantes con objetivos de dependencia de evidencia en el marco del articulo de ICLR 2027.
- Auditoria de evidencia en modelos de video: los scripts del repositorio de codigo aceptan `--model  --adapter <repositorio>` para ejecutar evaluaciones de dependencia de evidencia sobre Charades-STA.
- Localizacion de acciones en videos de actividades cotidianas: dado un video y una consulta como "persona abriendo una puerta", el modelo devuelve el intervalo temporal correspondiente, aprovechando el entrenamiento especifico en Charades-STA.
- Extraccion de segmentos relevantes para indexacion de video: el modelo puede señalar intervalos candidatos que alimenten pipelines de busqueda o resumen de video.
- Evaluacion comparativa de adaptadores LoRA: el checkpoint intermedio `step-100` permite estudiar la evolucion del rendimiento entre 800 y 4.800 pares de entrenamiento.
- Prototipado de asistentes de analisis de video: integrado con el modelo base Qwen2.5-VL-7B-Instruct, permite construir demos de consulta en lenguaje natural sobre videos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el adaptador aparece en las Tablas 26, 28, 29, 37 y 38 (Apéndice F) del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen2.5-VL-7B-Instruct en bfloat16 requiere aproximadamente 15-16 GB de VRAM para los pesos, mas memoria para el procesamiento de hasta 768 frames de video.
- GPU recomendadas: no especificadas en la informacion; por tamano del modelo base, GPU de 24 GB o superiores (RTX 4090, A100, H100) son adecuadas para inferencia en precision completa o bfloat16.
- Cabe en GPU consumer: si, en GPUs de 24 GB como la RTX 4090 con el modelo base en bfloat16; con cuantizacion del modelo base (no incluida en el adaptador) podria caber en GPUs de 16 GB.
- Opciones de despliegue: la model card solo documenta carga via `transformers>=5.12` y `peft>=0.19.1` con `qwen-vl-utils`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-sft-4800pairs-s0 | LoRA sobre 7B | No disponible | Video temporal grounding (Charades-STA) | Apache 2.0 | Hugging Face (iclropen) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible en la informacion | Vision-lenguaje general | Apache 2.0 | Hugging Face (Qwen) |
| Modelos placebo-controlados del mismo articulo | LoRA sobre 7B | No disponible | Video temporal grounding con terminos de margen | No disponible | Hugging Face (jinzijie-bupt) |

La comparativa se limita al modelo base y a las variantes del mismo estudio, ya que no se proporcionan datos de otros modelos de video temporal grounding.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en Charades-STA (4.800 pares); su generalizacion a otros dominios de video o a otros datasets de grounding no esta verificada.
- El entrenamiento usa solo la verosimilitud de la respuesta, sin terminos de margen; segun el propio articulo, esto lo define como linea base y no como el modelo de mejor rendimiento del estudio.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para este adaptador.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat critico de compatibilidad: los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos; cargar uno bajo la version equivocada no lanza error pero deja los pesos LoRA sin usar. Es obligatorio usar transformers 5.x (probado con 5.12.1) y peft >= 0.19.1, y verificar la carga con `tools/check_lora_keys.py`.
- El repositorio es una copia anonima de revision para ICLR 2027; puede no recibir mantenimiento ni actualizaciones.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base y no ha sido evaluado en el adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-sft-4800pairs-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
