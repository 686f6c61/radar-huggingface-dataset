# KaiwenDu/vjepa2-ucf101-robust-overfitting

## Resumen

`KaiwenDu/vjepa2-ucf101-robust-overfitting` es una coleccion de checkpoints de investigacion obtenidos al afinar el modelo de video auto-supervisado V-JEPA 2 (variante ViT-L/16, contexto de 64 fotogramas a 256x256) sobre un subconjunto de 20 clases de UCF-101. Lo desarrolla KaiwenDu, autor del estudio `vjepa2-robust-overfitting`, y su proposito no es ofrecer un modelo listo para produccion, sino servir como material reproducible para estudiar si aparece *robust overfitting* al hacer fine-tuning adversarial contra la funcion de perdida nativa de V-JEPA 2 (prediccion L1 de latentes enmascarados).

El hallazgo principal es que, con fine-tuning adversarial estandar (`lr=1e-5`, 30 epocas), no se observa robust overfitting: la variacion de la perdida adversarial en test held-out es `Δ_adv = -0.0000` con `p = 0.6119`. En cambio, con optimizacion agresiva (`lr=5e-5`, 50 epocas), la perdida adversarial de validacion y test empeora tras el pico (`Δ_adv = +0.0096`, `p < 0.0001`), pero ese deterioro procede enteramente de una deriva de alineacion con el objetivo limpio (`Δ_clean = +0.0105`, en 60/60 clips), mientras la brecha de perturbacion permanece plana o se contrae ligeramente (`Δ_gap = -0.0009`, `p = 0.1373`). La precision del linear probe directo con PGD-20 mejora de `46.7%` a `54.4%` y la deriva L2 del embedding se reduce de `0.408` a `0.317`.

El repositorio pesa 73.0 GB e incluye checkpoints exactos de PyTorch (`best.pt`, `final.pt`) y pesos safetensors sin perdida (`encoder.safetensors`, `predictor.safetensors`) por cada ejecucion. El `target_encoder` permanece congelado con los pesos oficiales de Meta V-JEPA 2 ViT-L/16 (`vitl.pt`, SHA-256 `5346856ec9df69487fe72a25bf2632aaa8112df33fb67708e3f7374edc1f7012`); solo se actualizan y almacenan el `encoder` de contexto y el `predictor`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 de V-JEPA 2 (encoder de contexto + predictor de latentes enmascarados; teacher congelado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 fotogramas a 256x256 en el modelo base; clips de 16 fotogramas a 256x256 en los experimentos de fine-tuning |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de video, sin interfaz linguistica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, `final.pt`) y safetensors (`encoder.safetensors`, `predictor.safetensors`) |
| Tamano del repositorio | 73.0 GB |
| Pipeline | feature-extraction |
| Modelo base | `facebook/vjepa2-vitl-fpc64-256` (commit upstream `204698b45b3712590f06245fbfba32d3be539812`) |
| Dataset de ajuste | Subconjunto estratificado de 20 clases de UCF-101, split oficial 1 (100 train, 20 val exploracion, 20 val confirmacion, 60 test held-out) |
| Ataque de entrenamiento | PGD-5 L-infinito (`epsilon = 4/255`, paso `1/255`) en espacio de pixeles `[0, 1]` |
| Evaluacion primaria | PGD-20 con `R=2` reinicios, `EOT=4` mascaras de ataque y 4 mascaras de scoring independientes; auditorias PGD-50/EOT-8 |
| Metricas | MAE de perdida adversarial, accuracy de linear probe, deriva L2 del embedding, rango efectivo |

## Arquitectura y entrenamiento

El modelo parte de V-JEPA 2 en su variante ViT-L/16 con contexto de 64 fotogramas, un encoder de video auto-supervisado que aprende representaciones prediciendo latentes enmascarados en un espacio latente. En este estudio se conserva un `target_encoder` congelado (`requires_grad=False`, en modo `eval()`, alimentado solo con entradas limpias) que actua como profesor fijo con los pesos oficiales de Meta, y se afinan unicamente el `encoder` de contexto y el `predictor` mediante la perdida nativa L1 de prediccion de latentes enmascarados.

El protocolo experimental es de objetivo fijo y diseno por etapas, con conjuntos disjuntos por grupo de origen: una etapa de exploracion (20 clips de validacion), una de confirmacion (20 clips, semillas 11, 22 y 33) y una de test held-out (60 clips, 3 semillas). Se comparan dos regimenes: fine-tuning adversarial con ataque PGD-5 en espacio de pixeles (`epsilon = 4/255`, paso `1/255`) y fine-tuning limpio, cada uno a dos tasas de aprendizaje (`1e-5` durante 30 epocas y `5e-5` durante 50 epocas). La evaluacion adversarial usa PGD-20 con dos reinicios, EOT de 4 mascaras y cuatro mascaras de scoring, complementada con auditorias de convergencia PGD-50/EOT-8. El computo se realizo en RunPod (coste total de 155,34 USD en 13 pods eliminados entre octubre y diciembre de 2026) y en local con un Apple M4 Max en MPS para las sondas lineales y el analisis estadistico.

