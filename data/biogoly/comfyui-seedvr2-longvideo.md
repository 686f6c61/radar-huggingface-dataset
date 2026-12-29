# Biogoly/ComfyUI-SeedVR2-LongVideo

## Resumen

ComfyUI-SeedVR2-LongVideo es un paquete de nodos personalizados y flujos de trabajo (workflows) para ComfyUI, desarrollado por el usuario Biogoly, que permite aplicar el modelo de restauracion y reescalado de video SeedVR2 sobre clips largos mediante procesado por lotes con solapamiento. El repositorio no contiene pesos de modelo propios: distribuye ficheros JSON de workflow, codigo de nodos y documentacion, y los pesos (SeedVR2 3B INT8, VAE, RIFE) se descargan por separado desde otros repositorios.

Su relevancia practica esta en resolver una limitacion concreta de SeedVR2 en ComfyUI: la VRAM disponible solo permite procesar ventanas cortas de fotogramas, de modo que el proyecto segmenta la secuencia en fragmentos solapados, restaura cada uno y compone el resultado, ademas de interpolar fotogramas con RIFE y reinyectar el audio original. La version 2.1 anade la opcion de repartir la restauracion entre dos GPU NVIDIA en paralelo.

El publico objetivo son usuarios de ComfyUI dedicados a postproduccion y restauracion de video, no desarrolladores que busquen un modelo de lenguaje. No hay informacion sobre arquitectura de red neuronal propia, parametros o contexto: es un componente de orquestacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de nodos personalizados y workflows para ComfyUI (orquestacion de SeedVR2 y RIFE); no define arquitectura de modelo propia |
| Parametros totales | No disponible (los pesos externos referenciados: SeedVR2 3B INT8; RIFE v4.26; H3 MiniMax pruned INT8) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; procesa ventanas de fotogramas (ejemplo documentado: 33 fotogramas con solapamiento configurable) |
| Tipos de cuantizacion | Los pesos referenciados usan INT8 (`seedvr2_3b_int8_convrot.safetensors`, `MiniMax_H3_FL2VA_pruned_int8_convrot.safetensors`) y FP16/FP32 para VAE y upscaler |
| Idiomas soportados | Ingles (segun metadatos del repo); la herramienta no procesa texto |
| Licencia | MIT |
| Formato de pesos | No incluye pesos. Los workflows y nodos son JSON y Python; los pesos externos estan en safetensors y GGUF no esta mencionado |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de codigo de integracion. El paquete contiene `__init__.py` y `nodes.py` en la raiz del directorio de `custom_nodes`, junto con varios workflows JSON (`SeedVR2_LongVideo_RIFE_v2.1.json`, `v2.0`, `LongVideo_H3_RIFE_v2.0.json` y `SeedVR2_LongVideo_Upscale_v1.4.json`). La logica de procesado divide el video en lotes de fotogramas que se solapan (`overlap_frames`, `chunk_seconds`), invoca SeedVR2 sobre cada ventana, y suelda las salidas; el nodo auxiliar `SeedVR2TemporalChunk auto` gestiona la division automatica de ventanas.

Los pipelines subyacentes son dos: SeedVR2 (restauracion y superresolucion de video, con un modelo de difusion de 3B parametros en INT8) y RIFE v4.26 (interpolacion de fotogramas). Opcionalmente se incluye un flujo H3 basado en MiniMax_H3 para "redibujado" Regen2K con refinamiento de rostros pequenos, y un upscaler latente 3D. Tras el procesado se copia de vuelta el audio original al contenedor MKV de salida via FFmpeg y VideoHelperSuite. No hay informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones tecnicas de red neuronal en la documentacion proporcionada: toda la innovacion descrita es de ingenieria de pipelines (lotizado con solapamiento, doble GPU con `--cuda-device all` y requisito de misma compute capability CUDA).

## Capacidades

