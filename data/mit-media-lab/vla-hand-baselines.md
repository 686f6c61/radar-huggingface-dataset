# MIT-Media-Lab/vla-hand-baselines

## Resumen

VLA-HAND baselines es un repositorio de checkpoints publicado por MIT-Media-Lab que reúne los dos modelos de referencia externos utilizados en el proyecto VLA-HAND, un trabajo centrado en visión-lenguaje-acción (VLA) aplicado a la manipulación robótica con manos. No se trata de un modelo único, sino de un paquete con dos arquitecturas distintas entrenadas y evaluadas bajo el mismo protocolo experimental: VITRA (PaliGemma2-3B con cabeza de acción DiT/DDPM) y SmolVLA (SmolVLM2-500M con política `SmolVLAPolicy` de LeRobot). Ambos se entrenaron sobre los mismos tres dominios (GigaHands, OakInk2 y TACO), con los mismos splits y estadísticas de normalización, lo que permite una comparación controlada.

El interés del repositorio es fundamentalmente metodológico y de reproducibilidad: publica los checkpoints con menor pérdida de validación de cada baseline, junto con sus configuraciones de entrenamiento y estadísticas de normalización, además de adaptaciones posteriores (T-ReX humano completo, adaptación Tachin y una réplica del editor táctil EgoTouch). El tamaño del repositorio es de 47,6 GB, lo que refleja que contiene pesos completos de varios modelos, no solo un checkpoint aislado.

La relevancia actual radica en que ofrece una base de comparación abierta para investigación en VLA robótico con estimación de pose de mano, un área donde los resultados rara vez son reproducibles por falta de checkpoints y protocolos detallados. La licencia es mixta: SmolVLA bajo Apache-2.0 y VITRA bajo los términos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos baselines: VITRA (PaliGemma2-3B + cabeza de acción DiT/DDPM) y SmolVLA (SmolVLM2-500M + `SmolVLAPolicy` de LeRobot) |
| Parametros totales | VITRA: aproximadamente 3B (backbone PaliGemma2-3B); SmolVLA: aproximadamente 500M (backbone SmolVLM2-500M) |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints `best.pt` en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Mixta: SmolVLA Apache-2.0; VITRA bajo Gemma Terms of Use (ver `vitra_original/NOTICE.md`) |
| Formato de pesos | `best.pt` (`torch.save` con `step`, `model` state dict, `config`, `val`, `action_mean`, `action_std`) |

## Arquitectura y entrenamiento

El repositorio contiene dos arquitecturas diferenciadas. VITRA parte de `VITRA-VLA/VITRA-VLA-3B`, un backbone PaliGemma2-3B acoplado a una cabeza de acción basada en Diffusion Transformer (DiT) con muestreo DDPM, que predice ángulos articulares MANO. SmolVLA parte de SmolVLM2-500M y utiliza la implementación `SmolVLAPolicy` de LeRobot, con un espacio de acción de pose de mano de 21 keypoints. Los pasos de entrenamiento fueron 10.000 para VITRA y 18.000 para SmolVLA.

Ambos modelos se entrenaron y evaluaron sobre los mismos tres dominios (GigaHands, OakInk2, TACO), con los mismos splits, estadísticas de normalización y protocolo de test, lo que hace que las cifras sean comparables dentro de sus limitaciones. Se seleccionó, para cada baseline, el checkpoint con menor pérdida de validación, y todos los números de test reportados provienen de ese checkpoint. Los checkpoints incluyen las estadísticas de normalización `action_mean` y `action_std` usadas en entrenamiento, pero no el estado del optimizador. No se detalla en la información disponible la composición exacta de los datasets ni si hubo etapas de RLHF o DPO.

## Capacidades

- Predicción de acciones robóticas de mano a partir de observaciones visuales y lenguaje (visión-lenguaje-acción).
- VITRA: predicción de ángulos articulares MANO, convertibles a pose de mano mediante cinemática directa MANO.
- SmolVLA: predicción directa de pose de mano de 21 keypoints.
- Estimación de traslación y rotación de muñeca, y de posición de dedos, en centímetros y grados respectivamente.
- Entrenamiento y evaluación multi-dominio (GigaHands, OakInk2, TACO).
- Adaptación a nuevos dominios: se publican checkpoints de adaptación Tachin.
- Versión ampliada de T-ReX humano (adaptación EgoTouch sin tactile) con procesador y código de carga autónomo.
- Réplica del editor táctil EgoTouch con cargador estricto y registro de verificación.
- Soporte de tool calling, agentes, modo thinking, visión general o audio: no disponible / no aplicable (es un modelo de política robótica, no un LLM conversacional).

## Casos de uso

