# longxianshen/anima-role-ref-kv-models

## Resumen

`longxianshen/anima-role-ref-kv-models` no es un modelo de lenguaje ni un modelo fundacional entrenado por el autor del repositorio. Es un **espejo (mirror) de pesos** que agrupa en un único repositorio de Hugging Face los cuatro conjuntos de pesos que necesita la extensión Forge WebUI del proyecto `anima-role-ref-kv-forge`. El objetivo declarado es facilitar la descarga cuando los repositorios originales no están disponibles o el acceso está restringido.

Los componentes empaquetados son: **SAM 3D Body** de Meta (reconstrucción de pose y forma corporal 3D a partir de una sola imagen), **BiRefNet lite** (segmentación de silueta/matte de retrato), el detector humano **YOLOX-L de DWPose** en formato ONNX y el estimador de pose **DWPose en TorchScript**. No hay pesos de un transformer generativo de texto; el pipeline es puramente de visión por computador orientado a pose y segmentación.

Por tanto, esta ficha describe un **paquete de artefactos de inferencia** (3,4 GB) y no un modelo con parámetros y contexto en el sentido habitual. Cualquier dato sobre número de parámetros, ventana de contexto o benchmarks de razonamiento no aplica y se marca como no disponible. La relevancia es operativa: permite montar el pipeline de pose/matte de la extensión sin depender de la disponibilidad de cuatro repositorios separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un unico modelo: SAM 3D Body (DINOv3 backbone + cabezas de pose/forma), BiRefNet lite (segmentacion de imagen), YOLOX-L (detector), DWPose (estimador de pose, TorchScript) |
| Parametros totales | No disponible (suma de varios modelos; no declarada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en precision original (`.ckpt`, `.pt`, `.safetensors`, `.onnx`) |
| Idiomas soportados | No aplica (vision; sin procesamiento de lenguaje) |
| Licencia | `other`: SAM 3D Body bajo SAM License (Meta); BiRefNet MIT; DWPose/YOLOX Apache-2.0 y MIT |
| Formato de pesos | PyTorch (`.ckpt`, `.pt`), safetensors (`.safetensors`), ONNX (`.onnx`) |

Tamanos de fichero declarados en la model card:

| Fichero | Bytes |
|---|---|
| `sam3dbody/model.ckpt` | 2.109.129.346 |
| `sam3dbody/assets/mhr_model.pt` | 696.110.248 |
| `birefnet/BiRefNet_lite/model.safetensors` | 177.634.392 |
| `controlnet/yzd-v/DWPose/yolox_l.onnx` | 216.746.733 |

## Arquitectura y entrenamiento

El repositorio no entrena nada: es un agregado de pesos de terceros. **SAM 3D Body** (Meta) estima pose y forma corporal 3D desde una sola imagen, con un backbone tipo DINOv3 y cabezas de predicción de parámetros corporales; el mirror comunitario de referencia es `jetjodh/sam-3d-body-dinov3`. **BiRefNet lite** es una variante ligera de BiRefNet para matting/segmentación de primer plano, adecuada para recorte de retratos. **DWPose** combina un detector YOLOX-L (aquí en ONNX) con un estimador de keypoints exportado a TorchScript con batch size 5; DWPose es la evolución "whole-body" de DW Pose orientada a keypoints de cuerpo, manos y rostro.

No se dispone de información sobre datasets de entrenamiento, número de tokens (no aplica), ni procesos de RLHF/DPO en la información proporcionada. La innovación relevante aquí no es algorítmica sino de empaquetado: unificar las dependencias de pesos de una extensión WebUI para hacerla reproducible y descargable en un solo paso.

## Capacidades

- Detección de personas en imagen (YOLOX-L vía DWPose).
- Estimación de pose 2D whole-body (keypoints de cuerpo, manos y rostro) con DWPose.
- Reconstrucción de pose y forma corporal 3D desde una sola imagen con SAM 3D Body.
- Segmentación/matte de retrato (silueta) con BiRefNet lite.
- Integración como backend de la extensión Forge WebUI `anima-role-ref-kv-forge`.
- Ejecución local mediante los formatos distribuidos (PyTorch, safetensors, ONNX).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- **Preprocesado de pose para ControlNet**: usar DWPose para extraer mapas de keypoints que alimenten un pipeline de generación de imagen condicionada por pose en Forge WebUI.
- **Recorte automático de retratos**: aplicar BiRefNet lite para generar máscaras de silueta y aislar al sujeto antes de tareas de edición o composición.
- **Reconstrucción 3D de cuerpo desde foto única**: emplear SAM 3D Body para obtener pose y forma corporal 3D en aplicaciones de avatares o análisis antropométrico aproximado.
- **Pipelines de captura de movimiento desde vídeo**: encadenar el detector YOLOX-L con DWPose para seguir keypoints frame a frame en secuencias.
- **Automatización de flujos de personaje/referencia**: montar el conjunto de pesos como dependencia fija de la extensión `anima-role-ref-kv-forge` para que el pipeline de referencia de personajes funcione sin descargas dispersas.
- **Despliegue offline o en entornos restringidos**: clonar el mirror y apuntar `arkv/sam3d_config.json` (`models_root`) al directorio local para operar sin acceso a los repositorios originales.
- **Reproducibilidad de entornos**: fijar versiones exactas de los pesos (con los tamaños en bytes documentados) para validar checksums en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (p. ej. AP de keypoints, IoU de segmentación) ni latencias para ninguno de los componentes.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial. Como referencia de orden de magnitud, el checkpoint de SAM 3D Body (~2,1 GB) y el modelo MHR (~0,7 GB) implican varios GB de memoria en GPU según precisión y batch; BiRefNet lite (~0,18 GB) y YOLOX-L ONNX (~0,22 GB) son ligeros.
- **GPU recomendadas**: no especificadas por el autor. Para SAM 3D Body se recomienda una GPU con suficiente VRAM (gama profesional tipo A100/H100 o consumer de gama alta como RTX 4090) por el tamaño del checkpoint; BiRefNet lite y YOLOX-L caben en GPUs consumer modestas.
- **¿Cabe en GPU consumer?**: probablemente sí para BiRefNet lite y YOLOX-L/DWPose; para SAM 3D Body depende de la VRAM disponible (no confirmado en la información).
- **Opciones de despliegue**: inferencia vía PyTorch/TorchScript para DWPose, ONNX Runtime para YOLOX-L, safetensors para BiRefNet; integrado en Forge WebUI a través de la extensión. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a visión).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con alternativas ni métricas que permitan establecerlas de forma rigurosa.

