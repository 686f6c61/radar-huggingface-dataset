# episod/vjepa2-ac-vitg-fpc64-256-droid-tt

## Resumen

`episod/vjepa2-ac-vitg-fpc64-256-droid-tt` es una copia de solo inferencia, en bf16 y recortada, del checkpoint ViT-giant action-conditioned de Meta V-JEPA 2-AC (`vjepa2-ac-vitg.pt`), un modelo de mundo latente para robótica postentrenado con el dataset de trayectorias robóticas DROID. No es un modelo de lenguaje ni un generador de vídeo: predice embeddings latentes, nunca píxeles, y opera a 8 fotogramas de resolución 256 px.

El repositorio existe para que el port a Tenstorrent Blackhole/TTNN (`tsingletaryTT/tt-vjepa2`) pueda descargar unos 2,6 GB en lugar de los aproximadamente 11 GB del checkpoint oficial. Los pesos son idénticos a los de Meta: se han eliminado el estado del optimizador, el gradient scaler y la copia del momentum target-encoder, y se han convertido todos los tensores de fp32 a bf16. El modelo base declarado en el Hub es `facebook/vjepa2-vitg-fpc64-256`, el encoder ViT-g/256 del que se postentrenó V-JEPA 2-AC, porque Meta nunca publicó el checkpoint action-conditioned en el Hub.