- Escalado de video por lotes solapados: el workflow por defecto duplica anchura, altura y tasa de fotogramas (un clip 1920x1080 a 24 fps produce 3840x2160 a 48 fps).
- Interpolacion de fotogramas nativa mediante RIFE v4.26, con multiplicador de FPS configurable.
- Restauracion de video con SeedVR2 3B INT8, con control de fidelidad y velocidad (por ejemplo, dimensiones de trabajo al 70%).
- Copia del audio original al fichero de salida MKV.
- Flujo alternativo H3 (MiniMax) para redibujado Regen2K con refinamiento opcional de rostros pequenos.
- Ejecucion en una o dos GPU NVIDIA en paralelo (v2.1, `dual_gpu`), requiriendo compute capability CUDA identica y VRAM suficiente en cada tarjeta para una copia independiente del modelo y una ventana.
- Ajuste de calidad mediante parametros explicitos: `scale`, `max_megapixels`, `overlap_frames`, `chunk_seconds`.
- Integracion con VideoHelperSuite (VHS 1.7.9) para planificacion de lotes y escritura de salida.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento; no es un modelo generativo de texto.

## Casos de uso

- Restauracion de archivo audiovisual: aplicar SeedVR2 con lotizado solapado sobre grabaciones largas de baja resolucion (por ejemplo DV o cintas digitalizadas) para obtener copias 4K, ajustando `overlap_frames` para minimizar cambios visibles en las juntas entre lotes.
- Reexportacion de material 1080p24 a 4K48: el workflow por defecto duplica dimensiones y FPS, adecuado para entregas de archivo o piezas de stock que requieren tasa de fotogramas superior.
- Postproduccion con hardware limitado: el parametro `max_megapixels` (por ejemplo 2 MP) y el porcentaje de dimensiones de trabajo (70%) permiten procesar clips largos en tarjetas consumer sin agotar VRAM.
- Aceleracion con dos GPU: en estaciones con dos NVIDIA de misma compute capability, activar `dual_gpu` reduce el tiempo total de restauracion al repartir las ventanas entre ambas tarjetas.
- Redibujado generativo de planos: el flujo H3 (MiniMax) con refinamiento de rostros pequenos sirve para reconstruir detalle en planos de archivo, comparando siempre a igual tamano de salida con SeedVR2 para detectar artefactos o parpadeo.
- Integracion en un pipeline de ComfyUI automatizado: instalar el paquete en `custom_nodes` y encolar el workflow JSON permite procesar lotes de clips desde la interfaz o mediante scripts, con salida en `ComfyUI/output/video/`.
- Evaluacion de calidad y tiempos: la documentacion recomienda cronometrar varios lotes de metraje representativo antes de lanzar un render largo, ya que un unico lote omite el trabajo repetido en las juntas y subestima el coste real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion solo aporta referencias cualitativas (por ejemplo, que el preset de SeedVR2 convierte una fuente 1280x720 en 2560x1440, mientras H3 apunta a unos 1920x1080, y que la comparacion de tiempos debe hacerse a igual dimension de salida) sin cifras de throughput ni latencia.

## Requisitos de hardware

- VRAM: no disponible en cifras; la documentacion indica que cada tarjeta debe tener VRAM suficiente para una copia independiente del modelo y una ventana. Con el modelo SeedVR2 3B INT8, esto implica al menos varios GB por instancia, a confirmar en pruebas propias.
- GPU recomendadas: no se enumeran modelos concretos; se exige NVIDIA con CUDA y, para doble GPU, compute capability identica entre ambas tarjetas.
- Tarjetas consumer: no se confirma compatibilidad con modelos concretos (RTX 4090, etc.); la reduccion de `max_megapixels` y de las dimensiones de trabajo sugieren que el flujo esta pensado para caber en GPUs de consumo, pero no hay cifras verificadas.
- Despliegue: ComfyUI 0.46.0 como version probada, VideoHelperSuite 1.7.9, FFmpeg y, para H3, ComfyUI-H3-Video-Upsampler. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Instalacion: clonar el repo en `ComfyUI/custom_nodes`, reiniciar ComfyUI, refrescar el navegador y abrir el JSON del workflow; en instalaciones ZIP, respaldar el directorio antiguo y extraer el nuevo manteniendo una sola copia con `__init__.py` y `nodes.py` en la raiz.
- Latencia y throughput: no disponibles; se recomienda medir con varios lotes representativos antes del render largo.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Biogoly/ComfyUI-SeedVR2-LongVideo | Nodos y workflows de ComfyUI para video largo | No aplica (pesos externos: SeedVR2 3B, RIFE v4.26, H3) | Ventanas de fotogramas con solapamiento configurable (ej. 33 fotogramas) | MIT | Hugging Face y GitHub |
| SeedVR2 (pesos base) | Modelo de restauracion y superresolucion de video | 3B (variante INT8) | Ventana limitada por VRAM | No disponible en la informacion | Requiere descarga separada |
| ComfyUI-H3-Video-Upsampler (sandpies) | Nodos y workflow para redibujado H3 / Regen2K | Pesos MiniMax H3 pruned INT8 | No disponible | No disponible | GitHub, requerido para el flujo H3 |
| VideoHelperSuite (Kosinkadink) | Extension de ComfyUI para carga/escritura de video | No aplica | No aplica | No disponible | GitHub, dependencia |

