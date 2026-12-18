# LiHuaMao-0810/RISE-DMD

## Resumen

RISE-DMD es un conjunto de adaptadores LoRA publicados por LiHuaMao-0810 para el modelo base `stabilityai/stable-diffusion-3.5-medium`, orientados a la generacion de imagenes en pocos pasos (4 NFE) mediante destilacion por coincidencia de distribuciones (Distribution Matching Distillation, DMD) combinada con optimizacion frente a recompensas "caja negra" (black-box reward optimization). El metodo subyacente se describe en el articulo arXiv:2612.01483, titulado "RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization".

El repositorio no redistribuye los pesos del modelo base, solo los adaptadores LoRA entrenados y el estado de entrenamiento del calentamiento DMD de 4.000 pasos. Se publican tres subcarpetas: `sd35-dmd-4000-warmup` (estado intermedio reutilizable para inferencia o para continuar el entrenamiento RISE), `sd35-rise-pickapic` (estudiante afinado con 300 actualizaciones RISE sobre Pick-a-Pic) y `sd35-rise-ocr` (estudiante afinado para renderizado de texto/OCR con 400 actualizaciones RISE alternadas 1:3).

La relevancia practica radica en que permite generar imagenes de 512 px con solo 4 evaluaciones de funcion (NFE) partiendo de SD3.5 Medium, reduciendo el coste de inferencia respecto a los 28-40 pasos tipicos de un sampler clasico, y con metricas de recompensa (PickScore, HPSv2.1, Aesthetic, ImageReward) superiores al checkpoint de calentamiento DMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre SD3.5 Medium (transformer de difusion con flow matching, MMDiT) |
| Parametros totales | No disponible (solo se publican los pesos del adaptador LoRA, repo de 0,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/INT8/FP8) |
| Idiomas soportados | No disponible (los prompts se procesan con el text encoder de SD3.5 Medium) |
| Licencia | Apache 2.0 (adaptadores); los pesos base de Stability AI se rigen por su propia licencia |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `student.safetensors`, `fake_score.safetensors`) + `adapter_config.json`, `state.json`, `training.pt` |

## Arquitectura y entrenamiento

El modelo se basa en SD3.5 Medium, un transformer de difusion con flow matching y arquitectura MMDiT (multimodal diffusion transformer) que opera a 512 px en esta configuracion. Sobre el se aplican adaptadores LoRA entrenados con PEFT. El pipeline de entrenamiento consta de dos fases: primero un calentamiento DMD de 4.000 pasos con batch global 128, TTUR=5 y `fake_score.adam_beta1=0.0`, que produce el checkpoint `sd35-dmd-4000-warmup`; despues, actualizaciones RISE-DMD que incorporan optimizacion frente a recompensas de caja negra (Pick-a-Pic y General-OCR) manteniendo un ancla `frozen_init_fake_score` con `reference_weight=0.01` y `advantage_clip_max=3.0` en el caso OCR.

La innovacion tecnica principal es RISE-DMD (Reward-Improved Self-Evolving Distribution Matching Distillation), que combina la destilacion DMD (para reducir el numero de pasos a 4 NFE) con una senal de recompensa externa tratada como caja negra, permitiendo afinar el estudiante hacia metricas como PickScore o HPSv2.1 sin acceso a los gradientes del modelo de recompensa. El estudiante de Pick-a-Pic se selecciona mediante cribado cada 100 pasos con 6 metricas sobre los primeros 512 prompts del split de test, y se evalua finalmente sobre los 2.048 prompts completos.

## Capacidades

- Generacion de imagenes text-to-image a 512 px con 4 NFE (pocos pasos).
- Destilacion DMD para inferencia rapida en comparacion con samplers de decenas de pasos.
- Optimizacion hacia recompensas de calidad estetica y alineacion con prompts (PickScore, HPSv2.1, Aesthetic, ImageReward, UnifiedReward).
- Renderizado de texto en imagen y tareas tipo OCR mediante el adaptador `sd35-rise-ocr`.
- Reanudacion del entrenamiento RISE desde el estado de calentamiento (`sd35-dmd-4000-warmup` incluye `training.pt` y `fake_score.safetensors`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un modelo de difusion, no un LLM).
- No se documentan modos de pensamiento, vision de entrada ni audio.

## Casos de uso

