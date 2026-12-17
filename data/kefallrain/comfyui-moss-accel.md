# kefallrain/comfyui-moss-accel

## Resumen

`kefallrain/comfyui-moss-accel` no es un modelo de IA generativa en sentido estricto, sino un paquete de nodos personalizados para ComfyUI que acelera la inferencia de MOSS-Image, un modelo de difusion de generacion de imagenes. Lo desarrolla el usuario kefallrain y se distribuye bajo licencia Apache 2.0. Su funcion es reducir el numero de pasadas del DiT (Diffusion Transformer) por imagen mediante una combinacion de pasos con CFG completo, pasos solo con prompt positivo que reutilizan la guia y pasos omitidos con extrapolacion lineal en el espacio `x0`.

El nodo se instala copiando el directorio en `ComfyUI/custom_nodes/` y no tiene dependencias externas mas alla del propio ComfyUI (escrito contra la version v0.46.0, API V3 de nodos). El paquete incluye ademas dos cargadores de text encoder Qwen3.5-9B "slim" sin dependencias: uno para checkpoints INT8 por fila con activaciones BF16 de 7,94 GB (`MOSSRowW8A16CLIPLoader`) y otro para checkpoints W4A8/FP8 de 4,93 GB (`MOSSSlimCLIPLoader`), pensado para GPUs de 8 a 12 GB.

