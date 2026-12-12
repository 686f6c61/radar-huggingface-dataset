# fastforks/vit

## Resumen

Vision Transformer (ViT) es un modelo de clasificación de imágenes publicado en el repositorio `fastforks/vit` de Hugging Face por el autor `fastforks`. Se trata de una implementación empaquetada del ViT original de Dosovitskiy et al. (2020), concretamente la variante `vit_base_patch16_224.augreg2_in21k_ft_in1k`, que divide la imagen en parches de 16x16 píxeles, los proyecta linealmente y los procesa con un encoder transformer pre-norm con token de clase. El repositorio no aloja pesos: actúa como tarjeta de modelo que referencia los pesos originales del autor (timm) y verifica su integridad mediante SHA-256.

La relevancia de este modelo radica en que el paquete `fastforks` ofrece backends optimizados (`portable` y `kernels`) que aceleran la inferencia respecto al código original. Según las mediciones publicadas, el backend `kernels` alcanza 1,66 ms por imagen en una RTX 5060 Ti frente a 5,48 ms del código original en fp16, con un pico de memoria de 200 MiB asignados. El modelo clasifica una imagen RGB de 224x224 en las 1000 clases de ImageNet-1k y devuelve logits.

La licencia del código es Apache-2.0 y los pesos del autor también son Apache-2.0 con uso comercial permitido. El modelo está pensado para investigación y producción en tareas de clasificación de imágenes, con soporte para CUDA y PyTorch, y una paridad numérica verificada frente al código de referencia (diferencia máxima absoluta de 0,002 en CPU float32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), parches 16x16, encoder transformer pre-norm con token de clase |
| Parametros totales | no disponible (variante base, patch16, 224; el número exacto no se indica en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224x224) |
| Tipos de cuantizacion | fp32 y fp16 (según backends medidos); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código y pesos del autor) |
| Formato de pesos | safetensors (pesos del autor referenciados, no alojados en este repo) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estándar: la imagen de entrada se divide en parches de 16x16 píxeles, cada parche se proyecta linealmente a un embedding y se añade un token de clase. La secuencia resultante pasa por un encoder transformer con normalización previa (pre-norm) y la salida del token de clase se usa para la clasificación. La entrada es fija de 224x224: se redimensiona el lado corto a 248 y se recorta al centro.

El entrenamiento corresponde a los pesos del autor `vit_base_patch16_224.augreg2_in21k_ft_in1k` de timm, preentrenado en ImageNet-21k / ImageNet-22k (release completo de ImageNet de otoño de 2011) y afinado en ImageNet-1k (ILSVRC 2012). El sufijo `augreg2` indica el uso de aumentación y regularización durante el preentrenamiento. No se detallan en la información proporcionada el número exacto de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF/DPO (no aplicable a un clasificador de imágenes). La innovación destacable del paquete `fastforks` es la implementación de kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la inferencia y reducen el uso de memoria, con verificación de paridad numérica frente al código original.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, devolviendo logits.
- Entrada de una única imagen RGB de 224x224 (redimensionado y recorte al centro fijos).
- Salida de logits con método `top(k)` para obtener las k clases más probables.
- Ejecución en GPU CUDA con backends `portable` y `kernels`, y selección automática con `mode="auto"`.
- Verificación de integridad de pesos mediante SHA-256.
- Paridad numérica con el código de referencia: diferencia máxima absoluta ≤ 0,002 en CPU float32 y error medio ≤ 0,02 en GPU float16.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento (es un clasificador de imágenes).

## Casos de uso

- Moderación de contenido visual: el modelo clasifica imágenes en categorías de ImageNet y puede usarse como primer filtro para detectar contenido no deseado en plataformas, con latencia de 1,66 ms por imagen en el backend `kernels`.
- Etiquetado automático de imágenes en pipelines de datos: procesar lotes de imágenes para generar etiquetas top-k y alimentar sistemas de búsqueda o recomendación, aprovechando el bajo consumo de memoria (200 MiB asignados).
- Clasificación en dispositivos con GPU de consumo: al caber en una RTX 5060 Ti de 16 GB con un pico de 0,2 GiB, es adecuado para aplicaciones de escritorio o edge con GPU NVIDIA.
- Preprocesamiento en sistemas de visión por computador: usar los logits como features o como etapa de clasificación previa en un pipeline mayor, con paridad numérica verificada frente a timm.
- Investigación y reproducción de experimentos: servir como referencia reproducible del ViT base con pesos del autor y verificación SHA-256, útil para comparar implementaciones.
- Despliegue en producción con backend optimizado: integrar el backend `kernels` en servicios de inferencia para obtener una aceleración de 3,3x frente al código original fp32 (1,66 ms vs 6,33 ms) y 1,8x frente al backend `portable`.
- Evaluación comparativa de backends: medir latencia y memoria entre `portable`, `kernels`, `torch.compile` y TensorRT para elegir la configuración óptima en un hardware concreto.

