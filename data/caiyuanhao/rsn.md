# CaiYuanhao/RSN

## Resumen

RSN (Residual Steps Network) es un modelo de estimacion de pose 2D multi-persona en imagenes, desarrollado originalmente por Yuanhao Cai y colaboradores (Peking University, Megvii y otros) y presentado en ECCV 2020, donde gano el COCO Keypoint Challenge 2019. El checkpoint publicado en este repositorio, `rsn-rtmpose-x.pth`, combina la arquitectura RSN con el backbone y la cabeza de RTMPose-X, anadiendo refinadores de pasos residuales, atencion espacial y confianza condicionada por la propuesta. El modelo predice las 17 articulaciones del esqueleto COCO a partir del recorte de cada persona detectada.

El modelo sigue un paradigma top-down: primero un detector de personas (YOLOX-S en el pipeline de demostracion) localiza a cada individuo y despues RSN + RTMPose-X estima los keypoints sobre cada recorte de 384 x 288 pixeles. Alcanza un AP de 79,124 en COCO val2017, ligeramente por encima del RTMPose-X oficial (78,818), a costa de una latencia por persona de 5,401 ms frente a 3,338 ms en una RTX A5000 con FP16.

Es relevante ahora porque ofrece una mejora de precision medible sobre RTMPose-X manteniendo un coste computacional contenido y una licencia permisiva (Apache 2.0), lo que facilita su integracion en pipelines de analisis de video, deporte, biomecanica o vigilancia sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top-down: detector de personas (YOLOX-S en demo) + RSN con backbone/cabeza RTMPose-X, refinadores de pasos residuales, atencion espacial y confianza condicionada por propuesta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint FP32 cargable con `torch.load(..., weights_only=True)`; evaluacion en FP16) |
| Idiomas soportados | en (etiqueta del repositorio; el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), fichero `rsn-rtmpose-x.pth` (~0,2 GB de repo) |

## Arquitectura y entrenamiento

RSN es una red convolucional para estimacion de pose que introduce el modulo de pasos residuales (residual steps), disenado para capturar representaciones locales finas y agregarlas de forma jerarquica. En este checkpoint, esa idea se combina con RTMPose-X: el backbone y la cabeza de RTMPose-X procesan cada recorte de persona (384 x 288) y se anaden refinadores RSN, atencion espacial y una senal de confianza condicionada por la propuesta de persona. La salida son 17 keypoints COCO por individuo.

El entrenamiento se realiza sobre COCO y MPII mediante el script `RTMPose-X/train.py` del repositorio de codigo. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). La evaluacion reportada usa las 5.000 imagenes de COCO val2017, 56 propuestas de persona (H56), inferencia con flip y OKS NMS.

## Capacidades

- Estimacion de pose 2D multi-persona con 17 keypoints COCO por persona.
- Deteccion de personas integrada en el pipeline de demostracion mediante YOLOX-S.
- Procesamiento de imagenes (JPG, PNG) y video (MP4) con salida anotada.
- Refinamiento de keypoints mediante pasos residuales y atencion espacial.
- Puntuacion de confianza condicionada por la propuesta de persona.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues, vision general, audio ni modo thinking.

## Casos de uso

- Analisis deportivo: extraccion de la pose de atletas en video para calcular angulos articulares, velocidad de movimiento o simetria corporal; la precision de 79,1 AP en COCO y la latencia de ~5 ms por persona lo hacen viable en tiempo casi real.
- Biomecanica y rehabilitacion: seguimiento de la postura de pacientes en grabaciones clinicas para medir rangos de movimiento, aprovechando la salida de 17 keypoints estandar.
- Animacion y motion capture de bajo coste: conversion de video convencional en esqueletos 2D para rigging o retargeting en produccion de contenido, sin necesidad de trajes de captura.
- Vigilancia y analisis de seguridad: deteccion de caidas, aglomeraciones o posturas anomalas en secuencias de camaras fijas, combinando el detector YOLOX-S con el estimador por persona.
- Interaccion persona-ordenador: control gestual o seguimiento corporal en aplicaciones de realidad aumentada o juegos, donde la licencia Apache 2.0 permite uso comercial sin friccion.
- Investigacion en vision por computador: linea base reproducible para comparar variantes de estimacion de pose top-down, con checkpoint verificado por SHA-256 y codigo de entrenamiento publico.
- Etiquetado asistido de datasets: generacion automatica de anotaciones de keypoints sobre grandes volumenes de imagenes para su posterior revision humana.

