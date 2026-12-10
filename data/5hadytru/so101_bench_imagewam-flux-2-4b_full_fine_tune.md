# 5hadytru/so101_bench_ImageWAM-FLUX.2-4B_full_fine_tune

## Resumen

ImageWAM (SO-101 Bench, full fine-tune) es un modelo de mundo-acción (world-action model, WAM) orientado a robótica manipulativa. Lo publica el usuario 5hadytru como artefacto del proyecto SO-101 Bench, un banco de evaluación de manipulación espacial accesible. El modelo parte de `yuyangalin/ImageWAM-FLUX.2-4B-InternData-A1-EE` y se ajusta completamente sobre el conjunto de teleoperación simulado `5hadytru/so101_bench_sim` (3.629 episodios, 1.996.120 fotogramas con cámaras overhead y de muñeca).

La arquitectura es híbrida: un backbone de edición de imágenes FLUX.2 [klein] base de 4B predice el lienzo de cámara futuro, mientras un DiT de acciones basado en mezcla de transformers (MoT) predice el chunk de acciones. El modelo recibe una única imagen de 288x256 (vista overhead 192x256 arriba, vista de muñeca 96x128 abajo a la izquierda), el estado propioceptivo del SO-101 y una instrucción en lenguaje natural codificada con Qwen3-4B.

Es relevante porque demuestra que un backbone de edición de imágenes de 4B puede reutilizarse como política visomotora en un robot de bajo coste (SO-101), con licencia MIT y pesos liberados. El checkpoint oficial es el paso 30.000 de un entrenamiento de 33.000 pasos, con una tasa de éxito de 15/39 (38,5%) en el conjunto de validación cerrado en Isaac Sim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de edición FLUX.2 [klein] base 4B (image-editing) + DiT de acciones basado en mixture-of-transformers (MoT) + codificador propioceptivo |
| Parametros totales | 4B en el backbone de edición (el conjunto completo no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la instrucción se codifica con Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, formato PyTorch nativo) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural procesadas por Qwen3-4B) |
| Licencia | MIT (backbone derivado de FLUX.2 [klein] base 4B, Apache-2.0) |
| Formato de pesos | `model.pt` (PyTorch), `config.yaml`, `dataset_stats.json`; el autoencoder `ae.safetensors` y el codificador de texto Qwen3-4B se cargan de repos upstream |

## Arquitectura y entrenamiento

El modelo combina dos componentes: un backbone de edición de imágenes FLUX.2 [klein] base 4B que predice el lienzo de cámara futuro (world model) y un DiT de acciones construido sobre mixture-of-transformers que predice el chunk de acciones. La entrada es una imagen compuesta de 288x256 (overhead 192x256 arriba, muñeca 96x128 abajo a la izquierda, esquina inferior derecha negra), el estado propioceptivo de 6 articulaciones del SO-101 rellenado hasta el layout de 16 dimensiones de efector final del checkpoint de preentrenamiento (brazo en slots 0-4, pinza en slot 7) y la instrucción codificada con Qwen3-4B. Las acciones son objetivos articulares absolutos en unidades LeRobot, en chunks de 32 a 30 Hz, de los que el cliente ejecuta 16 antes de replanificar.

El fine-tune es completo sobre `5hadytru/so101_bench_sim` (3.629 episodios, 1.996.120 fotogramas). Se entrenó durante 33.000 pasos en 4x A100-80GB con batch global de 128 (8 por GPU x 4 GPUs x 4 acumulaciones), AdamW con learning rate 2,5e-5, weight decay 0,01, warmup del 5% y decaimiento coseno hasta 0, en bf16, aproximadamente 2,1 épocas. El checkpoint oficial es el paso 30.000.

## Capacidades

- Predicción de acciones robóticas de manipulación en el robot SO-101 (6 articulaciones más pinza) a partir de imágenes de cámara overhead y de muñeca.
- Modelado de mundo visual: genera el lienzo de cámara futuro como señal auxiliar de representación.
- Condicionamiento por instrucción en lenguaje natural mediante Qwen3-4B.
- Control en bucle cerrado con replanificación cada 16 acciones de un chunk de 32 a 30 Hz.
- Generalización a objetos vistos y no vistos en el conjunto de validación (tareas named-bin, four-object bin, next-to, between y move).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM; es una política visomotora.
- Capacidades multilingües: no disponibles de forma explícita; dependen del codificador Qwen3-4B.

## Casos de uso