- Reproducción de experimentos en investigación VLA: el repositorio permite cargar los checkpoints exactos con los que se generaron las cifras de test, usando `load_pretrained(path)` del paquete correspondiente, lo que facilita replicar resultados publicados.
- Comparación controlada de arquitecturas: al compartir dominios, splits y normalización, VITRA y SmolVLA pueden compararse directamente en error de traslación y rotación de muñeca, aislando el efecto de la arquitectura.
- Desarrollo de políticas de manipulación con manos robóticas: SmolVLA, con 500M de parámetros, es adecuado para prototipado rápido en entornos con recursos limitados; VITRA, con 3B, para escenarios donde la predicción de articulaciones MANO sea preferible.
- Evaluación de estimación de pose de mano: los checkpoints sirven como referencia para medir el error de nuevos métodos en los tres dominios incluidos.
- Adaptación a un dominio propio: los checkpoints de adaptación Tachin documentan el procedimiento y las dependencias de inicialización congelada, útiles como plantilla para fine-tuning sobre datos nuevos.
- Investigación en modelos táctiles y de generación de vídeo: el T-ReX humano completo y la réplica del editor EgoTouch ofrecen pesos y código de carga para estudiar representaciones de mano en vídeo.
- Integración en pipelines de LeRobot: SmolVLA usa `SmolVLAPolicy`, por lo que puede integrarse en el ecosistema LeRobot para entrenamiento y despliegue de políticas.

## Benchmarks y rendimiento

Resultados de test sobre el split de test, primeros 8 pasos de control de cada ventana, tres dominios agrupados. Traslación de muñeca en cm, rotación de muñeca en grados (geodésica), dedos en cm; menor es mejor.

| Modelo | Traslación de muñeca | Rotación de muñeca | Dedos |
|---|---|---|---|
| SmolVLA | 0,7518 | 3,6235 | 1,0094 |
| VITRA | 1,0298 | 4,7789 | 1,7933 |

Nota: VITRA predice ángulos articulares, por lo que su error de dedos se mide tras cinemática directa MANO e incluye un suelo de FK que SmolVLA no tiene; las columnas de dedos no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un backbone de 3B en fp16 requiere del orden de 6-8 GB solo para pesos, más la cabeza de difusión y el procesador visual; SmolVLA, con 500M, requiere del orden de 1-2 GB en fp16. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, VITRA encaja en GPUs de 16-24 GB (RTX 4090, A10, L4) y SmolVLA en GPUs de 8-12 GB.
- Cabe en GPU de consumo: previsiblemente sí para SmolVLA en GPUs de 8 GB o más, y para VITRA en GPUs de 16 GB o más; no confirmado por el autor.
- Opciones de despliegue: carga mediante el paquete correspondiente con `Model` y `load_pretrained(path)`; SmolVLA a través de LeRobot (`SmolVLAPolicy`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Espacio de acción | Contexto | Licencia | Resultado (traslación muñeca) |
|---|---|---|---|---|---|
| SmolVLA (este repo) | ~500M | 21 keypoints | no disponible | Apache-2.0 | 0,7518 cm |
| VITRA (este repo) | ~3B | Ángulos MANO | no disponible | Gemma Terms of Use | 1,0298 cm |
| OpenVLA | no disponible en la información | Acciones discretizadas | no disponible | no disponible | no disponible |
| RT-2 / RT-X | no disponible en la información | Acciones robóticas | no disponible | no disponible | no disponible |

La comparación se limita a los dos baselines del propio repositorio, que comparten protocolo. No se dispone de cifras comparables de otros modelos VLA bajo el mismo protocolo en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints son específicos del proyecto VLA-HAND y de sus tres dominios; no son modelos generales de propósito.
- VITRA y SmolVLA tienen espacios de acción distintos (ángulos MANO frente a 21 keypoints), por lo que sus errores de dedos no son directamente comparables.
- El error de dedos de VITRA incluye un suelo de cinemática directa MANO que SmolVLA no tiene.
- Los checkpoints no incluyen estado del optimizador, por lo que no permiten reanudar entrenamiento de forma exacta.
- Las rutas en `training_config.json` apuntan a la máquina de entrenamiento original y deben adaptarse.
- Los checkpoints de adaptación Tachin son de parámetros entrenados, no modelos completos autónomos, y dependen de inicializaciones congeladas documentadas.
- El T-ReX humano publicado es la adaptación EgoTouch sin tactile, no el T-ReX táctil nativo.
- La réplica del editor EgoTouch no es el checkpoint original del paper.
- Licencia mixta: el uso comercial de VITRA está sujeto a los Gemma Terms of Use; revisar `NOTICE.md` antes de cualquier despliegue.
- No se dispone de información sobre sesgos, tasas de alucinación o cobertura idiomática, al no ser un modelo de lenguaje conversacional.
- No se han publicado requisitos de hardware ni latencias en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MIT-Media-Lab/vla-hand-baselines
- Código de entrenamiento y test: https://github.com/kaichen-z/VLA-HAND/tree/Kai_final/yuzhench_distill_editor/baselines (commit `baee56f`)
- Checkpoint T-ReX humano completo: https://huggingface.co/MIT-Media-Lab/vla-hand-baselines/tree/main/model/trex_full_egotouch
- Checkpoints de adaptación Tachin: https://huggingface.co/MIT-Media-Lab/vla-hand-baselines/tree/main/model/tachin_adaptation_20260922
- Réplica del editor EgoTouch: https://huggingface.co/MIT-Media-Lab/vla-hand-baselines/tree/main/model/trex_editor_egotouch_replica_20260930
- Modelo base VITRA: https://huggingface.co/VITRA-VLA/VITRA-VLA-3B
