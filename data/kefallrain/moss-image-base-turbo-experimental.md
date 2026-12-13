# kefallrain/moss-image-base-turbo-experimental

## Resumen

MOSS-Image-Base Turbo (Experimental) es un conjunto de checkpoints de destilación para el modelo de difusión texto-a-imagen OpenMOSS-Team/MOSS-Image-Base, publicados por el usuario kefallrain. No se trata de un modelo completo e independiente, sino de adaptadores LoRA y un checkpoint INT8 pre-fusionado que aceleran la inferencia del modelo base de 50 pasos a 10 pasos, manteniendo la fidelidad tonal y estructural. El repositorio se marca explícitamente como pre-release experimental, con esquemas y variantes sujetos a cambios entre revisiones.

El modelo base emplea una arquitectura transformer de difusión (DiT) con flow matching y 42 bloques transformer, según se desprende de la descripción de las 256 proyecciones lineales adaptadas. La destilación se realiza mediante DMD (Distribution Matching Distillation) sobre el modelo base, con un delta de pesos muy pequeño (L2 relativo medio de 0,001626 frente al base). Está pensado para flujos de trabajo en ComfyUI y Diffusers, con soporte para INT8 y despliegue en GPUs de consumo.

La relevancia actual reside en la reducción de latencia: en una RTX 5080 se reportan aproximadamente 1,72-1,74 s de tiempo de DiT y unos 2,02 s de latencia total en caché a 1024×1024 con 10 pasos, frente a los 50 pasos del profesor de referencia. Es material de evaluación temprana, no una versión estable; el autor remite a otros repositorios para la release v1 y para la variante SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con flow matching; 42 bloques transformer en el modelo base |
| Parametros totales | no disponible (el repo ocupa 8,2 GB; el checkpoint INT8 pre-fusionado pesa 5,06 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no gestiona contexto de texto en el sentido de LLM) |
| Tipos de cuantizacion | INT8 ConvRot ($H_{256}$) con capas de frontera en BF16; LoRA en safetensors (fused QKV y split QKV) |
| Idiomas soportados | no disponible (el prompt se procesa via text encoder qwen3.5_9b) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA adapters y checkpoint INT8 pre-fusionado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion (DiT) con formulacion de flow matching, compuesto por 42 bloques transformer. Los adaptadores publicados modifican 256 proyecciones lineales (QKV, bloque y modulacion) mas 4 proyecciones de tiempo/modulacion, con un delta L2 relativo medio de 0,001626 respecto al base. La destilacion emplea DMD (Distribution Matching Distillation) y se entrena para producir imagenes en 10 pasos de inferencia (NFE) en lugar de los 50 del profesor. Existe una rama `v2-fast/` en progreso orientada a destilacion multi-paso (6, 8 y 10 NFE) con supervision nativa del schedule tail-dense.

El checkpoint `v1.1-s1150` corresponde al paso 1150 de un adaptador EMA y se ofrece en tres variantes: LoRA fused QKV (rank 768 QKV / 256 bloque / 64 mod, 1,48 GiB), LoRA split QKV (rank 256 bloque / 64 mod, 1,11 GiB) y un checkpoint INT8 pre-fusionado (5,06 GiB) con capas de frontera en BF16. La innovacion principal es el schedule de sigmas tail-dense de 10 pasos (shift 5.0, power 1.4) que, segun el autor, mejora la limpieza de sombras y la fidelidad tonal sin coste adicional de latencia. El text encoder es qwen3.5_9b y el VAE es flux2-vae_small.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024×1024 en 10 pasos de inferencia.
- Inferencia acelerada por destilacion DMD, con CFG 1.0 y sin prompt negativo.
- Compatibilidad con LoRA de estilo posteriores (downstream style-LoRA) manteniendo diversidad multi-seed.
- Integracion nativa en ComfyUI mediante `LoraLoaderModelOnly`, `ModelSamplingAuraFlow` y `SamplerCustomAdvanced`.
- Integracion en Diffusers mediante el adaptador split QKV.
- Soporte de despliegue INT8 para entornos con VRAM limitada.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio; es exclusivamente generacion de imagen.

## Casos de uso

