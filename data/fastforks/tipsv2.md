# fastforks/tipsv2

## Resumen

TIPSv2 es una familia de codificadores de imagen basados en Vision Transformer (ViT) con tamaño de parche 14, desarrollada por Google DeepMind y presentada en CVPR 2026. El modelo se entrena mediante preentrenamiento texto-imagen con alineamiento parche-texto, lo que le permite producir tanto tokens densos por parche como dos tokens globales, y admite imágenes de cualquier resolución (tamaño nativo de 448 px).

El repositorio `fastforks/tipsv2` no aloja pesos: es una model card de integración que permite a la librería `fastforks` descargar los pesos originales de Google (`google/tipsv2-b14` y `google/tipsv2-l14`) y verificarlos mediante SHA-256. Ofrece dos variantes, B/14 y L/14, con licencia Apache-2.0 y uso comercial permitido.

Su relevancia radica en que proporciona una extracción de características de imagen rápida y verificable, con backends «portable» y «kernels» que aceleran la inferencia entre 1,6x y 5,0x respecto al código original, además de soporte para imágenes de gran resolución (probado hasta 3000x4000 px) en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con patch 14, preentrenamiento texto-imagen con alineamiento parche-texto |
| Parametros totales | no disponible (variantes B/14 y L/14; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; admite cualquier H x W >= 1, nativo 448 px) |
| Tipos de cuantizacion | no disponible (fp32 y fp16 en los benchmarks) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y código; uso comercial permitido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TIPSv2 emplea una arquitectura Vision Transformer con parches de 14 px, entrenada con preentrenamiento texto-imagen y una señal de alineamiento entre parches de la imagen y fragmentos de texto. La salida incluye `last_hidden_state` (tokens densos por parche), `pooler_output` (característica de imagen agregada) y `hidden_states`, además de dos tokens globales. El modelo acepta imágenes de cualquier tamaño H x W >= 1, que se redimensionan o rellenan internamente, con resolución nativa de 448 px.

Los datos de entrenamiento consisten en pares imagen-texto; ni el README del repositorio ni las model cards en las revisiones fijadas nombran el conjunto de datos concreto. No se documenta en la información disponible si hubo fases de RLHF o DPO (no aplica habitualmente a modelos de extracción de características). La innovación destacable es la combinación de tokens densos por parche con tokens globales, junto con las optimizaciones de implementación de `fastforks` (backend «kernels», `torch.compile`, TensorRT) que reducen latencia y memoria.

## Capacidades

- Extracción de características de imagen densas por parche y característica global agregada (`pooler_output`).
- Procesamiento de imágenes a cualquier resolución, sin recorte fijo obligatorio (probado hasta 3000x4000 px).
- Salidas múltiples: `last_hidden_state`, `pooler_output` y `hidden_states`.
- Dos variantes de tamaño: B/14 y L/14.
- Backends de ejecución: «portable» (PyTorch) y «kernels» (kernels optimizados de `fastforks/kernel-libs`).
- Compatible con `torch.compile` y TensorRT.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un codificador de imagen).
- No se describe modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: usar `pooler_output` como embedding global para indexar y recuperar imágenes similares mediante kNN o búsqueda vectorial, gracias a la buena precisión kNN en ImageNet-1k (63,48 % top-1 con L/14).
- Segmentación y clasificación densa: los tokens por parche (`last_hidden_state`) permiten alimentar cabezas de segmentación semántica o detección de objetos, ya que preservan información espacial a cualquier resolución.
- Moderación de contenido visual: extraer características de imágenes en pipelines de filtrado y entrenar clasificadores ligeros de contenido sensible sobre los embeddings.
- Indexación de catálogos de producto: generar embeddings de imágenes de producto en comercio electrónico para búsqueda visual y recomendación, con inferencia rápida (2,23 ms por imagen 224x224 en B/14 con backend portable).
- Análisis de imágenes de alta resolución: procesar fotografías de 12 MP (3000x4000) en GPU de consumo de 16 GB, con pico de memoria de 1,4 GiB (B/14) y 2,2 GiB (L/14), útil en inspección industrial o imágenes médicas.
- Extracción de características por lotes en producción: integrar el modelo en servicios de visión con TensorRT o `torch.compile` para reducir latencia (1,33 ms en B/14 a 224x224 con TensorRT).
- Investigación en visión multimodal: usar los tokens parche-texto alineados como backbone para tareas de grounding o recuperación texto-imagen.

