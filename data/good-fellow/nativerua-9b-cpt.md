# Good-Fellow/NativeRUA-9B-CPT

## Resumen

NativeRUA-9B-CPT es un checkpoint fundacional de preentrenamiento continuo (Stage-1 CPT) del proyecto Native-RUA, desarrollado por el grupo Good-Fellow y presentado en el articulo arXiv:2612.28879 ("Native-RUA: Learning to Use Robots Beyond Action Policies"). Se construye sobre el backbone Qwen/Qwen3.5-9B, un modelo hibrido Gated-DeltaNet + GQA con 9.409.813.744 parametros, y anade un encoder de vision congelado (ViT) para entrada pura RGB.

El modelo resuelve un problema concreto de la robotica de manipulacion: unificar en un unico VLM de 9B la localizacion de pixeles en rejilla de coordenadas 2D, el levantamiento geometrico 3D calibrado (triangulacion multivista y proyeccion sobre plano de soporte) y la generacion de subobjetivos en Python relativos a objetos, sin depender de modelos de segmentacion externos como SAM 3, sensores de profundidad, politicas de bajo nivel congeladas ni skills por tarea.

Su relevancia radica en que sirve como inicializacion compartida para todos los modelos downstream de Stage-2 SFT y Stage-3 RL del proyecto, que cubren los benchmarks RoboDojo, RoboTwin 2.0, LIBERO y el despliegue real en el robot bimanual Tianji Marvin M6. Se entrena durante 1 epoca con FSDP2/HSDP sobre trayectorias robot-code multi-benchmark combinadas con 127.000 muestras de VQA con Chain-of-Thought general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated-DeltaNet + GQA (backbone Qwen3.5-9B) con encoder de vision ViT congelado |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un backbone hibrido que combina capas Gated-DeltaNet con atencion GQA, y le incorpora un encoder de vision ViT congelado que procesa entrada pura RGB (sin profundidad, `depth=False`, y sin skills predefinidas, `skills=False`). El checkpoint se publica en BF16 con pesos en `model.safetensors` de aproximadamente 18,8 GB.

El entrenamiento corresponde a la Stage-1 de preentrenamiento continuo (CPT) durante 1 epoca, distribuido con FSDP2/HSDP y con el encoder de vision congelado. Los datos son trayectorias robot-code procedentes de varios benchmarks combinadas con 127.000 muestras de VQA con Chain-of-Thought general (`general_vqa_cot.tar` del dataset Good-Fellow/NativeRUA-Dataset). El objetivo de esta fase es instilar en el modelo el grounding en rejilla de coordenadas, la sintaxis de API Python acotada por eventos y el razonamiento espacial, preservando al mismo tiempo las capacidades multimodales generales del backbone.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y texto.
- Localizacion de pixeles en rejilla de coordenadas 2D sobre imagenes RGB.
- Levantamiento geometrico 3D calibrado: triangulacion multivista y proyeccion sobre plano de soporte.
- Generacion de subobjetivos en Python relativos a objetos, con sintaxis de API acotada por eventos.
- Control cerrado en bucle (closed-loop) puro RGB para manipulacion robotica.
- Razonamiento espacial y Chain-of-Thought multimodal (entrenado con 127.000 muestras de VQA CoT).
- Capacidades multimodales generales preservadas tras el CPT.
- Soporte de etiquetas think en el formato de salida (usado en el entrenamiento SFT con `THINK_WEIGHT=0.6`).
- No se documenta soporte de tool calling, function calling ni modo agente generico en la informacion disponible.

## Casos de uso

- Inicializacion para SFT de robotica: el checkpoint sirve como base compartida para todos los modelos Stage-2 SFT y Stage-3 RL del proyecto, de modo que un equipo que quiera entrenar su propio agente de manipulacion parte de un modelo ya adaptado a coordenadas, geometria 3D y codigo Python de subobjetivos.
- Manipulacion robotica con camaras RGB: al no requerir sensores de profundidad ni modelos de segmentacion externos, es adecuado para robots con hardware limitado a camaras RGB, como el Tianji Marvin M6 bimanual.
- Generacion de codigo de control de robot: el modelo produce subobjetivos en Python relativos a objetos, lo que permite integrarlo en pipelines de ejecucion donde el codigo generado se ejecuta como acciones de manipulacion.
- Investigacion en embodied AI: como checkpoint fundacional de un articulo con benchmarks publicados (RoboDojo, RoboTwin 2.0, LIBERO), sirve de punto de partida reproducible para comparar recetas de CPT y RL en manipulacion.
- Razonamiento espacial multimodal: las 127.000 muestras de VQA CoT y el grounding en rejilla de coordenadas lo hacen util en tareas de localizacion y comprension espacial sobre imagenes.
- Evaluacion de tecnicas de entrenamiento: al ser un checkpoint intermedio (Stage-1) con receta documentada (FSDP2/HSDP, 1 epoca, encoder congelado), es util para estudiar el efecto del CPT sobre capacidades multimodales generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para el checkpoint NativeRUA-9B-CPT en si, ya que es una inicializacion intermedia. La model card publica los resultados de los checkpoints downstream de la familia Native-RUA-9B, que parten de este CPT:

| Checkpoint | Etapa / Backbone | Benchmark | Rendimiento clave |
|---|---|---|---|
| NativeRUA-9B-CPT | Stage-1 CPT (Qwen3.5-9B) | Inicializacion compartida | Robot code multi-benchmark + 127k CoT VQA |
| NativeRUA-9B-RoboDojo | Stage-2 SFT + Stage-3 RL + Consolidation | RoboDojo (42 tareas, 3 semillas / 6.300 episodios) | 52,9 % SR / 61,7 Score (sin Open) · 51,3 % SR / 59,8 Score (All 5-Dim) |
| NativeRUA-9B-RoboTwin | Clean-Only 4-Round SFT + Step-GRPO | RoboTwin 2.0 (50 tareas, 100 semillas / 10.000 episodios) | 70,8 % Clean · 55,6 % Zero-Shot Rand. · 63,2 % Avg. (0/50 zero-SR) |
| NativeRUA-9B-Libero | Visual-Grid SFT + 14-Round Step-GRPO | LIBERO Series (19.930 episodios oficiales) | 95,8 % LIBERO-2k · 74,2 % PRO (7,9k) · 83,3 % Plus (10k) · 84,4 % Avg. |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y del encoder de vision; en la practica se recomienda al menos 24 GB de VRAM para inferencia en BF16.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) o GPUs con 24 GB o mas para inferencia en BF16.
- Cabe en GPU consumer de gama alta con 24 GB (por ejemplo, RTX 4090) en BF16 con margen ajustado; no se documentan pesos cuantizados en el repositorio, por lo que no se puede confirmar el comportamiento en GPUs de menos VRAM.
- Opciones de despliegue: la model card solo documenta `transformers` y descarga via `huggingface-cli`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no se puede confirmar su uso con llama.cpp u Ollama.
- Entrenamiento: la receta oficial usa FSDP2/HSDP, lo que implica despliegue multi-GPU para el Stage-2 SFT y Stage-3 RL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo comparte backbone con Qwen/Qwen3.5-9B (mismo numero de parametros y arquitectura hibrida Gated-DeltaNet + GQA), pero anade el encoder de vision y el CPT especifico de robotica; no se han publicado metricas de Qwen3.5-9B en esta informacion para comparar.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NativeRUA-9B-CPT | 9,41B | No disponible | Apache-2.0 | VLM robotico, Stage-1 CPT sobre Qwen3.5-9B |
| Qwen/Qwen3.5-9B | 9B (backbone) | No disponible | No disponible en esta informacion | Backbone base sin adaptacion robotica |
| Otros VLM roboticos de 9B | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio de Stage-1 CPT, no un modelo final: la model card lo describe explicitamente como inicializacion compartida para Stage-2 SFT y Stage-3 RL, por lo que su rendimiento en tareas de manipulacion sin fine-tuning posterior no esta garantizado.
- Riesgo de alucinacion en la generacion de coordenadas y codigo Python: el modelo produce localizaciones y subobjetivos que deben validarse en el bucle de control antes de ejecutarse en un robot real.
- Limitacion de idioma: la model card solo declara ingles (`language: en`), aunque el backbone Qwen3.5 puede tener capacidades multilingues no documentadas en esta ficha.
- Longitud de contexto no documentada: no se puede evaluar su comportamiento en conversaciones o trayectorias largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El checkpoint se publica unicamente en BF16 (~18,8 GB) sin versiones cuantizadas, lo que limita el despliegue en hardware con menos de 24 GB de VRAM.
- La receta de entrenamiento depende de scripts y entorno especificos del repositorio WZDTHU/NativeRUA (`nativerua-train`), lo que anade dependencias externas para reproducir el pipeline.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Good-Fellow/NativeRUA-9B-CPT
- Articulo arXiv: https://arxiv.org/abs/2612.28879
- Pagina del proyecto: https://wzdthu.github.io/NativeRUA/
- Repositorio GitHub: https://github.com/WZDTHU/NativeRUA
- Coleccion en Hugging Face: https://huggingface.co/collections/Good-Fellow/nativerua
- Dataset: https://huggingface.co/datasets/Good-Fellow/NativeRUA-Dataset
- Licencia: https://github.com/WZDTHU/NativeRUA/blob/main/LICENSE
- Checkpoint downstream RoboDojo: https://huggingface.co/Good-Fellow/NativeRUA-9B-RoboDojo
- Checkpoint downstream RoboTwin: https://huggingface.co/Good-Fellow/NativeRUA-9B-RoboTwin
- Checkpoint downstream Libero: https://huggingface.co/Good-Fellow/NativeRUA-9B-Libero
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