- Generacion rapida de imagenes en produccion: con 10 NFE y CFG 1.0, el modelo reduce el coste por imagen frente al profesor de 50 pasos, adecuado para pipelines que necesitan throughput alto a 1024×1024.
- Prototipado en ComfyUI: el grafo de nodos documentado permite cargar el LoRA fused QKV directamente sobre el base y evaluar resultados en segundos, ideal para iteracion de estilos.
- Despliegue en GPU de consumo: el checkpoint INT8 de 5,06 GiB permite ejecutar el modelo en equipos con VRAM ajustada, manteniendo capas de frontera en BF16 para reducir error de cuantizacion.
- Generacion de imagenes con control tonal preciso: el schedule tail-dense corrige el levantamiento de negros y reduce la deriva de luminosidad OKLab (~78% menos que v1), util en escenas oscuras o con sombras profundas.
- Experimentacion con destilacion: el repositorio expone checkpoints intermedios y deltas de pesos, util para investigadores que estudian DMD y schedules de sigmas en modelos de difusion.
- Integracion en pipelines Diffusers: el adaptador split QKV se puede fusionar en FP32 o entregar como LoRA cuantizado sobre el base INT8, encajando en servicios de generacion de imagen personalizados.
- Evaluacion comparativa de calidad: sirve como referencia para medir SSIM y correlacion de alta frecuencia frente al profesor de 50 pasos en tareas de investigacion.

## Benchmarks y rendimiento

Datos reportados por el autor en `v1.1-s1150` frente a v1, medidos a 1024×1024, 10 pasos (euler, CFG 1.0, tail-dense p=1.4) contra la referencia MOSS-Image-Base de 50 pasos, CFG 3.0 y SLG bloque 22, en RTX 5080:

| Metrica | v1.1-s1150 | v1 |
|---|---:|---:|
| Deriva mediana OKLab ($q50 \Delta L$) | +0,34 | +1,53 |
| SSIM | 0,541 | 0,510 |
| Correlacion de alta frecuencia alineada en fase | 0,155 | 0,120 |
| Tiempo DiT | ~1,72-1,74 s | no disponible |
| Latencia total en cache | ~2,02 s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint INT8 pre-fusionado ocupa 5,06 GiB en disco; con text encoder qwen3.5_9b y VAE flux2-vae_small, la VRAM total de inferencia no esta documentada.
- GPU recomendadas: RTX 5080 es la GPU usada por el autor para las mediciones; no se documentan otras.
- Cabe en GPU de consumo: si, segun el diseno INT8 orientado a "constrained VRAM setups"; no se especifican modelos concretos mas alla de la RTX 5080.
- Opciones de despliegue: ComfyUI (flujo recomendado con LoRA fused QKV), Diffusers (split QKV), y carga INT8 via `UNETLoader`.
- Latencia y throughput: ~1,72-1,74 s de DiT y ~2,02 s total en cache a 1024×1024 con 10 pasos en RTX 5080; throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pasos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kefallrain/moss-image-base-turbo-experimental | no disponible (repo 8,2 GB) | no aplica | 10 NFE | Apache-2.0 | Hugging Face, experimental |
| OpenMOSS-Team/MOSS-Image-Base (profesor) | no disponible | no aplica | 50 NFE | no disponible en la informacion | Hugging Face |
| kefallrain/moss-turbo-z3 (v1 estable) | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face |
| kefallrain/moss-sft-turbo-v1 (SFT) | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de parametros para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoints experimentales bajo iteracion activa; la estructura de interfaces y la retencion de checkpoints intermedios en `v2-fast/` pueden cambiar entre revisiones.
- Usar el schedule `simple` en lugar del `ManualSigmas` tail-dense puede levantar las sombras profundas en escenas oscuras.
- No mezclar estos pesos con MOSS-Image-SFT ni con LoRA entrenados sobre SFT.
- El checkpoint INT8 pre-fusionado introduce ruido de cuantizacion (error relativo medio 0,875% y maximo 0,942% en 166 lineales cuantizadas); el autor recomienda el LoRA separado sobre el base para mayor fidelidad estructural.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de MOSS-Image-Base conviene verificar las condiciones del modelo base.
- No se documentan sesgos, riesgos de alucinacion visual ni limitaciones de idioma; el prompt depende del text encoder qwen3.5_9b.
- No apto como sustituto de una release estable en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kefallrain/moss-image-base-turbo-experimental
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Release v1 estable: https://huggingface.co/kefallrain/moss-turbo-z3
- Variante SFT: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- Licencia: https://huggingface.co/kefallrain/moss-image-base-turbo-experimental/blob/main/LICENSE
