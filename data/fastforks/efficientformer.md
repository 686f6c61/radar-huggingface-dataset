# fastforks/efficientformer

## Resumen

EfficientFormer es una familia de clasificadores de imágenes propuesta por Li et al. (Snap Research, 2022) que combina bloques de pooling sobre mapas de características con bloques transformer sobre tokens. El repositorio `fastforks/efficientformer` no contiene pesos: es una model card que documenta cómo descargar los pesos originales publicados por el equipo de `timm` en Hugging Face y verificarlos mediante SHA-256.

La relevancia de esta ficha radica en que el repositorio actúa como capa de integración dentro del ecosistema `fastforks`, una librería con backend `portable` y backend `kernels` (CUDA) que acelera la inferencia de modelos de visión. Se ofrecen tres variantes de la familia (L1, L3 y L7) entrenadas sobre ImageNet-1k, con licencia Apache-2.0 y uso comercial permitido.

El modelo resuelve clasificación de imágenes RGB de tamaño fijo 224x224, devolviendo logits sobre las 1000 clases de ImageNet-1k. Es una opción ligera para tareas de clasificación en producción, con un consumo de memoria muy bajo (desde 0,1 GiB en la variante L1) y latencias en el rango de milisegundos en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques de pooling sobre mapas de características + bloques transformer sobre tokens (EfficientFormer, Li et al. 2022) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión; entrada fija 224x224) |
| Tipos de cuantizacion | fp32 y fp16 documentados; no se detallan otras cuantizaciones |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 (código y pesos de las tres variantes) |
| Formato de pesos | safetensors (pesos originales alojados en repos de `timm`) |

## Arquitectura y entrenamiento

EfficientFormer es una arquitectura híbrida de visión que procesa la imagen mediante etapas de pooling sobre mapas de características y, posteriormente, aplica bloques transformer sobre los tokens resultantes. Esta combinación busca reducir el coste computacional de la atención manteniendo la capacidad de modelado global de los transformers. El repositorio documenta tres variantes: `efficientformer_l1.snap_dist_in1k`, `efficientformer_l3.snap_dist_in1k` y `efficientformer_l7.snap_dist_in1k`, con tamaños crecientes y coste de inferencia proporcional.

El entrenamiento se realizó sobre ImageNet-1k (ILSVRC 2012, clasificación). La nomenclatura `snap_dist_in1k` indica pesos destilados por Snap Research sobre ImageNet-1k. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset más allá de ImageNet-1k, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a clasificación de imágenes). La innovación destacable es la propia arquitectura híbrida pooling+transformer, pensada para eficiencia en dispositivos con recursos limitados.

## Capacidades

- Clasificación de imágenes RGB de tamaño fijo 224x224 (redimensionado con lado corto 235 y recorte central).
- Salida de logits sobre las 1000 clases de ImageNet-1k.
- Tres variantes con distinto equilibrio precisión/coste: L1, L3 y L7.
- Ejecución en backend `portable` (fp16/fp32) y backend `kernels` (CUDA) con aceleración documentada.
- Compatibilidad con `torch.compile` y TensorRT (fp16) para reducir latencia.
- Exportación a ONNX y construcción de motores TensorRT documentada.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imágenes, no un modelo generativo).

## Casos de uso

- Moderación de contenido visual: clasificar imágenes entrantes en las 1000 clases de ImageNet-1k para filtrar categorías sensibles antes de su publicación, con latencias de 0,7–2 ms por imagen en el backend `kernels` sobre RTX 5060 Ti.
- Etiquetado automático de catálogos de producto: usar los logits de ImageNet-1k como señal débil para preetiquetar imágenes y reducir el trabajo manual de anotación, aprovechando el bajo consumo de memoria (0,1–0,3 GiB).
- Preprocesado en pipelines de visión mayores: emplear EfficientFormer como extractor/clasificador rápido en la primera etapa de un pipeline (detección, segmentación) para descartar o priorizar imágenes.
- Clasificación en dispositivos de borde con GPU de consumo: la variante L1 cabe holgadamente en GPUs consumer y permite procesar lotes grandes con fp16, adecuada para cámaras inteligentes o sistemas embebidos con GPU.
- Evaluación comparativa de backends: usar el repositorio como banco de pruebas para medir `portable` frente a `kernels`, `torch.compile` y TensorRT en un mismo checkpoint, gracias a las tablas de latencia y memoria publicadas.
- Servicio de clasificación de baja latencia: desplegar la variante L7 con TensorRT fp16 (1,40 ms por imagen) para APIs de clasificación que requieran throughput alto y memoria contenida (menos de 500 MiB).
- Filtrado previo en datasets de investigación: clasificar grandes volúmenes de imágenes para balancear o depurar conjuntos de datos antes de entrenar otros modelos.

