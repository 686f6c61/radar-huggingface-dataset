# canvit/canvitb16-add-vpe-finetune-g128px-s512px-c8-in1k-2026-08-01-nnx

## Resumen

CanViT-B (Canvas Vision Transformer, variante base) es un modelo de visión artificial de tipo "visión activa" desarrollado por el equipo de Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. A diferencia de un ViT convencional que procesa la imagen completa en una sola pasada, CanViT observa la escena mediante una secuencia de "glimpses" (recortes) y va construyendo y actualizando un lienzo (canvas) interno que representa la escena completa. Esta ficha corresponde al checkpoint concreto afinado para clasificación en ImageNet-1k con un canvas de 8 × 8 y escenas de 512 px.

El checkpoint aquí descrito parte del modelo preentrenado `canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02` (preentrenado en ImageNet-21k mediante destilación desde DINOv3) y se afina de extremo a extremo con la estrategia LP-FT (linear probing seguido de fine-tuning) durante 100.080 pasos sobre Cloud TPU. El resultado es un clasificador de 1.000 clases con 95,9 millones de parámetros, empaquetado en el formato del paquete `canvit-nnx` para JAX / Flax NNX.

Su relevancia radica en que explora un paradigma distinto al del ViT estándar: la inferencia se realiza de forma iterativa sobre glimpses de 128 px, lo que permite trade-off entre coste computacional y precisión (80,54 % top-1 con un glimpse, 83,09 % con tres). Es un modelo de investigación, no un clasificador de producción convencional, y su ecosistema (JAX/NNX) lo aleja de los pipelines habituales de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con mecanismo de visión activa (canvas + glimpses secuenciales); backbone tipo ViT-B/16 |
| Parametros totales | 95.928.936 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; escenas de 512 px y canvas de 8 × 8 con glimpses de 128 px |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato canvit-nnx, JAX / Flax NNX) |

## Arquitectura y entrenamiento

CanViT es un transformer de visión con un diseño de "visión activa": el modelo recibe un glimpse (recorte de 128 px) junto con una indicación de viewpoint, procesa ese recorte y actualiza un estado persistente (el canvas de 8 × 8) que acumula la información de la escena. La clasificación se emite a partir del estado del canvas tras uno o varios glimpses. El backbone es un ViT-B/16 con positional embeddings añadidos para los viewpoints (el sufijo `add-vpe` del nombre del checkpoint). El modelo se implementa en JAX / Flax NNX y se distribuye mediante el paquete `canvit-nnx`.

El preentrenamiento se realizó por destilación desde DINOv3 sobre ImageNet-21k, con escenas de 512 px y glimpses de 128 px. El afinamiento para ImageNet-1k consistió en LP-FT (primero linear probing, después fine-tuning completo) durante 100.080 pasos sobre Cloud TPU con JAX/Flax NNX. La model card indica que la conversión a NNX se verificó reproduciendo el export de `canvit-pytorch` 0.1 en la revisión `518c9fbd`, con trazabilidad en `provenance.json`. No se detalla la composición exacta del dataset de destilación ni si hubo RLHF/DPO (no aplica en un modelo de visión).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Procesamiento de escenas de 512 px mediante glimpses de 128 px sobre un canvas de 8 × 8.
- Inferencia iterativa: el modelo puede acumular información de varios glimpses antes de clasificar (1 o 3 glimpses evaluados).
- Selección de viewpoint: la API permite especificar el punto de vista del glimpse (`Viewpoint.full_scene` u otros).
- Estado persistente entre pasos (`init_state`), lo que habilita flujos de percepción secuencial.
- No soporta tool calling, function calling, agentes, generación de texto, código, matemáticas, visión generativa ni audio.
- Capacidades multilingües: no aplica.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificación de imágenes de alta resolución con coste controlado: dividir una escena de 512 px en glimpses de 128 px y clasificar con uno o tres pasos según el presupuesto de cómputo disponible (80,54 % vs. 83,09 % top-1).
- Investigación en visión activa: base para experimentos sobre políticas de selección de viewpoints y su impacto en la precisión, usando el estado del canvas como memoria.
- Prototipado de sistemas de percepción secuencial: usar `init_state` y la API de viewpoints para simular un agente que explora una escena por partes.
- Evaluación comparativa de paradigmas: contrastar el rendimiento de un ViT con visión activa frente a un ViT estándar en la misma tarea de clasificación.
- Reproducción de resultados académicos: el checkpoint reproduce el export de `canvit-pytorch` 0.1 en la revisión `518c9fbd`, útil para verificar pipelines de conversión.
- Docencia y divulgación: ejemplo práctico de implementación en JAX / Flax NNX de un modelo de visión con estado.
- Filtrado o etiquetado de imágenes en investigación: clasificación ImageNet-1k como tarea auxiliar en estudios que ya trabajan en el ecosistema JAX.

