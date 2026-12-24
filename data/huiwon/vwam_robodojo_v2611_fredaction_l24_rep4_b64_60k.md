# huiwon/vwam_robodojo_v2611_fredaction_l24_rep4_b64_60k

## Resumen

`vwam_robodojo_v2611_fredaction_l24_rep4_b64_60k` es un world-action model (WAM) de tipo video-diffusion para robótica, publicado por el usuario de Hugging Face `huiwon`. Se trata de un checkpoint experimental del recetario de entrenamiento RLDX-2-VWAM (release 2026-11) aplicado sobre el dataset RoboDojo, en el que se incorpora la ruta de acciones (action path) del método FRED pero sin su fase de self-distillation. El modelo combina un backbone de difusión de vídeo y un bloque ActionDiT que predice las acciones a partir de los tokens futuros generados por el backbone.

El checkpoint corresponde a la iteración 60.000 (60K), entrenada con 4 GPU NVIDIA H200 y batch global de 64 (16 clips por rank). El repositorio ocupa 95,2 GB e incluye los pesos en formato propio de PyTorch DistributedCheckpoint (4 ranks) junto con el scheduler y el estado del entrenador, pero no el estado del optimizador. La ficha es relevante para desarrolladores e investigadores que evalúan modelos de política visuomotora basados en difusión de vídeo, aunque por su carácter de checkpoint de investigación y su licencia `other` no debe considerarse listo para producción sin revisar los términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Video-diffusion world model con backbone transformer (24 capas usadas por la ruta de acción) + ActionDiT de 30 bloques; acción leída solo de tokens futuros (160 tokens del horizonte de acción) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; sin especificación de idiomas) |
| Licencia | other |
| Formato de pesos | torch DistributedCheckpoint (4 ranks), carpetas `model/` (net + net_ema), `scheduler/`, `trainer/` |

## Arquitectura y entrenamiento

El modelo sigue el esquema de world-action model: un backbone de difusión de vídeo que genera latentes futuros y un ActionDiT que produce las acciones. En esta variante FRED-action, el ActionDiT lee un forward separado en `no_grad` cuyos latentes futuros son ruido puro (sigma 1), de modo que la pérdida de acción entrena únicamente al ActionDiT y no actualiza el backbone. Ese forward se detiene tras la capa 24 del backbone. El ActionDiT, de 30 bloques, consume únicamente los tokens futuros (los dos latentes futuros del horizonte de acción, 160 tokens), sin latentes de historial ni de condicionamiento y sin K/V de texto, y cada uno de sus bloques lee la capa 24 del backbone (dos tercios de la profundidad).

El entrenamiento empleó 4 GPU H200 con batch global de 64 (16 clips por rank) durante 60.000 iteraciones, con una tasa de aprendizaje de 1e-4, decaimiento coseno hasta 0,01x, weight decay 0,01, betas (0,9, 0,95) y warm-up de 500 pasos. Los niveles de pérdida son los de FRED (vídeo 1, acción 1; el release usa 10 y 10). En cada paso se toman 4 muestras de sigma y ruido para la acción; el sigma de vídeo sigue 5u/(1+4u) con u uniforme y el de acción Beta(1,5; 1)/0,999. La evaluación se realiza con el código de la rama (`huiwon/fredstyle-20261218`, release/2026-11 en 36659a2), con un forward del backbone con el futuro en ruido puro y 4 pasos Euler de acción en rejilla uniforme (`C3_VIDEO_THEN_ACTION=1:4` o `--action-prefill-steps 4` en el servidor), usando los dos latentes de historial del cliente.

## Capacidades

- Generación de vídeo future-prediction y de latentes futuros mediante difusión de vídeo.
- Generación de acciones robóticas (política visuomotora) a partir de tokens futuros del horizonte de acción.
- Integración en el bucle de evaluación/servidor de la rama de entrenamiento (`C3_VIDEO_THEN_ACTION=1:4`, `--action-prefill-steps 4`).
- Soporte de condicionamiento por latentes de historial del cliente (dos latentes de historial).
- No soporta tool calling, agentes ni razonamiento multi-paso (modelo específico de robótica).
- Capacidades multilingües: no disponibles.
- No hay modo de pensamiento (`think`), visión-a-texto ni audio.

