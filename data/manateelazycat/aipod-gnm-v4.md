# manateelazycat/AIPod-GNM-v4

## Resumen

AIPod-GNM-v4 es un repositorio de pesos y archivos de ejecución empaquetados por el usuario manateelazycat para el sistema LazyCat AI Pod, centrado en el modelo morfable de cabeza 3D GNM v4 y en los modelos asociados de ajuste y renderizado de mallas faciales (GLR y GMR). No es un modelo de lenguaje: es un conjunto de artefactos de visión por computador orientados a reconstrucción y seguimiento de cabeza y rostro en 3D, con pesos en formato NumPy (`.npz`) y TensorFlow Lite (`.tflite`).

El repositorio redistribuye sin modificar los pesos oficiales de Google bajo licencia Apache 2.0 (`google/gnm-v4`, `google/glr-v4`, `google/gmr-v4` y `google/gnm-expression-mapper-v4`), y añade contenedores de ejecución ligeros para Jetson (AGX Thor y AGX Orin) basados en `ai-edge-litert` con aceleración WebGPU/Vulkan en FP32. Su relevancia práctica está en que facilita el despliegue en el borde de un pipeline completo de malla de cabeza 3D y landmarks faciales, con variantes de distinto coste computacional (edge_xxs y vit_large) y un mapeador a OpenXR.

El tamaño del repositorio es de 4,0 GB, con descargas y likes registrados en cero en el momento de la consulta. No se dispone de información sobre parámetros, contexto ni idiomas, ya que no son magnitudes aplicables a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer; incluye modelo morfable de cabeza 3D (GNM) y redes de ajuste de malla (GLR, GMR) en formato TensorFlow Lite; mapeador de expresiones a OpenXR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | FP32 (los runtimes indican WebGPU/Vulkan FP32); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy) y `.tflite` (TensorFlow Lite); contenedores `.tar.gz` para Jetson |

## Arquitectura y entrenamiento

El paquete se organiza en tres bloques. `edge_core/` contiene el modelo morfable de cabeza GNM v4 (`gnm_head.npz`, `gnm_openxr_head.npz`), la variante ligera `GLR edge_xxs` (`glr_head_small.tflite` con metadatos) y el `OpenXR Mapper` (`openxr_mapper.tflite` con metadatos). `studio_extra/` añade las variantes grandes `GLR vit_large` (`glr_head_large.tflite`) y `GMR vit_large` (`gmr_head.tflite`) para ajuste y renderizado de malla de cabeza 3D a partir de vídeo en el estudio. `runtime/` incluye archivos `FROM scratch` sin pesos para Jetson, con `ai-edge-litert` y aceleración WebGPU/Vulkan en FP32.

La nomenclatura `vit_large` sugiere el uso de backbones Vision Transformer en las variantes grandes de GLR y GMR, mientras que `edge_xxs` corresponde a una variante extremadamente pequeña para el borde. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO; estos datos no son aplicables o no están documentados en la información proporcionada. Tampoco se documentan innovaciones técnicas adicionales más allá del empaquetado de runtimes específicos por plataforma Jetson (`sm_110` para AGX Thor, `sm_87` para AGX Orin).

## Capacidades

- Reconstrucción y modelado morfable de cabeza 3D mediante GNM v4 en formato NumPy.
- Ajuste de malla de cabeza 3D a partir de vídeo con GLR (variantes `edge_xxs` y `vit_large`).
- Renderizado y ajuste de malla de cabeza 3D con GMR `vit_large`.
- Detección y seguimiento de landmarks faciales (según las etiquetas del repositorio).
- Mapeo de expresiones faciales a OpenXR mediante `openxr_mapper.tflite`.
- Ejecución en el borde en Jetson AGX Thor y AGX Orin mediante contenedores ligeros sin pesos.
- Aceleración WebGPU/Vulkan en FP32 a través de `ai-edge-litert`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Seguimiento facial en tiempo real en dispositivos Jetson: el contenedor `gnm-v4-orin-jp7-0.1.0.tar.gz` permite desplegar el pipeline GNM v4 en AGX Orin con L4T 38.x/39.x y `sm_87`, usando la variante `edge_xxs` para minimizar el coste computacional en el borde.
- Avatares y expresiones en aplicaciones OpenXR: el `OpenXR Mapper` traduce las expresiones del modelo GNM a parámetros OpenXR, lo que facilita integrar el seguimiento facial en aplicaciones de realidad extendida.
- Reconstrucción de cabeza 3D a partir de vídeo en estudio: `studio_extra/` incluye `GLR vit_large` y `GMR vit_large` para ajustar y renderizar mallas de cabeza 3D de mayor fidelidad a partir de grabaciones.
- Telepresencia y videollamadas con avatar: el modelo morfable `gnm_head.npz` puede alimentar un avatar 3D animado a partir del seguimiento facial en tiempo real.
- Captura de movimiento facial para animación: los landmarks faciales y las mallas generadas por GLR/GMR sirven como entrada para pipelines de animación de personajes.
- Prototipado en Jetson AGX Thor: el contenedor `gnm-v4-thor-0.1.0.tar.gz` (L4T 39.x, `sm_110`) permite validar el pipeline en la plataforma más reciente sin reconstruir dependencias.
- Investigación en visión por computador: los pesos `.npz` y `.tflite` redistribuidos sin modificar permiten reproducir los resultados de los modelos oficiales de Google en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 4,0 GB, pero no se desglosa el tamaño de cada peso ni el consumo en memoria de inferencia.
- GPU recomendadas: Jetson AGX Thor (`sm_110`, L4T 39.x) y Jetson AGX Orin (`sm_87`, L4T 36.x, 38.x y 39.x), según los contenedores incluidos.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para GPU de escritorio ni para RTX 4090 u otras.
- Opciones de despliegue: contenedores `FROM scratch` para Jetson con `ai-edge-litert` y aceleración WebGPU/Vulkan en FP32; los pesos `.tflite` pueden ejecutarse con TensorFlow Lite / LiteRT, y los `.npz` con NumPy.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (modelos morfables de cabeza 3D o ajuste de malla facial) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni utilizarse para tareas de texto, razonamiento o generación.
- Los pesos son redistribuciones sin modificar de los modelos oficiales de Google; cualquier limitación de los modelos originales (GNM v4, GLR v4, GMR v4, gnm-expression-mapper-v4) aplica igualmente aquí.
- No se documentan sesgos conocidos ni tasas de error del modelo en la información disponible.
- No se documentan limitaciones de contexto o idioma porque no aplican a este tipo de modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar la atribución a los proyectos upstream de Google y el archivo `LICENSE`.
- Los runtimes están atados a versiones concretas de L4T y arquitecturas `sm_110` y `sm_87`; no funcionarán en otras plataformas sin adaptación.
- El repositorio no documenta el consumo de memoria ni el rendimiento en inferencia, por lo que es necesario medirlo en el hardware objetivo antes de llevarlo a producción.
- No se documenta soporte para GPU de escritorio ni para aceleradores distintos de Jetson.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/AIPod-GNM-v4
- Modelos upstream citados en la model card: `google/gnm-v4`, `google/glr-v4`, `google/gmr-v4`, `google/gnm-expression-mapper-v4` (no se proporcionan URL directas en la información disponible).
- Licencia Apache 2.0: archivo `LICENSE` incluido en el repositorio.
