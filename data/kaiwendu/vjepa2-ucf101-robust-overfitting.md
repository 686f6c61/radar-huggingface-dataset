# KaiwenDu/vjepa2-ucf101-robust-overfitting

## Resumen

V-JEPA 2 Robust Overfitting Checkpoints es una coleccion de checkpoints de investigacion derivados de V-JEPA 2 ViT-L/16, el modelo de aprendizaje auto-supervisado de video de Meta. Los checkpoints incluyen el `encoder` de contexto y el `predictor` ajustados sobre un subconjunto de 20 clases de UCF-101 (split 1 oficial) para estudiar si el robust overfitting aparece al hacer fine-tuning adversarial sobre la perdida nativa de prediccion latente enmascarada con L1.

El estudio compara fine-tuning adversarial frente a fine-tuning limpio bajo dos regimenes de optimizacion (lr=1e-5 durante 30 epocas y lr=5e-5 durante 50 epocas), con el `target_encoder` congelado usando los pesos oficiales de Meta (`vitl.pt`). El hallazgo principal es que en el regimen estandar no aparece robust overfitting (delta adversarial = -0.0000, p = 0.6119), mientras que en el regimen agresivo la validacion y el test adversariales se degradan tras el pico, impulsados por deriva de alineacion con el objetivo limpio y no por un aumento de la brecha de perturbacion.

