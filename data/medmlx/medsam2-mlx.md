# MedMLX/medsam2-mlx

## Resumen

MedMLX/medsam2-mlx es un paquete de pesos convertidos a MLX del modelo MedSAM2, un sistema de segmentacion promptable de imagenes medicas en 3D (volumenes CT/MRI y videos) desarrollado originalmente por Jun Ma, Bo Wang y coautores en WangLab. El repositorio no entrena ni modifica el modelo: repaqueta los pesos publicados en wanglab/MedSAM2 (revision e4a6f35) para su ejecucion en Apple Silicon mediante la libreria mlx, preservando nombres, formas y valores originales.

El problema que resuelve es la segmentacion interactiva de estructuras y lesiones en imagenes medicas: el usuario aporta una caja (box) o prompt sobre un corte y el modelo propaga la mascara a los cortes adyacentes o a lo largo de un video. Es relevante para desarrolladores e investigadores que quieren ejecutar segmentacion medica en local en Mac con chip Apple, sin GPU NVIDIA ni servicios en la nube.

El repo (0,8 GB) contiene cinco checkpoints en formato float32 safetensors para el grafo `sam2.1_hiera_t512` de la libreria medsam2-mlx (>=0.7.1): MedSAM2_latest, MedSAM2_2411, MedSAM2_CTLesion, MedSAM2_MRI_LiverLesion y MedSAM2_US_Heart. La licencia es CC-BY-SA-4.0 y el uso declarado es investigacion y educacion, sin validacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM2 (image encoder jerarquico tipo Hiera + decoder de mascaras con memoria para propagacion en 3D/video), grafo `sam2.1_hiera_t512` |
| Parametros totales | no disponible (repo de pesos float32 de 0,8 GB para 5 checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; procesa cortes de volumen y secuencias de frames) |
| Tipos de cuantizacion | solo float32; no se publican versiones cuantizadas |
| Idiomas soportados | no disponible (modelo de segmentacion de imagen, sin entrada de texto) |
| Licencia | CC-BY-SA-4.0 (uso declarado: investigacion y educacion) |
| Formato de pesos | safetensors (float32) |
| Libreria | mlx (Apple Silicon) |
| Pipeline | image-segmentation |
| Checkpoints incluidos | MedSAM2_latest, MedSAM2_2411, MedSAM2_CTLesion, MedSAM2_MRI_LiverLesion, MedSAM2_US_Heart |
| Modelo base | wanglab/MedSAM2 (revision e4a6f35edd7e091619cbc0750f462f1574e23955) |
| Tarea | Segmentacion promptable en 3D de imagenes medicas y videos |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SAM2 aplicada al dominio medico: un encoder de imagen jerarquico Hiera (variante `sam2.1_hiera_t512`) que extrae caracteristicas multiescala, y un decoder de mascaras guiado por prompts (cajas u otros prompts) con un modulo de memoria que permite propagar la segmentacion a lo largo de cortes de un volumen 3D o de frames de video. El flujo de uso consiste en dar una caja alrededor del objetivo en un corte y propagar la mascara hacia delante, hacia atras o en ambas direcciones.

El entrenamiento y el metodo fueron realizados por WangLab; segun la model card, estos pesos se han convertido desde wanglab/MedSAM2 sin reentrenamiento. No se detalla en la informacion disponible el numero de tokens de imagen, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). Tampoco se documenta en el repo el numero exacto de parametros del checkpoint.

## Capacidades

- Segmentacion de imagenes medicas con prompt de caja (box) en un corte o frame.
- Propagacion temporal en 3D: genera mascaras consistentes en cortes adyacentes de un volumen CT/MRI (propagacion hacia delante, atras o ambas).
- Segmentacion de video en imagen medica (frames).
- Cinco checkpoints especializados: generico (`latest`, `2411`), lesiones en CT, lesiones hepaticas en MRI y corazon en ecografia (US).
- Entrada de volumenes en formato NIfTI (`.nii.gz`) y de imagenes/videos, segun el ejemplo de uso del repo.
- Ejecucion en dispositivo con Apple Silicon mediante MLX.
- No soporta tool calling, agentes ni lenguaje natural: no es un modelo de texto.

## Casos de uso

