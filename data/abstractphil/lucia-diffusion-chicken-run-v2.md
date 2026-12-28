# AbstractPhil/lucia-diffusion-chicken-run-v2

## Resumen

`AbstractPhil/lucia-diffusion-chicken-run-v2` es un modelo de generación de imagen texto-a-imagen desarrollado por el usuario AbstractPhil, identificado internamente como `UnifiedFlowDiT-706M` y publicado bajo licencia Apache 2.0. Se trata de un Diffusion Transformer (DiT) de flujo rectificado con 711.333.405 parámetros repartidos en 24 capas de dimensión 1024 y 16 cabezas, entrenado en resolución nativa de 1024 px con diversos formatos o "buckets" de aspecto (1024x1024, 1152x896, 896x1152, 1280x768 y 768x1280).

El modelo combina un VAE de FLUX.2-klein-4B (32 canales, latentes en fp32 con parches 2x2 a tokens de 128 dimensiones) con codificadores de texto y escena procedentes de Qwen3.5-2B y de un LoRA simbólico del propio autor. Incorpora mecanismos poco habituales como un conmutador de "fuerza de razonamiento" en cuatro niveles (0 a 3) y continuo en [0, 1], un Pentachoron de cinco facetas (ENTITY/LAYOUT/OPTICS/AFFECT/VERIFY) y un subpredictor 3D ciego (`CoreImprint3D`).