## Casos de uso

- **Investigación en world models para robótica**: el checkpoint permite reproducir y evaluar la receta RLDX-2-VWAM sobre RoboDojo, comparando la variante FRED-action sin self-distillation frente a `v2611_robodojo_default.yaml`.
- **Evaluación de políticas de difusión en simulación**: sirve para medir la calidad de la generación de acciones con 4 pasos Euler y un forward del backbone, integrado en el script de evaluación de la rama.
- **Benchmark de ablaciones de arquitectura**: útil para estudiar el efecto de que el ActionDiT lea solo la capa 24 del backbone y los 160 tokens futuros, sin historial ni condicionamiento de texto.
- **Generación de datos sintéticos de vídeo robótico**: el backbone de difusión de vídeo puede emplearse para producir secuencias de vídeo condicionadas en entornos de manipulación dentro de RoboDojo.
- **Base para fine-tuning de políticas**: al incluir `net` y `net_ema` más `scheduler/`, el checkpoint puede reanudarse con el launcher apuntando el output root a la carpeta `checkpoints/`.
- **Estudio de estabilidad del entrenamiento**: la configuración resuelta (`config.yaml`) y la línea de comandos (`launch_info.yaml`) permiten reproducir el ajuste de sigmas, learning rate y batch en nuevas ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 95,2 GB e incluye net, net_ema, scheduler y trainer; no se indica el tamaño de los pesos en inferencia).
- GPU recomendadas para entrenamiento: 4 x NVIDIA H200, batch global 64 (16 clips por rank), 60K iteraciones.
- GPU recomendadas para inferencia: no disponibles.
- Cabe en GPU de consumo: no disponible (sin datos de parámetros ni cuantizaciones publicadas).
- Opciones de despliegue: servidor propio de la rama FRED (flags `--action-prefill-steps 4`), evaluación con `C3_VIDEO_THEN_ACTION=1:4`; el checkpoint está en formato torch DistributedCheckpoint (4 ranks), no en safetensors ni GGUF, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vwam_robodojo_v2611_fredaction_l24_rep4_b64_60k` | no disponible | no disponible | sin benchmarks publicados | other | repo HF (0 descargas, 0 likes) |
| `v2611_robodojo_default.yaml` (variante del mismo release) | no disponible | no disponible | no disponible (referencia interna del autor) | other | solo como configuración, no como checkpoint publicado |
| Alternativas de world-action models (otras familias) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de investigación sin benchmarks publicados; no hay evidencia de rendimiento en tareas reales dentro de la información disponible.
- Licencia `other`: los términos concretos no aparecen en la información proporcionada, por lo que el uso comercial requiere consultar el texto de la licencia en el repositorio.
- Diseño de la ruta de acción restringido: el ActionDiT no usa historial, condicionamiento de texto ni latentes condicionantes, y solo lee la capa 24 del backbone; puede limitar la precisión en tareas que requieran contexto de instrucciones.
- El forward del ActionDiT se ejecuta con latentes futuros en ruido puro (sigma 1), por lo que la evaluación debe replicarse exactamente con el código de la rama para obtener resultados comparables.
- No se incluye el estado del optimizador; reanudar el entrenamiento exacto no es posible sin él (solo resume/evalúa con el árbol `checkpoints/`).
- Idiomas soportados no disponibles; es un modelo de robótica, no de texto multilingüe.
- Formato de pesos propietario (DistributedCheckpoint, 4 ranks): requiere PyTorch y la infraestructura del código del autor; no es directamente portable a runtimes estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_v2611_fredaction_l24_rep4_b64_60k
- Configuración de entrenamiento citada en la model card: `vwam/configs/v2611_robodojo_fredaction.yaml` (no disponible como URL pública)
- Rama citada: `huiwon/fredstyle-20261218`, release/2026-11 en commit 36659a2 (no disponible como URL pública)
- Paper, blog, repos o demos: no disponibles en la información proporcionada
