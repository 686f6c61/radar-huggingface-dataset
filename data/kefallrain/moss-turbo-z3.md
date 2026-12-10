# kefallrain/moss-turbo-z3

## Resumen

MOSS-Image-Base Turbo v1 es una destilación de pocos pasos del modelo de difusión texto-a-imagen OpenMOSS-Team/MOSS-Image-Base, publicada por el usuario kefallrain bajo el identificador kefallrain/moss-turbo-z3. Su objetivo es reducir el coste de inferencia del modelo base: mientras este último requiere 100 NFE (50 pasos con CFG 3.0 y Skip-Layer Guidance en el bloque 22), la variante Turbo genera imágenes finales en 10 pasos (y borradores en 8) con CFG 1.0, lo que se traduce en una reducción de un orden de magnitud en el número de evaluaciones de red.

El checkpoint se ha destilado mediante supervisión conjunta de rollouts a 8, 10 y 12 pasos, combinando eDMD Precise Teacher, proyección ortogonal de error de crítico PDMD, purificación espectral de amplitud SAP-DMD y Style-LoRA-Dropout simétrico. Esta última técnica permite que las LoRAs de estilo y personaje existentes para MOSS-Image-Base sigan siendo utilizables sin reentrenamiento, lo que facilita la adopción por parte de la comunidad que ya tiene flujos de trabajo montados sobre el modelo base.

