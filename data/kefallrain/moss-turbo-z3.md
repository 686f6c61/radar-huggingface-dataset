# kefallrain/moss-turbo-z3

## Resumen

MOSS-Image-Base Turbo v1 es un modelo de difusion texto-a-imagen destilado para generacion en pocos pasos, desarrollado por el usuario kefallrain sobre el modelo base OpenMOSS-Team/MOSS-Image-Base. Su proposito es reducir el coste computacional de inferencia: pasa de las 100 NFE del modelo base (50 pasos con CFG 3.0 y Skip-Layer Guidance en el bloque 22) a solo 10 NFE (8 para borradores), manteniendo el uso de CFG 1.0 y desactivando la guia Skip-Layer. Esto lo hace especialmente atractivo para entornos con VRAM limitada, como GPUs de consumo.

El modelo se distribuye en cuatro variantes de pesos pensadas para distintos presupuestos de VRAM: un checkpoint pre-fundido INT8 (5,04 GiB) para GPUs de 8 a 16 GB, un checkpoint BF16 (9,47 GiB) para GPUs de 24 GB o mas, y dos adaptadores LoRA (fused QKV y split QKV) para apilar sobre checkpoints base compatibles. La destilacion se realizo con supervision conjunta de rollouts a 8, 10 y 12 pasos, combinando eDMD Precise Teacher, proyeccion ortogonal de error de critico PDMD, purificacion espectral de amplitud SAP-DMD y Style-LoRA-Dropout simetrico, de modo que los LoRA de estilo y personaje existentes para MOSS-Image-Base sigan siendo utilizables sin reentrenamiento.

La relevancia actual del modelo radica en que permite ejecutar un pipeline texto-a-imagen de calidad en hardware de consumo con un coste de inferencia muy bajo (10 pasos, 1 NFE por paso), integrandose directamente en ComfyUI mediante el nodo `UNETLoader` o a traves del plugin `comfyui-moss-accel`, que incluye flujos de trabajo preconfigurados y cargadores optimizados del codificador de texto Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con flow matching (MOSS-Image-Base), 42 bloques transformer |
| Parametros totales | No disponible (el adaptador EMA afecta a 256 proyecciones lineales mas 4 proyecciones de tiempo/modulacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | INT8 ConvRot (pre-fundido), BF16 (stochastic rounding), LoRA rank 768/256/64 (fused QKV) y rank 256/64 (split QKV); codificador de texto en BF16, Row-W8A16 Slim o W4A8/FP8 Slim |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el codificador Qwen3.5-9B es multilingue, pero no se documenta el alcance) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints pre-fundidos INT8 y BF16; adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo parte de OpenMOSS-Team/MOSS-Image-Base, un transformer de difusion con flow matching compuesto por 42 bloques transformer. La destilacion produce un adaptador EMA que modifica 256 proyecciones lineales en todos los bloques mas 4 proyecciones de tiempo/modulacion, con un delta L2 relativo medio de 0,001541 respecto al modelo base. El entrenamiento emplea supervision conjunta de rollouts a 8, 10 y 12 pasos, e incorpora cuatro tecnicas: eDMD Precise Teacher (profesor preciso para la destilacion), PDMD con proyeccion ortogonal de error de critico, SAP-DMD con purificacion espectral de amplitud y Style-LoRA-Dropout simetrico para preservar la compatibilidad con LoRA de estilo y personaje existentes.

La innovacion principal es la reduccion de 100 NFE a 10 NFE (8 en borrador) con CFG 1.0, lo que elimina la necesidad de guia negativa y de Skip-Layer Guidance. El checkpoint INT8 pre-fundido presenta un error de cuantizacion relativo medio del 0,877 % y maximo del 0,981 % en 168 capas lineales. El pipeline recomendado usa sampler `euler`, scheduler `simple`, flow shift 5.0 (`ModelSamplingAuraFlow`), VAE `flux2-vae_small.safetensors` y codificador de texto `qwen3.5_9b`.

## Capacidades

- Generacion de imagenes texto-a-imagen en 10 pasos (8 para borradores, 12 opcional) con CFG 1.0.
- Destilacion few-step con calidad comparable al modelo base de 50 pasos, segun la galeria visual comparativa del autor.
- Compatibilidad con LoRA de estilo y personaje de MOSS-Image-Base sin reentrenamiento, gracias al Style-LoRA-Dropout simetrico.
- Apilamiento de LoRA sobre el checkpoint INT8 mediante `MOSSQuantLoRADelivery` (seguro para INT8).
- Integracion nativa en ComfyUI mediante `UNETLoader` y `ModelSamplingAuraFlow`.
- Soporte de carga optimizada del codificador de texto Qwen3.5-9B en variantes BF16, Row-W8A16 Slim (7,94 GB) y W4A8/FP8 Slim (4,93 GB).
- No se documentan capacidades de vision, audio, tool calling ni agentes (es un modelo puramente generativo de imagen).

## Casos de uso