## Benchmarks y rendimiento

Precisión en ImageNet-1k val (kNN top-1 %, k=20, 10000 imágenes etiquetadas / 5000 de test, crop central 224):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `tipsv2-b14` | 59,34 | 59,30 | 59,36 | 59,40 | 59,16 |
| `tipsv2-l14` | 63,48 | 63,44 | 63,42 | 63,42 | 63,42 |

Velocidad y memoria (224x224, RTX 5060 Ti 16 GB):

| Variante | Tiempo original fp32 | Original | Portable | Kernels | Memoria pico (MiB, portable) |
|---|---|---|---|---|---|
| `tipsv2-b14` | 7,03 ms | 7,21 ms | 2,23 ms | 1,41 ms | 235 / 268 |
| `tipsv2-l14` | 21,9 ms | 14,2 ms | 6,24 ms | 3,87 ms | 653 / 686 |

Aceleración de kernels frente al original: 5,0x (B/14) y 3,7x (L/14).

## Requisitos de hardware

- Memoria pico en inferencia: 175 MiB (B/14) y 593 MiB (L/14) con backend «kernels» a 224x224; hasta 1,4 GiB (B/14) y 2,2 GiB (L/14) en imágenes de 3000x4000.
- Cabe en GPU de consumo: probado en NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120).
- GPU recomendadas: RTX 5060 Ti 16 GB o superiores; para lotes grandes o imágenes de alta resolución se recomienda GPU con más memoria (no hay datos de A100/H100 en la información disponible).
- Opciones de despliegue: librería `fastforks` (backends «portable» y «kernels»), PyTorch con `torch.compile` y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de imagen).
- Latencia: 2,23 ms (B/14) y 6,24 ms (L/14) por imagen 224x224 en backend portable; 1,33 ms y 4,28 ms con TensorRT.
- Arranque: carga en 0,80-0,85 s (B/14) y 0,99-1,18 s (L/14); primera llamada en 0,02-0,07 s.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

| Modelo | Arquitectura | Parametros | Contexto/resolución | Precisión (ImageNet kNN) | Licencia |
|---|---|---|---|---|---|
| `tipsv2-b14` | ViT patch 14 | no disponible | cualquier tamaño (nativo 448 px) | 59,36 % | Apache-2.0 |
| `tipsv2-l14` | ViT patch 14 | no disponible | cualquier tamaño (nativo 448 px) | 63,42 % | Apache-2.0 |
| Alternativas (p. ej. CLIP/SigLIP ViT) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos; es necesario descargarlos de los repos de Google referenciados.
- Los datos de entrenamiento no están identificados en la model card ni en las model cards originales fijadas.
- El paquete de código original se describe como «research-use package»; conviene revisar las condiciones antes de usos distintos.
- Riesgo de alucinación no aplica directamente (no genera texto), pero los embeddings pueden heredar sesgos de los datos imagen-texto de entrenamiento (sesgos no documentados).
- Precisión limitada frente a clasificadores supervisados: la evaluación kNN marca 59-63 % top-1 en ImageNet-1k, inferior a modelos de clasificación específicos.
- La cuantización soportada no está documentada; solo se han probado fp32 y fp16.
- No hay información sobre soporte multilingüe ni sobre idiomas de las anotaciones de entrenamiento.
- Los benchmarks de velocidad se midieron en una única GPU (RTX 5060 Ti, sm_120); el rendimiento en otras arquitecturas puede variar.
- La variante `tipsv2-b14` con backend «kernels» muestra una precisión ligeramente inferior (59,16 % frente a 59,36 % en portable).

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/tipsv2
- Pesos originales B/14: https://huggingface.co/google/tipsv2-b14
- Pesos originales L/14: https://huggingface.co/google/tipsv2-l14
- Código de integración: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Código original Google DeepMind: https://github.com/google-deepmind/tips (commit `bf10a73`)
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia: https://huggingface.co/google/tipsv2-b14/blob/ed1e4dc6b74bf3935ae099e9d5eb30fa96528454/README.md
