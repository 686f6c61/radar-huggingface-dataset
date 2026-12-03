# develephant/Qwen-Image-Edit

## Resumen

Qwen-Image-Edit es un repositorio de empaquetado (repackaging) publicado por el usuario develephant en Hugging Face, que recopila en un unico lugar los pesos del modelo de edicion de imagenes Qwen-Image-Edit en sus variantes 2509 y 2511, junto con el modelo FireRed-Image-Edit-1.0 y varios LoRA de terceros. No se trata de un modelo entrenado desde cero por este autor, sino de una agregacion de ficheros en formato single-file safetensors lista para usarse directamente en ComfyUI.

El modelo subyacente, Qwen-Image-Edit, es un modelo de difusion para edicion de imagenes por instrucciones en lenguaje natural desarrollado por el equipo Qwen (Alibaba). Este repositorio facilita su despliegue en flujos de trabajo de ComfyUI al incluir los ficheros en distintas precisiones (bf16, fp8 e4m3fn, fp8mixed, int8 convrot) y los LoRA asociados para tareas como cambio de angulo, fusion, reiluminacion, migracion de luz o conversion de "anything to real".

Es relevante para desarrolladores e investigadores que quieran experimentar con edicion de imagenes mediante difusion sin tener que convertir pesos ni resolver dependencias, ya que todo el material esta empaquetado y documentado con rutas de instalacion y workflows oficiales. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones de los modelos base y de los LoRA incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (texto-a-imagen / edicion de imagen); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp8 e4m3fn, fp8mixed, int8 convrot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file, para ComfyUI) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen-Image-Edit. Por los tags y el pipeline declarado (diffusion-single-file), se trata de un modelo de difusion orientado a edicion de imagenes condicionada por instrucciones textuales. El repositorio incluye variantes de los modelos Qwen-Image-Edit, Qwen-Image-Edit-2509 y Qwen-Image-Edit-2511, ademas de FireRed-Image-Edit-1.0, lo que sugiere que el autor ha consolidado distintas generaciones y un modelo alternativo en un unico paquete.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste fino por preferencias. Los LoRA incluidos (Multiple-angles, Fusion, Relight, Light-Migration, Anything2RealAlpha, White_to_Scene) son ajustes de bajo rango publicados por terceros (dx8152, lrzjason) que anaden capacidades especificas de edicion sobre el modelo base.

## Capacidades

- Edicion de imagenes guiada por instrucciones en lenguaje natural (image editing por prompt).
- Variantes temporales del modelo base: 2509 y 2511, con posibles mejoras incrementales entre versiones.
- Capacidades adicionales mediante LoRA: cambio de angulo de camara (Multiple-angles), fusion de imagenes (Fusion), reiluminacion (Relight), migracion de iluminacion (Light-Migration), conversion de "cualquier cosa a real" (Anything2RealAlpha) y transformacion de fondo blanco a escena (White_to_Scene).
- Integracion nativa con ComfyUI mediante workflows oficiales publicados por Comfy-Org.
- Soporte de cuantizaciones bf16, fp8 e int8 para adaptarse a distintos presupuestos de VRAM.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues explicitas.

## Casos de uso

- Edicion fotografica asistida por prompt: un usuario describe el cambio deseado ("cambia el fondo a una playa al atardecer") y el modelo aplica la edicion sobre la imagen de entrada, util para retoque rapido sin herramientas manuales.
- Generacion de variaciones de producto: combinando el LoRA Multiple-angles se pueden obtener vistas del mismo objeto desde distintos angulos, adecuado para catalogos de e-commerce.
- Reiluminacion de escenas: con el LoRA Relight se puede recolocar la iluminacion de una fotografia para integrarla en un entorno distinto, util en postproduccion audiovisual.
- Conversion de bocetos o renders a imagen realista: el LoRA Anything2RealAlpha permite transformar ilustraciones o renders 3D en imagenes fotorealistas para presentaciones de diseno.
- Prototipado en ComfyUI: los workflows oficiales permiten a disenadores e investigadores montar pipelines de edicion en pocos minutos, sin escribir codigo.
- Investigacion en difusion: el paquete con multiples cuantizaciones y LoRA sirve como banco de pruebas para comparar precisiones (bf16 vs fp8 vs int8) y su impacto en la calidad de edicion.
- Automatizacion de edicion por lotes: al estar en formato single-file safetensors, se puede integrar en scripts que procesen lotes de imagenes con un mismo prompt o LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; dependeria del tamano real del modelo base y de la cuantizacion elegida (bf16 > fp8 > int8).
- GPU recomendadas: no disponible. Por el uso de cuantizaciones fp8 e int8, es plausible que funcione en GPUs consumer modernas, pero no hay datos confirmados.
- Compatibilidad con GPU consumer: no confirmada; las variantes int8_convrot y fp8mixed sugieren intencion de reducir requisitos, pero no se especifican minimos.
- Opciones de despliegue: ComfyUI (soporte nativo y workflows oficiales). Otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a modelos de difusion de este tipo o no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-Image-Edit (este repo) | no disponible | no disponible | Apache 2.0 | Hugging Face, ComfyUI | Repackaging con multiples cuantizaciones y LoRA |
| FireRed-Image-Edit-1.0 | no disponible | no disponible | no disponible | Hugging Face | Modelo base alternativo incluido en el paquete |
| Qwen-Image-Edit-2509 / 2511 | no disponible | no disponible | no disponible | Hugging Face | Versiones oficiales del modelo base Qwen |

No se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Este repositorio es un repackaging de terceros; no es el repositorio oficial del modelo Qwen-Image-Edit. La calidad y actualizacion dependen del autor develephant.
- La licencia Apache 2.0 se declara a nivel de repositorio, pero conviene verificar las licencias de los modelos base (Qwen, FireRed) y de cada LoRA incluido antes de uso comercial.
- El repositorio ocupa 288,2 GB, lo que implica requisitos de almacenamiento considerables y descargas largas.
- No hay informacion sobre sesgos, riesgo de alucinacion visual o limitaciones de idioma del modelo base en la documentacion proporcionada.
- Al ser modelos de difusion, pueden generar ediciones inconsistentes, artefactos o resultados no fieles al prompt; se recomienda validacion humana en produccion.
- Los enlaces a repositorios de LoRA en la model card contienen alguna inconsistencia (por ejemplo, un LoRA aparece enlazado a dos repositorios distintos), lo que puede complicar la trazabilidad.
- No se documentan requisitos minimos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/develephant/Qwen-Image-Edit
- Modelo base Qwen-Image-Edit: https://huggingface.co/Qwen/Qwen-Image-Edit
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Modelo base Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelo base FireRed-Image-Edit-1.0: https://huggingface.co/FireRedTeam/FireRed-Image-Edit-1.0
- LoRA Light-Migration: https://huggingface.co/dx8152/Qwen-Edit-2509-Light-Migration
- LoRA Multiple-angles: https://huggingface.co/dx8152/Qwen-Edit-2509-Multiple-angles
- LoRA Fusion: https://huggingface.co/dx8152/Qwen-Image-Edit-2509-Fusion
- LoRA Relight: https://huggingface.co/dx8152/Qwen-Edit-2509-Relight
- LoRA Anything2RealAlpha: https://huggingface.co/lrzjason/QwenEdit-Anything2Real_Alpha
- Workflow Qwen Image Edit 2509: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_edit_2509.json
- Workflow Qwen Image Edit 2511 Int8: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_edit_2511_int8.json
- Workflow Qwen Image Edit 2511 (Material Replacement): https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_edit_2511.json