- Generacion de imagenes en GPUs de consumo: el checkpoint INT8 de 5,04 GiB cabe en GPUs de 8 a 16 GB y ejecuta 10 pasos con 1 NFE por paso, lo que permite generar imagenes en equipos domesticos sin GPU de datacenter.
- Prototipado rapido de conceptos visuales: con 8 pasos en modo borrador y CFG 1.0, se pueden iterar prompts y composiciones con latencia muy baja antes de renderizar a 10 o 12 pasos.
- Integracion en ComfyUI para estudios de diseno: los flujos `moss_base_turbo_10nfe.json` y `moss_base_turbo_lora_10nfe.json` del plugin `comfyui-moss-accel` permiten montar pipelines de produccion visual con carga de LoRA de estilo.
- Personalizacion de estilo con LoRA existentes: al mantener compatibilidad con LoRA de MOSS-Image-Base, se pueden aplicar estilos o personajes ya entrenados sin reentrenar, apilandolos sobre el checkpoint INT8 o BF16.
- Renderizado por lotes en servidores con 24 GB o mas: el checkpoint BF16 (9,47 GiB) sirve como referencia de precision completa y permite apilar LoRA directamente con `LoraLoaderModelOnly` sin hooks de cuantizacion.
- Super-resolucion de 1K a 4K: combinado con `comfyui-moss-sr`, el modelo puede formar parte de un pipeline de mejora de resolucion tras la generacion inicial.
- Despliegue en entornos con memoria unificada: el BF16 es adecuado para hosts con memoria unificada, ampliando el alcance a estaciones de trabajo sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones visuales (matriz de galeria base 50 pasos frente a Turbo 10 pasos, y comparativa visual a 6 bandas con competidores sobre MOSS-Image-Base), pero no tablas de metricas numericas como FID, CLIP score o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: checkpoint INT8 pre-fundido de 5,04 GiB, pensado para GPUs de 8 a 16 GB; checkpoint BF16 de 9,47 GiB, para GPUs de 24 GB o mas o hosts con memoria unificada.
- Codificador de texto: Qwen3.5-9B en BF16 (7,94 GB en variante Row-W8A16 Slim) o W4A8/FP8 Slim (4,93 GB), lo que condiciona la VRAM total junto con el checkpoint.
- GPU recomendadas: no se especifican modelos concretos; por tamano, el INT8 encaja en RTX 3060/4060 de 8-12 GB y el BF16 en RTX 3090/4090 o A100/H100 de 24 GB o mas.
- Cabe en GPU de consumo: si, con la variante INT8 en GPUs de 8 a 16 GB.
- Opciones de despliegue: ComfyUI (nodo `UNETLoader` nativo o plugin `comfyui-moss-accel`), pipelines de Diffusers, y merges FP32 offline con el adaptador split QKV.
- Latencia y throughput: no se publican cifras concretas; la model card menciona que el `LoraLoaderModelOnly` nativo de ComfyUI 0.46.0 anade una sobrecarga de codificador de texto cacheado practicamente nula (1,99 s en el caso base citado, dato truncado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-Base Turbo v1 | No disponible (adaptador sobre MOSS-Image-Base) | No aplica | 10 NFE, CFG 1.0, sin Skip-Layer Guidance | Apache 2.0 | Hugging Face, Civitai, GitHub |
| MOSS-Image-Base (base) | No disponible | No aplica | 100 NFE (50 pasos, CFG 3.0, Skip-Layer Guidance bloque 22) | No disponible en la informacion | Hugging Face (OpenMOSS-Team) |
| MOSS-Image-SFT Turbo v1 | No disponible | No aplica | 8 pasos (LoRA de aceleracion para MOSS-Image-SFT) | No disponible en la informacion | Hugging Face (kefallrain) |

No se dispone de datos de benchmarks numericos para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No mezclar los pesos de destilacion de Base y SFT: para MOSS-Image-SFT o checkpoints SFT de la comunidad debe usarse el LoRA dedicado `kefallrain/moss-sft-turbo-v1`.
- No adjuntar `SkipLayerGuidanceDiTSimple` ni subir CFG por encima de 1.0 con los pesos Turbo v1; hacerlo degrada el resultado y anula el ahorro de computo.
- El prompt negativo no se utiliza en la configuracion recomendada (CFG 1.0).
- El error de cuantizacion del checkpoint INT8 es bajo (0,877 % medio, 0,981 % maximo en 168 capas), pero existe y puede afectar a detalles finos.
- No se documentan sesgos conocidos, riesgo de alucinacion visual ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base OpenMOSS-Team/MOSS-Image-Base, no detallada en la informacion proporcionada.
- El modelo es exclusivamente texto-a-imagen; no soporta tool calling, agentes ni modalidades adicionales.
- La informacion sobre latencia y throughput es incompleta (dato truncado en la model card), por lo que las estimaciones de produccion deben validarse en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/moss-turbo-z3
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- LoRA de aceleracion SFT: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- Super-resolucion: https://huggingface.co/kefallrain/comfyui-moss-sr
- Coleccion MOSS Suite: https://huggingface.co/collections/kefallrain/moss-and-fast-image-gen-suite-6b1e1b23429ea80612c70a82
- GitHub: https://github.com/lepetitprince716-prog/moss-turbo-z3
- Showcase interactivo: https://lepetitprince716-prog.github.io/moss-turbo-z3/
- Civitai Checkpoint: https://civitai.com/models/3079834
- Civitai LoRA: https://civitai.com/models/3079814
- Preprint Zenodo (DOI): https://zenodo.org/records/25059596
- Informe tecnico PDF: MOSS_Image_Base_Turbo_v1_TechReport.pdf (en el repositorio)
- Papers citados: arxiv:2611.17194, arxiv:2609.35768, arxiv:2609.29116