## Limitaciones y advertencias

- **No es un modelo original**: es un mirror; los derechos pertenecen a los autores originales y el repositorio no concede licencia adicional.
- **Licencia mixta y restrictiva en parte**: SAM 3D Body se rige por la SAM License de Meta, que puede imponer condiciones para uso comercial; BiRefNet (MIT), DWPose/YOLOX (Apache-2.0/MIT) son permisivas. Verificar cada componente antes de producción.
- **Riesgo de retirada**: el autor advierte que, si los originales lo solicitan, el repositorio puede eliminarse.
- **Sin métricas publicadas**: no hay benchmarks ni garantías de calidad para los pesos empaquetados.
- **Sesgos**: no documentados; los modelos de pose/segmentación pueden degradarse en cuerpos no estándar, oclusiones, iluminación adversa o imágenes de baja resolución.
- **Alcance limitado**: no procesa texto ni lenguaje; no sirve para tareas de NLP, razonamiento o agentes.
- **Integridad**: conviene validar los ficheros con los tamaños en bytes indicados antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/longxianshen/anima-role-ref-kv-models
- Proyecto de la extensión: https://github.com/373AA/anima-role-ref-kv-forge
- Mirror de SAM 3D Body: https://huggingface.co/jetjodh/sam-3d-body-dinov3
- BiRefNet lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- DWPose (detector): https://huggingface.co/yzd-v/DWPose
- DWPose TorchScript: https://huggingface.co/hr16/DWPose-TorchScript-BatchSize5
