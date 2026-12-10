# fastforks/swin

## Resumen

Swin Transformer es una arquitectura de vision por computador presentada por Liu et al. en 2021 que introduce atención de ventana desplazada (*shifted-window attention*) organizada en una jerarquía de cuatro etapas. Este repositorio concreto, `fastforks/swin`, no contiene pesos: es una model card que documenta la integración del checkpoint `swin_base_patch4_window7_224.ms_in22k_ft_in1k` dentro del framework fastforks, que descarga los pesos originales del autor desde Hugging Face y los verifica mediante SHA-256.

El modelo resuelve clasificación de imágenes sobre las 1000 clases de ImageNet-1k. Se trata de un transformer jerárquico con parches de 4x4 y ventanas de atención de 7x7, preentrenado en ImageNet-21k/22k y afinado posteriormente en ImageNet-1k, con resolución de entrada fija de 224x224 píxeles y salida de logits.

La relevancia de este repositorio es fundamentalmente de ingeniería: fastforks proporciona dos backends (portable y kernels CUDA propios) que aceleran la inferencia hasta 6,9x respecto al código original en fp32, con paridad numérica verificada frente a la implementación de referencia. Está pensado para desarrolladores que necesitan desplegar clasificación de imágenes con latencias de milisegundos en GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (transformer jerárquico con shifted-window attention, 4 etapas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión; entrada fija 224x224) |
| Tipos de cuantizacion | fp32, fp16 (portable y kernels); TensorRT fp16 |
| Idiomas soportados | no aplica (clasificación de imágenes, sin componente textual) |
| Licencia | MIT (pesos); Apache-2.0 (código original) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Swin Transformer organiza la imagen en parches de 4x4 y aplica atención dentro de ventanas locales de 7x7, desplazando la ventana entre bloques para permitir comunicación entre regiones vecinas. La red se estructura en cuatro etapas con resolución espacial decreciente y número de canales creciente, lo que produce representaciones jerárquicas similares a las de una CNN pero con atención global efectiva a través de las ventanas desplazadas. El checkpoint concreto es la variante *base* con parche 4, ventana 7 y entrada 224.

El entrenamiento reportado en la model card cubre ImageNet-21k / ImageNet-22k (release completa de otoño de 2011) como preentrenamiento y ImageNet-1k (ILSVRC 2012) como afinado. No se detallan en la información proporcionada el número exacto de tokens/imágenes vistas, la composición del dataset ni si hubo RLHF o DPO (no aplicable en clasificación). La innovación técnica destacable en este repositorio no está en el modelo sino en la integración: kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la inferencia y verificación de paridad numérica frente al código original (max |diff| <= 0.002 en CPU fp32; mean |diff| <= 0.02 y p99 <= 0.08 en GPU fp16).

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, con salida de logits y utilidad `top(k)` para obtener las k clases más probables.
- Entrada RGB única de tamaño fijo 224x224 (redimensionado con lado corto 248 y recorte central).
- Inferencia en fp32 y fp16, con backend *portable* (PyTorch) y backend *kernels* (CUDA propio).
- Compatibilidad con `torch.compile` y exportación a TensorRT / ONNX para despliegue de baja latencia.
- Verificación de integridad de pesos mediante SHA-256 contra el checkpoint del autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo *thinking*, visión generativa, audio ni generación de texto.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet para filtrar contenido no deseado en plataformas, con latencia de 1,48 ms por imagen vía TensorRT en RTX 5060 Ti.
- Etiquetado automático de catálogos de producto: preclasificar fotografías de e-commerce en categorías amplias antes de un paso de clasificación fina o de un humano en el bucle.
- Preprocesado en pipelines de visión: usar los logits como embedding/feature de entrada para modelos posteriores (detección, segmentación, re-ranking) gracias a la jerarquía de cuatro etapas.
- Control de calidad en manufactura: clasificar imágenes de piezas o productos en una línea de inspección, desplegando el backend *kernels* para throughput alto en GPU consumer.
- Investigación y docencia: referencia reproducible de Swin Transformer con paridad numérica verificada frente al código original, útil para experimentos de destilación o *benchmarking* de kernels.
- Clasificación en el borde con GPU modesta: el modelo cabe en 0,2 GiB de memoria pico en fp16, por lo que puede ejecutarse en tarjetas de 8 GB o menos para tareas de clasificación en tiempo real.
- Servicio de inferencia por lotes: integración en vLLM/TGI no aplica; en su lugar, servir con TensorRT o el backend *kernels* de fastforks detrás de un microservicio FastAPI.

