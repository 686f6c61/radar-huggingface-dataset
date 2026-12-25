# iclropen/evidence-audit-qwen7b-pc-a1-b003-s0

## Resumen

`evidence-audit-qwen7b-pc-a1-b003-s0` es un adaptador LoRA entrenado sobre Qwen2.5-VL-7B-Instruct para *video temporal grounding*, es decir, localizar el intervalo temporal de un evento descrito en texto dentro de un vídeo. Lo publica el colectivo `iclropen` como parte del material de revisión del artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320), aceptado en ICLR 2027.

El adaptador aplica un objetivo "controlado con placebo" que no solo premia la respuesta correcta, sino que penaliza que el modelo acierte por atajos no basados en la evidencia visual. Se entrena sobre 2.400 pares del split de entrenamiento de Charades-STA con cinco operadores de edición (swap, mask, blur, tshift, shuffle) y LoRA de rango 16 sobre las proyecciones de atención y MLP del modelo de lenguaje.

Es relevante porque mide y entrena explícitamente la dependencia de evidencia (Γ, en nats por token) en lugar de optimizar únicamente la precisión, un problema habitual en modelos de grounding temporal que aciertan por sesgos de duración o posición. El repositorio ocupa 0,2 GB e incluye solo los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal con torre de visión y LLM) |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base declara 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen2.5-VL-7B-Instruct` mediante PEFT. Los LoRA se aplican con r=16, alpha=32 y dropout de 0,05 sobre las proyecciones q/k/v/o y gate/up/down; el autor indica que en sus ejecuciones con transformers 4.51.x los pesos LoRA de la torre de visión no recibieron gradiente bajo gradient checkpointing, por lo que están a cero y el adaptador modifica únicamente el modelo de lenguaje. Esta es una limitación estructural importante del checkpoint.

El entrenamiento utiliza el objetivo placebo-controlado de la sección 4 del artículo: mantiene la probabilidad de la respuesta anotada ponderada por α y añade dos márgenes por operador de edición (la respuesta debe ser más probable en el vídeo limpio y en un placebo emparejado fuera del evento que en el vídeo con el evento editado). Un término hinge acota la caída de probabilidad bajo el placebo a `1,25 × caída de referencia + 0,10`. Se usan 2.400 pares de Charades-STA, 300 pasos de optimizador con acumulación de gradiente 8, lr 5e-6, semilla 0, pesos de operador Group-DRO, α=1,0 y β=0,03. La entrada de vídeo es a 2 fps con un máximo de 768 fotogramas y plantilla `timer1_default`. El adaptador publicado se reentrenó con los mismos datos, hiperparámetros y orden de ejemplos al no conservarse el original.

## Capacidades

- Localización temporal de eventos descritos en lenguaje natural sobre vídeo (video temporal grounding).
- Evaluación de dependencia de evidencia: el checkpoint está diseñado para que la predicción dependa del contenido visual del evento y no de su longitud o posición.
- Comprensión visual general heredada del modelo base Qwen2.5-VL-7B-Instruct (QA sobre imagen y vídeo, OCR, grounding espacial).
- Respuestas en formato de intervalo temporal interpretable; el 92,5% de las respuestas fueron interpretables como intervalo en la evaluación del autor.
- Conversación multimodal multi-turno heredada del base (no verificada en el adaptador).
- No se documenta soporte explícito de tool calling ni modo thinking en la información proporcionada.

## Casos de uso

- **Búsqueda de momentos concretos en archivos de vídeo**: dada una frase como "una persona barriendo el suelo", el adaptador devuelve el intervalo temporal. Es su tarea nativa de entrenamiento (Charades-STA).
- **Auditoría de sistemas de grounding para producción**: el repositorio incluye scripts de evaluación y auditoría que permiten medir Γ y la caída bajo ediciones del vídeo antes de desplegar un modelo de grounding.
- **Investigación en robustez de VLM**: sirve como checkpoint reproducible para estudiar atajos estadísticos en video temporal grounding y comparar con el base.
- **Anotación asistida de conjuntos de vídeo**: usar las predicciones del adaptador como primera capa de propuesta temporal para revisión humana en proyectos de etiquetado.
- **Detección de evidencia falsa en pipelines de vídeo**: combinando el adaptador con su auditoría se puede filtrar predicciones que no caen cuando el evento se desenfoca o se sustituye, señal de que no estaban usando evidencia real.
- **Resumen con marcas de tiempo**: encadenar el grounding con un VLM para generar capítulos o resúmenes con referencias temporales verificables.
- **Evaluación comparativa de adaptadores**: el repo `evidence-audit-code` acepta `--adapter`, por lo que se integra en experimentos con varios checkpoints y métricas de evidencia.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card comparan el adaptador reentrenado con el original sobre los primeros 200 preguntas del test de Charades-STA (Γ en nats por token, IC bootstrap agrupados por vídeo) y R@0.5 sobre las 3.720 preguntas de test a 2 fps con decodificación greedy.

| Metrica | Reentrenado (este repo) | Original (Tabla 6 del paper) |
|---|---|---|
| Γ, mask | +0,85 [0,63; 1,05], n=105 | +0,82, n=105 |
| Γ, swap | +0,63 [0,48; 0,77], n=105 | no disponible |
| Cambio de R@0.5 frente al base | +5,9 puntos [4,4; 7,4] (56,6% vs 50,7%) | no disponible |
| Respuestas con intervalo interpretable | 92,5% | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el modelo base es de 7B parámetros; en bfloat16 son ~14 GB de pesos y en cuantización 4 bits ~4–5 GB. Hay que sumar la memoria de las activaciones de vídeo (hasta 768 fotogramas a 2 fps) y el adaptador LoRA (0,2 GB). No se publican medidas exactas de VRAM ni throughput.
- **GPU recomendadas**: A100 80 GB o H100 para cómoda con fp16 y vídeos largos; RTX 4090 (24 GB) puede ejecutar el base en fp16 si se limita el número de fotogramas; consumer GPUs de 8–12 GB requieren cuantización del base a 4/8 bits.
- **Cabe en consumer GPU**: sí, siempre que el base se cuantice (por ejemplo con GPUs de 12 GB) y se recorte el número de fotogramas.
- **Opciones de despliegue**: el autor recomienda `transformers==4.51.3` con `peft==0.20.0` y `qwen-vl-utils`, cargando el base y luego el adaptador con `PeftModel.from_pretrained`. Al ser un adaptador LoRA, se puede fusionar con el base para usarlo en vLLM o TGI una vez convertido a formato MUJOICO/GGUF si el soporte lo permite; no se documenta integración oficial con llama.cpp, Ollama ni vLLM.
- **Compatibilidad**: el propio autor advierte que adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos y cargarlos en la versión equivocada no levanta error pero deja el LoRA sin efecto; para verificar, `tools/check_lora_keys.py`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a1-b003-s0 | LoRA sobre base 7B | no disponible | R@0.5 56,6% en Charades-STA test (2 fps, greedy); Γ mask +0,85 | Apache 2.0 | HF (`iclropen/evidence-audit-...`) |
| Qwen2.5-VL-7B-Instruct (base sin adaptador) | 7B | no disponible | R@0.5 50,7% en la misma medición | Apache 2.0 | HF (`Qwen/Qwen2.5-VL-7B-Instruct`) |
| Otros adaptadores del proyecto | LoRA | no disponible | no disponible | Apache 2.0 | HF (`jinzijie-bupt`) |

No se dispone de comparativas numéricas con otros modelos de video temporal grounding en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje: los LoRA de la torre de visión quedaron a cero por el uso de gradient checkpointing; no hay ajuste de visión.
- El checkpoint publicado es una réplica reentrenada; existe variabilidad estocástica respecto al original del paper (por ejemplo Γ mask +0,85 frente a +0,82).
- Dependencia estricta de versiones: transformers 4.51.x + peft 0.20. Una versión distinta puede cargar sin error y dejar el adaptador inerte.
- El 7,5% de las respuestas no fueron interpretables como intervalo en la evaluación del autor; para uso producción conviene validar el formato de salida.
- El entrenamiento se realizó solo sobre Charades-STA (2.400 pares); el rendimiento fuera de actividad diaria o dominios similares no está validado.
- Gamma se mide sobre n=105 preguntas localizadas por el modelo; las cifras tienen intervalos de confianza amplios.
- Licencia Apache 2.0 permite uso comercial, pero el autor no asume garantías ni respalda usos fuera de investigación.
- No hay información sobre sesgos, idiomas soportados ni límites de longitud de vídeo más allá de los 768 fotogramas del entrenamiento (a 2 fps, unos 6,4 minutos).

## Enlaces

- Modelo: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a1-b003-s0
- Paper: https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Código y evaluación en HF: https://huggingface.co/iclropen/evidence-audit-code
- Modelos y datos del autores: https://huggingface.co/jinzijie-bupt
- Página de proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
