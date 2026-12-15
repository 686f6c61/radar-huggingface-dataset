# MATLOWAI/qwen-image-2.1-turbo-shrink

## Resumen

`MATLOWAI/qwen-image-2.1-turbo-shrink` es un conjunto de adaptadores LoRA de tipo "basin" (control direccional de pesos) desarrollados por MATLOWAI para el modelo de generacion de imagenes Qwen-Image 2.1, con arquitectura de bloques Pre-Norm de 32 bloques. El paquete incluye tres LoRA Kohya de 385 KiB cada uno que aplican control de steer sin necesidad de hooks personalizados ("zero-hook"), y dos atlas espaciales 4x4 de 4,78 MiB que requieren el nodo `MAIDialBasinRack` de ComfyUI-Dials.

La propuesta tecnica del autor es que el control mediante LoRA zero-hook supera al control mediante hooks explicitos entre 1,4 y 6,0 veces en escenarios de steer con semilla bloqueada, incluyendo resolucion 1024 px, formato 16:9 y 2K. El pack esta pensado para flujos de trabajo en ComfyUI con el nodo estandar `LoraLoaderModelOnly`, y anade correccion de erratas tipograficas generadas por el modelo base y control espacial 2D sin coste de tiempo adicional.

Es relevante porque demuestra que el control fino de modelos de difusion de gran tamano puede lograrse con ficheros de menos de 400 KiB, sin modificar el modelo base ni requerir extensiones personalizadas, lo que reduce el coste de almacenamiento y de integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Kohya) sobre modelo base de difusion Qwen-Image 2.1, 32 bloques Pre-Norm |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base no se distribuye en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | Pesos en fp32 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (prompts en texto; el autor muestra ejemplos en ingles) |
| Licencia | `other` — hereda las licencias del modelo base upstream y del adaptador (`inherits-upstream-base-and-adapter-license`) |
| Formato de pesos | safetensors (LoRA y basins) |

## Arquitectura y entrenamiento

El paquete contiene adaptadores LoRA de rango 2 entrenados con Kohya sobre Qwen-Image 2.1, un modelo de difusion con 32 bloques Pre-Norm. El autor indica que la ausencia de una normalizacion RMSNorm posterior al MLP (`ffn_norm2`) en estos bloques permite que el control mediante LoRA alcance un ajuste de R² 0,996 y una relacion senal-ruido de 15,8 veces en steer de 8 esquinas con semilla bloqueada, superando a los hooks explicitos de `MAIDialBasinRack` entre 1,4 y 6,0 veces.

Los dos atlas espaciales 4x4 (`qwen21_early_spatial.basin.safetensors` y `qwen21_late_spatial.basin.safetensors`) aplican control por profundidad temprana y tardia respectivamente, con una separacion early/late de 3,36 veces y sin coste de tiempo adicional (0,00 s). No se documentan datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de imagenes text-to-image mediante el modelo base Qwen-Image 2.1 con los adaptadores LoRA aplicados.
- Control direccional de atributos mediante LoRA zero-hook con intensidades de -1,5 a +1,5 usando el nodo estandar `LoraLoaderModelOnly` de ComfyUI.
- Control espacial 2D mediante los atlas 4x4 early y late con `MAIDialBasinRack` (`space=spatial`, `strength=1.5`, `gate_steps=1`).
- Correccion de erratas tipograficas del modelo base en prompts OOD (el autor cita el ejemplo de "BOULANGEERIE" corregido a "BOULANGERIE 1924").
- Escalado a 1024 px, 16:9 y 2K con el mismo esquema de control.
- Integracion con flujos de trabajo de ComfyUI mediante grafos JSON incluidos en el repo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking, por tratarse de un adaptador de generacion de imagenes.

## Casos de uso

- Control de estilo en produccion grafica: aplicar los LoRA zero-hook con `LoraLoaderModelOnly` a intensidades fijas entre -1,5 y +1,5 permite dirigir atributos de la imagen sin modificar el modelo base ni instalar extensiones, lo que simplifica el despliegue en pipelines existentes de ComfyUI.
- Correccion de tipografia en carteles y rotulos: el atlas espacial tardio combinado con el LoRA zero-hook corrige erratas del modelo base en prompts fuera de distribucion, util para generar carteles con texto legible sin postprocesado.
- Generacion de imagenes a 2K con control fino: los adaptadores mantienen el control direccional a resolucion 2K (2,05 veces mejor DINO y 4,9 veces mejor LumD segun el autor), adecuado para impresion o fondos de alta resolucion.
- Composicion espacial 2D: los atlas early y late permiten organizar elementos por regiones de la imagen (grillas 4x4) con 0,00 s de sobrecoste, util para layouts de producto o escenas con distribucion controlada.
- Prototipado rapido en investigacion: el tamano reducido (385 KiB por LoRA) facilita versionar y compartir configuraciones de steer sin duplicar checkpoints de decenas de GB.
- Flujos 16:9 para contenido audiovisual: el autor reporta que el control zero-hook supera a los hooks explicitos en formato 16:9 (DINO 6,73 frente a 5,16), aplicable a thumbnails y frames de video.
- Evaluacion A/B reproducible: el Space interactivo del autor permite comparar variantes con semilla bloqueada antes de descargar los pesos, util para validar configuraciones en equipos de diseno.