## Benchmarks y rendimiento

Datos medidos en RTX 5060 Ti 16 GB (sm_120), torch 2.14.1+cu130, fastforks 939adfe8, 2026-11-06.

| Metrica | Original fp32 | Original fp16 | Portable | Kernels | TensorRT fp16 |
|---|---|---|---|---|---|
| Latencia (ms), 224x224 | 15,0 | 19,1 | 10,8 | 2,16 | 1,48 |
| Memoria pico asignada (MiB) | 538 | no disponible | 211 | 218 | 404 (engine + torch) |
| Memoria pico reservada (MiB) | 550 | no disponible | 230 | 238 | 432 |
| Carga (s) | 2,71 | no disponible | 2,03 | 2,28 | no disponible |
| Primera llamada (s) | 0,41 | no disponible | 0,14 | 0,09 | no disponible |

Precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| swin_base_patch4_window7_224.ms_in22k_ft_in1k | 86,28 / 97,82 | 86,30 / 97,82 | 86,24 / 97,86 | 86,20 / 97,86 | 86,24 / 97,86 |

Aceleración del backend *kernels*: 6,9x frente al original fp32 y 5,0x frente al portable. `torch.compile` alcanza 4,19 ms (26,9 s de compilación en frío) y TensorRT 1,48 ms (64,2 s de build de ONNX + engine).

## Requisitos de hardware

- VRAM estimada: 0,2 GiB de memoria pico asignada en fp16 (portable/kernels); 0,4 GiB con TensorRT (engine + torch). En fp32, 0,54 GiB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; los benchmarks se realizaron en RTX 5060 Ti 16 GB (sm_120). Para el backend *kernels* se requiere un kernel precompilado para la arquitectura de la GPU, descargado desde `fastforks/kernels` en el primer uso.
- Cabe holgadamente en GPU consumer: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, etc.
- Opciones de despliegue: fastforks (backend portable o kernels), PyTorch nativo, `torch.compile`, TensorRT y ONNX Runtime.
- Latencia y throughput: 1,48 ms/imagen con TensorRT fp16 en RTX 5060 Ti; 2,16 ms con kernels; 10,8 ms con portable. El backend *kernels* no hace *fallback* silencioso: lanza `BackendUnavailableError` si no hay kernel para la arquitectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swin Base (este repo) | no disponible | 224x224 fija | 86,28 % (fp32, medido) | MIT (pesos), Apache-2.0 (código) | Hugging Face (timm), fastforks |
| ViT Base patch16 224 (timm) | no disponible en la informacion | 224x224 fija | no disponible | Apache-2.0 | Hugging Face (timm) |
| ConvNeXt Base 224 (timm) | no disponible en la informacion | 224x224 fija | no disponible | MIT | Hugging Face (timm) |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos alternativos, por lo que la comparación cuantitativa de precisión y latencia queda limitada a los datos del propio Swin Base.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la model card solo documenta la integración; los pesos se descargan del repositorio del autor (`timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k`) y se verifican por SHA-256.
- Entrada fija de 224x224: no admite resoluciones variables sin redimensionado/recorte, lo que puede degradar la precisión en imágenes con objetos pequeños o relaciones de aspecto extremas.
- Clasificación limitada a las 1000 clases de ImageNet-1k; no cubre categorías fuera de ese vocabulario ni tareas de detección o segmentación.
- Riesgo de sesgo heredado del dataset ImageNet (ILSVRC 2012), con posibles desequilibrios demográficos y de representación de categorías.
- Riesgo de alucinación de clase: el modelo siempre devuelve una distribución sobre 1000 clases, incluso para imágenes fuera de dominio; conviene aplicar umbrales de confianza o detección de out-of-distribution.
- El backend *kernels* exige driver NVIDIA reciente y kernel precompilado para la arquitectura de GPU; si no está disponible, falla explícitamente en lugar de degradar a portable.
- La licencia MIT se aplica a los pesos según la evidencia enlazada; el código original es Apache-2.0. La model card advierte que es un paquete de investigación y recomienda revisar las cadenas de licencia antes de otros usos.
- Sin soporte multilingüe, tool calling ni agentes: no es adecuado para tareas conversacionales o de razonamiento textual.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/swin
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Pesos del autor: https://huggingface.co/timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k
- Código original (timm): https://github.com/huggingface/pytorch-image-models
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definición de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/swin/card.toml
