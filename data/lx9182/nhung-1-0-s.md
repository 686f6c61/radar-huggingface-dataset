# lx9182/nhung-1.0-s

## Resumen

Nhung-1.0-S es un backbone de Vision Transformer compacto de 21,89 millones de parámetros, desarrollado por el usuario lx9182 y publicado bajo licencia MIT. Está entrenado desde cero mediante un objetivo de aprendizaje autosupervisado dual que combina I-JEPA (arquitectura predictiva de representaciones conjuntas), MAE (autoencoder enmascarado con profundidad dividida) y regularización de varianza-covarianza para evitar el colapso de representaciones. Su propósito es la extracción de características de imagen y la clasificación de imágenes.

El modelo se entrenó exclusivamente con ImageNet-100 (126.000 imágenes sin etiquetas) en una única GPU NVIDIA L4, lo que lo convierte en un ejemplo de entrenamiento autosupervisado de bajo coste. A pesar de usar 10 veces menos datos que alternativas como ConvNeXt V2 Tiny de Meta, reporta una precisión k-NN Top-1 del 59,12 % frente al 30,44 % de este último, y supera a ViT-Small DINO en fine-tuning low-shot del 10 % (73,24 % frente a 62,78 %). Su relevancia actual reside en demostrar que arquitecturas ViT modernas con RoPE 2D, register tokens y SwiGLU pueden entrenarse de forma eficiente en presupuestos reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con I-JEPA + MAE de profundidad dividida |
| Parametros totales | 21.893.424 (21,89 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 3×224×224, 196 parches de 16×16) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización estándar de PyTorch) |
| Idiomas soportados | Inglés (etiqueta de idioma del Hub; el modelo procesa imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura ViT de 12 bloques con mejoras sobre el ViT-Small estándar: un stem de micro-convolución intra-parche de 3 capas aislado dentro de cada parche de 16×16 (sin fuga entre parches bajo enmascaramiento), codificación posicional 2D RoPE, 4 register tokens aprendibles para suprimir artefactos de fondo, Pre-RMSNorm con QK-Norm, atención con PyTorch SDPA (FlashAttention), FFN SwiGLU con dimensión oculta 1024 y LayerScale con inicialización 10⁻⁴. El entrenamiento combina tres pérdidas: L_JEPA (Smooth L1 latente con predictor de 6 capas y encoder objetivo EMA con stop-gradient), L_MAE (MSE de píxeles normalizados con decodificador ligero de 2 capas, peso λ_mae decae de 0,50 a 0,00 al 60 % de las épocas) y L_VarCov (regularización de varianza-covarianza con peso 0,02). Se entrenó 300 épocas sobre ImageNet-100 (126K imágenes) en una GPU L4, con ~125 unidades de cómputo de Google Colab.

## Capacidades

- Extracción de características de imagen mediante `AutoModel` y pipeline `image-feature-extraction`.
- Clasificación de imágenes mediante `AutoModelForImageClassification`.
- Aprendizaje autosupervisado: representaciones útiles en evaluación congelada (k-NN) y fine-tuning end-to-end.
- Soporte de resolución dinámica gracias a RoPE 2D (no limitado a 224×224 en evaluación).
- Compatibilidad con la API estándar de `transformers` (`AutoImageProcessor`, `trust_remote_code=True`).
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales más allá de visión.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede fine-tunearse con pocas etiquetas (low-shot) y desplegarse como clasificador ligero de 21,89 M de parámetros, adecuado para entornos con recursos limitados.
- Búsqueda visual por similitud: usar las características extraídas por el encoder como embeddings para recuperación de imágenes en bases de datos, aprovechando la evaluación k-NN reportada (59,12 % Top-1 en ImageNet-100).
- Preentrenamiento como backbone para tareas downstream: servir de inicialización para segmentación, detección o clasificación en dominios específicos con presupuestos de datos reducidos.
- Prototipado en investigación de SSL: referencia reproducible de entrenamiento I-JEPA + MAE en una sola GPU L4, útil para estudiar objetivos autosupervisados.
- Filtrado y moderación de contenido visual: clasificador ligero para cribar imágenes en pipelines de moderación con latencia baja (930,7 imgs/s en L4 según el autor).
- Sistemas de visión embebidos o edge: el tamaño reducido (0,2 GB de repo) y la inferencia rápida lo hacen viable en GPUs consumer o dispositivos con VRAM limitada.

## Benchmarks y rendimiento

| Metrica | Nhung-1.0-S | ConvNeXt V2 Tiny (fcmae) | ViT-Small DINO |
|---|---|---|---|
| Parametros | 21,89 M | No disponible | No disponible |
| Full k-NN Top-1 (ImageNet-100) | 59,12 % | 30,44 % | No disponible |
| Fine-tune low-shot 10 % Top-1 | 73,24 % | No disponible | 62,78 % |
| Throughput en L4 | 930,7 imgs/s | 525,0 imgs/s | No disponible |

El autor también compara el throughput con Swin-Tiny (805,1 imgs/s) en L4. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (21,89 M de parámetros ≈ 88 MB de pesos) más activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA L4 (referencia del autor), RTX 4090, RTX 3090, A100, H100; también viable en GPUs de gama baja.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` con PyTorch (SDPA/FlashAttention), exportación a ONNX o TorchScript; no se menciona soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de visión de este tipo).
- Latencia y throughput: 930,7 imgs/s en NVIDIA L4 según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nhung-1.0-S | 21,89 M | 224×224 (RoPE 2D dinámico) | k-NN 59,12 %, low-shot 73,24 % | MIT | Hugging Face |
| ConvNeXt V2 Tiny (fcmae) | No disponible | 224×224 | k-NN 30,44 % | No disponible | Hugging Face (Meta) |
| ViT-Small DINO | No disponible | 224×224 | low-shot 62,78 % | No disponible | Hugging Face |
| Swin-Tiny | No disponible | 224×224 | Throughput 805,1 imgs/s en L4 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo con 126.000 imágenes de ImageNet-100 sin etiquetas; la generalización a dominios muy distintos (médico, satelital, etc.) no está validada.
- Riesgo de sesgos heredados del dataset ImageNet-100 (clases y distribución limitadas).
- No es un modelo generativo ni multimodal: no produce texto ni responde a instrucciones.
- El uso de `trust_remote_code=True` implica ejecutar código personalizado del autor; revisar el código antes de desplegar en producción.
- Licencia MIT permite uso comercial, pero el modelo no incluye garantías ni soporte.
- El autor reporta métricas propias sin validación independiente; los resultados deben tratarse con cautela.
- No hay información sobre cuantización ni despliegue optimizado más allá de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/lx9182/nhung-1.0-s
- Dataset: https://huggingface.co/datasets/clane9/imagenet-100
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
