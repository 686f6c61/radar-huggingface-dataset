# longxianshen/anima-role-ref-kv-models

## Resumen

`longxianshen/anima-role-ref-kv-models` no es un modelo de lenguaje ni un modelo generativo: es un repositorio espejo que empaqueta los pesos de visión por computador que necesita la extensión `anima-role-ref-kv-forge` para Forge Neo (Stable Diffusion WebUI Forge). El paquete reúne cuatro bloques de modelos: SAM 3D Body de Meta para estimar pose y forma corporal en 3D a partir de una sola imagen, Depth-Anything-V2 Base para mapas de profundidad, BiRefNet lite para segmentación de personas y DWPose (YOLOX + TorchScript) como cadena alternativa de detección de pose.

El propósito es operativo: el plugin descarga estos pesos desde sus repositorios originales, y este mirror ofrece una copia consolidada (zip de 3,47 GB con 12 ficheros, más los ficheros sueltos, 7,5 GB de repo) para cuando los upstream fallan o están restringidos. El autor declara explícitamente que no es el autor original de ninguno de los modelos y que no redistribuye el adapter `anima-role-ref-kv-v3.1.safetensors`, que se obtiene aparte desde `AnticPan/Anima-Role-Ref-KV` bajo licencia no comercial.

Su relevancia es de infraestructura: permite reproducir el pipeline de referencias de pose/ profundidad/ máscara que consume el adapter de Anima sin depender de la disponibilidad de cinco repositorios distintos. No hay información sobre arquitectura de lenguaje, contexto, idiomas ni cuantizaciones porque no aplica: son modelos de visión con pesos en safetensors, ckpt, ONNX y TorchScript.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de modelos de visión: SAM 3D Body (DINOv3 backbone, estimación 3D), Depth-Anything-V2 Base (ViT/DPT para profundidad monocular), BiRefNet lite (segmentación saliente), DWPose (YOLOX detector + TorchScript pose) |
| Parametros totales | No disponible por componente; tamaños de fichero: SAM 3D Body `model.ckpt` 2.109.129.346 B y `mhr_model.pt` 696.110.248 B; Depth-Anything-V2 Base 389.916.980 B; BiRefNet lite 177.634.392 B; YOLOX-L ONNX 216.746.733 B; DWPose TorchScript 135.059.124 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en precisión original (ckpt, safetensors, ONNX, TorchScript) |
| Idiomas soportados | No aplica (entrada de imagen; sin capacidades de texto) |
| Licencia | Mixta: SAM License (SAM 3D Body, Meta), Apache-2.0 (Depth-Anything-V2, DWPose), MIT (BiRefNet, YOLOX); el adapter asociado es de uso no comercial |
| Formato de pesos | `model.ckpt`, `model.safetensors`, `mhr_model.pt`, `.onnx`, `.torchscript.pt` y un zip agregado `arkv-models-2026-12-13-noadapter.zip` (3.724.622.795 B, SHA256 `f98c97df45ad2da35dc6f28e3cdedd801611a0ca1dcb0d23859b069cc0567cc2`) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco pipelines de visión independientes, cada uno con su propia arquitectura y su propio entrenamiento upstream, del que este mirror no aporta detalles:

- `sam3dbody/`: SAM 3D Body de Meta, con backbone DINOv3, que regresa parámetros de cuerpo humano (pose y forma, formato MHR) desde una única imagen. Se conservan solo `model.ckpt`, `model_config.yaml`, `assets/mhr_model.pt`, `LICENSE` y `README.md`; los notebooks, scripts de evaluación y material de demo (unos 333 ficheros, 65 MB) se eliminaron el 2026-12-13.
- `depth/DepthAnythingV2-Base-hf/`: Depth-Anything-V2 Base en formato Hugging Face (`model.safetensors`), para profundidad monocular.
- `birefnet/BiRefNet_lite/`: BiRefNet lite, segmentación de primer plano (máscara de persona).
- `controlnet/yzd-v/DWPose/`: detector YOLOX-L en ONNX (`yolox_l.onnx`).
- `controlnet/hr16/DWPose-TorchScript-BatchSize5/`: estimador de pose DWPose en TorchScript con batch size 5 (`dw-ll_ucoco_384_bs5.torchscript.pt`).

No se documenta en la información disponible ningún proceso de entrenamiento, dataset, número de tokens ni técnicas de ajuste (RLHF/DPO) para estos componentes. Tampoco hay innovaciones declaradas más allá de las propias de cada modelo upstream. El directorio `controlnet/` (DWPose) es opcional como respaldo si se usa únicamente la cadena de SAM 3D Body.

## Capacidades

