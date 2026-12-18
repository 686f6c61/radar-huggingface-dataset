# CaiYuanhao/RSN-RTMPose-X

## Resumen

RSN-RTMPose-X es un modelo de estimación de pose 2D multi-persona en top-down que combina la arquitectura RTMPose-X con refinadores de pasos residuales (RSN), atención espacial y confianza condicionada por propuesta. Lo desarrolla CaiYuanhao y se publica en Hugging Face como checkpoint de PyTorch para la tarea de detección de keypoints. El modelo predice los 17 puntos articulares del conjunto COCO a partir de cada recorte de persona detectada previamente.

La propuesta RSN original se presentó en ECCV 2020 y ganó el COCO Keypoint Challenge de 2019. Esta variante integra RSN sobre RTMPose-X y alcanza un AP de 79,124422 en COCO val2017, ligeramente por encima del RTMPose-X oficial (78,818237). Es relevante para pipelines de visión por computador que necesitan estimación de pose precisa en escenas con múltiples personas, como análisis deportivo, vigilancia o interacción persona-ordenador.

El repositorio ocupa 0,2 GB, incluye el checkpoint `rsn-rtmpose-x.pth` con SHA-256 verificado y una demo Gradio en Hugging Face Spaces, además de scripts de inferencia y entrenamiento en el repositorio GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top-down multi-person 2D pose: RTMPose-X con refinadores de pasos residuales (RSN), atención espacial y confianza condicionada por propuesta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada por persona de 384 × 288 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`.pth`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema top-down: primero se detectan las personas en la imagen (con YOLOX-S en el pipeline interactivo) y después se estima la pose de cada recorte individual. La red base es RTMPose-X, sobre la que se añaden refinadores de pasos residuales (RSN), atención espacial y una cabecera de confianza condicionada por la propuesta de persona. La salida son los 17 keypoints del conjunto COCO.

Según la model card, el entrenamiento se realiza sobre COCO y MPII mediante el script `RTMPose-X/train.py`. No se detallan el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de visión). Tampoco se especifican innovaciones como decodificación especulativa o atención lineal. La evaluación reportada emplea las 5.000 imágenes de COCO val2017, 56 propuestas de persona (H56), inferencia con flip y OKS NMS.

## Capacidades

- Estimación de pose 2D multi-persona en top-down, prediciendo 17 keypoints COCO por persona.
- Detección de personas integrada en el pipeline mediante YOLOX-S (dependencia externa).
- Procesamiento de imágenes y vídeos a través de la demo Gradio y del script `pipeline.py`.
- Refinamiento de representaciones locales mediante pasos residuales (RSN) para keypoints delicados.
- Confianza condicionada por propuesta para filtrar detecciones.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingüismo; es un modelo exclusivamente de visión.

## Casos de uso

- Análisis deportivo: el pipeline acepta vídeos y estima poses de varios jugadores por fotograma, lo que permite extraer trayectorias articulares y métricas de movimiento en grabaciones de fútbol u otros deportes.
- Vigilancia y seguridad: combinado con YOLOX-S, detecta y estima la pose de múltiples personas en escenas de interior o exterior para análisis de comportamiento y conteo de personas activas.
- Interacción persona-ordenador: la estimación de 17 keypoints por persona sirve para control gestual o seguimiento corporal en aplicaciones de realidad aumentada y control por movimiento.
- Rehabilitación y fisioterapia: el modelo puede extraer ángulos articulares en vídeos de ejercicios para evaluar rangos de movimiento, siempre que la persona esté correctamente detectada.
- Animación y captura de movimiento: los keypoints COCO por fotograma permiten reconstruir esqueletos 2D para animación de personajes o retargeting a modelos 3D.
- Investigación en visión por computador: como baseline reproducible en COCO val2017 (AP 79,124422) para comparar métodos de pose estimation y estudiar el efecto de los refinadores RSN.
- Procesamiento por lotes en servidores: el checkpoint es un único archivo `.pth` cargable con `torch.load(..., weights_only=True)`, lo que facilita su integración en pipelines de inferencia batch.

## Benchmarks y rendimiento

| Modelo | COCO val2017 AP |
|---|---:|
| RTMPose-X oficial | 78,818237 |
| RSN + RTMPose-X | 79,124422 |

La evaluación usa las 5.000 imágenes de COCO val2017, H56 propuestas de persona, inferencia con flip y OKS NMS. El pipeline interactivo con YOLOX-S tiene tiempos y predicciones dependientes del fotograma y del número de personas; no se publican cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,2 GB y el checkpoint es un único archivo `.pth`.
- GPU recomendadas: no disponible. La model card menciona instrucciones de configuración CUDA en el repositorio GitHub y una demo local para CPU.
- Cabe en GPU de consumo: no se especifica; existe un modo CPU para la demo local.
- Opciones de despliegue: PyTorch nativo (`torch.load`), demo Gradio (`python app.py`), script CLI `RTMPose-X/pipeline.py` para imágenes y vídeos, y Hugging Face Spaces.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | COCO val2017 AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RSN-RTMPose-X | Top-down multi-persona | 384 × 288 por persona | 79,124422 | Apache-2.0 | Hugging Face, GitHub, Spaces |
| RTMPose-X oficial | Top-down multi-persona | 384 × 288 por persona | 78,818237 | no disponible en la información | Referenciado en la model card |
| RSN original (ECCV 2020) | Top-down multi-persona | no disponible | no disponible | no disponible | GitHub del autor |

No se dispone de datos de parámetros totales ni de contexto para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la estimación de keypoints puede producir detecciones erróneas cuando la persona está ocluida o mal recortada.
- Limitaciones de contexto o idioma: es un modelo de visión; la etiqueta de idioma `en` del repositorio no implica capacidades lingüísticas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación de avisos; conviene revisar las condiciones del detector YOLOX-S empleado en el pipeline, cuya licencia no se detalla en la model card.
- Caveats para producción: el rendimiento end-to-end depende del detector de personas (YOLOX-S) y del número de personas por fotograma; el AP reportado asume H56 propuestas, flip inference y OKS NMS, por lo que no debe extrapolarse directamente a pipelines sin esas condiciones.
- No se publican requisitos de VRAM, latencia ni throughput, lo que dificulta dimensionar despliegues en producción sin mediciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/RSN-RTMPose-X
- Repositorio GitHub: https://github.com/caiyuanhao1998/RSN
- Página del proyecto: https://caiyuanhao1998.github.io/RSN-Project/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CaiYuanhao/RSN
- Paper arXiv: https://arxiv.org/abs/2003.04030
- Leaderboard COCO 2019 Keypoints: https://caiyuanhao1998.github.io/RSN-Project/coco-leaderboard-2019.html
- Artículo en Zhihu: https://zhuanlan.zhihu.com/p/112297707
- Checkpoint: https://huggingface.co/CaiYuanhao/RSN/resolve/main/rsn-rtmpose-x.pth
- Manifiesto `config.json`: https://huggingface.co/CaiYuanhao/RSN/blob/main/config.json
- Instrucciones de entrenamiento: https://github.com/caiyuanhao1998/RSN/blob/master/RTMPose-X/TRAINING.md