## Benchmarks y rendimiento

Exactitud en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| `vit_base_patch16_224.augreg2_in21k_ft_in1k` | 85,88 / 97,70 | 85,90 / 97,70 | 85,84 / 97,70 | 85,86 / 97,68 | 85,88 / 97,68 |

Rendimiento y memoria (clasificación sintética, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Entrada | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|---|
| `vit_base_patch16_224.augreg2_in21k_ft_in1k` | 224x224 | 6,33 | 5,48 | 3,02 | 1,66 | 3,3x | 1,8x | 531 / 548 | 205 / 390 | 200 / 248 |

Carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `vit_base_patch16_224.augreg2_in21k_ft_in1k` | 2,49 | 0,73 | 2,05 | 0,28 | 0,00 | 0,07 |

torch.compile y TensorRT:

| Modelo | Entrada | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compile cold (s) | ONNX + engine build (s) | Memoria pico portable (MiB) | Compile (MiB) | Kernels (MiB) | TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `vit_base_patch16_224.augreg2_in21k_ft_in1k` | 224x224 | 3,02 | 2,10 | 1,14 | 1,66 | 7,26 | 28,6 | 205 / 390 | 238 / 266 | 200 / 248 | 394 / 420 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0,2 GiB asignados en pico con el backend `kernels` (0,3 GiB reservados) en fp16; 205 MiB asignados con `portable`.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; las mediciones se realizaron en una RTX 5060 Ti 16 GB (sm_120). El backend `kernels` requiere un kernel precompilado para la arquitectura de la GPU (se descarga desde `fastforks/kernels` en el primer uso) y un driver NVIDIA reciente.
- Cabe en GPU de consumo: sí, con un pico de 0,2 GiB, cabe en cualquier GPU NVIDIA con al menos 1 GB de VRAM.
- Opciones de despliegue: paquete `fastforks` (`pip install fastforks`), con backends `portable` y `kernels`; también se documentan `torch.compile` y TensorRT (1,14 ms por imagen en fp16).
- Latencia y throughput: 1,66 ms por imagen con `kernels` (≈600 imágenes/s), 3,02 ms con `portable`, 2,10 ms con `torch.compile` y 1,14 ms con TensorRT fp16 en la RTX 5060 Ti. La primera llamada con `kernels` tarda 0,07 s y la carga 2,05 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/vit` (esta ficha) | no disponible (ViT base, patch16) | 224x224 fija | 85,88 % top-1 en ImageNet-1k (5000 imágenes); 1,66 ms/imagen con kernels | Apache-2.0 | Hugging Face (tarjeta, pesos referenciados de timm) |
| `timm/vit_base_patch16_224.augreg2_in21k_ft_in1k` | ViT base, patch16 (≈86 M, no confirmado en la información) | 224x224 fija | 85,88 % top-1 (referencia original) | Apache-2.0 | Hugging Face (pesos del autor) |
| Otras alternativas de clasificación de imágenes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo original de timm del que deriva.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona, no soporta tool calling ni agentes.
- Entrada fija de 224x224: no admite resoluciones variables ni imágenes de mayor tamaño sin redimensionado y recorte.
- Clases limitadas a las 1000 de ImageNet-1k: no cubre categorías fuera de ese vocabulario.
- Riesgo de sesgo: los datos de entrenamiento (ImageNet-21k/1k) pueden contener sesgos demográficos y de representación; no se documentan análisis de sesgo en la información.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que el paquete es de "research-use package" y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- El backend `kernels` requiere un kernel precompilado para la arquitectura de GPU y un driver NVIDIA reciente; si no existe, lanza `BackendUnavailableError` sin fallback silencioso.
- El repositorio no aloja pesos: depende de la disponibilidad de los enlaces externos del autor (timm) y de la verificación SHA-256.
- No se documentan idiomas soportados porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/vit
- Pesos del autor (timm): https://huggingface.co/timm/vit_base_patch16_224.augreg2_in21k_ft_in1k
- Repositorio del código: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Código original (timm): https://github.com/huggingface/pytorch-image-models
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Tarjeta de configuración: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/vit/card.toml
- Evidencia de licencia: https://huggingface.co/timm/vit_base_patch16_224.augreg2_in21k_ft_in1k/blob/063c6c38a5d8510b2e57df480445e94b231dad2c/README.md
