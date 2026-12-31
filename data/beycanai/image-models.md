# beycanai/image-models

## Resumen

`beycanai/image-models` no es un modelo individual, sino un repositorio agregador de pesos de generacion y edicion de imagen para ComfyUI, organizado por familias y replicando la estructura de carpetas `models/` de ComfyUI. Lo mantiene el usuario beycanai y agrupa checkpoints de difusion, text encoders, VAE, LoRAs y ControlNets de terceros, copiados sin modificacion desde sus fuentes originales salvo que la tabla indique lo contrario. El repositorio ocupa 175,9 GB, acumula 3442 descargas y 1 like, y se actualizo el 31 de diciembre de 2026.

El paquete cubre cuatro familias principales: Qwen-Image (generacion y edicion, versiones 2511 y 2512), Z-Image Turbo, Krea 2 y Kandinsky ImageSR 2.0, con una familia adicional mencionada de forma parcial (MiniMax H3 Image) cuyo listado aparece truncado en la model card. La mayoria de los checkpoints de difusion y los text encoders estan cuantizados en INT8 con la tecnica ConvRot, orientada a reducir huella de memoria en GPUs de consumo, y se acompanan de LoRAs de destilado de 4 pasos (Lightning de lightx2v) para acelerar la inferencia.

Su relevancia practica es de empaquetado y reproducibilidad: un unico comando de descarga deja un ComfyUI listo con modelos, encoders, VAE y adaptadores de control (depth, pose, identidad, inpainting, estilo, multi-angulo). La contrapartida es una licencia mixta y heterogenea, con pesos bajo Apache-2.0, MIT, la Krea 2 Community License y permisos especificos de Civitai, lo que obliga a revisar terminos por archivo antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (agregador de multiples modelos de difusion; sin arquitectura propia) |
| Parametros totales | No disponible (varia por archivo; repo de 175,9 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ConvRot (mayoria de checkpoints y text encoders), bf16 (LoRAs, algunos VAE) |
| Idiomas soportados | No disponible |
| Licencia | `other`: licencia mixta por archivo (Apache-2.0, MIT, Krea 2 Community License, Civitai permissions, Krea 2 Identity Edit V2 License) |
| Formato de pesos | safetensors, empaquetado como single-file para ComfyUI |

## Arquitectura y entrenamiento

El repositorio no define arquitectura ni proceso de entrenamiento propios: distribuye pesos de difusion latente de terceros con sus text encoders, VAE y adaptadores. Las familias incluidas son Qwen-Image 2512 (generacion), Qwen-Image-Edit 2511 (edicion) con encoder `qwen_2.5_vl_7b_int8_convrot`, Z-Image Turbo con encoder `qwen_3_4b_int8_convrot`, Krea 2 en variantes raw y turbo con encoder `qwen3vl_4b_int8_convrot`, y Kandinsky ImageSR 2.0 para superresolucion. Los VAE provienen de Qwen-Image, Wan 2.1 (incluida una variante de reescalado 2x reconvertida a bf16 por el autor) y Z-Image Turbo.

La innovacion tecnica destacable es la cuantizacion INT8 ConvRot aplicada a los checkpoints de difusion, los text encoders y algunos ControlNets (Qwen-Image-2512-Fun-Controlnet-Union 2602, InstantX ControlNet-Union y Z-Image-Turbo-Fun-Controlnet-Union 2.1). Los ControlNets en INT8 ConvRot requieren la extension `ComfyUI-ConvRot-ControlNet`. El flujo descrito exige `ComfyUI-BCNodes`, y los archivos de Kandinsky ImageSR 2.0 y los LoRAs de depth, pose y style reference de Krea 2 se descargan automaticamente en el primer uso. No se documentan datos de entrenamiento, volumen de tokens ni etapas de RLHF o DPO para ningun componente.

## Capacidades

- Generacion de imagen texto-a-imagen con Qwen-Image 2512, Z-Image Turbo y Krea 2 (raw y turbo).
- Edicion de imagen guiada por instrucciones con Qwen-Image-Edit 2511, incluyendo LoRAs de multiple-angulo, consistencia de edicion, face swap y mezcla de roles/escena.
- Edicion de identidad e inpainting en Krea 2 mediante LoRAs especificos (`krea2_identity_edit_v1_2`, `krea2_identity_edit_v2`, `krea2_general_edit_v2`, `krea2_inpaint_edit_v2`).
- Superresolucion de imagen con Kandinsky ImageSR 2.0, mas upscaling de VAE 2x (Wan 2.1, variante image-only) y un modelo de upscaling en espacio latente.
- Control condicional de la generacion con ControlNets Union (Qwen-Image e InstantX) y LoRAs de depth y pose (OpenPose) para Krea 2, y referencias de estilo.
- Generacion acelerada por destilado: LoRAs Lightning de 4 pasos para Qwen-Image 2512, Qwen-Image-Edit 2511 y Qwen-Image, mas un LoRA turbo de rango 64 para Krea 2.
- Integracion directa en ComfyUI mediante descarga por arbol de carpetas y nodos de `ComfyUI-BCNodes`.
- No se documentan capacidades de tool calling, agentes, audio, video, ni soporte multilingue explicito.

## Casos de uso

- Canal de generacion de imagenes en produccion con ComfyUI: un `hf download beycanai/image-models --local-dir ComfyUI/models` deja disponibles checkpoints, encoders y VAE listos para pipelines de texto-a-imagen sin ensamblaje manual de dependencias.
- Edicion fotografica conversacional: Qwen-Image-Edit 2511 permite modificar una imagen existente con instrucciones en lenguaje natural, y los LoRAs de consistencia y multiple-angulo mantienen la identidad y permiten rotaciones de punto de vista para catalogos de producto.
- Superresolucion de material de archivo: Kandinsky ImageSR 2.0 junto con el VAE de reescalado 2x y el upscaler latente permiten pasar imagenes de baja resolucion a resoluciones de impresion o retoque dentro del mismo grafo.
- Prototipado visual acelerado: los LoRAs Lightning de 4 pasos reducen el numero de pasos de muestreo frente a la generacion completa, adecuado para iteracion creativa rapida y pruebas de concepto.
- Control estructural en diseno y arquitectura: los ControlNets Union y los LoRAs de depth y pose condicionan la composicion a mapas de profundidad, esqueletos OpenPose o mapas de borde, util para bocetos, storyboards y maquetas.
- Inpainting y retoque dirigido: los LoRAs de inpaint y edicion general de Krea 2 permiten sustituir objetos o regiones concretas sin regenerar la escena completa, aplicable a retoque de ecommerce y limpieza de material grafico.
- Personajes consistentes en series visuales: los LoRAs de identidad y face swap cubren la coherencia de personaje entre planos en ilustracion, comics y contenido promocional.
- Estandarizacion de entorno de investigacion: al conservar los archivos sin cambios salvo los casos marcados como modificados, el repositorio sirve como snapshot reproducible de pesos y licencias para comparativas entre familias (Qwen-Image, Z-Image Turbo, Krea 2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible en la model card. El repositorio no publica requisitos por archivo ni mediaciones de memoria; los checkpoints de difusion y los text encoders estan en INT8 ConvRot, lo que reduce la huella frente a pesos bf16, pero sin cifras concretas no puede estimarse la VRAM exacta.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probable, dado el uso de cuantizacion INT8 orientada a reducir memoria y la integracion explicita con ComfyUI, pero no se especifican modelos de GPU verificados.
- Despliegue: ComfyUI es el entorno de referencia, con la extension `ComfyUI-BCNodes` y, para los ControlNets en INT8 ConvRot, `ComfyUI-ConvRot-ControlNet`. Tambien se referencian `ComfyUI-VAE-Utils` para el upscaling latente. No hay datos de soporte en vLLM, TGI, llama.cpp ni Ollama, que no aplican a modelos de difusion de este tipo.
- Almacenamiento: 175,9 GB para el repositorio completo; la descarga puede acotarse por carpetas o archivos individuales si no se necesitan todas las familias.
- Latencia y throughput: no disponible; dependera del checkpoint, del uso de LoRAs de 4 pasos y del hardware.

## Comparativa con modelos similares

| Aspecto | beycanai/image-models | Comfy-Org/Qwen-Image_ComfyUI | Comfy-Org/Krea-2 | kandinskylab/Kandinsky-ImageSR-2.0 |
|---|---|---|---|---|
| Tipo | Agregador multi-familia | Repack de una familia | Repack de una familia | Modelo de superresolucion |
| Cobertura | Qwen-Image, Z-Image Turbo, Krea 2, Kandinsky ImageSR 2.0, mas MiniMax H3 (listado truncado) | Qwen-Image | Krea 2 | Kandinsky ImageSR 2.0 |
| Cuantizacion | INT8 ConvRot y bf16 | No disponible | No disponible | INT8 ConvRot (repo del autor del modelo) |
| Extras incluidos | LoRAs, ControlNets, VAE, upscalers, text encoders | VAE y repack | Checkpoints, LoRAs, encoder | VAE |
| Licencia | Mixta por archivo | Apache-2.0 | Krea 2 Community License | MIT |
| Ventaja | Descarga unica y entorno completo | Procedencia oficial por familia | Procedencia oficial por familia | Especializado en upscaling |

La comparativa es a nivel de empaquetado y no de rendimiento, ya que no hay datos de benchmarks para ninguno de los componentes en la informacion disponible. Frente a los repositorios de Comfy-Org, este agregador aporta variedad de familias y adaptadores ya cuantizados, a cambio de una gestion de licencias mas compleja.

## Limitaciones y advertencias

- Licencia mixta: el repositorio declara `license: other` y cada archivo conserva la licencia de su fuente. Conviven Apache-2.0, MIT, la Krea 2 Community License, la Krea 2 Identity Edit V2 License y permisos de Civitai con condiciones especificas (credit required y uso comercial limitado al servicio de generacion de Civitai). Es obligatorio verificar los textos en `licenses/` archivo por archivo antes de cualquier despliegue comercial.
- Componentes no comerciales: los checkpoints y LoRAs derivados de Krea 2 estan sujetos a la Krea 2 Community License, mas restrictiva que Apache-2.0; no deben tratarse como equivalentes al bloque Qwen-Image.
- Dependencias de terceros no triviales: los ControlNets en INT8 ConvRot requieren una extension especifica (`ComfyUI-ConvRot-ControlNet`) y el flujo general `ComfyUI-BCNodes`; sin ellas los grafos no funcionan.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente, artefactos en manos, texto ilegible o fidelidad inexacta a la instruccion, especialmente con LoRAs de 4 pasos donde el muestreo reducido baja el detalle.
- Archivos modificados: la variante `qwen_image_vae_wan2.1_2x.safetensors` (bf16), `z_image_vae_bf16.safetensors` y los ControlNets reint cuantizados a INT8 ConvRot difieren del original; conviene validar su comportamiento antes de sustituir archivos oficiales.
- VAE de terceros: el repositorio usa como VAE de Qwen-Image el VAE de Wan 2.1, no necesariamente el VAE canonico de Qwen-Image; puede haber diferencias sutiles de color o detalle respecto al flujo oficial.
- Trazabilidad: aunque el autor afirma que cada archivo se copia sin cambios salvo indicacion expresa, no se publican hashes ni datos de benchmarks que permitan verificar equivalencia numerica con las fuentes.
- Listado incompleto en documentacion: la seccion de MiniMax H3 Image aparece truncada en la model card, por lo que se desconoce su contenido real y sus licencias.
- Sin informacion sobre sesgos, idiomas ni moderacion: no hay datos publicados sobre sesgos demograficos, filtros de contenido o rendimiento en idiomas distintos del ingles en las instrucciones, ni sobre politicas de seguridad de las familias subyacentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/image-models
- Nodos de ComfyUI asociados: https://github.com/0xBeycan/ComfyUI-BCNodes
- Extension para ControlNets ConvRot: https://github.com/0xBeycan/ComfyUI-ConvRot-ControlNet
- Utilidades de VAE y upscaling latente: https://github.com/spacepxl/ComfyUI-VAE-Utils
- LoRA de mezcla de roles y escena (Civitai): https://civitai.com/models/2142049
