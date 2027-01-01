# fastforks/regnet

## Resumen

RegNetY (fastforks) es la implementación de la familia RegNetY de Radosavovic et al. (2020) dentro del framework fastforks, un runtime centrado en inferencia rápida de modelos de visión. El repositorio no aloja pesos propios: fastforks descarga los checkpoints oficiales de `torchvision` (`regnet_y_16gf-3e4a00f9.pth`) y los verifica mediante SHA-256. Se distribuye una única variante estable, `regnety_160.tv2_in1k@1`, orientada a clasificación de imágenes en ImageNet-1k con salida de logits.

La propuesta técnica no es una arquitectura nueva, sino un runtime alternativo con dos backends (portable y kernels CUDA propios) que reduce latencias de inferencia a 2,63 ms en modo portable y 1,70 ms con kernels sobre una RTX 5060 Ti, frente a 12,1 ms del código original en fp32. La entrada está fijada a 224x224 píxeles y el modelo reporta un top-1 del 83,70 % en 5000 imágenes aleatorias de validación de ImageNet-1k, con paridad numérica verificada contra el código de referencia.

Es relevante ahora para desarrolladores que necesitan clasificación de imágenes en producción con baja latencia y footprint de memoria contenido (201–225 MiB asignados en GPU) sin depender de servidores de inferencia pesados. El proyecto fastforks está en fase temprana (37 descargas, 0 likes), lo que conviene tener presente al evaluarlo como dependencia estable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RegNetY: etapas residuales de convoluciones agrupadas con squeeze-and-excitation |
| Parámetros totales | 68,8 M (denominación `16gf` de RegNetY, no confirmado en la información suministrada) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 224x224 (redimensionado a lado corto 232 y recorte central) |
| Tipos de cuantización | fp32 y fp16 documentados; cuantizaciones enteras no disponibles |
| Idiomas soportados | no aplica (modelo de visión; no hay idiomas declarados) |
| Licencia | Código BSD-3-Clause; licencia de pesos no declarada por los autores, inferida como BSD-3-Clause por proceder de `torchvision` |
| Formato de pesos | `.pth` (checkpoint PyTorch oficial de `torchvision`); descarga externa verificada por SHA-256 |

## Arquitectura y entrenamiento

RegNetY combina la búsqueda de diseño de redes RegNet (Radosavovic et al. 2020) con bloques residuales de convoluciones agrupadas y módulos squeeze-and-excitation. La variante servida es `regnety_160.tv2_in1k`, equivalente a `regnet_y_16gf` de torchvision preentrenada en ImageNet-1k (ILSVRC 2012) mediante el recetario de visión de torchvision (`tv2_in1k`). No se documentan RLHF, DPO ni entrenamiento adicional por parte de fastforks: el checkpoint es el oficial de los autores de torchvision.

Las innovaciones relevantes de esta ficha son de runtime, no de modelo. fastforks ofrece el backend `portable` (implementación PyTorch) y el backend `kernels` con núcleos CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `dw_conv`, `torch_resize`), que se descargan precompilados desde `fastforks/kernel-libs`. La paridad numérica se comprueba contra el código original en el commit fijado: en CPU fp32 la diferencia máxima absoluta es ≤ 0,002; en GPU fp16 el error medio absoluto es ≤ 0,02 y el percentil 99 ≤ 0,08.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k; la salida son logits y el método `result.top(k)` devuelve las k clases más probables.
- Inferencia con entrada fija de 224x224 píxeles (redimensionado a 232 en el lado corto y recorte central).
- Ejecución en GPU con CUDA en fp16 como precisión por defecto, con modo fp32 disponible.
- Selección automática de backend con `mode="auto"`, que elige `kernels` cuando está disponible y registra la decisión.
- Ejecución compatible con `torch.compile` y exportación hasta TensorRT (engine fp16), con tiempos de preparación documentados.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües: es un clasificador puro.

## Casos de uso

