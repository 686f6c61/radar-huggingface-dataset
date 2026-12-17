# Mo-ZheHan/FreeAct

## Resumen

FreeAct es un conjunto de checkpoints de investigación para adaptación de políticas robóticas sin demostraciones del dominio objetivo, desarrollado por Zhe-Han Mo, Jia-Ning Li, Jiaxi Song, Meng-Hao Guo y Shi-Min Hu (publicado en NeurIPS 2026). El método parte de una política visión-lenguaje-acción (VLA) preentrenada y la adapta a un entorno nuevo generando vídeos sintéticos de las tareas objetivo, etiquetándolos con un modelo de acción latente (LAM) físicamente fundamentado y entrenando la política sobre esos tokens latentes junto con supervisión de acciones del dominio fuente.

La política se construye sobre Qwen3-VL-4B-Instruct mediante adaptadores LoRA de rango 64 y 64 tokens de acción latente añadidos al vocabulario. A partir de una imagen de vista del agente y una instrucción en lenguaje natural, el modelo predice 4 tokens de acción latente y un cabezal continuo (`action_decoder.pt`) decodifica sus estados ocultos en un chunk de acciones de efector final de 7 dimensiones. El repositorio (18,5 GB) incluye el LAM de etapa 1, la VLA preentrenada de etapa 2, la política adaptada de etapa 3, variantes auto-evolucionadas y baselines con tokenizadores UniVLA y LAPA.

