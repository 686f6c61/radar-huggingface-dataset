# MedMLX/biomedclip-mlx

## Resumen

BiomedCLIP es un modelo multimodal de embeddings imagen-texto desarrollado originalmente por Microsoft Research (Sheng Zhang, Yanbo Xu, Naoto Usuyama, Hoifung Poon y coautores) y entrenado sobre quince millones de pares imagen-texto biomedicos. Esta ficha corresponde a `MedMLX/biomedclip-mlx`, una conversion del checkpoint original `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` a SafeTensors para ejecutarse de forma nativa con MLX sobre Apple Silicon. El modelo no genera texto: produce embeddings de imagen y de texto en un espacio comun y permite classificacion zero-shot de imagenes medicas puntuando descripciones candidatas.

La arquitectura es un CLIP bimodal: un codificador visual ViT-Base de patch 16 a 224x224 y un codificador textual PubMedBERT con longitud maxima de 256 tokens, sumando unos 195,9 millones de parametros totales. Es relevante ahora porque ofrece inferencia local en Mac (Metal) sin GPU dedicada, con un repositorio de 0,8 GB y licencia MIT, lo que facilita prototipos de investigacion en imagen medica 2D (radiografia, resonancia, histopatologia) sin depender de infraestructura en la nube.

El modelo esta orientado a investigacion: la model card de Microsoft desaconseja explicitamente el despliegue clinico, y las probabilidades devueltas son relativas al conjunto de descripciones proporcionado, no probabilidades absolutas de diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP bimodal: ViT-Base/16 (224x224) + PubMedBERT (max. 256 tokens) |
| Parametros totales | 195.902.721 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de texto; imagen 224x224, 2D y 8 bits |
| Tipos de cuantizacion | no disponible (pesos SafeTensors en el repo; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (repositorio de 0,8 GB, revision fijada `4a7223bd9919964b92293152ffb939454bcb0fe2`) |

## Arquitectura y entrenamiento

BiomedCLIP sigue el paradigma contrastivo de CLIP aplicado al dominio biomedico. El codificador de imagen es un Vision Transformer base con parches de 16x16 sobre entradas de 224x224 y el codificador de texto es PubMedBERT limitado a 256 tokens; ambos proyectan a un espacio compartido donde se calcula la similitud coseno entre imagen y descripcion. El modelo base se entreno con quince millones de pares imagen-texto biomedicos, segun la publicacion en NEJM AI (arXiv:2303.00915). No hay datos disponibles en la informacion proporcionada sobre el numero exacto de tokens vistos ni sobre fases de RLHF o DPO.

El repositorio de MedMLX no modifica los pesos: el checkpoint original de Microsoft se convierte a SafeTensors y se empaqueta para MLX, con un paquete Python (`biomedclip-mlx`) y una CLI/MCP server `medmlx` que descargan los pesos en la primera ejecucion. La innovacion practica de esta variante no es algorimica sino de despliegue: ejecucion nativa en Apple Silicon con Metal via MLX, sin dependencias de PyTorch.

## Capacidades

- Embeddings de imagen 2D y de texto en un espacio comun.
- Clasificacion zero-shot de imagenes medicas puntuando un conjunto de descripciones candidatas.
- Recuperacion y matching imagen-texto (similitud coseno).
- Probabilidades relativas por descripcion para cada imagen (ranking, no calibracion absoluta).
- Inferencia local en Apple Silicon con MLX nativo.
- Integracion mediante paquete Python, CLI y servidor MCP (`medmlx`).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Capacidades multiidioma no disponibles: solo texto en ingles.
- Sin soporte documentado de vision 3D, video ni audio.

## Casos de uso

- Clasificacion zero-shot de radiografias y cortes de resonancia: pasar una imagen y una lista de etiquetas ("chest X-ray", "brain MRI", "histopathology slide") para obtener la descripcion mas probable sin reentrenamiento ni fine-tuning.
- Tamizado exploratorio de colecciones de imagen medica: incrustar lotes de imagenes y buscar por texto aproximado ("radiologia de torax con consolidacion") mediante similitud de embeddings.
- Organizacion de datasets de investigacion: etiquetar y agrupar imagenes heterogeneas (ISIC, OpenNeuro, TCIA, CellProfiler) antes de construir un conjunto anotado mas fino.
- Prototipos en portatil Mac: ejecutar embeddings en un Mac con MLX sin GPU dedicada para iterar rapido en pipelines de investigacion con un repositorio de 0,8 GB.
- Analisis asistido de laminas histopatologicas: comparar una imagen contra descripciones textuales de hallazgos para priorizar casos en revision manual (uso de investigacion).
- Integracion en agentes/herramientas via MCP: exponer la clasificacion zero-shot como herramienta de un flujo MedMLX en entorno local para etiquetado asistido.
- Validacion de pipelines multimodales: usar el checkpoint como referencia en comparaciones experimentales frente a otros codificadores biomedicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas propias para esta variante MLX; se remite a la publicacion original (NEJM AI, doi:10.1056/AIoa2400640; arXiv:2303.00915) para los resultados de BiomedCLIP.

## Requisitos de hardware

- Inferencia pensada para Apple Silicon con Metal y Python 3.13 (dependencia explicita: MLX aplica solo a chips Apple).
- Repositorio de pesos de 0,8 GB; con 195,9 millones de parametros, la memoria de trabajo es moderada y previsiblemente cabe en Mac con 8-16 GB de memoria unificada.
- No hay requisitos publicados para GPU CUDA (A100, H100, RTX 4090); esta variante usa MLX y no documenta otro backend.
- Opciones de despliegue documentadas: paquete `biomedclip-mlx` (Python), CLI `medmlx run` y servidor MCP `medmlx[mcp]`, con descarga de pesos fijada a la revision `4a7223bd9919964b92293152ffb939454bcb0fe2`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedMLX/biomedclip-mlx | 195,9 M | 256 tokens de texto | MIT (pesos originales) | Hub, MLX/Apple Silicon | Conversion del checkpoint de Microsoft |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | No disponible en la informacion | 256 tokens de texto | No disponible en la informacion | Hub (original) | Modelo base del que procede esta conversion |
| Otros codificadores biomedicos | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Microsoft desaconseja el despliegue clinico: este modelo es para investigacion, no para diagnostico ni decisiones asistenciales.
- Solo acepta imagenes 2D de 8 bits; hay que ventanear cortes de CT o MRI y convertir radiografias de 16 bits antes de la inferencia.
- Solo texto en ingles; no se documenta soporte multilingue.
- Las probabilidades devueltas son relativas al conjunto de descripciones proporcionado, no probabilidades absolutas.
- Riesgo de sesgo por los datos de entrenamiento (quince millones de pares imagen-texto biomedicos) y por la conversion del vocabulario a SafeTensors; no se documenta evaluacion de sesgos en esta ficha.
- Riesgo de alucinacion no aplica en el sentido generativo (no genera texto), pero la clasificacion zero-shot puede asignar etiquetas incorrectas si las descripciones candidatas no cubren la realidad de la imagen.
- Requiere Apple Silicon con MLX: no es una opcion directa para servidores Linux/CUDA sin reexportar los pesos a otro runtime.
- El checkpoint es una conversion no oficial de los pesos de Microsoft; la licencia del repo es MIT, pero deben respetarse los avisos (`NOTICE`) y la cita a la publicacion original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/biomedclip-mlx
- Modelo original: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Paper original (NEJM AI): https://doi.org/10.1056/AIoa2400640
- Preprint original: https://arxiv.org/abs/2303.00915
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- MedMLX sitio: https://medmlx.org/models/ y https://medmlx.org/get-started/
- Repositorio y CLI: https://github.com/MedMLX/medmlx
- Licencia: https://huggingface.co/MedMLX/biomedclip-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/biomedclip-mlx/blob/main/NOTICE
