# fastforks/efficientformer-l1-snap-dist-in1k-fp16

## Resumen

`efficientformer-l1-snap-dist-in1k-fp16` es una conversión a float16 del checkpoint `timm/efficientformer_l1.snap_dist_in1k`, un EfficientFormer-L1 entrenado para clasificación de imágenes en ImageNet-1k y distribuido por la librería `timm`. Lo publica el proyecto fastforks, que aplica un pipeline determinista de conversión numérica: pliega 33 capas BatchNorm dentro de las capas precedentes y convierte a float16 únicamente los tensores donde la pérdida de precisión es despreciable, sin reentrenar nada.

Su relevancia es práctica más que algorítmica: el archivo pasa de 49,3 MB (49 335 032 bytes) a 35,9 MB (35 943 928 bytes), lo que reduce el peso en disco y la transferencia PCIe durante la carga para modelos de visión en edge, móvil o servidores con presupuesto de VRAM ajustado. Al ser un derivado de un backbone de `timm` con arquitectura EfficientFormer-L1, mantiene la interfaz de clasificación estándar (1000 clases de ImageNet-1k) y la licencia Apache-2.0 del original.

No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto en tokens y no soporta idiomas ni tool calling. Es un clasificador de imágenes con 10,2 millones de parámetros aproximados (el dato exacto no se detalla en la ficha del autor) cuya única función es asignar una etiqueta de ImageNet-1k a una imagen de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer-L1 (vision transformer con token mixer de atención y capas de reducción de dimensión, diseño de latencia optimizada para dispositivos) |
| Parametros totales | No disponible en la informacion proporcionada (EfficientFormer-L1 corresponde a la variante ligera de la familia; el autor no publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: es un clasificador de imágenes, no un modelo de lenguaje |
| Tipos de cuantizacion | Float16 (22 de 115 tensores en float16, el resto en float32); 33 capas BatchNorm plegadas y eliminadas; sin cuantizacion entera (INT8/INT4) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo `efficientformer-l1-snap-dist-in1k-fp16.safetensors`, 35,9 MB) |

## Arquitectura y entrenamiento

EfficientFormer-L1 es una red de visión de la familia EfficientFormer, diseñada para reducir la latencia de inferencia mediante un esquema de token mixer que combina autoatención en las etapas finales con operaciones locales y de proyección en las etapas iniciales, además de capas de reducción de tokens entre etapas y convoluciones 1x1 en los bloques MLP. La variante L1 es la más pequeña de la familia. El checkpoint base es `timm/efficientformer_l1.snap_dist_in1k`, publicado por `timm` y entrenado sobre ImageNet-1k con la receta `snap_dist_in1k` (destilación de Snapdist sobre ImageNet-1k).