## Capacidades

- Extraccion de caracteristicas de video mediante el encoder de contexto afinado (tag `feature-extraction`).
- Prediccion de latentes enmascarados en dominio de video, heredada de la formulacion nativa de V-JEPA 2.
- Robustez adversarial frente a perturbaciones L-infinito de magnitud `4/255` en pixeles, medida con PGD-20 y auditorias PGD-50/EOT-8.
- Evaluacion de transferencia adversarial y de linear probe (limpio y adversarial) sobre embeddings de video.
- Capacidades linguisticas, de tool calling, de agentes, de vision estatica o de audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Investigacion sobre robust overfitting adversarial: reproducir el protocolo de tres etapas (exploracion, confirmacion, test held-out) para verificar si la perdida adversarial degrada tras el pico en tareas de prediccion latente de video. El modelo es adecuado porque aporta checkpoints `best` y `final` por semilla y regimen, con estadisticas y valores `p` ya calculados.
- Auditoria de robustez en modelos de video auto-supervisados: usar los checkpoints para medir la brecha de perturbacion (`gap`) y la deriva de alineacion con el objetivo limpio (`Δ_clean`) en clips UCF-101, comparando fine-tuning adversarial frente a limpio.
- Desarrollo de sondas lineales sobre embeddings de video: emplear los tensores safetensors de `encoder` y `predictor` para entrenar linear probes en version limpia y adversarial (con y sin transferencia) y reproducir las cifras de `85% / 85%` y `90% / 65%` reportadas en la etapa de exploracion.
- Analisis de deriva de embeddings: medir la distancia L2 entre representaciones antes y despues del ajuste (de `0.408` a `0.317`) y el rango efectivo como indicador de contraccion o colapso representacional.
- Estudio de hiperparametros y tasas de aprendizaje en fine-tuning adversarial de video: el repositorio incluye pares de ejecuciones a `lr=1e-5`/30 epocas y `lr=5e-5`/50 epocas con semillas 0, 11, 22 y 33, lo que permite aislar el efecto de la tasa de aprendizaje y la duracion.
- Referencia para replicacion en otros backbones: el codigo del estudio (`github.com/ItsKaiwenDu/vjepa2-robust-overfitting`) y los pesos fijos del teacher permiten trasladar el protocolo a otras variantes de V-JEPA 2 manteniendo el objetivo de verificacion.

## Benchmarks y rendimiento

Resultados de la etapa de exploracion (`exploration_validation`, 20 clips):

| Ejecucion | Semilla | LR | Epocas | Val Adv inicial | Mejor epoca | Mejor Val Adv | Val Adv final | Gap | PGD-50/EOT-8 | Probe (limpio / adv) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `adversarial-finetune/seed-0` | 0 | `1e-05` | 30 | 0.6910 | 30 | 0.5951 | 0.5951 | 0.0000 | 0.6040 | 85% / 85% |
| `adversarial-finetune/seed-0-stress-lr5e5` | 0 | `5e-05` | 50 | 0.6857 | 20 | 0.5914 | 0.6001 | 0.0086 | no disponible | no disponible |
| `clean-finetune/seed-0` | 0 | `1e-05` | 30 | 0.6859 | 30 | 0.6584 | 0.6584 | 0.0000 | 0.7082 | 90% / 65% |
| `clean-finetune/seed-0-stress-lr5e5` | 0 | `5e-05` | 50 | 0.6878 | 30 | 0.6470 | 0.6513 | 0.0043 | no disponible | no disponible |

Resultados de la etapa de confirmacion (`confirmation_validation`, 20 clips):

| Ejecucion | Semilla | LR | Epocas | Val Adv inicial | Mejor epoca | Mejor Val Adv | Val Adv final | Gap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `adversarial-finetune/seed-11` | 11 | `1e-05` | 30 | 0.6776 | 24 | 0.5933 | 0.5937 | 0.0004 |
| `adversarial-finetune/seed-11-stress-lr5e5` | 11 | `5e-05` | 50 | 0.6779 | 20 | 0.5907 | 0.5998 | 0.0092 |
| `adversarial-finetune/seed-22` | 22 | `1e-05` | 30 | 0.6812 | 20 | 0.5932 | 0.5938 | 0.0006 |
| `adversarial-finetune/seed-22-stress-lr5e5` | 22 | `5e-05` | 50 | 0.6796 | 10 | 0.5895 | 0.5991 | 0.0096 |
| `adversarial-finetune/seed-33` | 33 | `1e-05` | 30 | 0.6781 | 23 | 0.5935 | 0.5937 | 0.0002 |
| `adversarial-finetune/seed-33-stress-lr5e5` | 33 | `5e-05` | 50 | 0.6792 | 20 | 0.5882 | 0.6004 | 0.0122 |
| `clean-finetune/seed-11` | 11 | `1e-05` | 30 | 0.6791 | 23 | 0.6477 | 0.6594 | 0.0117 |
| `clean-finetune/seed-11-stress-lr5e5` | 11 | `5e-05` | 50 | 0.6788 | 20 | 0.6407 | 0.6478 | 0.0070 |
| `clean-finetune/seed-22` | 22 | `1e-05` | 30 | 0.6767 | 15 | 0.6517 | 0.6551 | 0.0034 |
| `clean-finetune/seed-22-stress-lr5e5` | 22 | `5e-05` | 50 | 0.6789 | 20 | 0.6403 | 0.6435 | 0.0032 |
| `clean-finetune/seed-33` | 33 | `1e-05` | 30 | 0.6798 | 30 | 0.6530 | 0.6530 | 0.0000 |
| `clean-finetune/seed-33-stress-lr5e5` | 33 | `5e-05` | 50 | 0.6810 | 50 | 0.6396 | 0.6396 | 0.0000 |

