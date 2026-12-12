# fastforks/efficientvit

## Resumen

EfficientViT es una familia de modelos de visión por computador para clasificación de imágenes presentada por Cai et al. en 2023 desde el MIT Han Lab. La arquitectura combina etapas basadas en MBConv con un mecanismo de atención lineal ReLU multi-escala (LiteMLA), lo que permite obtener una precisión competitiva con un coste computacional muy reducido en comparación con los transformers de visión convencionales, cuyo coste de atención crece de forma cuadrática con la resolución.

El repositorio `fastforks/efficientvit` no contiene pesos: es una model card que actúa como manifiesto para el paquete `fastforks`, una biblioteca de inferencia que descarga los pesos originales del autor desde `timm/efficientvit_b2.r288_in1k`, verifica su integridad mediante SHA-256 y ofrece dos backends de ejecución (`portable` y `kernels`). La variante incluida es `efficientvit_b2.r288_in1k`, entrenada sobre ImageNet-1k y con entrada fija de 288x288 píxeles.

Su relevancia práctica reside en el rendimiento en inferencia: con el backend `kernels` (kernels CUDA propios) alcanza aproximadamente 1,12 ms por imagen a 224x224 en una RTX 5060 Ti, frente a los 10,7 ms de la implementación original en fp32, manteniendo una precisión top-1 del 84,28 % en ImageNet-1k. Está pensado para despliegues de clasificación de imágenes de baja latencia y bajo consumo de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientViT (MBConv + atención lineal ReLU multi-escala, LiteMLA) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 288x288) |
| Tipos de cuantización | no disponible (soporta fp32 y fp16 en los backends `portable` y `kernels`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código y pesos de la variante) |
| Formato de pesos | safetensors (pesos originales en `timm/efficientvit_b2.r288_in1k`) |

## Arquitectura y entrenamiento

EfficientViT es una red neuronal convolucional híbrida que intercala etapas de MBConv con bloques de atención lineal multi-escala (LiteMLA). La atención lineal ReLU evita el coste cuadrático de la self-attention estándar, de modo que el modelo escala de forma lineal con la resolución de entrada, lo que resulta adecuado para imágenes de alta resolución y despliegues con requisitos estrictos de latencia. La variante `b2` usa una resolución de entrenamiento y evaluación de 288x288 (redimensionado del lado corto y recorte central).