Su relevancia actual reside en que permite reducir el tiempo de generacion de imagenes de forma sustancial en hardware de consumo: en el flujo de dos pasadas incluido (`1024×1024` base de 25 pasos a `1456×1456` de refinado en 7 pasos con `denoise 0.35`), el preset `fast` + `refine` baja el tiempo mediano de `16,20 s` a `10,58 s` (+53,1% de rendimiento) en una RTX 5080. El repositorio no contiene pesos de modelo (tamano 0,0 GB): solo codigo, workflows y figuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: nodo de aceleracion para ComfyUI que opera sobre el DiT de MOSS-Image |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el nodo; los cargadores incluidos soportan INT8 por fila con activaciones BF16 (7,94 GB) y W4A8/FP8 (4,93 GB) para el text encoder Qwen3.5-9B |
| Idiomas soportados | No disponibles (la documentacion esta en ingles y chino simplificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (el nodo no incluye pesos); workflows en formato JSON de UI y API de ComfyUI |

## Arquitectura y entrenamiento

El componente principal es el nodo `MOSS-Image Accelerate`, que se coloca en la linea MODEL justo antes del sampler, despues del cargador de modelo, los LoRA y `ModelSamplingAuraFlow`. Su mecanismo se basa en que, con CFG mayor que 1, cada paso de muestreo cuesta normalmente dos pasadas del DiT (una para el prompt positivo y otra para el negativo). Tras un calentamiento con CFG completo, el nodo permite que los pasos programados evaluen solo el prompt positivo (`C`, reutilizando la guia, o `N`, sin guia en una pasada de denoise parcial) o que omitan el modelo y extrapolen linealmente sobre sigma en el espacio `x0` denoised (`S`).

Los presets definen patrones de pasos: `F` es un paso con CFG completo (dos pasadas), `C` un paso solo positivo que reutiliza la guia (una pasada), `S` un paso omitido (ninguna pasada) y `N` un paso solo positivo sin guia. El preset `refine` usa `N` y esta disenado para pasadas de denoise parcial. El preset `light` (calentamiento 0,32, patron `CF`) ahorra entre un 15% y un 17% de pasadas segun el numero de pasos (por ejemplo, 42/50 en 25 pasos y 83/100 en 50 pasos). El preset por defecto es `balanced`.

El paquete incluye dos cargadores de text encoder Qwen3.5-9B "slim" para checkpoints a los que se han eliminado los pesos no usados `lm_head`, `visual` y `mtp`. `MOSSRowW8A16CLIPLoader` carga el checkpoint INT8 por fila + BF16 de 7,94 GB mediante `ModelMMAP` y `ModelPatcherDynamic` con fichero respaldado de ComfyUI v0.46+ (ensamblado en 0,73 s, +0,13 GB de commit privado de CPU, con retroceso automatico a streaming sin mmap en versiones anteriores). Asigna directamente los parametros hoja no cuantizados en lugar de llamar a `layer.load_state_dict(..., strict=False)` para evitar un pico de RAM de ~22 GB en FP32 de ComfyUI v0.46 (issue Comfy-Org/ComfyUI#18019). `MOSSSlimCLIPLoader` realiza una inspeccion de claves safetensors solo de cabecera en menos de 1 ms para checkpoints W4A8/FP8 de 4,93 GB en GPUs de 8 a 12 GB.

## Capacidades

- Aceleracion de muestreo en MOSS-Image reduciendo el numero de pasadas del DiT por imagen (patrones `F`, `C`, `S` y `N`).
- Presets predefinidos (`light`, `balanced`, `fast`, `refine`, `fast_50`, `custom`) con calentamiento configurable y patrones de pasos.
- Registro por muestreo de una linea con preset, pasos, cobertura, plan y pasadas servidas (por ejemplo, `forwards 35 of 50 (plan 35), served F15 C5 S5`).
- Carga de text encoder Qwen3.5-9B "slim" en dos variantes: INT8 por fila con activaciones BF16 (7,94 GB) y W4A8/FP8 (4,93 GB).
- Inspeccion de cabecera safetensors en menos de 1 ms para checkpoints FP8/W4A8.
- Compatibilidad con LoRA de estilo (painterly y cel) mantenida a 2x de zoom segun la documentacion.
- Workflows de ejemplo listos para usar en formato UI y API de ComfyUI, con modulo A/B integrado para comparar contra el sampler sin acelerar.
- Soporte de pasadas de denoise parcial (coverage menor que 1,00) para refinado tras upscale.

## Casos de uso

- Generacion de imagenes en hardware de consumo: con el stack de dos pasadas de 2 megapixeles (`MOSS-Image-Base` INT8 + `SkipLayerGuidanceDiTSimple` en bloque 22 + `fast_50` + `refine`), una RTX 4060 Ti de 16 GB y 32 GB de RAM completa el render en 36,3 s de media, un 20,3% mas rapido que un render sin acelerar de 1 MP (45,5 s) y con el doble de pixeles.
- Flujos de trabajo con refinado por upscale: el preset `refine` esta disenado para pasadas de denoise parcial (por ejemplo, 7 pasos con `denoise 0.35` tras un upscale Lanczos a `1456×1456`), de modo que la segunda pasada cuesta 12/18 pasadas en lugar de 18/18.
- Iteracion rapida de prompts en produccion creativa: el preset `fast` reduce el tiempo mediano de 16,20 s a 10,58 s en una RTX 5080 manteniendo una nitidez de 0,985x respecto al flujo sin acelerar, lo que permite evaluar mas variaciones por sesion.
- Comparacion controlada A/B de calidad: el workflow de UI incluye un modulo A/B que ejecuta las mismas semillas por el sampler plano de `25 + 9` pasos y coloca cada etapa junto a la acelerada en un nodo de comparacion de imagenes; los nodos estan desactivados por defecto para no anadir coste.
- Despliegue en GPUs de 8 a 12 GB: el cargador `MOSSSlimCLIPLoader` con checkpoint W4A8/FP8 de 4,93 GB y la inspeccion de cabecera en menos de 1 ms permiten cargar el text encoder en equipos con poca VRAM.
- Integracion en pipelines de ComfyUI existentes: el nodo se inserta en la linea MODEL sin dependencias adicionales, por lo que se puede anadir a grafos ya existentes (UNETLoader, ModelSamplingAuraFlow, KSampler) y desactivar con `off` para recuperar el sampler plano.
- Generacion con LoRA de estilo: los resultados documentados mantienen intactos los LoRA de estilo painterly y cel a 2x de zoom, lo que permite usar la aceleracion en flujos con estilos personalizados.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes:

| Escenario | Hardware | Tiempo | Comparacion |
|---|---|---|---|
| Flujo de dos pasadas, `1024×1024` 25 pasos base + Lanczos `1456×1456` 7 pasos refine (`denoise 0.35`), `fast` + `refine`, 14 prompts | RTX 5080 | 10,58 s mediana | 16,20 s sin acelerar; +53,1% de rendimiento; nitidez 0,985x; RGB rel-L2 0,0645 frente al mismo seed sin acelerar |
| Stack de 2 MP: `fast_50` (`1248×832`, 50 pasos, euler/simple, CFG 3,0, 48/100 pasadas) + Lanczos 1,4x (`1728×1152`) + `refine` (9 pasos, `denoise 0,35`, 12/18 pasadas) | RTX 4060 Ti 16 GB, 32 GB RAM | 36,3 s de media (37,2-39,0 s con LoRA de estilo nativo de Base) | 45,5 s de un render sin acelerar de 1 MP; 20,3% mas rapido con el doble de pixeles |
| Flujo poster: Pass 1 de 12 pasos con CFG 1,0 (`euler/normal`) sobre `moss_opd_fast12_v1.safetensors` (`832×1216`) + Lanczos a `1152×1680` + Pass 2 `refine` de 7 pasos (CFG 2,5, `er_sde/simple`, `denoise 0,35`) | RTX 5080 | 6,10 s de extremo a extremo | No disponible |

Pasadas por imagen por preset frente al sampler plano (segun la tabla parcial de la model card):

| Preset | Calentamiento | Patron | 8 pasos | 15 pasos | 20 pasos | 25 pasos | 30 pasos | 50 pasos |
|---|---|---|---|---|---|---|---|---|
| `light` | 0,32 | `CF` | 16/16, 0% | 25/30, 17% | 34/40, 15% | 42/50, 16% | 50/60, 17% | 83/100, 17% |
| `balanced` (por defecto) | 0,32 | No disponible (tabla truncada) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa para el nodo (no tiene pesos). Los cargadores de text encoder incluidos estan dimensionados para 8-12 GB de GPU con el checkpoint W4A8/FP8 de 4,93 GB, y el checkpoint INT8 por fila con activaciones BF16 ocupa 7,94 GB.
- GPU recomendadas segun los datos publicados: RTX 5080 (flujos de dos pasadas y poster) y RTX 4060 Ti de 16 GB con 32 GB de RAM (stack de 2 MP).
- Cabe en GPU de consumo: si, segun los benchmarks en RTX 5080 y RTX 4060 Ti 16 GB; el cargador `MOSSSlimCLIPLoader` esta orientado a GPUs de 8 a 12 GB.
- Opciones de despliegue: ComfyUI v0.46.0 o superior con la API V3 de nodos; instalacion copiando o enlazando el directorio en `ComfyUI/custom_nodes/` y reiniciando ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un nodo de ComfyUI).
- Latencia y throughput: 10,58 s de mediana por imagen en el flujo de dos pasadas en RTX 5080 (+53,1% frente a 16,20 s); 36,3 s de media para un render de 2 MP en RTX 4060 Ti 16 GB; 6,10 s de extremo a extremo en el flujo poster de 12+7 pasos en RTX 5080.
- Requisito adicional de memoria: el cargador INT8 por fila evita un pico de RAM de ~22 GB en FP32 de ComfyUI v0.46 mediante asignacion directa de parametros hoja, con un commit privado de CPU de +0,13 GB.

## Comparativa con modelos similares

No se dispone de informacion sobre nodos o paquetes de aceleracion comparables en la documentacion proporcionada. La model card menciona como referencia indirecta el sampler plano de ComfyUI (sin aceleracion) y el flujo con `SkipLayerGuidanceDiTSimple`, pero no se aportan datos de otros aceleradores como para establecer una comparativa con parametros, contexto, rendimiento y licencia.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sampler plano de ComfyUI (referencia del autor) | No aplica | No aplica | 16,20 s en el flujo de dos pasadas en RTX 5080 | No disponible | Incluido en ComfyUI |
| Otros nodos de aceleracion de difusion | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El resultado acelerado no es identico pixel a pixel al flujo sin acelerar: en el mismo seed la diferencia es de RGB rel-L2 0,0645 y la nitidez medida es de 0,985x.
- La tabla de presets de la model card esta truncada en la informacion disponible: solo se detalla el preset `light`; los datos de `balanced` (por defecto) y del resto de presets no estan disponibles.
- El repositorio no contiene pesos de modelo (tamano 0,0 GB): los nombres de fichero de los workflows (`moss_image.safetensors`, `qwen3.5_9b.safetensors`, `flux2_vae.safetensors`, `style_lora.safetensors`) son marcadores de posicion que el usuario debe sustituir por sus propios ficheros en los nodos cargadores.
- Requiere ComfyUI v0.46.0 o superior para aprovechar `ModelMMAP` y `ModelPatcherDynamic`; en versiones anteriores el cargador INT8 por fila retrocede a streaming en buffer sin mmap.
- El nodo `MOSS-Image Accelerate` debe colocarse en la linea MODEL justo antes del sampler y despues del cargador de modelo, los LoRA y `ModelSamplingAuraFlow`; una colocacion incorrecta en el grafo puede invalidar la aceleracion.
- El modulo A/B del workflow de UI esta desactivado por defecto; si se activa, anade el coste de ejecutar tambien el sampler plano.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los modelos MOSS-Image, Qwen3.5-9B ni los LoRA que el usuario cargue, cuyas licencias son independientes.
- No se han publicado datos sobre sesgos, idiomas soportados por el nodo ni riesgos de alucinacion, ya que el componente no genera texto ni imagenes por si mismo.
- El paquete se declara "zero-dependency" respecto a ComfyUI, pero depende de la API V3 de nodos y de las versiones concretas de ComfyUI citadas; cambios futuros en esa API podrian romper la compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kefallrain/comfyui-moss-accel
- Figura de benchmark y limites: https://huggingface.co/kefallrain/comfyui-moss-accel/resolve/main/assets/02-benchmark-and-limits-en.png
- Figura de arquitectura del workflow de dos pasadas: https://huggingface.co/kefallrain/comfyui-moss-accel/resolve/main/assets/01-workflow-architecture-en.png
- Issue de ComfyUI sobre el pico de RAM en FP32: https://github.com/Comfy-Org/ComfyUI/issues/18019
- README en chino simplificado: README.zh-CN.md (referenciado en la model card, sin URL absoluta disponible)
- Workflows incluidos en el repositorio: `workflows/moss_accel_two_pass.json`, `workflows/moss_accel_two_pass.api.json`, `workflows/moss_base50_fast50_two_pass.json`, `workflows/moss_base50_fast50_two_pass.api.json`, `workflows/moss_opd12_refine7_poster.json`, `workflows/moss_opd12_refine7_poster.api.json`