## Benchmarks y rendimiento

Precisión sobre ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 en %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `efficientformer_l1.snap_dist_in1k` | 81,14 / 95,22 | 81,16 / 95,24 | 81,14 / 95,12 | 81,14 / 95,14 | 81,12 / 95,12 |
| `efficientformer_l3.snap_dist_in1k` | 83,12 / 96,32 | no disponible | no disponible | no disponible | no disponible |
| `efficientformer_l7.snap_dist_in1k` | no disponible | no disponible | no disponible | no disponible | no disponible |

Latencia y memoria (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Variante | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| L1 | 4,87 | 6,40 | 3,72 | 0,704 | 6,9x | 93 / 104 |
| L3 | 8,39 | 11,0 | 6,37 | 1,21 | 6,9x | 161 / 216 |
| L7 | 12,3 | 15,9 | 9,65 | 2,04 | 6,0x | 300 / 324 |

Con `torch.compile` y TensorRT fp16 (variante L1): 1,69 ms y 0,335 ms respectivamente. El resto de datos de latencia, memoria y tiempos de compilación están disponibles en la model card y en el documento de benchmarks del repositorio.

## Requisitos de hardware

- VRAM estimada: 0,1 GiB (L1), 0,2 GiB (L3) y 0,3 GiB (L7) en fp16 con backend `portable`; hasta ~0,5 GiB en L7 con TensorRT (motor + torch).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; los benchmarks se realizaron en RTX 5060 Ti 16 GB (sm_120). Para TensorRT se recomienda una GPU con soporte de la versión de TensorRT instalada.
- Cabe en GPU de consumo: sí, las tres variantes caben en cualquier GPU consumer moderna (incluso con 4 GB de VRAM).
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (CUDA), `torch.compile`, exportación ONNX y TensorRT.
- Latencia y throughput: 0,704 ms (L1), 1,21 ms (L3) y 2,04 ms (L7) por imagen con backend `kernels`; con TensorRT fp16, 0,335 ms (L1), 0,750 ms (L3) y 1,40 ms (L7). El throughput escala de forma aproximadamente lineal con el tamaño de lote, aunque no se publican cifras de lote en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientFormer L1 (este repo) | no disponible | 224x224 | 81,14 % | Apache-2.0 | Pesos en `timm`, card en `fastforks` |
| EfficientFormer L3 (este repo) | no disponible | 224x224 | 83,12 % | Apache-2.0 | Pesos en `timm`, card en `fastforks` |
| EfficientFormer L7 (este repo) | no disponible | 224x224 | no disponible | Apache-2.0 | Pesos en `timm`, card en `fastforks` |
| Otros clasificadores de la familia EfficientNet / ViT | no disponible | 224x224 | no disponible | varía | no disponible |

No se dispone en la información proporcionada de datos de modelos alternativos comparables (parámetros, precisión y latencia) para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio no aloja pesos: es solo una model card; la descarga y verificación de pesos depende de enlaces externos a `timm` y de la comprobación SHA-256.
- Entrada fija 224x224: no admite resoluciones arbitrarias sin redimensionado y recorte central, lo que puede degradar la precisión en imágenes con relaciones de aspecto extremas.
- Clasificación limitada a las 1000 clases de ImageNet-1k; no cubre categorías fuera de ese vocabulario.
- No es un modelo generativo: no soporta texto, tool calling, agentes ni razonamiento multi-paso.
- Riesgo de sesgo heredado de ImageNet-1k (desequilibrios de clase, sesgos culturales y de representación).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Licencia Apache-2.0 permite uso comercial según la model card; el autor advierte que las cadenas de licencia del código original se registran tal cual y deben revisarse antes de cualquier otro uso.
- Tier experimental: la integración en `fastforks` se marca como experimental, por lo que conviene validar en producción antes de adoptarla.
- Los benchmarks se realizaron en una única GPU (RTX 5060 Ti 16 GB); el rendimiento en otros hardware puede diferir.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/efficientformer
- Repositorio de código `fastforks`: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Pesos L1: https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k
- Pesos L3: https://huggingface.co/timm/efficientformer_l3.snap_dist_in1k
- Pesos L7: https://huggingface.co/timm/efficientformer_l7.snap_dist_in1k
- Código original (pytorch-image-models, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Documento de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/efficientformer/card.toml
- Evidencia de licencia (README de L1): https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k/blob/8738a58190800aaf5995f453b05f643df453a565/README.md