## Limitaciones y advertencias

- No es un modelo de IA: no incluye pesos ni arquitectura; el rendimiento depende por completo de los modelos externosSeedVR2, RIFE y H3.
- Riesgo de artefactos en las juntas entre lotes solapados: la documentacion advierte de posibles cambios visibles y recomienda inspeccionar las uniones y ajustar `overlap_frames` (8 a 4) o `chunk_seconds`.
- Riesgo de parpadeo o textura inventada en el flujo H3: la guia indica comparar el mismo detalle en movimiento a lo largo de varios fotogramas y volver a SeedVR2 si aparecen artefactos.
- Las comparaciones de tiempo y calidad entre presets no son directas: los tamanos de salida difieren (2560x1440 frente a 1920x1080 sobre la misma fuente), por lo que hay que igualar `scale` o `max_megapixels`.
- El doble GPU exige misma compute capability CUDA y una copia completa del modelo por tarjeta; con VRAM insuficiente en cualquiera de las dos no funcionara.
- Requiere versiones concretas y probadas (ComfyUI 0.46.0, VHS 1.7.9); en instalaciones ZIP hay que evitar copias duplicadas del nodo en `custom_nodes`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un proyecto recien creado y sin validacion de la comunidad; conviene tratarlo como experimental.
- Licencia MIT para el codigo, pero las licencias de los pesos externos (SeedVR2, MiniMax H3, RIFE) no se especifican en la informacion disponible y deben verificarse antes de uso comercial.
- Documentacion solo en ingles; no hay garantia de soporte de sistemas de video no estandar (codecs, contenedores o tasas de fotogramas extranos) mas alla de lo indicado con FFmpeg y VHS.
- No hay informacion sobre sesgos, porque la herramienta no genera contenido de texto ni decisiones; los sesgos relevantes serian los de los modelos subyacentes, no descritos aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo
- Codigo fuente en GitHub (commit eae485c): https://github.com/biogoly/ComfyUI-SeedVR2-LongVideo/tree/eae485c35ac2e33107258e9ee18c075a00fd519e
- Changelog: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/blob/main/CHANGELOG.md
- Workflow SeedVR2 + RIFE v2.1: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/resolve/main/workflows/SeedVR2_LongVideo_RIFE_v2.1.json
- Workflow SeedVR2 + RIFE v2.0: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/resolve/main/workflows/SeedVR2_LongVideo_RIFE_v2.0.json
- Workflow H3 + RIFE v2.0: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/resolve/main/workflows/LongVideo_H3_RIFE_v2.0.json
- Workflow SeedVR2 v1.4: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/resolve/main/workflows/SeedVR2_LongVideo_Upscale_v1.4.json
- FasterWhisper/VideoHelperSuite: https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite
- ComfyUI-H3-Video-Upsampler: https://github.com/sandpies/ComfyUI-H3-Video-Upsampler
- Pesos RIFE v4.26: https://huggingface.co/Comfy-Org/Frame-Interpolation/resolve/main/frame_interpolation/rife_v4.26.safetensors
