# 1aurent/vit_base_patch16_224.carzero

## Resumen

`1aurent/vit_base_patch16_224.carzero` es un encoder visual ViT-B/16 extraido del modelo multimodal CARZero, presentado en CVPR 2024 por investigadores de la University of Science and Technology of China. CARZero es un framework de alineamiento por atencion cruzada disenado para clasificacion zero-shot en radiologia: alinea representaciones de imagenes de torax con representaciones de informes radiologicos para permitir clasificar patologias no vistas durante el entrenamiento.

Este repositorio contiene unicamente la torre visual del checkpoint `CARZero_best_model.ckpt`, portada al formato de timm con `num_classes=0`. No incluye el encoder de texto (BioClinicalMPBERT) ni el modulo de fusion por atencion cruzada, por lo que no permite reproducir el pipeline zero-shot completo de CARZero: se ofrece como backbone de extraccion de caracteristicas (feature extraction) para imagenes de radiografia de torax.

El modelo parte de una inicializacion con masked image modeling (MAE/M3AE) y se afina sobre 377.110 radiografias de torax de MIMIC-CXR mediante el alineamiento cross-attention de CARZero. Con 85,8 millones de parametros y entradas de 224x224, es un encoder compacto y ligero (0,3 GB de repo) pensado para servir de base a tareas downstream de vision medica, no como clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16): embed dim 768, profundidad 12, 12 cabezas, MLP ratio 4 |
| Parametros totales | 85.798.656 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224x3, patch 16x16x3) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de vision; el encoder de texto asociado, no incluido, es BioClinicalMPBERT) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cargable via timm con `hf-hub:`) |

## Arquitectura y entrenamiento

Se trata de un transformer de vision estandar ViT-B/16 (12 bloques, dimension de embedding 768, 12 cabezas de atencion, MLP ratio 4) con parches de 16x16 sobre imagenes de 224x224. La inicializacion emplea masked image modeling con MAE/M3AE, un esquema de preentrenamiento auto-supervisado que reconstruye parches enmascarados. Posteriormente, el encoder se afina dentro del framework CARZero, que aplica alineamiento por atencion cruzada entre las representaciones visuales y las representaciones de los informes radiologicos, con el objetivo de mejorar la separabilidad de patologias en regimen zero-shot.

El corpus de entrenamiento es MIMIC-CXR (377.110 radiografias de torax). En este repositorio solo se ha portado la torre visual: las claves `CARZero.img_encoder.model.*` del checkpoint original se remapean 1:1 al layout de timm. El preprocesado del pipeline de evaluacion original consiste en lectura en escala de grises, redimensionado del lado mayor a 256 con `cv2.INTER_AREA`, padding a cero hasta 256x256, recorte central a 224 y normalizacion con estadisticas propias de CXR (media 0,4978, desviacion tipica 0,2449); el `pretrained_cfg` registra la transformacion timm mas cercana (interpolacion `box`, `crop_pct` 0,875, recorte central).

## Capacidades

- Extraccion de embeddings visuales de imagenes de radiografia de torax (salida de 768 dimensiones por imagen).
- Backbone para clasificacion de imagenes mediante cabezas lineales o fine-tuning supervisado (el modelo se entrega con `num_classes=0`).
- Representaciones alineadas con informes radiologicos, utiles como base para tareas de vision-lenguaje downstream.
- Aprendizaje por transferencia en dominios de imagen medica (radiologia de torax).
- No incluye generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No incluye vision-lenguaje end-to-end: el encoder de texto y el modulo de fusion no estan en este repo.
- Capacidades multilingues: no aplica (modelo puramente visual).

## Casos de uso