- Estimación de pose y forma corporal 3D a partir de una sola imagen (SAM 3D Body).
- Generación de mapas de profundidad monocular (Depth-Anything-V2 Base).
- Segmentación de primer plano / máscara de persona (BiRefNet lite).
- Detección de personas con YOLOX-L (DWPose).
- Estimación de pose 2D con DWPose en TorchScript, con batch de 5.
- Integración como proveedor de referencias (pose, profundidad, máscara) para el adapter Anima Role-Ref-KV en Forge Neo.
- Sin capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Reproducción del pipeline de referencias en Forge Neo: descomprimir `arkv-models-2026-12-13-noadapter.zip` en la raíz de Forge para que la extensión `anima-role-ref-kv-forge` encuentre `webui/extensions/anima-role-ref-kv-forge/arkv/models/{sam3dbody,depth,birefnet,controlnet}/...` y deje de descargar de los upstream.
- Descarga selectiva por componente: usar `hf download --include "sam3dbody/*"` o `--include "depth/*" --include "birefnet/*"` para instalar solo lo necesario según el flujo de trabajo (por ejemplo, solo profundidad + máscara si no se usa pose 3D).
- Entorno con acceso restringido a Hugging Face o GitHub: el mirror evita depender de `jetjodh/sam-3d-body-dinov3`, `depth-anything/Depth-Anything-V2-Base-hf`, `ZhengPeng7/BiRefNet_lite`, `yzd-v/DWPose` y `hr16/DWPose-TorchScript-BatchSize5` de forma individual.
- Verificación de integridad en despliegues: el zip incluye `README_MODELS.txt` con bytes y SHA256 por fichero, y la model card publica el SHA256 del zip, lo que permite comprobar la descarga antes de montar el entorno.
- Flujos de control de pose en generación de imagen: alimentar ControlNet con las salidas de DWPose o con los mapas de profundidad de Depth-Anything-V2 para condicionar la generación de personajes.
- Segmentación de personajes para composición: usar BiRefNet lite para obtener máscaras de primer plano en pipelines de edición o inpainting.
- Reconstrucción 3D aproximada de cuerpo humano desde una foto: SAM 3D Body devuelve parámetros de forma y pose, útil para previsualización o para generar referencias de pose.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia por tamaño de pesos, SAM 3D Body suma unos 2,8 GB en `model.ckpt` + `mhr_model.pt`; Depth-Anything-V2 Base ~390 MB; BiRefNet lite ~178 MB; YOLOX-L ONNX ~217 MB; DWPose TorchScript ~135 MB. La suma de todos los componentes ronda los 3,7 GB en disco, por lo que la inferencia concurrente de todos ellos requiere varios GB de VRAM adicionales para activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, caben en GPU consumer con 8 GB o más si se ejecutan por separado.
- Cabe en GPU consumer: previsiblemente sí, componente a componente; no hay datos oficiales de consumo de VRAM.
- Opciones de despliegue: la extensión `anima-role-ref-kv-forge` de Forge Neo; los formatos ONNX y TorchScript permiten ejecución con ONNX Runtime y PyTorch respectivamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo único sino un mirror de varios modelos de visión; no se proporcionan datos comparativos con alternativas.

## Limitaciones y advertencias

- El repositorio no es el autor original de ninguno de los modelos; solo empaqueta y reorganiza pesos de terceros.
- Licencias mixtas: SAM 3D Body está sujeto a la SAM License de Meta; Depth-Anything-V2 y DWPose a Apache-2.0; BiRefNet y YOLOX a MIT. Cualquier uso comercial debe revisar cada licencia upstream por separado.
- El adapter `anima-role-ref-kv-v3.1.safetensors` no se incluye y tiene licencia no comercial; se obtiene con `python install.py --fetch-adapter` desde `AnticPan/Anima-Role-Ref-KV`.
- El mirror no añade licencia propia ni concede derechos adicionales; si los autores originales solicitan la retirada, el contenido puede desaparecer.
- Se eliminaron los notebooks, scripts de evaluación y demos del paquete de SAM 3D Body (unos 333 ficheros, 65 MB), por lo que no hay ejemplos de uso ni utilidades de validación en el repo.
- No hay información sobre sesgos, tasas de alucinación (no aplica a modelos de visión) ni rendimiento medido.
- La fecha de creación indicada (2026-12-10) y la de actualización (2026-12-12) son las reportadas por la plataforma; no hay más contexto temporal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/longxianshen/anima-role-ref-kv-models
- Zip agregado: https://huggingface.co/longxianshen/anima-role-ref-kv-models/resolve/main/arkv-models-2026-12-13-noadapter.zip
- Plugin `anima-role-ref-kv-forge`: https://github.com/373AA/anima-role-ref-kv-forge
- Releases del plugin (sin pesos): https://github.com/373AA/anima-role-ref-kv-forge/releases/latest
- Adapter original (no comercial): https://huggingface.co/AnticPan/Anima-Role-Ref-KV
- Galería de poses: https://github.com/anhao/ai-pose-gallery-zh
- SAM 3D Body (mirror comunitario): https://huggingface.co/jetjodh/sam-3d-body-dinov3
- Depth-Anything-V2 Base HF: https://huggingface.co/depth-anything/Depth-Anything-V2-Base-hf
- BiRefNet lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- DWPose (YOLOX): https://huggingface.co/yzd-v/DWPose
- DWPose TorchScript: https://huggingface.co/hr16/DWPose-TorchScript-BatchSize5