La conversión de fastforks no implica reentrenamiento: todos los pesos son la versión cuantizada del checkpoint original. El proceso pliega 33 capas BatchNorm en la capa precedente en float32, elimina sus tensores y los registra en la metadena `fastforks_folded_bn`. Después convierte a float16 solo los tensores seguros (22 de 115 tensores en coma flotante), dejando en float32 las estadísticas de normalización, los embeddings de posición y de token, los tensores 0-D y 1-D y las matrices que float16 alteraría de forma perceptible (|x| > 65504 o error relativo > 1e-3), incluidos los `mlp.fc2` de todas las etapas y `stages.3.blocks.4.token_mixer.`. Los nombres de clave, las formas y los tensores enteros no cambian. El autor verifica que, cargando con fastforks en CUDA, el resultado es byte a byte idéntico a convertir el float32 original, en modo `portable` y `kernels` (comprobado en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130 y fastforks 0.5.1).

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k (pipeline de clasificación de imagen en la familia `timm`).
- Extracción de features de imagen (backbone) reutilizable para tareas de visión descendentes.
- Inferencia en float16 en CUDA, con menor huella de memoria y de archivo que el original en float32.
- Soporte de ejecución en CPU: al ser un safetensors estándar, `load_state_dict` castea los tensores float16 al dtype del modelo.
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni multimodalidad más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles o de borde: con 35,9 MB de pesos en float16 y un diseño orientado a latencia en dispositivos, puede integrarse en apps de etiquetado automático de fotos o filtrado de contenido sin depender de la nube.
- Pre-verificación en pipelines de datos: usar el modelo como clasificador rápido para etiquetar o descartar imágenes antes de pasarlas a un modelo más grande, aprovechando el bajo coste de inferencia y la carga rápida.
- Extracción de features para tareas descendentes: congelar el backbone y entrenar una cabeza de clasificación para un dominio concreto (detección de defectos, clasificación de productos) sin volver a entrenar la base.
- Servicio de clasificación en producción con vLLM o TGI no aplica; en su lugar se desplegaría con TorchServe, Triton o un endpoint FastAPI sobre `timm`/`torch`, donde el menor tamaño de archivo acelera el arranque en contenedores.
- Filtrado de datasets de entrenamiento: clasificar automáticamente imágenes de un corpus para detectar clases no deseadas o etiquetas inconsistentes antes de entrenar otros modelos.
- Benchmark o comparación de cuantizaciones: usar este checkpoint como referencia float16 frente al original float32 para medir el impacto de la conversión en precisión y latencia.
- Prototipado de sistemas de visión en entornos con VRAM limitada: cabe en cualquier GPU de consumo, incluidas tarjetas con 4 GB o menos, lo que permite pruebas locales sin provisionar hardware dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta la verificación de equivalencia numérica del archivo convertido respecto al float32 original, sin métricas de precisión (top-1/top-5) ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de decenas de megabytes para los pesos (35,9 MB en float16, con los tensores conservados en float32) más el espacio de activaciones, que depende del tamaño de entrada; el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquiera con soporte CUDA; el autor verificó la conversión en una NVIDIA GeForce RTX 5060 Ti. Funciona también en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta actual (RTX 3060, 4060, 4090, etc.) y en muchas integradas.
- Opciones de despliegue: carga directa con `timm` y PyTorch (`torch.load`/`safetensors`), fastforks para la ruta optimizada en CUDA, o servidores de inferencia de visión como TorchServe o Triton. No aplica `llama.cpp`, Ollama ni cuantización GGUF, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| efficientformer-l1-snap-dist-in1k-fp16 (este) | No disponible | Imagen, 1000 clases | Apache-2.0 | Hugging Face (fastforks) | Checkpoint convertido a float16, sin reentrenar |
| timm/efficientformer_l1.snap_dist_in1k | No disponible | Imagen, 1000 clases | Apache-2.0 | Hugging Face (timm) | Original en float32, 49,3 MB |
| Otras variantes EfficientFormer (L2, L3, L7) | No disponible | Imagen, 1000 clases | Apache-2.0 | Hugging Face (timm) | Misma familia, distinto tamaño y coste |
| Otros backbones de visión de `timm` (por ejemplo ViT-Small, DeiT-Small, MobileNetV3) | No disponible | Imagen, 1000 clases | Apache-2.0 / varias | Hugging Face (timm) | No hay comparativa numérica publicada en la información disponible |

Los parámetros exactos y los rendimientos comparados no están publicados en la información proporcionada; la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Solo clasifica imágenes en las 1000 clases de ImageNet-1k; no describe escenas ni responde preguntas, y su utilidad fuera de ese espacio de etiquetas exige reentrenamiento de la cabeza.
- Riesgo de errores de clasificación inherente a un modelo ligero entrenado con destilación; no hay métricas publicadas que permitan estimar la precisión tras la conversión a float16.
- La conversión a float16 vacía las BatchNorm originales: si se carga el archivo sin fastforks, deben reemplazarse por `torch.nn.Identity()` o los resultados serán incorrectos (una BatchNorm inicializada por defecto divide por sqrt(1+eps)).
- Los tensores mantenidos en float32 deben cargarse en float32; forzar toda la red a float16 sin el pipeline de fastforks puede alterar los resultados en los `mlp.fc2` y en `stages.3.blocks.4.token_mixer.`.
- Licencia Apache-2.0: permite uso comercial con atribución; los derechos de autor siguen siendo de los autores del modelo original, y la conversión float16 es obra de los mantenedores de fastforks.
- El usuario queda advertido de que fastforks no está afiliado a los autores originales.
- No hay información sobre sesgos del dataset ni sobre robustez frente a dominios fuera de distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/efficientformer-l1-snap-dist-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k
- Revisión concreta del modelo base usada en la conversión: https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k/tree/8738a58190800aaf5995f453b05f643df453a565
- Herramienta fastforks: https://github.com/kleinicke/fastforks
- Script de conversión incluido en el repositorio: `convert_fp16.py` (dentro del repo de Hugging Face)