- Moderación de contenido en pipelines de subida de imágenes: el modelo clasifica una imagen en 2,63 ms (portable) o 1,70 ms (kernels) por petición en una RTX 5060 Ti, lo que permite filtrar en línea imágenes sospechosas antes de almacenarlas.
- Etiquetado automático de catálogos de comercio electrónico: con un top-1 del 83,7 % sobre ImageNet-1k se puede preasignar categoría a fotografías de producto y reservar la revisión humana para casos de baja confianza.
- Clasificación en el borde con restricciones de memoria: 201–225 MiB de memoria asignada en GPU en fp16 permiten ejecutar el modelo en GPUs de gama media o en equipos con presupuesto de VRAM reducido.
- Deduplicación y organización de archivos fotográficos: el modelo asigna una etiqueta de dominio por imagen para construir índices de búsqueda semántica básica sobre grandes colecciones.
- Servidores de inferencia con presupuesto de latencia estricto: la combinación de backend `kernels` (1,70 ms) o TensorRT (1,78 ms) reduce la latencia en un 7,1x respecto al código original en fp32, útil en endpoints síncronos de clasificación.
- Investigación comparativa de runtimes: el proyecto incluye protocolo y medidas de paridad numérica contra el código original, por lo que sirve como banco de pruebas para medir el impacto de checkpoints alternativos en inferencia CUDA.
- Integración en entornos Python sin servidores especializados: la API `classification.load(...)` instalada con `pip install fastforks` permite clasificar una imagen con una sola llamada dentro de un script existente.

## Benchmarks y rendimiento