## Benchmarks y rendimiento

| Modelo | COCO val2017 AP | Latencia de pose por persona |
|---|---:|---:|
| RTMPose-X oficial | 78,818 | 3,338 ms |
| RSN + RTMPose-X | 79,124 | 5,401 ms |

Condiciones: 5.000 imagenes de COCO val2017, 56 propuestas de persona (H56), inferencia con flip y OKS NMS. Latencia medida en RTX A5000 con FP16, CUDA Graph, batch 1, Conv/BN fusionados y una pasada de 384 x 288 por persona. No se han publicado resultados de otros benchmarks (MPII, CrowdPose, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa ~0,2 GB en FP32, por lo que la huella de pesos es reducida y el consumo dominante proviene de las activaciones y del detector YOLOX-S.
- GPU recomendadas: RTX A5000 (medida de referencia del autor), A100, H100, RTX 4090 y, en general, cualquier GPU CUDA con soporte FP16.
- Cabe en GPU de consumo: previsiblemente si en tarjetas como RTX 3060/4060 o superiores, aunque no se proporcionan cifras de VRAM exactas.
- Opciones de despliegue: PyTorch nativo mediante el pipeline del repositorio (`RTMPose-X/pipeline.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 5,401 ms por persona en RTX A5000 con FP16 y CUDA Graph; el tiempo extremo a extremo del pipeline depende del detector YOLOX-S, del frame y del numero de personas.

## Comparativa con modelos similares

| Modelo | Enfoque | AP COCO val2017 | Latencia por persona | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| RSN + RTMPose-X | Top-down, RSN + RTMPose-X | 79,124 | 5,401 ms | Apache 2.0 | Hugging Face + GitHub |
| RTMPose-X oficial | Top-down, RTMPose-X | 78,818 | 3,338 ms | no disponible en la informacion | no disponible en la informacion |
| Otros estimadores top-down (p. ej. HRNet, ViTPose) | Top-down convolucional / transformer | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al RTMPose-X oficial, unico modelo con datos en la informacion proporcionada. No se dispone de cifras de HRNet, ViTPose u otras alternativas para una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo especializado en pose 2D: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Depende de un detector de personas externo (YOLOX-S en la demo); errores de deteccion o propuestas mal recortadas degradan la estimacion.
- Solo predice 17 keypoints COCO; no cubre manos, cara detallada ni esqueletos de otros dominios sin reentrenamiento.
- Riesgo de fallo en oclusiones severas, multitudes densas, recortes parciales o resoluciones muy bajas, habitual en estimacion top-down.
- Posibles sesgos heredados de COCO y MPII en cuanto a distribucion de genero, etnia, vestimenta y contextos representados.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias del detector YOLOX-S y del codigo de terceros empleados en el pipeline.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia distintos de PyTorch.
- La model card solo declara idioma "en", aunque el modelo no procesa lenguaje; la etiqueta es meramente administrativa.
- Verificar la integridad del checkpoint con el SHA-256 indicado antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/RSN
- Checkpoint: https://huggingface.co/CaiYuanhao/RSN/resolve/main/rsn-rtmpose-x.pth
- Config y manifiesto: https://huggingface.co/CaiYuanhao/RSN/blob/main/config.json
- Demo interactiva: https://huggingface.co/spaces/CaiYuanhao/RSN
- Codigo en GitHub: https://github.com/caiyuanhao1998/RSN
- Pagina del proyecto: https://caiyuanhao1998.github.io/RSN-Project/
- Paper (arXiv): https://arxiv.org/abs/2003.04030
- Instrucciones de entrenamiento: https://github.com/caiyuanhao1998/RSN/blob/master/RTMPose-X/TRAINING.md
- Documentacion de estadisticas de descargas del Hub: https://huggingface.co/docs/hub/models-download-stats