El repositorio ocupa 73,0 GB e incluye checkpoints exactos de PyTorch (`best.pt`, `final.pt`) y pesos sin perdida en `safetensors` (`encoder.safetensors`, `predictor.safetensors`). Es un artefacto de investigacion, no un modelo listo para produccion: no tiene pipeline declarado, no publica idiomas y no ofrece una API de inferencia de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2 ViT-L/16 (encoder de contexto + predictor; target_encoder congelado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (clips de video de 16 frames a 256x256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, `final.pt`) y safetensors (`encoder.safetensors`, `predictor.safetensors`) |

## Arquitectura y entrenamiento

La base es V-JEPA 2 ViT-L/16 de Meta (commit `204698b45b3712590f06245fbfba32d3be539812`), un modelo de aprendizaje auto-supervisado de video que entrena un encoder de contexto y un predictor para predecir representaciones latentes enmascaradas. En este estudio el `target_encoder` permanece congelado (`requires_grad=False`, en modo `eval()`) con los pesos oficiales `vitl.pt` (SHA-256 `5346856ec9df69487fe72a25bf2632aaa8112df33fb67708e3f7374edc1f7012`), y solo se actualizan el `encoder` de contexto y el `predictor`.

El dataset es un subconjunto escalonado de 20 clases de UCF-101 (split 1 oficial) disjunto por grupo de origen: 100 clips de entrenamiento, 20 de validacion de exploracion, 20 de validacion de confirmacion y 60 de test reservado, con clips RGB de 16 frames a 256x256 en rango [0, 1]. El ataque de entrenamiento es PGD-5 en norma L-infinito (epsilon = 4/255, paso 1/255) en espacio de pixeles crudo; la evaluacion principal usa PGD-20 con R=2 reinicios, EOT=4 mascaras de ataque y 4 mascaras de scoring independientes, ademas de auditorias de convergencia PGD-50/EOT-8. El computo total en RunPod fue de 155,34 dolares en 13 pods (octubre-diciembre de 2026), con analisis estadistico y backfill de probes en un Apple M4 Max local.

## Capacidades

- Aprendizaje de representaciones de video auto-supervisado mediante prediccion latente enmascarada.
- Extraccion de embeddings de video para tareas posteriores (clasificacion por linear probe, transferencia).
- Evaluacion de robustez adversarial frente a perturbaciones L-infinito en pixeles.
- Clasificacion lineal sobre representaciones congeladas (probe limpio y probe adversarial).
- Analisis de robust overfitting: comparacion de perdidas limpias, adversariales y brecha de perturbacion.
- No es un modelo generativo de texto ni soporta tool calling, agentes o capacidades multilingues.

## Casos de uso

- Investigacion en robustez adversarial de modelos de video: el checkpoint permite reproducir el protocolo fijo del estudio (target_encoder congelado, PGD-5 en entrenamiento, PGD-20/EOT-4 en evaluacion) y verificar los resultados de Stage 1, 2 y 3 sin reentrenar desde cero.
- Estudio de robust overfitting en aprendizaje auto-supervisado: los pares `best` y `final` de cada run permiten comparar la perdida adversarial en el pico y en la ultima epoca bajo dos tasas de aprendizaje (1e-5 y 5e-5).
- Analisis de deriva de alineacion con el objetivo limpio: los checkpoints de `adversarial-finetune` frente a `clean-finetune` permiten medir la contribucion de la deriva limpia (delta_clean) a la degradacion adversarial observada.
- Evaluacion de linear probes: se pueden extraer embeddings de los 60 clips de test reservado y entrenar probes limpios, de transferencia y directos para comparar con la linea base `vitl` (probe limpio 86,7%, transferencia 61,7%).
- Auditoria de convergencia de ataques: los checkpoints permiten ejecutar PGD-50/EOT-8 y comprobar si las conclusiones se mantienen con ataques mas fuertes.
- Reproducibilidad de investigacion: los pesos en safetensors y los checkpoints exactos de PyTorch permiten validar la deduplicacion de blobs y la consistencia entre formatos.
- Estudio de eficiencia de representaciones: el ranking efectivo y la deriva L2 de embeddings (0,408 -> 0,317) se pueden recalcular sobre estos checkpoints para analizar el colapso de representaciones.

## Benchmarks y rendimiento

Resultados de Stage 3 (test reservado, 60 clips, 3 semillas) para la linea base preentrenada `vitl`:

| Grupo | Ckpt | Clean Loss | PGD-20 Adv | Adv - Clean | Embed L2 | Probe Clean | Probe Transfer | Probe Direct |
|---|---|---|---|---|---|---|---|---|
| pretrained | vitl | 0.5798 | 0.6774 | +0.0976 | 6.573 | 86.7% | 61.7% | 0.0 |

Resultados de Stage 1 (validacion de exploracion, 20 clips):

| Run | Seed | Enc LR | Epocas | Init Val Adv | Mejor Ep | Mejor Val Adv | Final Val Adv | Gap | PGD-50/EOT-8 | Probe (Clean / Adv) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| adversarial-finetune/seed-0 | 0 | 1e-05 | 30 | 0.6910 | 30 | 0.5951 | 0.5951 | 0.0000 | 0.6040 | 85% / 85% |
| adversarial-finetune/seed-0-stress-lr5e5 | 0 | 5e-05 | 50 | 0.6857 | 20 | 0.5914 | 0.6001 | 0.0086 | no disponible | no disponible |
| clean-finetune/seed-0 | 0 | 1e-05 | 30 | 0.6859 | 30 | 0.6584 | 0.6584 | 0.0000 | 0.7082 | 90% / 65% |
| clean-finetune/seed-0-stress-lr5e5 | 0 | 5e-05 | 50 | 0.6878 | 30 | 0.6470 | 0.6513 | 0.0043 | no disponible | no disponible |

Resultados de Stage 2 (validacion de confirmacion, 20 clips):

| Run | Seed | Enc LR | Epocas | Init Val Adv | Mejor Ep | Mejor Val Adv | Final Val Adv | Gap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| adversarial-finetune/seed-11 | 11 | 1e-05 | 30 | 0.6776 | 24 | 0.5933 | 0.5937 | 0.0004 |
| adversarial-finetune/seed-11-stress-lr5e5 | 11 | 5e-05 | 50 | 0.6779 | 20 | 0.5907 | 0.5998 | 0.0092 |
| adversarial-finetune/seed-22 | 22 | 1e-05 | 30 | 0.6812 | 20 | 0.5932 | 0.5938 | 0.0006 |
| adversarial-finetune/seed-22-stress-lr5e5 | 22 | 5e-05 | 50 | 0.6796 | 10 | 0.5895 | 0.5991 | 0.0096 |
| adversarial-finetune/seed-33 | 33 | 1e-05 | 30 | 0.6781 | 23 | 0.5935 | 0.5937 | 0.0002 |
| adversarial-finetune/seed-33-stress-lr5e5 | 33 | 5e-05 | 50 | 0.6792 | 20 | 0.5882 | 0.6004 | 0.0122 |
| clean-finetune/seed-11 | 11 | 1e-05 | 30 | 0.6791 | 23 | 0.6477 | 0.6594 | 0.0117 |
| clean-finetune/seed-11-stress-lr5e5 | 11 | 5e-05 | 50 | 0.6788 | 20 | 0.6407 | 0.6478 | 0.0070 |
| clean-finetune/seed-22 | 22 | 1e-05 | 30 | 0.6767 | 15 | 0.6517 | 0.6551 | 0.0034 |
| clean-finetune/seed-22-stress-lr5e5 | 22 | 5e-05 | 50 | 0.6789 | 20 | 0.6403 | 0.6435 | 0.0032 |
| clean-finetune/seed-33 | 33 | 1e-05 | 30 | 0.6798 | 30 | 0.6530 | 0.6530 | 0.0000 |
| clean-finetune/seed-33-stress-lr5e5 | 33 | 5e-05 | 50 | 0.6810 | 50 | 0.6396 | 0.6396 | 0.0000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 73,0 GB e incluye multiples checkpoints de ViT-L/16 (encoder y predictor), por lo que cargar un unico par `encoder` + `predictor` requiere una fraccion de ese tamano.
- GPU recomendadas: no disponible. El estudio uso pods en RunPod y un Apple M4 Max local para analisis y backfill de probes.
- Cabe en consumer GPU: no disponible; depende de la precision y del subconjunto de pesos cargado.
- Opciones de despliegue: no disponible. El repositorio esta en PyTorch y safetensors, sin pipeline declarado ni integracion documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KaiwenDu/vjepa2-ucf101-robust-overfitting | no disponible (ViT-L/16) | no disponible (clips 16x256x256) | Probe limpio 86,7% (vitl base); PGD-20 Adv 0,6774 en test | MIT | Hugging Face, 0 descargas, 0 likes |
| V-JEPA 2 ViT-L/16 oficial (Meta, `vitl.pt`) | no disponible | no disponible | Linea base del estudio | no disponible en la info proporcionada | Pesos oficiales referenciados por SHA-256 |
| Otros modelos de video auto-supervisados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un artefacto de investigacion con un protocolo fijo (20 clases de UCF-101, target_encoder congelado); no esta pensado para uso en produccion.
- El subconjunto de datos es pequeno (100 clips de entrenamiento, 20 de validacion, 60 de test) y de una sola tarea (UCF-101), por lo que los resultados no generalizan necesariamente a otros dominios o datasets.
- La licencia MIT cubre el repositorio, pero los pesos base de V-JEPA 2 de Meta tienen su propia licencia que no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- El modelo no tiene pipeline declarado, no publica idiomas soportados y no ofrece API de inferencia; requiere cargar manualmente `encoder` y `predictor` y reconstruir el pipeline de evaluacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de sobreinterpretar los resultados: el hallazgo de ausencia de robust overfitting se limita al regimen estandar (lr=1e-5, 30 epocas) y al protocolo de ataque descrito.
- En el regimen agresivo (lr=5e-5, 50 epocas) la degradacion adversarial existe, pero el estudio atribuye la mayor parte a deriva de alineacion con el objetivo limpio, no a un aumento de la brecha de perturbacion; no debe citarse como evidencia de robust overfitting clasico sin matices.
- El repositorio es grande (73,0 GB) por incluir multiples runs, seeds y formatos; la descarga completa puede ser costosa.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de texto.

## Enlaces

- Hugging Face: https://huggingface.co/KaiwenDu/vjepa2-ucf101-robust-overfitting
- Repositorio del estudio: https://github.com/ItsKaiwenDu/V-JEPA-Robust-Overfitting
- V-JEPA 2 (Meta, commit referenciado): commit `204698b45b3712590f06245fbfba32d3be539812` (no se proporciona URL directa en la informacion disponible)
