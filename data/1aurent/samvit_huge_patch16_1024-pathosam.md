# 1aurent/samvit_huge_patch16_1024.pathosam

## Resumen

samvit_huge_patch16_1024.pathosam es un encoder de imágenes Segment Anything Model (SAM) ViT-H/16 afinado por el grupo Computational Cell Analytics (Universidad de Göttingen) como parte del proyecto PathoSAM. El modelo es un backbone de extracción de características especializado en histopatología: recibe imágenes de 1024 x 1024 píxeles y devuelve embeddings de 256 canales con resolución 64 x 64, pensados para alimentar tareas de segmentación de núcleos celulares. No incluye el prompt encoder ni el mask decoder de SAM, solo el encoder visual.

El modelo parte del checkpoint micro-sam vit_h_histopathology (SAM ViT-H/16 preentrenado sobre SA-1B) y se afina sobre un conjunto diverso de datos de segmentación de núcleos en histopatología. Con 637 millones de parámetros y una profundidad de 32 bloques con atención global en los bloques 7, 15, 23 y 31, es un backbone pesado pero de referencia para visión computacional en patología digital.

Su relevancia actual radica en que la segmentación de núcleos es una tarea fundamental en el análisis de imágenes histológicas (recuento celular, gradación tumoral, morfometría), y este modelo ofrece una alternativa abierta (licencia MIT) a backbones propietarios. Está pensado como componente de un pipeline mayor, no como modelo autónomo de inferencia, y se integra de forma nativa con la librería timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM ViT-H/16 (image encoder, transformer con atención por ventanas y bloques de atención global) |
| Parametros totales | 637.026.048 (637,0 M, solo encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada fija de 1024 x 1024 x 3 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,5 GB) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo SAM (samvit_huge_patch16) con parche de 16 x 16 x 3, dimensión de embedding 1280, 32 bloques y 16 cabezas de atención. Usa atención por ventanas de tamaño 14 con atención global en los bloques 7, 15, 23 y 31, y una neck que proyecta la salida a 256 canales con resolución espacial 64 x 64. La salida de `forward_features` tiene forma (batch_size, 256, 64, 64); la salida de `model(data)` es un vector medio-pooled de (batch_size, num_features).

El entrenamiento parte del checkpoint micro-sam vit_h_histopathology (SAM ViT-H/16 preentrenado sobre SA-1B) y se afina sobre un conjunto diverso de datos de histopatología para segmentación de núcleos, dentro del proyecto PathoSAM. El framework utilizado es PyTorch / micro-sam. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables en un modelo de visión). La innovación principal es la adaptación del encoder SAM al dominio histológico manteniendo la interfaz estándar de timm.

## Capacidades

- Extracción de características visuales de imágenes histológicas de 1024 x 1024 píxeles.
- Generación de embeddings SAM de 256 canales x 64 x 64 mediante `forward_features`.
- Salida medio-pooled lista para clasificación o retrieval mediante la llamada directa al modelo.
- Base para segmentación de núcleos celulares cuando se combina con el prompt encoder y el mask decoder de SAM (no incluidos en este repo).
- Integración nativa con timm (`timm.create_model` con `hf-hub:`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Segmentación de núcleos en histopatología: usar el encoder como backbone para alimentar el mask decoder de SAM y obtener máscaras de núcleos celulares en imágenes de tejido teñido; es adecuado porque ha sido afinado específicamente sobre datos de segmentación de núcleos.
- Recuento y morfometría celular: extraer embeddings y aplicar cabezas de detección o clustering para cuantificar densidad y tamaño nuclear en portaobjetos digitalizados, aprovechando la resolución de 64 x 64 del mapa de características.
- Recuperación de imágenes por similitud (image retrieval): usar el vector medio-pooled de 256 dimensiones para indexar y buscar parches histológicos similares en bases de datos de patología.
- Clasificación de tejidos y subtipos tumorales: congelar el encoder y entrenar un clasificador lineal sobre los embeddings para tareas de diagnóstico asistido, gracias a la calidad de las representaciones del dominio.
- Preprocesado en pipelines de patología digital: integrar el encoder en flujos de análisis de portaobjetos completos (WSI) para generar mapas de características que alimenten etapas posteriores de segmentación o detección.
- Investigación en modelos fundacionales de patología: servir como baseline o componente de comparación en estudios de representaciones auto-supervisadas en histología, dado que es abierto (MIT) y reproducible vía timm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 4-6 GB para una imagen de 1024 x 1024 en fp32; el modelo tiene 637 M de parámetros (unos 2,5 GB en fp32, 1,3 GB en fp16).
- GPU recomendadas: A100, H100 o RTX 4090 para procesar lotes grandes; RTX 3090/4080 suficientes para lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3070/4060 Ti en adelante) para inferencia con lote 1.
- Opciones de despliegue: timm (nativo), PyTorch; exportación a ONNX no documentada; no aplica vLLM, llama.cpp ni Ollama (es un modelo de visión, no de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samvit_huge_patch16_1024.pathosam | 637 M | 1024 x 1024 | no aplica | MIT | Hugging Face (timm) |
| SAM ViT-H/16 original (SA-1B) | 637 M | 1024 x 1024 | no aplica | Apache 2.0 | Meta / Hugging Face |
| micro-sam vit_h_histopathology | 637 M | 1024 x 1024 | no aplica | MIT (micro-sam) | GitHub / Hugging Face |
| Otros backbones histológicos (p. ej. CTransPath, Phikon) | variable | variable | no aplica | variable | Hugging Face |

La comparación con CTransPath o Phikon es orientativa: no se dispone en la información proporcionada de datos de rendimiento que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El repo contiene únicamente el image encoder; no incluye prompt encoder ni mask decoder, por lo que no puede realizar segmentación de extremo a extremo sin componentes adicionales de SAM.
- El modelo está especializado en histopatología; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior.
- Riesgo de sesgo asociado al dataset de entrenamiento: la composición no se detalla, por lo que pueden existir sesgos hacia determinados tejidos, tinciones o centros hospitalarios.
- No es un modelo generativo: no produce texto ni razonamiento, y no debe evaluarse con métricas de LLM.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los componentes SAM originales y de los datos de entrenamiento.
- El preprocesado exacto de SAM (resize del lado más largo a 1024 + zero-pad) difiere del transform por defecto de timm; para comportamiento bit-exacto hay que aplicar el preprocesado manualmente.
- No se han publicado benchmarks en la información disponible, lo que limita la evaluación objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1aurent/samvit_huge_patch16_1024.pathosam
- Paper: https://arxiv.org/abs/2502.00408 (Segment Anything for Histopathology, MIDL 2025)
- Repositorio PathoSAM: https://github.com/computational-cell-analytics/patho-sam
- Licencia PathoSAM: https://github.com/computational-cell-analytics/patho-sam/blob/main/LICENSE
- Librería timm: https://github.com/huggingface/pytorch-image-models
- Imagen de ejemplo (HistoSSLscaling): https://github.com/owkin/HistoSSLscaling/raw/main/assets/example.tif