Su relevancia radica en que elimina la necesidad de demostraciones expertas en el dominio destino, un cuello de botella habitual en robótica: la política fuente sin adaptación alcanza solo un 1,6 % de éxito en las tareas A–E, mientras que la política adaptada llega al 56,8 % y las variantes auto-evolucionadas al 73,6 % (y hasta el 92–94 % en entornos con cambio de cámara o de objeto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en Qwen3-VL-4B-Instruct con adaptadores LoRA (rango 64) y 64 tokens de acción latente añadidos; LAM auxiliar VQ-VAE sobre features de DINOv3 ViT-B/16 |
| Parametros totales | No disponible (modelo base Qwen3-VL-4B-Instruct de 4B; el repositorio ocupa 18,5 GB e incluye varios checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (excepción: `lam/lam.ckpt` contiene pesos DINOv3 ViT-B/16 sujetos a la DINOv3 License) |
| Formato de pesos | safetensors (librería PEFT); incluye `action_decoder.pt` y `action_stats.json` en PyTorch |

## Arquitectura y entrenamiento

El sistema tiene dos componentes. El modelo de acción latente (LAM) es un VQ-VAE entrenado sobre features congeladas de DINOv3 ViT-B/16 que codifica dos fotogramas separados 1 segundo en 4 tokens procedentes de un codebook de 64 entradas; durante el entrenamiento se fundamenta en el movimiento del efector final en el marco de la cámara. La política es Qwen3-VL-4B-Instruct con adaptadores LoRA de rango 64 y 64 tokens de acción latente añadidos: recibe una imagen de vista del agente y una instrucción, predice 4 tokens de acción latente, y un cabezal continuo (`action_decoder.pt`, acompañado de `action_stats.json`) decodifica los estados ocultos de esos tokens en un chunk de acciones 7D de efector final.

El entrenamiento se organiza en tres etapas: (1) entrenamiento del LAM; (2) preentrenamiento de la VLA sobre datos fuente; (3) adaptación al dominio destino usando vídeos generados con Wan 2.6 etiquetados por el LAM, junto con supervisión de acciones del dominio fuente. Los datos empleados incluyen demostraciones de DROID y LIBERO, vídeos generados con Wan 2.6 y rollouts seleccionados por un MLLM (véanse los datasets `Mo-ZheHan/FreeAct-Data` y `Mo-ZheHan/droid`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se usaron RLHF o DPO.

## Capacidades

- Generación de acciones robóticas: predice chunks de acciones 7D de efector final a partir de imagen e instrucción.
- Comprensión visión-lenguaje heredada de Qwen3-VL-4B-Instruct (el modelo base es un VLM).
- Representación de acciones latentes discretas mediante 4 tokens de un codebook de 64 entradas.
- Adaptación a nuevos entornos sin demostraciones expertas del dominio destino, mediante vídeos generados y pseudoetiquetado con el LAM.
- Auto-evolución: variantes `self_evolve*` que mejoran la política a partir de rollouts seleccionados por un MLLM.
- Seguimiento de instrucciones en inglés (único idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en adaptación de políticas robóticas: reproducir el pipeline de tres etapas (LAM, preentrenamiento VLA, adaptación) sobre LIBERO u otros entornos simulados para estudiar transferencia sin demostraciones.
- Evaluación comparativa de tokenizadores de acción latente: los checkpoints `baselines/univla` y `baselines/lapa` permiten comparar directamente el LAM propuesto (56,8 % en tareas A–E) frente a UniVLA (4,0 %) y LAPA (12,0 %) bajo el mismo protocolo de 50 rollouts por tarea.
- Manipulación de mesa con brazo Franka en simulación: la política adaptada `stage3` ejecuta tareas A–E con un 56,8 % de éxito y tareas con cambio de cámara o de objeto (botella de ketchup) con un 74 % y un 60 % respectivamente.
- Mejora iterativa mediante auto-evolución: usar `self_evolve` (73,6 % en A–E) y sus variantes específicas de entorno (`self_evolve_camera` con 92 %, `self_evolve_bottle` con 94 %) como punto de partida para estudiar ciclos de mejora con rollouts filtrados por MLLM.
- Generación de datos sintéticos para robótica: emplear el LAM para etiquetar vídeos generados por modelos de vídeo (Wan 2.6) y construir datasets de acciones latentes para nuevas tareas.
- Estudio de fundamentación física de representaciones latentes: analizar cómo el alineamiento con el movimiento del efector final en el marco de la cámara afecta a la transferencia entre dominios.
- Línea base para métodos de adaptación sin demostraciones: comparar nuevos enfoques contra los porcentajes publicados (1,6 % sin adaptación, 56,8 % con adaptación, 73,6 % con auto-evolución) en el mismo entorno simulado.

## Benchmarks y rendimiento

Tasa de éxito (%) sobre 50 rollouts simulados por tarea, según la model card:

| Checkpoint | Tareas | Éxito (%) |
|---|---|---:|
| Política fuente sin adaptación | A–E | 1,6 |
| `stage3` (política adaptada) | A–E / B (cambio de cámara) / C (botella de ketchup) | 56,8 / 74 / 60 |
| `self_evolve` | A–E | 73,6 |
| `self_evolve_camera` | B (cambio de cámara) | 92 |
| `self_evolve_bottle` | C (botella de ketchup) | 94 |
| `baselines/univla` (tokenizador UniVLA) | A–E | 4,0 |
| `baselines/lapa` (tokenizador LAPA) | A–E | 12,0 |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje o visión (MMLU, HumanEval, GSM8K, etc.) para estos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base Qwen3-VL-4B-Instruct tiene 4B parámetros; el repositorio completo ocupa 18,5 GB porque incluye múltiples checkpoints (LAM, etapa 2, etapa 3, variantes auto-evolucionadas y baselines), no porque un único checkpoint tenga ese tamaño.
- GPU recomendadas: no disponible. No se especifican GPU concretas (A100, H100, RTX 4090, etc.) en la model card.
- Viabilidad en GPU de consumo: no confirmada; no hay datos publicados sobre cuantizaciones ni requisitos mínimos.
- Opciones de despliegue: implementaciones propias en PyTorch (`github.com/Mo-ZheHan/FreeAct`) y Jittor (`github.com/Mo-ZheHan/FreeAct-Jittor`), con descarga vía `hf download` y evaluación mediante `scripts/eval.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / tokenizador | Tareas evaluadas | Éxito (%) | Licencia |
|---|---|---|---:|---|
| FreeAct `stage3` | Qwen3-VL-4B-Instruct + LAM propio | A–E | 56,8 | Apache-2.0 (DINOv3 aparte) |
| FreeAct `self_evolve` | Qwen3-VL-4B-Instruct + LAM propio | A–E | 73,6 | Apache-2.0 (DINOv3 aparte) |
| FreeAct `baselines/univla` | Qwen3-VL-4B-Instruct + tokenizador UniVLA | A–E | 4,0 | Apache-2.0 (DINOv3 aparte) |
| FreeAct `baselines/lapa` | Qwen3-VL-4B-Instruct + tokenizador LAPA | A–E | 12,0 | Apache-2.0 (DINOv3 aparte) |
| Política fuente sin adaptación | Qwen3-VL-4B-Instruct | A–E | 1,6 | Apache-2.0 |

La comparación se limita a los baselines incluidos en el propio repositorio (UniVLA y LAPA como tokenizadores de acción latente). No se dispone de datos comparativos frente a otras políticas VLA (por ejemplo, OpenVLA) en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento y evaluación exclusivamente en simulación (LIBERO, brazo Franka sobre mesa); el despliegue en robots reales queda fuera del alcance sin validación adicional.
- Las políticas están especializadas en las tareas objetivo del artículo; no son políticas generalistas.
- Solo se declara inglés como idioma soportado.
- Riesgo de alucinación y sesgos: no documentados en la model card; al ser un modelo de acciones sobre un VLM, los errores de percepción o de instrucción pueden traducirse en acciones incorrectas.
- Restricción de licencia: los checkpoints son Apache-2.0, pero `lam/lam.ckpt` contiene pesos de DINOv3 ViT-B/16 sujetos a la DINOv3 License, que debe revisarse antes de uso comercial.
- El repositorio incluye múltiples checkpoints y baselines; debe seleccionarse el subdirectorio correcto (`stage3`, `self_evolve`, etc.) al descargar.
- Uso previsto: investigación en adaptación de políticas robóticas; no hay evidencia publicada de robustez fuera de las condiciones simuladas del artículo.
- Número de descargas y likes registrados: 0 en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mo-ZheHan/FreeAct
- Paper (PDF): https://freeact.pages.dev/FreeAct.pdf
- arXiv: https://arxiv.org/abs/2611.40406
- Página del proyecto: https://freeact.pages.dev/
- Código (PyTorch): https://github.com/Mo-ZheHan/FreeAct
- Código (Jittor): https://github.com/Mo-ZheHan/FreeAct-Jittor
- Dataset FreeAct-Data: https://huggingface.co/datasets/Mo-ZheHan/FreeAct-Data
- Dataset DROID: https://huggingface.co/datasets/Mo-ZheHan/droid
- OpenReview: https://openreview.net/forum?id=wNWxVVntG2
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio Qwen3-VL: https://github.com/QwenLM/Qwen3-VL
- DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://huggingface.co/Mo-ZheHan/FreeAct/blob/main/lam/DINOv3_LICENSE.md
- DROID: https://droid-dataset.github.io/
- LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- OpenVLA: https://github.com/openvla/openvla
- Wan Video: https://github.com/Wan-Video
- UniVLA: https://github.com/OpenDriveLab/UniVLA
- LAPA: https://github.com/LatentActionPretraining/LAPA