Es relevante ahora porque V-JEPA 2-AC resuelve tareas de manipulación sin entrenamiento específico por tarea ni calibración del entorno, y este repositorio facilita su despliegue en hardware no GPU (Tenstorrent) con un formato de pesos reducido y verificable mediante script.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g/16 (encoder) + predictor AC frame-causal |
| Parametros totales | 1.317.394.944 (encoder 1.012.173.952 + predictor 305.220.992) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 fotogramas a 256 px (fpc64-256) |
| Tipos de cuantizacion | bf16 (almacenamiento); el port TTNN usa bf16-mixed con LayerNorm y residual stream en fp32 |
| Idiomas soportados | no disponible (modelo de vídeo/robótica, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `torch.save` dict (`vjepa2-ac-vitg.inference.pt`, 2.635.046.805 bytes, sha256 `6359ca086316783016a3b600e103af9e29d1c109ad5f66908d0a63473e4eaba2`) |

## Arquitectura y entrenamiento

El checkpoint contiene dos módulos. El `encoder` es un ViT-g/16 con 40 bloques, dimensión oculta 1408 y 22 cabezas de atención (484 tensores, 1.012.173.952 parámetros). El `predictor` es un predictor AC frame-causal con 24 bloques, dimensión oculta 1024 y 16 cabezas (300 tensores, 305.220.992 parámetros). Las claves llevan el prefijo `module.`, como en el checkpoint original de Meta, y el dict incluye además `epoch` (= 315) y una cadena de procedencia `source`.

V-JEPA 2-AC se postentrenó a partir del encoder de vídeo autosupervisado V-JEPA 2 sobre una cantidad pequeña de datos de interacción robótica (DROID), según `configs/train/vitg16/droid-256px-8f.yaml`. El modelo predice embeddings latentes condicionados por acción, no píxeles. Este repositorio no ha reentrenado ni modificado los pesos: solo ha aplicado `scripts/strip_checkpoint.py` para eliminar el estado de entrenamiento y convertir a bf16. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Predicción latente de vídeo condicionada por acción (world model) para planificación y control robótico.
- Resolución de tareas de manipulación sin entrenamiento específico por tarea ni calibración del entorno.
- Rollout con acción cero para evaluación por violación de expectativa (adaptación metodológica del autor).
- Carga directa de los state dicts en `VJEPA2Encoder.from_state_dict` y `VJEPA2Predictor.from_state_dict` del port TTNN, y en las clases de referencia de Meta `VisionTransformer` y `VisionTransformerPredictorAC`.
- Soporte de ejecución en Tenstorrent Blackhole mediante TTNN (bf16-mixed, traced replay).
- No soporta generación de texto, tool calling, agentes lingüísticos ni capacidades multilingües.

## Casos de uso

- Planificación de manipulación robótica: el modelo predice el estado latente futuro dado un historial de 8 fotogramas y una acción candidata, lo que permite evaluar trayectorias antes de ejecutarlas en un brazo real.
- Evaluación de políticas en simulación: integrar el predictor como modelo de mundo para hacer rollouts de bajo coste sin renderizar píxeles, acelerando la comparación de políticas.
- Despliegue en hardware Tenstorrent: usar el port TTNN con estos pesos para inferencia en Blackhole con 120,7 ms por forward y 66,3 fotogramas de entrada por segundo.
- Investigación en world models latentes: reproducir el checkpoint oficial a partir de `scripts/strip_checkpoint.py` y comparar numéricamente frente a la referencia en fp32.
- Evaluación de razonamiento físico: emplear el rollout de acción cero sobre IntPhys 2 para medir violación de expectativa en escenas sintéticas.
- Prototipado de control basado en modelo: generar candidatos de acción y seleccionar el que minimiza la distancia entre el embedding predicho y el objetivo, en entornos DROID-like.
- Benchmark de ports a aceleradores: usar la métrica PCC (0,9970 encoder, 0,9972 predictor) como test de correctitud de nuevas implementaciones.

## Benchmarks y rendimiento

Los datos disponibles describen el port TTNN ejecutando estos pesos, no el checkpoint aislado.

| Metrica | Valor |
|---|---|
| PCC encoder vs referencia PyTorch fp32 | 0,9970 |
| PCC predictor vs referencia PyTorch fp32 | 0,9972 |
| Umbral de aceptacion | >= 0,995 |
| Latencia (8 frames @ 256 px, 1 Blackhole, TTNN bf16-mixed, traced replay) | 120,7 ms/forward |
| Throughput | 66,3 input-frames/s |
| Comparacion CPU (Ryzen 7 9700X, PyTorch fp32 eager) | 4293,2 ms/forward; 35,6x mas lento |
| IntPhys 2, split Main (506 pares), accuracy por pares | 0,613 (azar 0,5) |
| IntPhys 2 por dificultad | Easy 0,731; Medium 0,605; Hard 0,583 |
| IntPhys 2 condicion solidity | 0,507 (azar) |

No evaluado: MVPBench, CausalVQA, Something-Something v2, Epic-Kitchens-100, ni ensayos de tasa de éxito en robot real, LIBERO o SimplerEnv. No se dispone de comparación con GPU.

## Requisitos de hardware

- VRAM/RAM: el fichero de pesos ocupa 2,6 GB en bf16; en fp32 la referencia ronda los 5,3 GB solo de pesos, más activaciones.
- GPU recomendadas: no disponible (no se publican mediciones en GPU). Cualquier GPU con >= 8 GB de VRAM debería poder cargar los pesos en bf16.
- Consumer GPU: cabe en GPUs de gama media-alta con 8 GB o más, aunque no hay cifras de latencia publicadas.
- Hardware alternativo: Tenstorrent Blackhole con TTNN, con 120,7 ms/forward medidos en un solo chip.
- Despliegue: el port TTNN (`tsingletaryTT/tt-vjepa2`) para Blackhole; en GPU/CPU, PyTorch con `torch.load(..., weights_only=True)` y las clases de referencia de Meta. No es un paquete tt-model instalable: `tt model pull` / `tt-model pull` no pueden instalarlo.
- Latencia y throughput: 120,7 ms/forward y 66,3 input-frames/s en Blackhole; 4293,2 ms/forward en CPU Ryzen 7 9700X con PyTorch fp32 eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| episod/vjepa2-ac-vitg-fpc64-256-droid-tt | 1.317.394.944 | 8 frames @ 256 px | MIT | Hub, 2,6 GB, solo inferencia bf16 |
| facebook/vjepa2-vitg-fpc64-256 | no disponible | 64 frames @ 256 px (encoder base) | no disponible | Hub; encoder ViT-g/256 del que se postentrenó V-JEPA 2-AC |
| Checkpoint oficial vjepa2-ac-vitg.pt | 1.317.394.944 | 8 frames @ 256 px | MIT (repo vjepa2) | Descarga directa fbaipublicfiles, 11,76 GB, fp32 con estado de entrenamiento |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El almacenamiento en bf16 es con pérdida frente al original fp32; todas las cifras PCC se midieron sobre este fichero bf16. El port TTNN mantiene LayerNorm y el residual stream en fp32 por ese motivo.
- Solo se conserva el `encoder` de contexto, no el momentum `target_encoder`.
- Es un repositorio de pesos, no un paquete tt-model: no se puede instalar con `tt model pull` ni `tt-model pull`; no hay bundle publicable todavía.
- La evaluación en IntPhys 2 usa una adaptación por rollout de acción cero que el propio autor califica de compromiso metodológico; la condición solidity puntúa al nivel del azar (0,507).
- No hay evaluaciones en robot real, LIBERO ni SimplerEnv, ni en MVPBench, CausalVQA, Something-Something v2 o Epic-Kitchens-100.
- No es un modelo lingüístico: no genera texto, no soporta tool calling ni capacidades multilingües.
- Licencia MIT, sin restricciones comerciales conocidas, pero el uso en robótica real requiere validación propia de seguridad.
- No se dispone de datos sobre sesgos del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/episod/vjepa2-ac-vitg-fpc64-256-droid-tt
- Modelo base en Hugging Face: https://huggingface.co/facebook/vjepa2-vitg-fpc64-256
- Port TTNN a Tenstorrent: https://github.com/tsingletaryTT/tt-vjepa2
- Resultados del port: https://github.com/tsingletaryTT/tt-vjepa2#results
- Model card del port: https://github.com/tsingletaryTT/tt-vjepa2/blob/main/MODEL_CARD.md
- Script de recorte del checkpoint: https://github.com/tsingletaryTT/tt-vjepa2/blob/main/scripts/strip_checkpoint.py
- Encoder funcional TTNN: https://github.com/tsingletaryTT/tt-vjepa2/blob/main/tt/functional_encoder.py
- Predictor funcional TTNN: https://github.com/tsingletaryTT/tt-vjepa2/blob/main/tt/functional_predictor.py
- Repositorio oficial de Meta V-JEPA 2: https://github.com/facebookresearch/vjepa2
- Paper V-JEPA 2: https://arxiv.org/abs/2506.09985
- Checkpoint oficial: https://dl.fbaipublicfiles.com/vjepa2/vjepa2-ac-vitg.pt
- Dataset IntPhys 2: https://huggingface.co/datasets/facebook/IntPhys2
