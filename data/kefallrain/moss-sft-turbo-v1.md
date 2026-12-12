# kefallrain/moss-sft-turbo-v1

## Resumen

MOSS SFT Turbo v1 es una LoRA de aceleración para inferencia de un transformer de difusión de 5B parámetros denominado MOSS SFT, orientado a generación de imágenes texto-a-imagen. La publica el usuario kefallrain bajo licencia Apache-2.0 y su función es reducir el número de pasos de muestreo necesarios de 25 (o 50 en BF16) a solo 8, sin necesidad de CFG (classifier-free guidance). El resultado es una aceleración de entre 3,55x y 29x según la configuración de referencia, manteniendo una fidelidad visual alta respecto al modelo profesor.

La relevancia de esta pieza radica en que permite ejecutar un modelo de difusión de 5B en GPUs de gama consumidora con latencias por debajo de los 3 segundos en 1024x1024, usando únicamente nodos estándar de ComfyUI (sin nodos personalizados). Además, el autor publica dos variantes de pesos: una fusionada para ComfyUI y otra con QKV separado para Diffusers/PEFT, con hashes SHA-256 verificados.

Se trata de una LoRA, no de un modelo base completo: requiere el checkpoint oficial MOSS SFT como base y no debe aplicarse sobre MOSS-Image-Base. El repositorio ocupa 2,8 GB, aunque los archivos LoRA suman 1,48 GiB y 1,11 GiB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre diffusion transformer (MOSS SFT, 5B) |
| Parametros totales | No disponible (LoRA de rango 256 sobre base de 5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen) |
| Tipos de cuantizacion | Base INT8 ConvRot (recomendada para 16 GB) o BF16 (24 GB+); LoRA en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos variantes: ComfyUI fused QKV y Diffusers/PEFT split QKV) |

## Arquitectura y entrenamiento

La LoRA se aplica sobre un diffusion transformer de 5B parámetros (MOSS SFT), con rango 256 y estructura block-diagonal de 768 bloques en la variante fusionada para ComfyUI. El autor indica que el delta de pesos de la LoRA es quirúrgico: un 0,119% de cambio, frente a un error de cuantización INT8 ConvRot del 0,876% (8,01x mayor). Por eso el release solo incluye LoRAs sin fusionar: el 99,91% de las actualizaciones rotadas quedan por debajo de 0,5 LSB, con un 96,54% de coincidencia exacta con la base INT8 sin fusionar.

El entrenamiento es de tipo destilación (distillation) desde un profesor de 25 pasos INT8, con el objetivo de producir un estudiante de 8 pasos libre de CFG. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplica en un modelo de difusión). La innovación técnica principal es la aceleración por destilación con CFG scale 1.0 (negative prompt ignorado) y flow shift de 5.0 mediante `ModelSamplingAuraFlow`.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución 1024x1024.
- Muestreo acelerado a 8 pasos (por defecto) o 10 pasos (micro-detalle adicional).
- Inferencia sin CFG (CFG scale 1.0, negative prompt ignorado).
- Compatibilidad con ComfyUI mediante `LoraLoaderModelOnly` con nodos estándar, sin nodos personalizados.
- Compatibilidad con Diffusers y PEFT mediante la variante split QKV.
- Apilamiento con LoRAs de estilo de la comunidad entrenadas con SFT (hasta 3 LoRAs totales sin sobrecoste en caliente).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Generación de imágenes en producción con latencia baja: con 8 pasos y CFG desactivado, el modelo rinde en 1,64 s en caliente en una RTX 5080, lo que permite servir peticiones interactivas en 1024x1024 sin colas largas.
- Prototipado rápido en ComfyUI: al no requerir nodos personalizados, se puede integrar en flujos existentes con `LoraLoaderModelOnly` y `ModelSamplingAuraFlow` (shift 5.0), reduciendo el tiempo de iteración de diseño.
- Estilización por capas: al permitir apilar hasta 3 LoRAs de estilo SFT sin coste adicional en caliente, es adecuado para pipelines donde se combinan estilos de la comunidad sobre una misma base.
- Despliegue en GPUs de 16 GB: con la base INT8 ConvRot y el text encoder W4A8 Slim Qwen3.5-9B, el pico de VRAM baja a 11,79 GiB y la latencia en frío a 2,09 s, lo que habilita estaciones de trabajo de gama media.
- Generación de variantes de imagen a escala: la aceleración de 17,57x en frío frente a 50 pasos BF16 permite procesar lotes grandes en el mismo hardware, útil para catalogos de producto o assets de marketing.
- Investigación en destilación de difusión: los datos de auditoría de cuantización (error INT8 0,876% frente a delta LoRA 0,119%) y las métricas DINOv2, SigLIP-2 y OKLab sirven como referencia para estudiar el impacto de la cuantización en LoRAs destiladas.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 5080, 1024x1024, N=24, frente al profesor de 25 pasos INT8:

| Metodo | Frio / Caliente (s) | DINOv2 CLS | SigLIP-2 Img | OKLab dL | OKLab dE | Lap Ratio |
|---|---:|---:|---:|---:|---:|---:|
| Profesor 25 pasos INT8 (50 NFE) | 9,99 / 9,01 | 1,0000 | 1,0000 | +0,00 | 0,00 | 1,000 |
| Ours 8st + W4A8 Slim TE | 2,09 / 1,62 | 0,8669 | 0,9704 | +1,18 | 11,05 | 0,750 |
| Ours 8st Vanilla LoRA | 2,81 / 1,64 | 0,8518 | 0,9710 | +1,20 | 10,90 | 0,726 |
| Ours 10st Vanilla LoRA | 3,22 / 2,04 | 0,8497 | 0,9722 | +1,74 | 11,03 | 0,826 |
| DiffSynth 8st LoRA | 2,80 / 1,63 | 0,8460 | 0,9719 | +3,77 | 11,27 | 0,726 |
| Lodestones 8st DMD LoRA | 2,81 / 1,64 | 0,8161 | 0,9593 | -0,47 | 12,34 | 0,382 |

Aceleraciones declaradas: 3,55x en frío y 5,50x en caliente frente al profesor de 25 pasos INT8; 17,57x en frío y 29,03x en caliente frente a 50 pasos BF16. Con el text encoder W4A8 Slim Qwen3.5-9B, la latencia en frío baja a 2,09 s (4,77x) y el pico de VRAM a 11,79 GiB.

## Requisitos de hardware

- VRAM estimada: 14,83 GiB con LoRA vanilla; 11,79 GiB con base INT8 ConvRot y text encoder W4A8 Slim Qwen3.5-9B.
- GPU de referencia del benchmark: NVIDIA RTX 5080.
- GPU recomendadas: RTX 5080 para los datos publicados; GPUs de 16 GB para la configuración INT8 + W4A8 Slim; GPUs de 24 GB o más para BF16.
- Cabe en GPU de consumo: sí, en RTX 5080 y en GPUs de 16 GB con la configuración cuantizada.
- Opciones de despliegue: ComfyUI 0.46.0 (nodos estándar), Diffusers/PEFT (variante split QKV).
- Latencia y throughput: 2,81 s en frío / 1,64 s en caliente (8 pasos, vanilla); 2,09 s / 1,62 s con W4A8 Slim TE; 3,22 s / 2,04 s a 10 pasos. Apilado de hasta 3 LoRAs: 1,63 s en caliente con +0,00 s de sobrecoste.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Frio / Caliente (s) | DINOv2 CLS | Licencia |
|---|---|---:|---:|---:|---|
| MOSS SFT Turbo v1 (8st) | LoRA destilada | 8 | 2,81 / 1,64 | 0,8518 | Apache-2.0 |
| DiffSynth 8st LoRA | LoRA destilada | 8 | 2,80 / 1,63 | 0,8460 | No disponible |
| Lodestones 8st DMD LoRA | LoRA DMD | 8 | 2,81 / 1,64 | 0,8161 | No disponible |
| Profesor 25 pasos INT8 | Base cuantizada | 25 | 9,99 / 9,01 | 1,0000 | No disponible |

La comparativa se limita a los métodos incluidos en el benchmark del autor; no se dispone de datos de otros modelos de difusión comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una LoRA, no un modelo autónomo: requiere el checkpoint oficial MOSS SFT como base y no debe aplicarse sobre MOSS-Image-Base.
- CFG desactivado: el negative prompt se ignora y `SkipLayerGuidance` debe deshabilitarse; no se puede usar guidance negativa.
- Pérdida de fidelidad respecto al profesor: DINOv2 CLS cae a 0,8518 y OKLab dE sube a 10,90, con Lap Ratio de 0,726 (pérdida de detalle fino).
- El autor desaconseja fusionar los pesos en INT8 o BF16 por el error de cuantización (0,876% frente a 0,119% de delta LoRA) y la varianza de redondeo estocástico (delta_cos = 0,570).
- Sin datos de sesgos, idiomas soportados ni evaluación de alucinación visual en la información disponible.
- Los benchmarks proceden de un único hardware (RTX 5080) y de un conjunto N=24; la extrapolación a otras GPUs no está verificada.
- Licencia Apache-2.0 permite uso comercial, pero las LoRAs de estilo de la comunidad apiladas pueden tener licencias propias que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- GitHub (workflows y report): https://github.com/lepetitprince716-prog/moss-sft-turbo-v1
- Showcase interactivo: https://lepetitprince716-prog.github.io/moss-sft-turbo-v1/
- Mirror en ModelScope: https://modelscope.cn/models/mypr1nce/moss-sft-turbo-v1
- Release base companion: https://huggingface.co/kefallrain/moss-turbo-z3