Precisión sobre ImageNet-1k (validación, 5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `regnety_160.tv2_in1k` | 83,62 / 96,56 | 83,62 / 96,54 | 83,64 / 96,64 | 83,62 / 96,64 | 83,70 / 96,64 |

Tiempo de inferencia sintética a 224x224 en RTX 5060 Ti 16 GB (sm_120), fp16 salvo indicación:

| Variante | Original fp32 | Original | Portable | Kernels | Aceleración kernels |
|---|---|---|---|---|---|
| `regnety_160.tv2_in1k` | 12,1 ms | 12,2 ms | 2,63 ms | 1,70 ms | 7,1x vs original; 1,5x vs portable |

Tiempo de carga y primera llamada:

| Variante | Carga original | Carga portable | Carga kernels | 1ª llamada original | 1ª llamada portable | 1ª llamada kernels |
|---|---|---|---|---|---|---|
| `regnety_160.tv2_in1k` | 3,07 s | 1,34 s | 1,46 s | 0,48 s | 0,18 s | 0,04 s |

Compilación y TensorRT (mismo hardware):

| Variante | Portable | Compile | TensorRT fp16 | Kernels | Preparación compile (1ª llamada en frío) | Preparación ONNX + engine |
|---|---|---|---|---|---|---|
| `regnety_160.tv2_in1k` | 2,63 ms | 5,42 ms | 1,78 ms | 1,70 ms | 8,01 s | 28,1 s |

Memoria pico (asignada / reservada, MiB):

| Variante | Original | Portable | Kernels | Compile | TensorRT (engine + torch) |
|---|---|---|---|---|---|
| `regnety_160.tv2_in1k` | 512 / 524 | 225 / 312 | 201 / 274 | 236 / 290 | 364 / 420 |

Las medidas se registraron el 6 de noviembre de 2026 sobre una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130 y fastforks 939adfe8 (portable y kernels) y 7c91993 (portable fp32). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 225 MiB asignados / 312 reservados en portable fp16; 201 / 274 MiB con kernels; 512 / 524 MiB en el código original fp32. Es decir, menos de 0,5 GiB en todos los modos.
- GPU recomendadas: cualquier NVIDIA con CUDA reciente; el backend `kernels` requiere un núcleo precompilado descargado de `fastforks/kernel-libs` para la arquitectura de GPU concreta. Las medidas publicadas son en RTX 5060 Ti 16 GB (sm_120). Para A100, H100 o RTX 4090 no hay datos específicos disponibles.
- Cabe en cualquier GPU consumer con 1 GiB de VRAM disponible o más, incluidas GPUs de gama de entrada; el ejecutor portable funciona también en CPU.
- Opciones de despliegue: `fastforks` con backends `portable` (PyTorch) y `kernels` (CUDA), `torch.compile` y exportación a ONNX con engine TensorRT fp16. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: 2,63 ms (portable) y 1,70 ms (kernels) por imagen a 224x224 en RTX 5060 Ti; 1,78 ms con TensorRT fp16. El throughput en imágenes por segundo no está publicado explícitamente, pero se deriva del tiempo por petición.
- Advertencias de despliegue: el backend `kernels` lanza `BackendUnavailableError` si no existe un binario compatible con la GPU y nunca recurre silenciosamente al backend portable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión ImageNet-1k top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetY (fastforks, variante 160) | no disponible (denominación 16gf) | imagen 224x224 | 83,70 % (5000 imágenes, kernels) | BSD-3-Clause (código; pesos asumidos) | Hugging Face (`fastforks/regnet`), pesos externos de torchvision |
| RegNetY 16GF (torchvision) | 68,8 M (no confirmado en la ficha) | imagen 224x224 | 83,62 % (5000 imágenes, fp32) según medidas del propio proyecto | BSD-3-Clause | `pytorch/vision` |
| Eficientes alternativos (ResNet-50, ConvNeXt) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han incluido en la información suministrada datos de modelos comparables de terceros; la única comparativa con cifras es contra el propio `torchvision` original, cuyas precisiones figuran en la tabla de benchmarks. Cualquier otra comparación con ResNet, ConvNeXt o EfficientNet queda fuera de lo aportado.

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado exclusivamente con ImageNet-1k; hereda los sesgos de etiquetado y cobertura de ese dataset (personas, objetos y contextos no representados tendrán confianza baja o errónea). No se documentan evaluaciones de sesgo específicas.
- Alucinación: al ser un clasificador, no "alucina" texto, pero puede producir etiquetas incorrectas con confianza alta en distribuciones fuera de dominio; conviene aplicar umbral sobre la probabilidad top-1 o servir un conjunto de rechazo.
- Limitaciones de entrada: la entrada es fija a 224x224 con redimensionado a lado corto 232 y recorte central, lo que puede descartar contenido relevante en imágenes con aspecto extremo.
- Cobertura léxica: la salida se limita a las 1000 clases de ImageNet-1k; no hay detección de cajas, segmentación ni descripción textual.
- Licencia: aunque `license_name` es "see-model-card", los autores del checkpoint no declaran una licencia separada de pesos; el proyecto asume BSD-3-Clause a partir del código de `torchvision`. Antes de uso comercial conviene verificar la cadena de licencias y documentar dicha suposición.
- Madurez del proyecto: versión de desarrollo temprana (37 descargas, 0 likes), sin garantías de estabilidad de API; conviene fijar la versión de `fastforks` y del commit del kernel en producción.
- Dependencia del backend CUDA: el modo `kernels` depende de núcleos precompilados para la arquitectura de GPU y de drivers NVIDIA recientes; en entornos sin ese binario hay que usar el backend portable o una GPU compatible.
- No se reportan métricas en datasets adicionales, ni evaluación de robustez ante adversarios, ni de rendimiento en precisión fp8 o int8.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/regnet
- Checkpoint oficial de torchvision (pesos de terceros): https://download.pytorch.org/models/regnet_y_16gf-3e4a00f9.pth
- Código de fastforks: https://github.com/kleinicke/fastforks
- Definición del modelo en fastforks (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/regnet/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Núcleos CUDA precompilados: https://huggingface.co/fastforks/kernel-libs
- Código original (`pytorch/vision`, commit fijado): https://github.com/pytorch/vision
- Licencia de `torchvision`: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