- Extraccion de caracteristicas para clasificacion multi-etiqueta de patologias toracicas: se congelan los embeddings de 768 dimensiones y se entrena un clasificador ligero (regresion logistica o MLP) sobre un dataset etiquetado propio, aprovechando el afinamiento previo sobre MIMIC-CXR.
- Recuperacion de imagenes similares (image retrieval): indexar los embeddings de un archivo de radiografias y buscar casos visualmente parecidos por similitud coseno para apoyo a la revision de casos.
- Preentrenamiento de modelos downstream: usar el encoder como inicializacion en tareas de segmentacion o deteccion con arquitecturas que acepten un backbone ViT, reduciendo el coste de entrenamiento frente a inicializar desde ImageNet.
- Analisis de calidad de imagen o preprocesado: emplear los embeddings como descriptor para detectar adquisiciones anomalas (rotaciones, recortes, ruido) antes de pasarlas a un pipeline diagnostico.
- Investigacion en alineamiento vision-lenguaje: combinar este encoder con un encoder de texto clinico y un modulo de atencion cruzada para reproducir o extender el planteamiento de CARZero.
- Clustering no supervisado de cohortes radiologicas: agrupar estudios por similitud de embedding para exploracion de subpoblaciones o curacion de datasets.
- Evaluacion comparativa de backbones medicos: banco de pruebas para medir la calidad de representaciones ViT-B/16 afinadas en dominio clinico frente a alternativas genericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (AUC, F1, etc.) del encoder aislado ni comparaciones numericas con otros backbones.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,35 GB de pesos; en FP16/BF16, unos 0,17 GB. Con overhead de activaciones para lotes pequenos, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve (RTX 3060, RTX 4060, RTX 4090); en servidor, A100/H100 no son necesarias pero funcionan para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: timm (carga directa desde el hub), PyTorch nativo, exportacion a ONNX/TorchScript para servir con ONNX Runtime o Triton; no hay pesos GGUF publicados para llama.cpp/Ollama (no aplica a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un ViT-B/16 de 224x224, el coste por imagen es bajo y el throughput en GPU es alto para lotes de decenas o cientos de imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_base_patch16_224.carzero | 85,8 M | 224x224 | Radiografia de torax (MIMIC-CXR) | Apache-2.0 | Hugging Face (timm) |
| ViT-B/16 ImageNet (timm) | ~86 M | 224x224 | Imagen natural | Apache-2.0 | Hugging Face (timm) |
| BiomedCLIP (ViT-B/16) | ~86 M (vision) | 224x224 | Biomedico multimodal | MIT (verificar) | Hugging Face |
| RAD-DINO (ViT-B) | ~86 M | 518x518 | Radiografia de torax | Apache-2.0 (verificar) | Hugging Face |

Los datos de la columna de alternativas son orientativos y deben verificarse en sus respectivas model cards; la informacion proporcionada no incluye comparaciones de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Solo se incluye la torre visual: no es posible reproducir la clasificacion zero-shot de CARZero sin el encoder de texto y el modulo de atencion cruzada.
- El modelo se entrega con `num_classes=0`; no produce etiquetas directamente, requiere una cabeza o pipeline downstream.
- Entrenado exclusivamente con MIMIC-CXR (radiografia de torax); el rendimiento fuera de ese dominio (otras modalidades, otras regiones anatomicas) no esta documentado y previsiblemente sera pobre.
- Riesgo de sesgo de dominio: MIMIC-CXR procede de un unico centro hospitalario y poblacion, lo que puede limitar la generalizacion a otras instituciones o demografias.
- Riesgo de alucinacion: no aplica en sentido generativo, pero un clasificador construido sobre estos embeddings puede producir falsos positivos/negativos con consecuencias clinicas; no debe usarse como herramienta diagnostica sin validacion.
- Uso clinico: no hay validacion regulatoria ni marcado CE/FDA; cualquier aplicacion medica requiere evaluacion independiente.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero el uso de datos MIMIC-CXR esta sujeto a sus propios terminos (PhysioNet credentialed access); verificar obligaciones derivadas.
- No hay datos publicados de benchmarks, calibracion ni robustez; el modelo tiene muy pocas descargas (45) y nula traccion comunitaria, por lo que su mantenimiento no esta garantizado.
- El preprocesado esperado es especifico (escala de grises, padding a 256, recorte central 224, estadisticas CXR); usar las transformaciones por defecto de timm sin revisar puede degradar los embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1aurent/vit_base_patch16_224.carzero
- Repositorio CARZero: https://github.com/laihaoran/CARZero
- Paper CARZero (arXiv): https://arxiv.org/abs/2402.17417
- DOI CVPR 2024: https://doi.org/10.1109/CVPR52733.2024.01059
- Dataset MIMIC-CXR: https://physionet.org/content/mimic-cxr/1.0.0/
- Licencia CARZero: https://github.com/laihaoran/CARZero/blob/main/LICENSE
- Imagen de ejemplo (torchxrayvision): https://github.com/mlmed/torchxrayvision
