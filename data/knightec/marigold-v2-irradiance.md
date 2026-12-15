# KnighTec/marigold-v2-irradiance

## Resumen
Marigold V2 Irradiance es un modelo de difusion image-to-image desarrollado por KnighTec (bajo el repositorio de sven-luepke) que estima la irradiancia difusa que incide sobre las superficies visibles a partir de una unica fotografia RGB. Se trata de un finetune tipo LoRA sobre el backbone Qwen/Qwen-Image-Edit-2509, orientado a descomposicion intrinseca de imagenes (intrinsic image decomposition), en concreto a la tarea complementaria del albedo: predecir la iluminacion en lugar de la reflectancia.

El modelo se entrena con escenas sinteticas de interior del dataset Hypersim (23.642 imagenes de entrenamiento y 200 de validacion) y produce irradiancia difusa tone-mapped en RGB lineal (primarios Rec. 709, rango [0, 1]), preservando sombras, sombreado y luz coloreada mientras suprime el color de la superficie. Es relevante porque extiende el recetario de albedo de Marigold V2 hacia la estimacion de iluminacion fisicamente plausible, util en pipelines de relighting, aumento de datos y vision por computador.

El repositorio ocupa 1,9 GB e incluye los pesos LoRA, el decoder VAE entrenable y los embeddings de prompt; el backbone Qwen base se descarga por separado. El modelo esta marcado con `inference: false` en la model card y requiere clonar el repositorio de codigo para ejecutar inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion image-to-image con backbone transformer Qwen/Qwen-Image-Edit-2509 congelado en BF16 y LoRA de rango 128 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; inferencia a resolucion de entrada redondeada a multiplos de 16) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en BF16; el recetario upstream usaba backbone 4-bit) |
| Idiomas soportados | no disponible (modelo de imagen; no aplica idioma de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible explicitamente; el repo contiene directorios `irradiance/*` y `qwen_text_embeddings/*` junto con pesos de decoder VAE (formato de fichero no detallado en la informacion disponible) |

## Arquitectura y entrenamiento
El modelo parte del recetario de albedo de Marigold V2 y lo adapta a la prediccion de irradiancia. Utiliza el transformer de Qwen/Qwen-Image-Edit-2509 congelado en BF16 (en lugar del backbone 4-bit del recetario original), con bloques del transformer y VAE compilados con `torch.compile` y gradient checkpointing desactivado. Se entrena una LoRA de rango 128 junto con el decoder VAE, manteniendo el prompt fijo de albedo y un schedule de 30.000 pasos.

Los datos provienen de Hypersim: el dataset builder empareja el color HDR de Hypersim con el pase de iluminacion difusa del renderer, aplica tone mapping Khronos PBR Neutral a ambos y conserva la resolucion nativa de 1.024 x 768 (el recetario upstream de albedo entrenaba a 768 x 576). El entrenamiento empleo 23.642 imagenes sinteticas de interior y 200 frames de validacion, excluyendo el split de test oficial. El entrenamiento duro aproximadamente 5 horas y 47 minutos en una NVIDIA H200 con batch size 1.

## Capacidades
- Estimacion de irradiancia difusa a partir de una sola fotografia RGB.
- Prediccion de irradiancia tone-mapped en RGB lineal (primarios Rec. 709, rango [0, 1]).
- Preservacion de sombreado, sombras y luz coloreada, suprimiendo el color de la superficie.
- Salida en arrays float32 RGB (3 x alto x ancho) para su uso directo en flujos de trabajo en RGB lineal, mas previsualizaciones PNG.
- Inferencia a resolucion de entrada redondeada a multiplos de 16, con opcion de fijar `--width` y `--height`.
- No dispone de tool calling, function calling, capacidades de agente ni modo thinking: es un modelo puramente image-to-image.
- No hay capacidades multilingues de texto ni procesamiento de audio descritas.

## Casos de uso
- Relighting y edicion de iluminacion: el modelo separa la iluminacion de la superficie, permitiendo sustituir o modificar la luz de una escena conservando el albedo estimado con el recetario complementario.
- Aumento de datos sinteticos: generando mapas de irradiancia sobre imagenes reales se pueden construir pares para entrenar modelos de descomposicion intrinseca o de relighting.
- Reconstruccion 3D y renderizado inverso: la irradiancia difusa estimada sirve como pista de iluminacion para estimar condiciones luminicas en pipelines de fotogrametria o NeRF.
- Vision por computador en interiores: analisis de calidad de iluminacion en fotografias de interior, donde el entrenamiento con Hypersim proporciona dominio adecuado.
- Preprocesado para modelos de albedo: al ser la tarea complementaria del albedo de Marigold V2, se puede encadenar con el checkpoint de albedo para obtener la descomposicion completa (albedo + irradiancia).
- Investigacion en descomposicion intrinseca: punto de partida reproducible (codigo, configuracion de entrenamiento y metricas de validacion publicadas) para experimentar con nuevas recetas de iluminacion.

## Benchmarks y rendimiento
La model card publica metricas de validacion sobre 200 imagenes de Hypersim (seed 1234) para los pesos liberados (30.000 pasos). La perdida total es masked RGB L1 + 0,2 x DINOv3 spatial loss.

| Pesos liberados | Total loss ↓ | MAE ↓ | Error absoluto mediano ↓ | RMSE ↓ | PSNR ↑ |
|---|---:|---:|---:|---:|---:|
| 30.000 pasos | 0,12164 | 0,03796 | 0,01880 | 0,07386 | 24,80 dB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma numerica; la model card indica que se necesita una GPU CUDA con memoria suficiente para el backbone BF16 de Qwen/Qwen-Image-Edit-2509 (el backbone se descarga por separado).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H200; para inferencia se requiere una GPU CUDA compatible con BF16, sin modelos concretos especificados.
- Cabe en consumer GPU: no disponible; no se especifica si cabe en GPUs de consumo.
- Opciones de despliegue: script `scripts/infer.py` del repositorio `sven-luepke/marigold-v2` (commit 37ad9a30a28d55f0c8ac4b5dbf82d169fa000853) con `--modality irradiance`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion image-to-image).
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (5 h 47 min en H200 con batch size 1).

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Marigold V2 Irradiance (este) | Difusion image-to-image, LoRA | Qwen/Qwen-Image-Edit-2509 (BF16 congelado) | Entrada redondeada a multiplos de 16; entrenado a 1.024 x 768 | PSNR 24,80 dB, MAE 0,03796 en validacion Hypersim | apache-2.0 | Hugging Face (KnighTec/marigold-v2-irradiance) |
| Marigold V2 albedo (recetario upstream) | Difusion image-to-image | Qwen (backbone 4-bit) | Entrenado a 768 x 576 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | GitHub huawei-bayerlab/marigold-v2 |
| Qwen/Qwen-Image-Edit-2509 (modelo base) | Edicion de imagen | Qwen transformer + VAE | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen-Image-Edit-2509) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias
- Entrenado exclusivamente con escenas sinteticas de interior de Hypersim; el rendimiento en escenas exteriores o dominios muy distintos no esta validado (aunque la model card muestra ejemplos cualitativos de exterior).
- El modelo predice irradiancia difusa tone-mapped, no iluminacion fisica absoluta; el uso en flujos lineales requiere respetar el rango [0, 1] y los primarios Rec. 709.
- Riesgo de alucinacion en la estimacion de iluminacion en regiones ambiguas u ocluidas, inherente a los modelos generativos de difusion.
- `inference: false` en la model card: no es un modelo listo para usar con la libreria `transformers` estandar; requiere clonar el repositorio de codigo y descargar el backbone Qwen por separado.
- Dependencia de una GPU CUDA con memoria suficiente para el backbone BF16; no se documenta soporte CPU.
- La licencia apache-2.0 cubre este repositorio, pero el backbone Qwen/Qwen-Image-Edit-2509 tiene su propia licencia que debe verificarse antes de uso comercial.
- El repositorio no incluye el backbone Qwen base; el tamano de 1,9 GB corresponde solo a los pesos LoRA, decoder VAE y embeddings de prompt.
- No se documentan sesgos conocidos ni evaluaciones fuera de Hypersim.

## Enlaces
- Hugging Face: https://huggingface.co/KnighTec/marigold-v2-irradiance
- Repositorio GitHub (fork): https://github.com/sven-luepke/marigold-v2
- Configuracion de entrenamiento: https://github.com/sven-luepke/marigold-v2/blob/37ad9a30a28d55f0c8ac4b5dbf82d169fa000853/marigoldv2/experiments/qwen_irradiance/training_irradiance.yaml
- Marigold V2 upstream: https://github.com/huawei-bayerlab/marigold-v2
- Recetario de albedo upstream: https://github.com/huawei-bayerlab/marigold-v2/tree/9926d93b0780de5f64bee20895b25a56a98ffbf8/marigoldv2/experiments/20260803_qwen_albedo
- Dataset builder de irradiancia: https://github.com/sven-luepke/marigold-v2/tree/37ad9a30a28d55f0c8ac4b5dbf82d169fa000853/scripts/hypersim_irradiance
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Metricas de validacion (CSV): https://huggingface.co/KnighTec/marigold-v2-irradiance/resolve/main/assets/validation-loss.csv
- Metricas de validacion durante entrenamiento (CSV): https://huggingface.co/KnighTec/marigold-v2-irradiance/resolve/main/assets/validation-metrics.csv