- Segmentacion de lesiones en CT: usando `MedSAM2_CTLesion` o `MedSAM2_latest`, se marca una caja sobre una lesion en un corte y se propaga la mascara por el volumen para obtener el volumen segmentado en 3D.
- Segmentacion hepatica en MRI: con `MedSAM2_MRI_LiverLesion`, se marca la region de interes en un corte y se obtienen mascaras coherentes a lo largo de la secuencia.
- Ecocardiografia en USB: con `MedSAM2_US_Heart`, se segmenta el corazon en frames de ecografia para analisis de estructura o seguimiento.
- Investigacion y educacion en segmentacion medica: prototipado rapido en local en Mac para probar prompts y validar mascaras sin infraestructura GPU.
- Preprocesado para pipelines de analisis: generar mascaras binarias para cuantificacion de volumen, extraccion de ROIs o entreno de modelos posteriores.
- Desarrollo de herramientas de anotacion asistida: usar el modelo como ayuda interactiva para generar mascaras iniciales que un experto revisa, acelerando la anotacion.
- Prototipos de aplicaciones de bajo recurso sanitario en Apple Silicon: despliegue en MacBook o Mac Studio para pruebas de viabilidad sin servidor dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no aporta metricas propias (Dice, IoU, etc.) ni tablas comparativas; los resultados del metodo MedSAM2 deben consultarse en el paper original arXiv:2504.03600.

## Requisitos de hardware

- Pesos en float32 con un repo de 0,8 GB total; cada checkpoint individual ocupa una fraccion de ese tamano (estimacion: cientos de MB). La VRAM/memoria unificada necesaria para inferencia es no disponible, pero cabe en memoria unificada de Macs modernos.
- Hardware objetivo: Apple Silicon (frameworks MLX). No se publican requisitos para GPU NVIDIA.
- GPUs recomendadas: no aplica para esta version MLX; para la version original wanglab/MedSAM2 se puede usar GPU NVIDIA segun su repositorio (no se detallan requisitos aqui).
- Cabe en consumer: si en Mac con chip Apple Silicon (memoria unificada suficiente para cargar el checkpoint y el volumen); no hay datos concretos de modelo minimo.
- Despliegue: libreria `medsam2-mlx` >=0.7.1 sobre MLX; descarga de pesos con `huggingface-hub`, no hay version vLLM/llama.cpp/Ollama/TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; depende del tamano del volumen y de la propagacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/medsam2-mlx | no disponible (repo 0,8 GB, 5 checkpoints float32) | Segmentacion promptable 3D con MLX | CC-BY-SA-4.0 | Hugging Face, libreria mlx |
| wanglab/MedSAM2 | mismo grafo `sam2.1_hiera_t512` | Segmentacion promptable 3D (pesos originales, sin version MLX) | segun su model card (CC-BY-SA-4.0 en el conversion; revisar upstream) | Hugging Face, repositorio bowang-lab/MedSAM2 |
| SAM 2.1 (Meta) | no disponible | Segmentacion promptable 2D y video, no especifica medica | licencia Apache 2.0 del proyecto SAM (revisar) | Hugging Face / GitHub |
| Otros wrappers MLX de SAM | no disponible | Segmentacion | variable | disponibles en el ecosistema MLX |

Nota: los datos de SAM 2.1 y otros wrappers no se aportan en la informacion disponible del repo y deben verificarse; no se inventan cifras de rendimiento.

## Limitaciones y advertencias

- Uso declarado solo para investigacion y educacion; no validado para uso clinico ni diagnostico.
- Licencia CC-BY-SA-4.0: implica atribucion y comparticion bajo la misma licencia (share-alike), lo que condiciona el uso en productos derivados; revisar implicaciones para uso comercial.
- Requiere un prompt de caja (u otro prompt) sobre el objetivo; no es segmentacion 100% automatica sin intervencion.
- Riesgo de mascaras inexactas en lesiones o estructuras atipicas, con volumenes de baja calidad o fuera de dominio; el repo no publica metricas de rendimiento.
- Es una conversion de pesos: los errores o sesgos del modelo original (sesgos de dataset, dominios cubiertos) se heredan.
- Solo soportado en MLX/Apple Silicon; no hay version cuantizada ni optimizada para GPU NVIDIA en este repositorio.
- Tamaño exacto de parametros y requisitos de memoria concretos no estan disponibles en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/medsam2-mlx
- Files del repo: https://huggingface.co/MedMLX/medsam2-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/medsam2-mlx/blob/main/LICENSE_CC_BY_SA_4.0.txt
- NOTICE: https://huggingface.co/MedMLX/medsam2-mlx/blob/main/NOTICE
- Modelo base: https://huggingface.co/wanglab/MedSAM2
- Repositorio original: https://github.com/bowang-lab/MedSAM2
- Paper original: https://arxiv.org/abs/2504.03600
- Libreria medsam2-mlx: https://github.com/MedMLX/medsam2-mlx
- Pagina del modelo MedMLX: https://medmlx.org/models/medsam2-mlx/
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