El entrenamiento se realizó sobre ImageNet-1k (ILSVRC 2012, clasificación). La model card no detalla el número de tokens, la composición exacta del dataset, ni si hubo fases de ajuste fino con RLHF/DPO (no aplicable en clasificación). La innovación técnica destacable es el uso de atención lineal ReLU multi-escala en lugar de self-attention cuadrática, junto con la implementación de kernels CUDA específicos (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la inferencia en el backend `kernels` de fastforks.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, con salida de logits.
- Entrada de una única imagen RGB con resolución fija de 288x288 (redimensionado del lado corto a 288 y recorte central).
- Inferencia en fp32 y fp16 en los backends `portable` y `kernels`.
- Backend `kernels` con kernels CUDA propios para GPUs NVIDIA recientes (requiere driver reciente y binario precompilado para la arquitectura de GPU).
- Backend `portable` compatible con CPU (fp32) y GPU.
- Exportación a ONNX y TensorRT (según los datos de preparación de la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general ni audio: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes subidas por usuarios en las 1000 categorías de ImageNet para filtrar contenido no deseado en pipelines de subida, aprovechando la latencia de ~1 ms por imagen del backend `kernels`.
- Etiquetado automático de catálogos de producto: preclasificar imágenes de inventario en categorías amplias antes de un clasificador específico de dominio, reduciendo el coste del paso posterior.
- Filtrado previo en sistemas de visión: descartar imágenes irrelevantes (por ejemplo, sin objetos de interés) antes de invocar modelos más pesados, gracias al bajo consumo de memoria (~85-88 MiB pico en `portable`/`kernels`).
- Clasificación en tiempo real en vídeo: procesar fotogramas a 224x224 o 288x288 con el backend `kernels` para etiquetar escenas o detectar categorías de objetos a alta frecuencia.
- Prototipado e investigación en visión: usar `fastforks` para cargar el modelo con una API simple y comparar precisión y latencia frente a otras arquitecturas, con verificación de paridad frente al código original.
- Despliegue en GPUs de consumo: ejecutar el modelo en una RTX 5060 Ti 16 GB u otras GPUs consumer, con opciones de compilación (`torch.compile`, TensorRT) para reducir la latencia a 0,79 ms con TensorRT fp16.
- Servicio de clasificación de bajo coste: servir la clasificación como microservicio con el backend `portable` en CPU (fp32) o GPU (fp16), dado el reducido uso de memoria.

## Benchmarks y rendimiento

Precisión en ImageNet-1k (validación, 5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `efficientvit_b2.r288_in1k` | 84,28 / 96,64 | 84,26 / 96,64 | 84,22 / 96,64 | 84,26 / 96,62 | 84,28 / 96,60 |

Latencia y memoria (clasificación sintética, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Entrada | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico (MiB, asignada / reservada): original / portable / kernels |
|---|---|---|---|---|---|---|---|---|
| `efficientvit_b2.r288_in1k` | 224x224 | 10,7 ms | 14,7 ms | 12,9 ms | 1,12 ms | 9,5x | 11,5x | 173 / 194 · 85 / 144 · 88 / 170 |

Carga y primera llamada:

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `efficientvit_b2.r288_in1k` | 1,84 / 2,31 / 2,43 | 1,89 / 0,73 / 0,07 |

Compilación y TensorRT (224x224):

| Modelo | Portable | Compile | TensorRT fp16 | Kernels | Preparación compile (s) | Preparación ONNX + engine (s) | Memoria pico (MiB): portable / compile / kernels / TensorRT |
|---|---|---|---|---|---|---|---|
| `efficientvit_b2.r288_in1k` | 12,9 ms | 6,91 ms | 0,790 ms | 1,12 ms | 11,0 | 35,3 | 85 / 144 · 120 / 164 · 88 / 170 · 154 / 216 |

Paridad con el código original: CPU fp32 con diferencia máxima absoluta <= 0,002; GPU fp16 (portable y kernels) con diferencia media absoluta <= 0,05 y p99 <= 0,2 en los logits de salida.

## Requisitos de hardware

- VRAM estimada: muy baja; memoria pico asignada de 85 MiB (`portable`) y 88 MiB (`kernels`) a 224x224, y 0,1 GiB pico en la prueba a 288x288 en fp16.
- GPU recomendadas: cualquier GPU NVIDIA reciente; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120). El backend `kernels` requiere un binario precompilado para la arquitectura de la GPU y un driver NVIDIA reciente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con suficiente memoria (el modelo ocupa menos de 1 GiB en inferencia).
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), exportación a ONNX y TensorRT, y `torch.compile`. La model card no menciona vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput: 1,12 ms por imagen con `kernels` a 224x224; 0,790 ms con TensorRT fp16; 12,9 ms con `portable`; 6,91 ms con `torch.compile`. La primera llamada con `kernels` es de 0,07 s frente a 0,73 s en `portable` y 1,89 s en el original.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Entrada | Precisión ImageNet-1k top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EfficientViT b2 (esta ficha) | MBConv + atención lineal ReLU | no disponible | 288x288 fija | 84,28 % | Apache-2.0 | Pesos en `timm/efficientvit_b2.r288_in1k`, carga vía `fastforks` |
| EfficientViT (otras variantes b0-b3) | MBConv + atención lineal ReLU | no disponible | variable | no disponible | Apache-2.0 | Repositorio `timm` |
| Otros clasificadores de la familia ViT/CNN de `timm` | Transformer o CNN | no disponible | variable | no disponible | variable | `timm` |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos comparables, por lo que la comparativa cuantitativa concreta no está disponible.

## Limitaciones y advertencias

- El modelo es exclusivamente un clasificador de imágenes de ImageNet-1k; no genera texto, no razona y no soporta tool calling ni agentes.
- La entrada es fija a 288x288 (redimensionado del lado corto y recorte central); no admite resoluciones arbitrarias sin adaptación.
- El backend `portable` en fp16 a batch 1 está limitado por el lanzamiento de kernels: timm convierte q, k, v a fp32 y de vuelta en cada bloque LiteMLA, lo que hace que 224x224 tarde 12-13 ms frente a 10,7 ms del original fp32; el backend `kernels` reduce esto a 1,1 ms.
- El backend `kernels` requiere un binario precompilado para la arquitectura de GPU y un driver NVIDIA reciente; si no existe, lanza `BackendUnavailableError` y no recurre a otro backend.
- Riesgo de sesgos y alucinación: no disponible en la información proporcionada; al ser un clasificador, el riesgo relevante es la clasificación errónea y los sesgos heredados del dataset ImageNet-1k.
- Licencia Apache-2.0 para código y pesos de la variante, con uso comercial permitido según la model card; el autor indica que las cadenas de código original se registran tal cual y deben comprobarse antes de cualquier otro uso.
- No se han publicado en la información disponible datos sobre idiomas, sesgos demográficos ni evaluación fuera de ImageNet-1k.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/efficientvit
- Pesos originales (timm): https://huggingface.co/timm/efficientvit_b2.r288_in1k
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de pytorch-image-models (commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/efficientvit/card.toml
