# fastforks/tapir

## Resumen

TAPIR (Tracking Any Point with per-frame Initialization and temporal Refinement) es una red neuronal desarrollada por Google DeepMind (Doersch, Yang, Vecerik et al., 2023) para el seguimiento de cualquier punto a lo largo de un vídeo completo. El repositorio `fastforks/tapir` no contiene pesos propios: es una model card que documenta la integración de TAPIR y BootsTAPIR en la librería `fastforks`, con verificación de los pesos originales mediante SHA-256 y kernels optimizados para el backend `kernels`.

El modelo resuelve la tarea de point tracking offline: dada una secuencia de fotogramas y un conjunto de puntos de consulta `(t, x, y)`, devuelve la posición de cada punto en todos los fotogramas y la probabilidad de que sea visible. Es relevante porque ofrece una implementación portable y verificable de un modelo de referencia en el estado del arte del seguimiento de puntos, con licencia Apache-2.0 y uso comercial permitido.

La arquitectura combina un encoder ResNet que procesa cada fotograma a 256 x 256, un cost volume por fotograma contra las características de la consulta y cuatro refinamientos estilo PIPs que corrigen la trayectoria completa de forma conjunta. La variante BootsTAPIR añade autoentrenamiento sobre aproximadamente 15 millones de clips de vídeo real no etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet encoder por fotograma + cost volume + 4 refinamientos PIPs (MLP mixer depthwise-conv sobre frames) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana temporal: vídeo completo, offline) |
| Tipos de cuantizacion | fp16, fp32 (soportados en la integración); no se documentan GGUF ni int8 |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pt` (PyTorch checkpoint); exportación a ONNX y TensorRT documentada |
| Entrada | vídeo (fotogramas en orden) y puntos de consulta `(t, x, y)`; H x W >= 32, múltiplo de 32 |
| Salidas | `tracks`, `visibility` |
| Backends | `portable`, `kernels` |
| Variantes | `bootstapir@1`, `tapir@1` |

## Arquitectura y entrenamiento

TAPIR es una red de seguimiento de puntos offline. Un encoder ResNet procesa cada fotograma a resolución 256 x 256 y genera características. Para cada fotograma se calcula un cost volume contra las características de la consulta, del que se derivan la posición inicial, la visibilidad y la incertidumbre. A continuación, cuatro refinamientos estilo PIPs (correlaciones locales y un mixer MLP con convoluciones depthwise sobre los fotogramas de cada trayectoria) corrigen la trayectoria completa de una sola vez, en lugar de fotograma a fotograma.

El entrenamiento de TAPIR se realiza sobre secuencias sintéticas Kubric MOVi-E (variante panning). BootsTAPIR parte de la misma red y se entrena adicionalmente con BootsTAP, un esquema de autoentrenamiento sobre aproximadamente 15 millones de clips de vídeo real no etiquetados (no publicados). No se documentan fases de RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Seguimiento de cualquier punto (Tracking Any Point) a lo largo de un vídeo completo, de forma offline.
- Predicción de visibilidad por punto y fotograma, con salida de incertidumbre.
- Soporte de resoluciones de entrada arbitrarias con H x W >= 32, redimensionadas a múltiplos de 32; probado hasta 3000 x 4000.
- Ejecución en fp16 y fp32, con backends `portable` y `kernels`.
- Exportación a ONNX y TensorRT para aceleración en producción.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual de keypoint detection y tracking.

## Casos de uso

- Seguimiento de objetos en vídeo de vigilancia: dado un punto sobre un vehículo o una persona en el primer fotograma, el modelo devuelve su trayectoria y visibilidad en todos los fotogramas, lo que permite análisis de movimiento sin detección por fotograma.
- Rotoscopia y postproducción: selección de puntos de referencia sobre un actor o un objeto para transferir máscaras y efectos a lo largo de un plano, aprovechando la corrección global de la trayectoria.
- Análisis deportivo: seguimiento de articulaciones o del balón a partir de puntos anotados manualmente, con la visibilidad como indicador de oclusión.
- Robótica y manipulación: seguimiento de puntos de agarre o de piezas en secuencias de cámara para estimar movimiento relativo entre fotogramas.
- Biomedicina y microscopía: seguimiento de partículas o células en secuencias de imagen, usando la incertidumbre para filtrar detecciones poco fiables.
- Evaluación de modelos de tracking: el repositorio sirve como referencia reproducible (SHA-256 verificado) para comparar implementaciones contra el código original de DeepMind en TAP-Vid DAVIS.
- Procesamiento por lotes en GPU de consumo: con 480x854 y fp16, `tapir` tarda 141 ms con el backend `kernels` y consume 463 MiB asignados, lo que permite integrarlo en pipelines locales.

## Benchmarks y rendimiento

Precisión en TAP-Vid DAVIS (protocolo query-first, AJ / delta_avg / OA en %):

| Variante | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| `bootstapir` (cada 3er vídeo) | 65,49 / 76,75 / 92,56 | 65,53 / 76,72 / 92,55 | 65,56 / 76,78 / 92,44 | 65,49 / 76,76 / 92,58 | 65,51 / 76,72 / 92,51 |
| `bootstapir` (completo) | 62,27 / 74,62 / 89,67 | no disponible | 62,29 / 74,61 / 89,66 | 62,26 / 74,59 / 89,68 | 62,27 / 74,61 / 89,64 |
| `tapir` (cada 3er vídeo) | 62,63 / 74,54 / 90,14 | 62,62 / 74,60 / 90,18 | 62,74 / 74,59 / 90,11 | 62,62 / 74,51 / 90,14 | 62,73 / 74,55 / 90,21 |

Velocidad y memoria (sintético, 480x854, RTX 5060 Ti 16 GB):

| Modelo | Tiempo original | Tiempo portable | Tiempo kernels | Memoria pico portable (MiB) |
|---|---|---|---|---|
| `bootstapir` | 243 ms | 233 ms | 191 ms | 499 / 568 |
| `tapir` | 187 ms | 182 ms | 141 ms | 463 / 548 |

Aceleración con TensorRT fp16 a 480x854: `bootstapir` 13,2 ms (frente a 233 ms portable); `tapir` 6,47 ms (frente a 182 ms portable). El coste de preparación es alto: 207 s de compilación en frío y 65,0 s de build de ONNX y engine para `bootstapir`; 169 s y 55,2 s para `tapir`.

## Requisitos de hardware

- VRAM estimada: 463-499 MiB asignados (548-568 MiB reservados) a 480x854 en fp16; 5,5-5,6 GiB asignados (6,0-6,1 GiB reservados) a 3000x4000.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; probado en RTX 5060 Ti 16 GB (sm_120). Para TensorRT se requiere GPU NVIDIA compatible.
- Cabe en GPU de consumo: sí, con amplio margen en tarjetas de 8 GB o más para resoluciones habituales.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), exportación a ONNX y TensorRT; no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: 141-233 ms por clip sintético de 480x854 según backend; 6,47-13,2 ms con TensorRT fp16.
- Arranque: carga de pesos entre 0,19 y 1,14 s según backend; primera llamada entre 0,66 y 0,90 s.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|
| TAPIR / BootsTAPIR (este repo) | Cost volume + refinamiento PIPs offline | Vídeo completo | Apache-2.0 | Pesos en Google Cloud, verificación SHA-256 |
| AllTracker | Tracking denso por fotograma | Online | no disponible | no disponible |
| LocoTrack | Correlaciones locales | Vídeo completo | no disponible | no disponible |
| TAPNext / Track-On | Tracking online | Online | no disponible | no disponible |

Los datos de precisión de esta tabla proceden del protocolo TAP-Vid DAVIS documentado en la model card; no se dispone de especificaciones de parámetros ni licencias de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no aloja pesos: la librería descarga los checkpoints originales de Google Cloud y los valida por SHA-256; sin acceso a esas URLs el modelo no es utilizable.
- El entrenamiento de BootsTAPIR usa aproximadamente 15 millones de clips de vídeo real no publicados, lo que impide reproducir el entrenamiento y auditar la composición de los datos.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que el paquete original es de uso de investigación y recomienda revisar las cadenas de licencia antes de cualquier otro uso.
- El modelo es offline: requiere el vídeo completo en memoria, lo que limita su uso en streaming o en tiempo real con vídeos largos.
- No procesa lenguaje ni audio; no dispone de tool calling ni capacidades de agente.
- La precisión cae en el conjunto completo de TAP-Vid DAVIS frente al subconjunto de un tercio de vídeos (AJ 62,27 frente a 65,49 en `bootstapir`), lo que indica variabilidad entre secuencias.
- La compilación con TensorRT exige varios minutos de preparación en frío, poco adecuada para despliegues efímeros.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo de regresión de coordenadas, los errores se manifiestan como derivas de trayectoria y falsos positivos de visibilidad.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/tapir
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de DeepMind (tapnet, commit ceedd60bb9f6): https://github.com/google-deepmind/tapnet
- Pesos BootsTAPIR: https://storage.googleapis.com/dm-tapnet/bootstap/bootstapir_checkpoint_v2.pt
- Pesos TAPIR: https://storage.googleapis.com/dm-tapnet/tapir_checkpoint_panning.pt
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definición de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/tracking/models/tapir/card.toml
- Evidencia de licencia del proyecto original: https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md#license-and-disclaimer