Su relevancia actual reside en que es el segundo hito de una familia de tres checkpoints (`pretrain`, `polished` y el futuro `edit`), con una cadena de afinado documentada paso a paso (`v2.0`, `v2.1-r1`, `v2.1-r3`) y métricas de retención cuantitativas sobre un conjunto de validación fijo de 256 muestras. El repositorio ocupa 105,5 GB, lo que incluye los pesos y los artefactos de entrenamiento archivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con rectified flow), 24 capas, d=1024, h=16, RoPE axial 2D GoldenIrrational, atención híbrida alterna [chordal, softmax] y Rotary FIND en capas impares |
| Parametros totales | 711.333.405 (711,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (uso texto-a-imagen; ventana de tokens del codificador Qwen3.5-2B no especificada en la información proporcionada) |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (`apache-2.0`) |
| Formato de pesos | safetensors (librería `transformers`, con `custom_code`) |

## Arquitectura y entrenamiento

El núcleo es un Diffusion Transformer de flujo rectificado (rectified flow) con atención híbrida que alterna capas de tipo chordal y softmax (`Golden_HybridChordal`), usando RoPE axial 2D con frecuencias irracionales doradas y un mecanismo Rotary FIND en las capas impares. El VAE proviene de `black-forest-labs/FLUX.2-klein-4B` (subcarpeta `vae`), con latentes de 32 canales en fp32 y parches 2x2 que producen tokens de 128 dimensiones. La condición textual se obtiene de `Qwen/Qwen3.5-2B` con el LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` proyectado a `cond_dim=2048`.

El entrenamiento se organiza en tres etapas progresivas de resolución: 256 px (14.000 pasos, 3,58 M vistas, shift 1,5), 512 px (16.000 pasos, 2,05 M vistas, shift 2,5) y 1024 px (14.000 pasos, 1,79 M vistas, shift 3,0), seguido de un pulido (`polish`) de 8.000 pasos sin enmascaramiento a 1024 px. Las revisiones v2.1-r1 y v2.1-r3 añaden 3.800 pasos (486 k vistas) y 10.000 pasos adicionales (1,28 M vistas sin enmascarar, `lr=4.5e-5`, `x0_weight=0.25`, `roi_power=1.0`, `bg_teacher_weight=0.0`, ancla de profesor `0.12` solo en replay), sobre 48.925 filas de traits en entorno limpio y un 30 % de replay de preservación del núcleo v2. El modelo se entrenó con dropout `uncond` para permitir guiado negativo desacoplado (`3Br-Std Neg` y `x0-APG Neg`), aunque no hay información sobre RLHF, DPO ni preferencias humanas.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024 px con formato de aspecto nativo en cinco resoluciones (1024x1024, 1152x896, 896x1152, 1280x768, 768x1280).
- Conmutador de fuerza de razonamiento (`Arm R1`): cuatro niveles discretos (0=off, 1=quick, 2=medium, 3=deep) y un control continuo `reasoning_strength` en [0, 1].
- Pentachoron de cinco facetas (ENTITY, LAYOUT, OPTICS, AFFECT, VERIFY) para estructurar la condición de escena.
- Subpredictor 3D ciego (`CoreImprint3D` + `SceneBlobBridge`, peso `w_3d=0.03`) para dar coherencia geométrica a la escena, con correlación `r = 0.9264` en la revisión v2.1-r3.
- Prompt negativo real entrenado con dropout `uncond`, compatible con guiado negativo estándar y APG.
- Sin capacidades documentadas de tool calling, function calling, agentes ni multi-turno: es un modelo text-to-image, no conversacional.

## Casos de uso

- Prototipado de concepto visual a 1024 px: el modelo permite generar ilustraciones en cinco formatos de aspecto sin reescalado, útil para diseño de portadas y banners de blog.
- Generación de fondos e ilustraciones para interfaces: los buckets 1280x768 y 768x1280 cubren encuadres panorámicos y verticales sin recortes.
- Exploración de coherencia geométrica en escenas con objetos 3D: el subpredictor `CoreImprint3D` (r=0,9264) induce alineación de perspectiva para escenas con figuras y arquitectura.
- Investigación de control condicional: el conmutador de razonamiento y el Pentachoron permiten estudiar cómo varía la fidelidad de la imagen según la profundidad del "reasoning" sin cambiar el modelo.
- Ablación de guiado negativo: al haberse entrenado con dropout `uncond`, sirve para comparar guiado estándar frente a `x0-APG Neg` en un pipeline de evaluación reproducible.
- Base para el modelo de edición (`lucia-diffusion-chicken-run-v2-1024-edit`), que hereda los pesos de `-polished` v2.1-r3 y amplía con edición de doble marco sobre SynthEdit Apache 2.0.
- Recuperación de checkpoints intermedios: el repositorio archiva las etapas 256, 512, 1024, v2.0, v2.1-r1 y v2.1-r3 junto a logs, útil para reproducibilidad académica.

## Benchmarks y rendimiento

Evaluación sobre un holdout fijo de 256 muestras con semilla de ruido congelada (`2a2c9b61...`), métrica de flujo MSE (`U/T/Q/M/D` = niveles 0/1/2/3/deep):

| Etapa | Resolución | Pasos (`B_eff` / vistas) | `3d_off` MSE | `3d_on` MSE | CF3 OPTICS Win | CF5 Blind 3D `r` |
|---|---|---:|---|---|---:|---:|
| Stage 1 | 256 px | 14.000 / 3,58 M | 0,7594 / 0,7497 / 0,7475 / 0,7469 / 0,7469 | 0,7184 / 0,7113 / 0,7079 / 0,7073 / 0,7073 | 95,31 % | 0,9267 |
| Stage 2 | 512 px | 16.000 / 2,05 M | 0,7017 / 0,6986 / 0,6978 / 0,6977 / 0,6976 | 0,6787 / 0,6762 / 0,6741 / 0,6739 / 0,6739 | 97,27 % | 0,9367 |
| Stage 3 (`pretrain`) | 1024 px | 14.000 / 1,79 M | 0,6669 / 0,6662 / 0,6658 / 0,6658 / 0,6658 | 0,6611 / 0,6606 / 0,6593 / 0,6593 / 0,6592 | 100 % | 0,8936 |
| Stage 3 (`v2.0 polished`) | 1024 px | +8.000 / 1,02 M | 0,6647 / 0,6641 / 0,6638 / 0,6638 / 0,6638 | 0,6587 / 0,6582 / 0,6571 / 0,6571 / 0,6571 | 100 % | 0,9103 |
| Stage 3 (`v2.1-r1`) | 1024 px | +3.800 / 486 k | 0,6649 / 0,6643 / 0,6639 / 0,6638 / 0,6638 | 0,6584 / 0,6578 / 0,6568 / 0,6568 / 0,6568 | 100 % | 0,9178 |
| Stage 3 (`v2.1-r3`) | 1024 px | +10.000 / 1,28 M | 0,6635 / 0,6629 / 0,6625 / 0,6624 / 0,6624 | 0,6565 / 0,6559 / 0,6550 / 0,6550 / 0,6550 | 99,61 % | 0,9264 |

Otros datos de la revisión v2.1-r3: `deep vs text = -0,000487` en `3d_off` (75,00 % de victorias) y `-0,000904` en `3d_on` (80,08 % de victorias), con monotonicidad estricta entre niveles. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de imagen estándar (FID/CLIP) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (105,5 GB) incluye checkpoints archivados, no el peso único del modelo vivo.
- Parámetros de peso en el Hub: 711,3 M, lo que sitúa al modelo en el rango que normalmente cabe en GPUs de consumo, pero el documento no aporta cifras de VRAM verificadas.
- GPU recomendadas: no disponible.
- Opciones de despliegue: `transformers` con `custom_code` (requiere confiar en código remoto del repositorio); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Tipo |
|---|---|---|---|---|
| `AbstractPhil/lucia-diffusion-chicken-run-v2` | 711,3 M | 1024 px, 5 buckets de aspecto | Apache 2.0 | DiT flujo rectificado |
| `AbstractPhil/lucia-diffusion-chicken-run-v2-1024-pretrain` | No disponible | 1024 px | Apache 2.0 | Checkpoint base de la misma familia |
| `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished` | No disponible | 1024 px | Apache 2.0 | Checkpoint pulido de la misma familia |
| `black-forest-labs/FLUX.2-klein-4B` | 4 B (VAE usado, 32 ch) | No disponible | No disponible | Modelo base de VAE |
| `Qwen/Qwen3.5-2B` | 2 B | No disponible | No disponible | Codificador de texto |

No se dispone de benchmarks públicos (FID, CLIP, MMLU) ni de cifras de parámetros de alternativas externas a la familia en la información proporcionada, por lo que la comparativa cuantitativa con modelos de terceros queda como "no disponible".

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`: contiene `custom_code` y módulos propios (`CoreImprint3D`, `SceneBlobBridge`, Rotary FIND, Golden_HybridChordal), lo que implica ejecutar código del autor en inferencia.
- Idiomas soportados no documentados; el uso con prompts en castellano u otros idiomas no está validado explícitamente.
- El subpredictor 3D ciego tiene `w_3d=0.03`, un peso bajo que puede dar coherencia geométrica solo aproximada.
- Los benchmarks reportados son métricas internas de flujo MSE sobre un holdout de 256 muestras propio; no hay evaluación con FID, CLIP ni juicio humano.
- El modelo está etiquetado en el Hub con `pipeline: text-to-image` y `feature-extraction` a la vez, lo que sugiere etiquetado mixto no depurado; conviene verificar la tubería real antes de integrarlo.
- El repo pesa 105,5 GB por los checkpoints archivados; descargar el modelo completo en un pipeline de producción exige planificar el almacenamiento.
- Riesgo de sesgo y de contenido no seguro no evaluado en la información disponible.
- Licencia Apache 2.0 permitida para uso comercial, pero las obligaciones de atribución y aviso deben respetarse.
- La versión `-edit` (edición de doble marco) está anunciada como "next up" y no disponible todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run-v2
- Checkpoint base de pretrain: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA simbólico de imagen: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio de etapas y logs (mencionado en la model card): https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run-v2
- Paper, blog y demo: no disponibles en la información proporcionada.