- Generacion rapida de imagenes en produccion: con 4 NFE y 512 px, el coste por imagen es bajo, adecuado para APIs de generacion de imagenes donde la latencia importa mas que la fidelidad maxima.
- Prototipado de interfaces y mockups: generar variaciones de escenas (por ejemplo, "A cinematic photo of a red sports car driving along a misty coastal highway at sunset") con seed fija para iterar disenos.
- Renderizado de texto en carteles y rotulos: el adaptador `sd35-rise-ocr` esta afinado para producir texto legible en imagen (por ejemplo, letreros de tienda con la palabra "RISE-DMD"), util para generar mockups de carteleria.
- Investigacion en destilacion de modelos de difusion: el checkpoint de calentamiento DMD y el estado de entrenamiento permiten reproducir el pipeline RISE-DMD y comparar recetas de recompensa.
- Ajuste fino con recompensas de caja negra: usar `sd35-dmd-4000-warmup` como punto de partida para entrenar nuevos estudiantes RISE hacia otras metricas (estetica, alineacion, OCR) sin reentrenar desde cero.
- Evaluacion comparativa de recompensas: el estudiante Pick-a-Pic sirve como referencia para medir el efecto de RISE sobre PickScore, CLIPScore, HPSv2.1, Aesthetic, ImageReward y UnifiedReward en el split de 2.048 prompts.
- Generacion de datos sinteticos para entrenamiento: imagenes a 512 px con 4 NFE para aumentar datasets de vision con coste reducido.

## Benchmarks y rendimiento

Evaluacion sobre Pick-a-Pic `test.txt` (2.048 prompts, 4 NFE, seed=42):

| Modelo | NFE | PickScore ↑ | CLIPScore ↑ | HPSv2.1 ↑ | Aesthetic ↑ | ImageReward ↑ | UnifiedReward ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `sd35-dmd-4000-warmup` (Step 4000) | 4 | 21.7467 | 0.28500 | 0.3148 | 5.9902 | 1.2393 | 0.6878 |
| `sd35-rise-pickapic` (Step 4300) | 4 | 22.9828 | 0.29081 | 0.3454 | 6.6196 | 1.4859 | 0.7306 |

Referencia diagnostica a 1 NFE (2.048 prompts, 5 metricas locales): `sd35-dmd-4000-warmup` obtiene PickScore 20.7939, CLIPScore 0.28176, HPSv2.1 0.2566, Aesthetic 5.6605 e ImageReward 0.8774. El modelo `sd35-rise-pickapic` esta entrenado exclusivamente para generacion a 4 NFE (`default_nfe: 4`).

Validacion en entrenamiento de `sd35-rise-ocr` (Step 400, 4 NFE): OCR = 0.935, HPSv2.1 = 0.309, PickScore/26 = 0.892, CLIPScore = 0.319 (genL = 0.040).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo del adaptador ocupa 0,6 GB, pero la inferencia requiere cargar SD3.5 Medium completo (pesos base no incluidos en este repo).
- GPU recomendadas: no disponible en la informacion proporcionada. Dado que se trata de SD3.5 Medium a 512 px y 4 NFE, se espera que quepa en GPUs consumer de gama alta, pero no se documentan medidas concretas.
- Cabe en GPU consumer: no confirmado en la documentacion; no se especifican modelos (RTX 4090, etc.).
- Opciones de despliegue: el repositorio proporciona `scripts/sample.py` del proyecto RISE-DMD-open; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no para difusion).
- Latencia y throughput: no disponibles; solo se indica 4 NFE por imagen a 512 px.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica comparacion documentada es interna entre el checkpoint de calentamiento DMD (`sd35-dmd-4000-warmup`) y el estudiante afinado con RISE (`sd35-rise-pickapic`), ya recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sd35-rise-pickapic` (este repo) | LoRA sobre SD3.5 Medium | No aplica | PickScore 22.9828 (4 NFE) | Apache 2.0 (adaptador) | Hugging Face |
| `sd35-dmd-4000-warmup` | LoRA sobre SD3.5 Medium | No aplica | PickScore 21.7467 (4 NFE) | Apache 2.0 (adaptador) | Hugging Face |
| SD3.5 Medium base | No disponible en el repo | No aplica | No disponible en la informacion | Licencia de Stability AI | Hugging Face (repo de Stability) |

## Limitaciones y advertencias

- Los pesos del modelo base SD3.5 Medium no se redistribuyen; el usuario debe obtenerlos por separado y cumplir la licencia de Stability AI, que puede imponer restricciones distintas a las del adaptador Apache 2.0.
- `sd35-rise-pickapic` esta entrenado exclusivamente para 4 NFE; usarlo con otros valores de NFE puede degradar la calidad.
- La evaluacion se limita a 512 px y al split de Pick-a-Pic; no hay datos de generalizacion a otras resoluciones ni a dominios fuera de ese conjunto.
- El adaptador OCR se valida solo en entrenamiento (Step 400) con metricas internas; no se reportan evaluaciones independientes de OCR.
- No se documentan sesgos conocidos, tasas de alucinacion visual ni comportamiento multilingue en prompts.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- El articulo asociado (arXiv:2612.01483) y el repositorio GitHub son la unica fuente de detalle metodologico; conviene revisarlos antes de adoptar el modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/LiHuaMao-0810/RISE-DMD
- Articulo arXiv: https://arxiv.org/abs/2612.01483
- Repositorio GitHub: https://github.com/LiHuaMao-0810/RISE-DMD-open
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
