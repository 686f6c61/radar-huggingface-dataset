# 1aurent/samvit_base_patch16_1024.pathosam

## Resumen

samvit_base_patch16_1024.pathosam es un encoder de imagen del modelo Segment Anything (SAM) ViT-B/16, afinado por el grupo Computational Cell Analytics de la Universidad de Göttingen como parte de PathoSAM, un trabajo orientado a la segmentación de núcleos celulares en imágenes de histopatología. El repositorio contiene únicamente el encoder de imagen: no incluye el prompt encoder ni el mask decoder de SAM, por lo que su función es extraer embeddings visuales, no producir máscaras de segmentación de forma autónoma.

El modelo parte del checkpoint vit_b_histopathology de micro-sam (derivado a su vez de SAM ViT-B/16 entrenado sobre SA-1B) y se afina sobre un conjunto diverso de datos histopatológicos. Con 89,7 millones de parámetros y una entrada fija de 1024 x 1024 píxeles con parches de 16 x 16, genera características de 256 canales con resolución espacial 64 x 64, adecuadas para tareas posteriores de segmentación o clasificación a nivel de núcleo y de tejido.

Su relevancia radica en que adapta un backbone genérico de segmentación al dominio histológico, donde las distribuciones de color, textura y morfología celular difieren sustancialmente de las imágenes naturales. Se distribuye con licencia MIT y en formato compatible con timm, lo que facilita su integración en pipelines de investigación en patología computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (SAM image encoder, timm samvit_base_patch16) con atención por ventanas y bloques de atención global |
| Parametros totales | 89.670.912 (89,7 M, solo encoder de imagen) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 1024 x 1024 x 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con timm) |

Otros datos técnicos: tamaño de parche 16 x 16 x 3, dimensión de embedding 768, profundidad 12, 12 cabezas, ventana de atención de tamaño 14, bloques de atención global en las posiciones [2, 5, 8, 11]. Salida del neck con 256 canales y resolución 64 x 64. Tamaño del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de tipo SAM ViT-B/16. Procesa imágenes de 1024 x 1024 píxeles divididas en parches de 16 x 16, con 12 bloques transformer de 768 dimensiones y 12 cabezas de atención. Emplea atención por ventanas de tamaño 14 con bloques de atención global intercalados en las capas 2, 5, 8 y 11, un esquema heredado de SAM que equilibra coste computacional y alcance espacial. La salida del neck produce un mapa de características de 256 canales a resolución 64 x 64, mientras que la salida directa del modelo entrega características promediadas por pooling global.

El entrenamiento parte del checkpoint vit_b_histopathology de micro-sam y se afina sobre datos de segmentación de núcleos en histopatología dentro del proyecto PathoSAM. El framework utilizado es PyTorch con micro-sam. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un encoder de visión). El trabajo se describe en el artículo "Segment Anything for Histopathology" (MIDL 2025).

## Capacidades

- Extracción de características visuales de imágenes histopatológicas mediante forward_features, con salida de forma (batch_size, 256, 64, 64).
- Generación de embeddings globales promediados por pooling para clasificación o recuperación de imágenes.
- Servir como backbone congelado o ajustable para cabezales de segmentación de núcleos celulares.
- Integración con el ecosistema timm mediante carga directa desde el Hub.
- Procesamiento de imágenes RGB de 1024 x 1024 con normalización ImageNet.
- No incluye prompt encoder ni mask decoder: no realiza segmentación por sí mismo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Segmentación de núcleos en imágenes de biopsias: el encoder genera embeddings densos de 64 x 64 que alimentan un decodificador de máscaras para delimitar núcleos celulares en tejido teñido con H&E, tarea para la que fue afinado.
- Clasificación de tejido a nivel de parche: usando la salida promediada del modelo como vector de características para un clasificador lineal que distinga tipos de tejido o regiones tumorales.
- Recuperación de imágenes por similitud: los embeddings globales permiten indexar y buscar imágenes histológicas morfológicamente parecidas en grandes archivos de patología.
- Preentrenamiento de modelos de patología computacional: sirve como inicialización de dominio específico para arquitecturas posteriores, reduciendo la necesidad de datos etiquetados.
- Detección de anomalías en control de calidad de portaobjetos: comparar embeddings de parches para identificar artefactos, desenfoques o regiones sin tejido.
- Segmentación interactiva asistida por patólogo: combinado con el prompt encoder y el mask decoder de SAM, el encoder proporciona características adaptadas al dominio que mejoran la respuesta a indicaciones del usuario sobre regiones de interés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 89,7 M de parámetros; en precisión FP32 ocupa aproximadamente 0,36 GB de pesos, y en FP16 alrededor de 0,18 GB. El consumo real depende del tamaño de lote y de la resolución de entrada de 1024 x 1024, que eleva la memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM puede ejecutar inferencia en lotes pequeños; para procesamiento por lotes a gran escala se recomiendan A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, ajustando el tamaño de lote.
- Opciones de despliegue: timm con PyTorch, micro-sam y, en general, cualquier runtime que cargue pesos safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samvit_base_patch16_1024.pathosam | 89,7 M | 1024 x 1024 | Histopatología (núcleos) | MIT | Hugging Face (timm) |
| SAM ViT-B/16 original | ~89 M (encoder) | 1024 x 1024 | Imágenes naturales | Apache 2.0 | Meta AI |
| micro-sam vit_b_histopathology | ~89 M (encoder) | 1024 x 1024 | Histopatología | MIT | Hugging Face / GitHub |

La comparación se limita a variantes del mismo backbone SAM, ya que la model card no proporciona referencias a otros encoders de patología ni datos de rendimiento frente a ellos. El modelo se distingue del SAM original por su ajuste específico al dominio histológico y del checkpoint de micro-sam por el afinamiento adicional dentro de PathoSAM.

## Limitaciones y advertencias

- El repositorio contiene solo el encoder de imagen; para segmentar hacen falta el prompt encoder y el mask decoder de SAM, que no se incluyen.
- La entrada está fijada a 1024 x 1024; el preprocesado de timm redimensiona directamente, mientras que el comportamiento exacto de SAM requiere resize del lado más largo más relleno de ceros, lo que puede introducir diferencias si no se aplica manualmente.
- No se documentan sesgos específicos, pero al entrenarse en datos histopatológicos puede presentar menor generalización ante tinciones, escáneres o laboratorios distintos de los del conjunto de entrenamiento.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí de falsos positivos o negativos en las características extraídas ante tejido atípico o artefactos.
- No soporta procesamiento de lenguaje ni tareas multilingües.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento originales y del checkpoint base de micro-sam.
- El modelo tiene pocas descargas y ninguna interacción en el Hub, por lo que su validación externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/samvit_base_patch16_1024.pathosam
- Artículo: https://arxiv.org/abs/2502.00408
- Repositorio PathoSAM: https://github.com/computational-cell-analytics/patho-sam
- Licencia PathoSAM: https://github.com/computational-cell-analytics/patho-sam/blob/main/LICENSE
- Imagen de ejemplo (HistoSSLscaling): https://github.com/owkin/HistoSSLscaling/raw/main/assets/example.tif