El repositorio (18,4 GB) distribuye cuatro variantes de pesos: dos checkpoints pre-fusionados (INT8 ConvRot de 5,04 GiB y BF16 estocástico de 9,47 GiB) y dos adaptadores LoRA (QKV fusionado de 1,48 GiB y QKV separado de 1,11 GiB). Está pensado para integrarse en ComfyUI y en pipelines Diffusers, con un ecosistema de nodos propio (comfyui-moss-accel) que incluye cargadores de text encoder Qwen3.5-9B en versiones slim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con flow matching (MOSS-Image), 42 bloques, destilado a pocos pasos |
| Parametros totales | no disponible (el adaptador LoRA afecta a 256 proyecciones lineales mas 4 proyecciones de tiempo/modulacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el text encoder es Qwen3.5-9B) |
| Tipos de cuantizacion | INT8 ConvRot (H256), BF16 estocastico, LoRA rank 768/256/64; text encoder en BF16, Row-W8A16 y W4A8/FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (INT8 pre-fusionado, BF16 pre-fusionado y adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo base MOSS-Image es un transformer de difusion con formulacion de flow matching. Turbo v1 no modifica la topologia: aplica un adaptador EMA sobre 256 proyecciones lineales distribuidas en los 42 bloques del transformer, mas 4 proyecciones de tiempo/modulacion, con un delta relativo L2 medio de 0,001541 respecto al modelo base. La destilacion combina cuatro componentes: eDMD Precise Teacher (profesor de alta precision), PDMD con proyeccion ortogonal del error de critico, SAP-DMD para purificar la amplitud espectral y Style-LoRA-Dropout simetrico para preservar la compatibilidad con LoRAs externas.

El entrenamiento emplea supervisión de rollouts conjuntos a 8, 10 y 12 pasos, de modo que un mismo checkpoint ofrece calidad progresiva segun el numero de NFE. La configuracion de inferencia recomendada es sampler `euler`, scheduler `simple`, flow shift 5.0 (`ModelSamplingAuraFlow`), CFG 1.0 (1 NFE por paso, sin negative prompt y con Skip-Layer Guidance desactivado), VAE `flux2-vae_small.safetensors` y text encoder Qwen3.5-9B.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 en 10 pasos (8 para borradores, 12 opcional).
- Destilacion de pocos pasos con CFG 1.0, lo que elimina la necesidad de negative prompt y de Skip-Layer Guidance.
- Compatibilidad con LoRAs de estilo y personaje del modelo base MOSS-Image-Base sin reentrenamiento, gracias al Style-LoRA-Dropout simetrico.
- Apilado de LoRAs en paralelo seguro sobre pesos INT8 mediante `MOSSQuantLoRADelivery` (modo `packed_bf16`).
- Integracion nativa en ComfyUI mediante `UNETLoader`, `ModelSamplingAuraFlow`, `CFGGuider`, `SamplerCustomAdvanced` y `VAEDecode`.
- Soporte de text encoder Qwen3.5-9B en tres variantes: BF16 estandar (7,94 GB), Row-W8A16 Slim (7,94 GB) y W4A8/FP8 Slim (4,93 GB).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking; es exclusivamente texto-a-imagen.

## Casos de uso

- Generacion de imagenes en produccion con presupuesto de VRAM ajustado: el checkpoint INT8 de 5,04 GiB permite ejecutar el modelo en GPUs de 8 a 16 GB dentro de ComfyUI, con tiempos de 5,78 s en caliente en una RTX 5080 y 46,00 s en una RTX 4060 Ti a 1024x1024.
- Iteracion rapida de conceptos artisticos: los 8 pasos de borrador permiten explorar variaciones de prompt a bajo coste antes de renderizar la version final a 10 pasos.
- Pipelines de generacion por lotes: al requerir 10 NFE en lugar de 100, el throughput por imagen se multiplica aproximadamente por diez respecto al base a igual hardware, lo que abarata la produccion masiva de assets.
- Reutilizacion de LoRAs existentes de MOSS-Image-Base: estudios y creadores que ya dispongan de LoRAs de estilo o personaje pueden apilarlas sobre el checkpoint Turbo sin reentrenar, usando `LoraLoaderModelOnly` en ComfyUI 0.46.0 o `MOSSQuantLoRADelivery` en versiones anteriores.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante BF16 estocastica (9,47 GiB) encaja en GPUs de 24 GB o en hosts con memoria unificada, y permite apilar LoRAs directamente sin hooks de cuantizacion.
- Integracion en flujos de ComfyUI ya existentes: los workflows `moss_base_turbo_10nfe.json` y `moss_base_turbo_lora_10nfe.json` del paquete comfyui-moss-accel permiten sustituir el modelo base por Turbo manteniendo la estructura del grafo.
- Prototipado de aplicaciones de diseno generativo: la latencia de 4,40 s en caliente a 24 NFE con `tcfg_15` + AB2 (configuracion zero-training sobre el base) sirve como referencia de que el modelo Turbo a 10 NFE ofrece un equilibrio similar con menos pasos.

## Benchmarks y rendimiento

Medidos como medianas de 3 ejecuciones (tras 1 warmup) a 1024x1024 en RTX 5080 16 GB (ComfyUI 0.46.0) y RTX 4060 Ti 16 GB (ComfyUI 0.42.1 vanilla), con puntuacion de calidad sobre 24 prompts multigenero (168 imagenes, IC bootstrap al 95% sobre 2.000 remuestreos) frente a Base 50-step INT8:

| Configuracion (1024x1024) | NFE | RTX 5080 frio / caliente | RTX 4060 Ti frio / caliente | VRAM pico (5080) | DINOv2 (N=24) | SigLIP2-Img | SigLIP2-Txt |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base 50-step BF16 | 100 | 49,28 s / 47,59 s | 130,57 s / 121,62 s | 15,16 GiB | - | - | - |
| Base 50-step INT8 (ref) | 100 | 18,22 s / 17,28 s | 48,13 s / 46,00 s | 15,07 GiB | 1,0000 | 1,0000 | 0,1958 |
| `tcfg_20` (zero-training) | 33 | 6,77 s / 5,78 s | - | 15,09 GiB | 0,9244 | 0,9806 | 0,1962 |
| `tcfg_15` + AB2 (zero-training) | 24 | 5,29 s / 4,40 s | - | 15,09 GiB | 0,9107 | 0,9790 | 0,1965 |
| `tcfg_15_reuse20` (zero-training) | 20 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de la tabla comparan principalmente configuraciones zero-training sobre el modelo base; la model card no incluye una fila explicita con las metricas del checkpoint Turbo v1 a 10 NFE, por lo que no se dispone de sus valores DINOv2 ni SigLIP2 en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el checkpoint INT8 ConvRot ocupa 5,04 GiB en disco y esta pensado para GPUs de 8 a 16 GB; el BF16 estocastico ocupa 9,47 GiB y requiere 24 GB o memoria unificada.
- VRAM pico medida en RTX 5080 16 GB: 15,07-15,16 GiB con las configuraciones evaluadas (base INT8 y zero-training), lo que sugiere que el modelo completo con text encoder Qwen3.5-9B y VAE se acerca al limite de 16 GB.
- GPUs recomendadas: RTX 5080 16 GB (5,78 s en caliente con `tcfg_20`), RTX 4060 Ti 16 GB (46,00 s en caliente con base INT8 a 50 pasos), y por encima A100/H100 para despliegues de mayor concurrencia (no se aportan medidas para estas).
- Cabe en GPU de consumo: si, en RTX 4060 Ti 16 GB y RTX 5080 16 GB con la variante INT8; en GPUs de 8 GB no hay medida publicada pero el checkpoint de 5,04 GiB esta etiquetado como "default for 8 to 16 GB GPUs".
- Opciones de despliegue: ComfyUI (vanilla o con el paquete comfyui-moss-accel), pipelines Diffusers, y nodos especificos `MOSSRowW8A16CLIPLoader`, `MOSSSlimCLIPLoader`, `MOSSQuantLoRADelivery` y `MOSSImageAccelerate`.
- Latencia y throughput: 5,78 s en caliente con `tcfg_20` (33 NFE) y 4,40 s con `tcfg_15` + AB2 (24 NFE) en RTX 5080; 46,00 s en caliente con base INT8 (100 NFE) en RTX 4060 Ti. El apilado de LoRAs en ComfyUI 0.46.0 anade un overhead de text encoder practicamente nulo (1,99 s sin LoRA, 1,98 s con una, 1,97 s con dos en RTX 5080).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MOSS-Image-Base Turbo v1 (este) | no disponible | 10 NFE (8 borrador, 12 opcional) | Apache 2.0 | Hugging Face + ComfyUI | Destilado, CFG 1.0, compatible con LoRAs del base |
| OpenMOSS-Team/MOSS-Image-Base | no disponible | 100 NFE (50 pasos, CFG 3.0 + SLG bloque 22) | no disponible en la informacion | Hugging Face | Modelo base sin destilar; referencia de calidad |
| Configuraciones zero-training (`tcfg_20`, `tcfg_15` + AB2) | no disponible | 33 y 24 NFE | Apache 2.0 (presumible, sobre base) | ComfyUI via `MOSSImageAccelerate` | No requieren destilacion; calidad DINOv2 0,9244 y 0,9107 frente a 1,0000 del base INT8 |

No se dispone de datos de otros modelos texto-a-imagen comparables (por ejemplo, Flux, SD3.5 o Qwen-Image) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio ecosistema MOSS-Image.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo destilado; al heredar del base MOSS-Image, es previsible que arrastre los sesgos de su dataset de entrenamiento, no detallado en la informacion.
- Riesgo de alucinacion visual: como todo modelo generativo texto-a-imagen, puede producir contenido incoherente o fiel solo parcialmente al prompt; no se aportan metricas de fidelidad al prompt mas alla de SigLIP2-Txt.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni longitud de contexto del text encoder; el uso previsto es texto-a-imagen, no comprension o generacion de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base OpenMOSS-Team/MOSS-Image-Base debe verificarse por separado; la informacion proporcionada no incluye su licencia.
- El checkpoint esta pensado para CFG 1.0: subir CFG por encima de 1.0 o activar `SkipLayerGuidanceDiTSimple` degrada o rompe la generacion con los pesos Turbo.
- Los presets CFG-reuse de `MOSSImageAccelerate` (`fast_50`, `tcfg_20`, `tcfg_15`, `tcfg_15_reuse20`) estan disenados para el base sin destilar; a CFG 1.0 el nodo se desactiva automaticamente, por lo que no deben combinarse con Turbo v1.
- El apilado de LoRAs sobre INT8 requiere `MOSSQuantLoRADelivery` en versiones de ComfyUI anteriores a 0.46.0; en 0.46.0 `LoraLoaderModelOnly` funciona con overhead despreciable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual (kefallrain), no la organizacion OpenMOSS-Team; conviene validar los checksums SHA-256 publicados antes de usarlo en produccion.
- No se han publicado resultados de benchmarks del checkpoint Turbo v1 a 10 NFE en la informacion disponible; las metricas de la tabla corresponden a configuraciones zero-training sobre el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/moss-turbo-z3
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio comfyui-moss-accel: https://github.com/lepetitprince716-prog/moss-turbo-z3
- Paper referenciado arXiv:2611.17194: https://arxiv.org/abs/2611.17194
- Paper referenciado arXiv:2609.35768: https://arxiv.org/abs/2609.35768
- Paper referenciado arXiv:2609.29116: https://arxiv.org/abs/2609.29116