- Manipulación robótica de bajo coste con SO-101: el modelo actúa como política visomotora que traduce instrucciones en lenguaje natural e imágenes de cámara en objetivos articulares absolutos, adecuado para laboratorios y aficionados con hardware económico.
- Investigación en world-action models: sirve como punto de partida para estudiar cómo un backbone de edición de imágenes de 4B puede predecir el futuro visual y las acciones de forma conjunta.
- Evaluación comparativa en SO-101 Bench: el checkpoint permite reproducir la línea base de 15/39 en el conjunto de validación cerrado en Isaac Sim y comparar variantes de fine-tune.
- Tareas de recogida y colocación (pick-and-place) en entornos simulados: las tareas named-bin y four-object bin del banco evalúan la capacidad de seleccionar y depositar objetos en contenedores designados.
- Tareas espaciales relacionales: las tareas next-to y between requieren razonamiento espacial sobre la posición relativa de objetos, aprovechando la señal de mundo visual del backbone.
- Reentrenamiento con datos propios: al liberarse el recetario, la configuración y el servidor en el repositorio de SO-101 Bench, el modelo puede ajustarse a nuevos conjuntos de teleoperación con el mismo formato de cámaras y acciones.
- Despliegue en bucle cerrado con cliente ligero: el servidor `imagewam_server.py` separa la inferencia del control del robot, lo que facilita integrarlo en pilas de control existentes.

## Benchmarks y rendimiento

Conjunto de validación SO-101 Bench (`real_gr00t_val_v2`, 39 episodios cerrados en Isaac Sim, tareas named-bin, four-object bin, next-to, between y move, objetos vistos y no vistos):

| Paso | 3k | 6k | 9k | 12k | 15k | 18k | 21k | 24k | 27k | 30k | 33k |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Éxito /39 | 1 | 4 | 6 | 9 | 11 | 16 | 15 | 7 | 15 | 15 | 14 |

El paso 30.000 obtiene 15/39 (38,5%). Según el autor, se eligió dentro de la meseta de 15-16/39 de los pasos 18k-30k, y esas puntuaciones están dentro del ruido de un conjunto de 39 episodios. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Entrenamiento: 4x A100-80GB con batch global de 128 en bf16 durante 33.000 pasos.
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,0 GB y el backbone es de 4B, por lo que se requiere una GPU con suficiente memoria para cargar el backbone, el autoencoder y el codificador Qwen3-4B.
- GPU recomendadas: A100-80GB o H100 para entrenamiento; para inferencia, GPUs de gama alta con al menos 24 GB de VRAM (RTX 4090, A6000) son candidatas razonables, aunque no se confirma en la model card.
- Cabe en GPU de consumo: no confirmado; depende de la cuantización del backbone y del codificador de texto, no documentada.
- Opciones de despliegue: servidor propio `scripts/imagewam_server.py` del repositorio SO-101 Bench; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el control opera a 30 Hz con chunks de 32 acciones y replanificación cada 16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ImageWAM SO-101 full fine-tune (este) | 4B (backbone) | no disponible | 15/39 (38,5%) en SO-101 Bench val | MIT | Hugging Face |
| yuyangalin/ImageWAM-FLUX.2-4B-InternData-A1-EE (base) | 4B (backbone) | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| Políticas tipo GR00T / RT-2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos en la información proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Tasa de éxito limitada: 15/39 (38,5%) en validación, con alta variabilidad entre pasos (de 1/39 a 16/39) y ruido considerable en un conjunto de solo 39 episodios.
- Específico del robot SO-101 y del conjunto simulado: el layout propioceptivo de 16 dimensiones, el formato de cámaras 288x256 y las unidades LeRobot están fijados; no es un modelo generalista.
- Dependencia de componentes externos: el autoencoder `ae.safetensors` y el codificador Qwen3-4B se cargan de repos upstream, lo que añade requisitos de versionado y reproducibilidad.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución más allá del conjunto de validación; no se documentan.
- Evaluación exclusivamente en simulación (Isaac Sim); el rendimiento en el robot físico no está confirmado en la model card.
- Licencia MIT, pero el backbone deriva de FLUX.2 [klein] base 4B (Apache-2.0); conviene revisar las condiciones de ambos al uso comercial.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso; su uso está acotado al control visomotor.
- Idiomas soportados no documentados; el comportamiento multilingüe depende de Qwen3-4B y no se ha evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/5hadytru/so101_bench_ImageWAM-FLUX.2-4B_full_fine_tune
- Modelo base: https://huggingface.co/yuyangalin/ImageWAM-FLUX.2-4B-InternData-A1-EE
- Paper: https://huggingface.co/papers/2610.36420
- Proyecto SO-101 Bench: https://so101-bench.github.io/
- Código: https://github.com/5hadytru/so101_bench
- Dataset de fine-tune: https://huggingface.co/datasets/5hadytru/so101_bench_sim