## Benchmarks y rendimiento

| Metrica | Resultado reportado por el autor | Referencia |
|---|---|---|
| R² (steer 8 esquinas, semilla bloqueada) | 0,996 | LoRA zero-hook |
| SNR | 15,8× | LoRA zero-hook |
| Ventaja frente a hooks explicitos (1K) | 1,4×–6,0× | `MAIDialBasinRack` |
| DINO en 16:9 | 6,73 frente a 5,16 | Hooks explicitos |
| DINO en 2K | 2,05× | Hooks explicitos |
| LumD en 2K | 4,9× | Hooks explicitos |
| CLIP OOD (20 prompts) | 29,81 (top del autor) | Modelo base |
| Tiempo de inferencia (LoRA fijo) | 4,32 s | ComfyUI |
| Separacion early/late (atlas espacial) | 3,36× | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score completo) en la informacion disponible. Las cifras anteriores son metricas internas del autor, no verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen-Image 2.1, no incluido en este repo.
- GPU recomendadas: no disponibles; el autor no especifica hardware de referencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con `LoraLoaderModelOnly` (stock) para los LoRA zero-hook; `MAIDialBasinRack` del repositorio ComfyUI-Dials para los atlas espaciales. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un adaptador de difusion).
- Latencia y throughput: 4,32 s por generacion con intensidades LoRA fijas entre semillas; el autor advierte que aleatorizar las intensidades LoRA en cada semilla provoca un re-patching completo del modelo en ComfyUI.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image 2.1 Turbo Shrink (este repo) | LoRA zero-hook + atlas espacial | 385 KiB por LoRA; 4,78 MiB por atlas | 1K, 16:9, 2K | `other` (hereda upstream) | Hugging Face, 0 descargas |
| FLUX.2-Klein Turbo Shrink | LoRA zero-hook + 2D spatial | 481 KiB | 2K | `other` (hereda upstream) | Hugging Face (MATLOWAI) |
| Z-Image Turbo Shrink | LoRA + 2D spatial | 331 KiB | Hasta 2K | `other` (hereda upstream) | Hugging Face (MATLOWAI) |
| Krea 2 Turbo Shrink | Delta LoRA + basins | 9,1–31 MB / 529 KiB | No disponible | `other` (hereda upstream) | Hugging Face (MATLOWAI) |

La comparativa se limita a otros packs del mismo autor porque no se dispone de informacion sobre adaptadores equivalentes de terceros para Qwen-Image 2.1.

## Limitaciones y advertencias

- Licencia `other` que hereda las condiciones del modelo base Qwen-Image 2.1 y del adaptador; es necesario revisar ambas antes de cualquier uso comercial.
- El repo no incluye el modelo base Qwen-Image 2.1; sin el, los adaptadores no son funcionales.
- Las metricas de rendimiento (R², SNR, DINO, LumD, CLIP) son autoinformadas por el autor y no se han verificado de forma independiente.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Los atlas espaciales requieren el nodo `MAIDialBasinRack` de ComfyUI-Dials; los LoRA zero-hook funcionan con nodos estandar.
- Aleatorizar las intensidades LoRA entre semillas provoca re-patching completo del modelo en ComfyUI y degrada la latencia.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de los prompts de ejemplo del autor.
- El tamano del repo figura como 0,0 GB pese a listar ficheros de hasta 4,78 MiB; posible inconsistencia de metadatos.
- Riesgo de alucinacion tipografica en texto generado: el propio autor documenta erratas del modelo base que los adaptadores solo corrigen parcialmente en prompts OOD.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink
- Space interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodologia del Space: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials (GitHub): https://github.com/matlowai/ComfyUI-Dials
- Codigo de investigacion DeTangle (GitHub): https://github.com/matlowai/DeTangle
- Suite OOD 20 prompts (Exp 49B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=qwen21_exp49b_ood20
- Suite zero-hook 8 esquinas (Exp 49A): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=qwen21_exp49a_detangle_0hook
- Suite 16:9 y 2K (Exp 53): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=qwen21_exp53_16x9_2k
- Suite grilla 2D (Exp 47B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=qwen21_exp47b_2d_grid
