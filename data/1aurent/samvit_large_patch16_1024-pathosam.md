# 1aurent/samvit_large_patch16_1024.pathosam

## Resumen

`samvit_large_patch16_1024.pathosam` es un encoder de imagen del Segment Anything Model (SAM) ViT-L/16, ajustado fino como parte de PathoSAM sobre un conjunto diverso de datos de histopatología para segmentación de núcleos celulares. Lo desarrolla el grupo Computational Cell Analytics (dirigido por el Prof. Dr. Constantin Pape) de la Universidad de Göttingen, y se publica bajo licencia MIT.

El repositorio contiene únicamente el encoder de imagen, sin el prompt encoder ni el mask decoder del SAM original. Su función es extraer embeddings de imagen SAM de forma `(batch_size, 256, 64, 64)` a partir de entradas de 1024 x 1024 píxeles, lo que lo convierte en un backbone de extracción de características para pipelines de segmentación y análisis de imágenes histológicas.

Es relevante porque traslada el preentrenamiento masivo de SAM (SA-1B) al dominio histopatológico mediante ajuste fino con micro-sam, ofreciendo un backbone de 308,3 millones de parámetros listo para usarse con `timm` y compatible con el ecosistema de segmentación de patología. Está pensado para investigadores que necesitan representaciones densas de tejido en lugar de un modelo generativo de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SAM ViT-L/16 (image encoder, timm `samvit_large_patch16`) |
| Parámetros totales | 308.278.272 (308,3 M, solo encoder) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1024 x 1024 x 3) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16 según timm) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo SAM ViT-L/16 con parche de 16 x 16 x 3, dimensión de embedding 1024, profundidad 24, 16 cabezas de atención, ventana de atención de 14 y bloques de atención global en las posiciones [5, 11, 17, 23]. La salida del cuello (neck) es de 256 canales x 64 x 64, que constituye el embedding de imagen SAM. Se parte del checkpoint `vit_l_histopathology` de micro-sam (encoder SAM ViT-L/16 preentrenado en SA-1B y ya adaptado a histopatología) y se ajusta fino sobre datos de segmentación de núcleos de PathoSAM.

El entrenamiento se realizó con PyTorch y micro-sam. La innovación principal no es arquitectónica sino de dominio: reutiliza el preentrenamiento de SAM y lo especializa en histopatología, manteniendo la interfaz estándar de timm. El preprocesamiento canónico de SAM redimensiona el lado más largo a 1024 con interpolación bilineal y rellena con ceros hasta 1024 x 1024, usando media y desviación típica de ImageNet; la transformación de timm redimensiona directamente a 1024 x 1024, por lo que para un comportamiento bit-exacto de SAM hay que aplicar manualmente el resize-longest-side más zero-pad.

## Capacidades

- Extracción de características de imagen: genera embeddings SAM de forma `(batch_size, 256, 64, 64)` mediante `forward_features`.
- Segmentación de núcleos celulares en imágenes histopatológicas, como backbone dentro de pipelines PathoSAM/micro-sam.
- Salida pooled de 256 dimensiones mediante la llamada directa al modelo (features del neck promediadas).
- Integración nativa con `timm` (`timm.create_model` con `hf-hub:`), incluyendo resolución automática de transformaciones de datos.
- Compatibilidad con el ecosistema SAM para tareas de segmentación asistida por prompts (requiere añadir prompt encoder y mask decoder externos).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual de feature-extraction.

## Casos de uso

- Segmentación de núcleos en investigación oncológica: usar el encoder como backbone para detectar y delimitar núcleos celulares en portaobjetos teñidos con H&E, alimentando el mask decoder de SAM o cabezas de segmentación propias.
- Análisis morfométrico de tejidos: extraer embeddings densos de 256 canales y calcular estadísticas de forma, densidad y textura nuclear para estudios de grado tumoral.
- Búsqueda por similitud de parches histológicos: indexar los embeddings `(256, 64, 64)` de regiones de tejido para recuperar parches visualmente similares en bases de datos de patología.
- Preentrenamiento de clasificadores aguas abajo: congelar el encoder y entrenar cabezas ligeras para clasificación de subtipos tumorales o detección de mitosis con pocos datos etiquetados.
- Control de calidad de portaobjetos: detectar regiones con densidad nuclear anómala o artefactos de tinción comparando embeddings frente a distribuciones de referencia.
- Segmentación interactiva asistida: integrar el encoder en una herramienta donde el patólogo aporta puntos o cajas como prompts y el sistema devuelve máscaras de núcleos, aprovechando el ajuste fino en dominio histológico.
- Extracción de features para pipelines de病理ómica: generar representaciones por parche que alimenten modelos de supervivencia o respuesta a tratamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-2,5 GB en fp16 para una imagen de 1024 x 1024 (308 M de parámetros más activaciones de atención); en fp32, en torno a 2,5-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; A100/H100 para procesamiento por lotes a gran escala; RTX 4090 para lotes moderados.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y superiores, incluso con lotes pequeños.
- Opciones de despliegue: `timm` con PyTorch (vía recomendada), exportación a ONNX/TorchScript, integración en micro-sam; no se documenta soporte de llama.cpp/Ollama (no aplica a visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1aurent/samvit_large_patch16_1024.pathosam` | 308,3 M | 1024 x 1024 | Histopatología (núcleos) | MIT | Hugging Face (timm) |
| SAM ViT-L/16 original (SA-1B) | ~308 M (encoder) | 1024 x 1024 | Imágenes naturales | Apache 2.0 | Meta / Hugging Face |
| micro-sam `vit_l_histopathology` | ~308 M (encoder) | 1024 x 1024 | Histopatología | MIT | Hugging Face (micro-sam) |
| Otros backbones de patología (p. ej. UNI, Virchow) | no disponible | no disponible | Histopatología | no disponible | Hugging Face |

La comparación cuantitativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo incluye el encoder de imagen: no genera máscaras por sí mismo; requiere prompt encoder y mask decoder externos para segmentación completa.
- El preprocesamiento de timm no es bit-exacto respecto a SAM; para reproducir el comportamiento original hay que aplicar resize-longest-side más zero-pad manualmente.
- Modelo especializado en histopatología: su rendimiento fuera de ese dominio (imágenes naturales, otras modalidades médicas) no está garantizado.
- Riesgo de sesgo ligado a los datos de entrenamiento: la distribución de tinciones, tejidos y escáneres del dataset PathoSAM puede no representar otros entornos clínicos.
- No apto para uso clínico directo sin validación externa; es una herramienta de investigación.
- Sin capacidades de texto, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Licencia MIT permisiva para uso comercial, pero conviene revisar las condiciones de los datos y checkpoints base (SAM, micro-sam) de los que deriva.
- No se han publicado métricas de benchmarks ni estimaciones de latencia en la información disponible, lo que dificulta comparaciones objetivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1aurent/samvit_large_patch16_1024.pathosam
- Paper "Segment Anything for Histopathology" (MIDL 2025): https://arxiv.org/abs/2502.00408
- Repositorio PathoSAM: https://github.com/computational-cell-analytics/patho-sam
- Licencia del proyecto PathoSAM: https://github.com/computational-cell-analytics/patho-sam/blob/main/LICENSE
- Imagen de ejemplo (HistoSSLscaling): https://github.com/owkin/HistoSSLscaling/raw/main/assets/example.tif
- Documentación de timm: https://github.com/huggingface/pytorch-image-models
- micro-sam: https://github.com/computational-cell-analytics/micro-sam