En la etapa de test held-out (60 clips, 3 semillas) la model card enumera las columnas `Clean Loss`, `PGD-20 Adv`, `Adv - Clean`, `Embed L2`, `Probe Clean`, `Probe Transfer`, `Probe Direct` y `Eff Rank`, pero los valores numericos correspondientes no estan disponibles en la informacion proporcionada.

Resumen estadistico reportado: `Δ_adv = -0.0000` (`p = 0.6119`) en regimen estandar; `Δ_adv = +0.0096` (`p < 0.0001`), `Δ_clean = +0.0105` en 60/60 clips y `Δ_gap = -0.0009` (`p = 0.1373`) en regimen agresivo; precision del probe directo con PGD-20 de `46.7%` a `54.4%`; deriva L2 de `0.408` a `0.317`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El tamano del repositorio (73.0 GB) incluye multiples ejecuciones (13 pares `best.pt`/`final.pt` aproximados y sus safetensors), por lo que no equivale al peso de un unico checkpoint.
- GPU recomendadas: no disponibles en la informacion proporcionada. El estudio uso RunPod para el entrenamiento adversarial (coste de 155,34 USD en 13 pods, octubre-diciembre de 2026) y un Apple M4 Max con backend MPS para sondas limpias y analisis estadistico.
- Si cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye como checkpoints de PyTorch (`best.pt`, `final.pt`) y safetensors (`encoder.safetensors`, `predictor.safetensors`); no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni motores similares.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `KaiwenDu/vjepa2-ucf101-robust-overfitting` | no disponible (ViT-L/16) | 64 fotogramas a 256x256 (base) | Checkpoints de estudio de robust overfitting adversarial en V-JEPA 2 | MIT | Hugging Face (0 descargas, 0 likes) |
| `facebook/vjepa2-vitl-fpc64-256` | no disponible (ViT-L/16) | 64 fotogramas a 256x256 | Modelo base auto-supervisado de video | no disponible | Hugging Face |
| Otros checkpoints UCF-101 sobre V-JEPA 2 | no disponible | no disponible | Clasificacion o extraccion de caracteristicas | no disponible | no disponible |

No se han identificado en la informacion proporcionada alternativas directamente comparables en la misma tarea concreta (estudio de robust overfitting adversarial sobre la perdida latente de V-JEPA 2).

## Limitaciones y advertencias

- El dataset de ajuste es un subconjunto de 20 clases de UCF-101 (100 clips de entrenamiento), por lo que las conclusiones no se extrapolan sin validacion a otras taxonomias ni a escalas mayores.
- La etapa de test held-out usa 60 clips y tres semillas; el poder estadistico es limitado para detectar efectos pequenos.
- El deterioro observado con `lr=5e-5` se atribuye a la deriva de alineacion con el objetivo limpio y no a una brecha de perturbacion creciente, lo que condiciona la interpretacion de los resultados como *robust overfitting* clasico.
- El `target_encoder` esta congelado con pesos de Meta; los checkpoints solo contienen `encoder` y `predictor`, de modo que el modelo no es autocontenido sin el checkpoint oficial `vitl.pt`.
- Las ejecuciones `clean-finetune/seed-33` y `clean-finetune/seed-33-stress-lr5e5` alcanzan su minimo en la ultima epoca, por lo que `best` y `final` contienen tensores identicos.
- No se han documentado sesgos del modelo, riesgos de alucinacion ni restricciones de idioma (el modelo no tiene interfaz linguistica).
- Licencia MIT permite uso comercial, pero los pesos derivan de `facebook/vjepa2-vitl-fpc64-256`, cuya licencia no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso productivo ni de mantenimiento continuo. Fecha de actualizacion: 25 de diciembre de 2026.
- No hay informacion sobre cuantizacion, latencia o despliegue en motores de inferencia, por lo que no se puede evaluar su viabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/KaiwenDu/vjepa2-ucf101-robust-overfitting
- Repositorio del estudio: https://github.com/ItsKaiwenDu/vjepa2-robust-overfitting
- Modelo base: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