## Benchmarks y rendimiento

Resultados de la model card: precisión top-1 (%) en el conjunto de validación de ImageNet-1k, con viewpoints C2F, escenas de 512 px y canvas de 8 × 8. Media sobre 11 ejecuciones, con intervalo bootstrap del 95 % cuando las ejecuciones difieren.

| Glimpses | Top-1 | Intervalo 95 % |
|---|---|---|
| 1 | 80,54 | — |
| 3 | 83,09 | 83,04 a 83,13 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K no aplican; no hay datos de otras tareas de visión).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 95,9 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,38 GB y en bf16 unos 0,19 GB, a lo que hay que sumar el estado del canvas y las activaciones (moderadas para escenas de 512 px y batches pequeños).
- GPU recomendadas: no especificadas por el autor; el modelo se entrenó en Cloud TPU. Al ser JAX/NNX, funciona en GPU NVIDIA con CUDA y en TPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; se requiere una GPU compatible con JAX (por ejemplo, RTX 4090) y suficiente memoria para el batch y el canvas.
- Opciones de despliegue: paquete `canvit-nnx` sobre JAX / Flax NNX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de visión de este ecosistema).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanViT-B (este checkpoint) | 95,9 M | escenas 512 px, canvas 8 × 8, glimpses 128 px | 80,54 % top-1 (1 glimpse), 83,09 % (3 glimpses) en ImageNet-1k | MIT | Hugging Face, JAX/NNX |
| ViT-B/16 estándar | ~86 M | imagen completa 224 px | no disponible en esta información | varía según checkpoint | amplia en Hugging Face / timm |
| DINOv3 (modelo docente) | no disponible | no disponible | no disponible | DINOv3 License | GitHub facebookresearch/dinov3 |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación numérica directa no es posible.

## Limitaciones y advertencias

- Modelo de investigación: la model card no documenta sesgos específicos, pero al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y representación de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en clases ambiguas o fuera de distribución.
- Limitaciones de contexto: el rendimiento depende del número de glimpses y de la política de viewpoints; con un solo glimpse la precisión cae unos 2,5 puntos respecto a tres.
- Restricciones de licencia: el checkpoint se publica bajo MIT, pero el preentrenamiento se hizo por destilación desde DINOv3, que tiene su propia DINOv3 License; conviene revisar las implicaciones para uso comercial derivadas de esa dependencia.
- Ecosistema: requiere JAX / Flax NNX y el paquete `canvit-nnx`; no hay pesos en formatos estándar de PyTorch ni GGUF.
- Idiomas: no aplica, es un modelo exclusivamente de visión.
- Para producción: no hay datos publicados de latencia, throughput ni robustez fuera de ImageNet-1k; el uso en producción requeriría validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/canvitb16-add-vpe-finetune-g128px-s512px-c8-in1k-2026-08-01-nnx
- Modelo base (preentrenado): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- DINOv3 (modelo docente): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
