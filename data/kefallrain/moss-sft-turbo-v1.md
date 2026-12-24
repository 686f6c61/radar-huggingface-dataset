# kefallrain/moss-sft-turbo-v1

## Resumen
MOSS SFT Turbo v1 es una LoRA de destilación y aceleración para inferencia sin CFG (CFG-free) publicada por el usuario kefallrain sobre el modelo de difusión OpenMOSS-Team/MOSS-Image-SFT, un transformer de difusión de 5.000 millones de parámetros con flow matching. La LoRA reduce el coste de muestreo de 25 pasos (50 NFE) a 8 o 10 pasos con CFG a 1,0, lo que en una RTX 5080 rebaja el tiempo de generación de una imagen de 1024×1024 de 9,99 s (frío) / 9,01 s (caliente) a 2,81 s / 1,64 s, es decir, en torno a 3,5 veces más rápido.

El principal atractivo es que funciona con nodos estándar de ComfyUI (LoraLoaderModelOnly) sin nodos personalizados, y se puede apilar con otras LoRA de estilo entrenadas sobre SFT sin penalización de latencia en caliente. Se distribuye en dos variantes de pesos: una fusionada con QKV combinado para ComfyUI (1,48 GiB) y otra con QKV separado para Diffusers/PEFT (1,11 GiB), ambas bajo licencia Apache-2.0.

El repositorio incluye flujos de trabajo de ComfyUI listos para usar, gráficas de comparación frente a maestros de 25 pasos y LoRA rivales (DiffSynth, Lodestones DMD), y custodios de calidad objetivos (DINOv2 CLS, SigLIP-2, OKLab dE). Es relevante ahora porque permite desplegar generación de imagen de alta resolución en GPUs de 16 GB de clase consumidor con latencias de ~1,6 s por imagen, acercando el coste de inferencia de un DiT de 5B a lo que antes requería modelos mucho más pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión (diffusion transformer) con flow matching; modelo base MOSS-Image-SFT |
| Parámetros totales | No disponible el número exacto de parámetros de la LoRA (tamaño de fichero: 1,48 GiB fused QKV / 1,11 GiB split QKV); el modelo base es de 5B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | Compatible con checkpoints INT8 ConvRot, FP8-scaled, clean-FP8 y SFT INT8 del modelo base |
| Idiomas soportados | No disponible (modelo text-to-image; prompts en texto libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (variantes fused QKV para ComfyUI y split QKV para Diffusers/PEFT) |

## Arquitectura y entrenamiento
La LoRA se aplica sobre OpenMOSS-Team/MOSS-Image-SFT, un transformer de difusión (DiT) de 5B parámetros entrenado con flow matching. La LoRA está entrenada mediante destilación para acelerar el muestreo: reduce el número de pasos necesarios a 8 (por defecto) o 10 (mayor detalle y texto denso), con CFG fijado a 1,0 de forma que el prompt negativo se ignora y el muestreo es CFG-free. El flujo de inferencia recomendado encadena UNETLoader, LoraLoaderModelOnly (strength 1,0), ModelSamplingAuraFlow con shift 5,0, CFGGuider con cfg 1,0, SamplerCustomAdvanced (euler/simple) y VAEDecode.

El autor declara compatibilidad con múltiples variantes cuantizadas del modelo base (INT8 ConvRot, FP8-scaled, clean-FP8, SFT INT8) y con checkpoints comunitarios derivados de SFT, como Dirty-Moss V3, MOSS-Image 2.5D Anime, Moody Moss Mix V7.2, Realism By Stable Yogi v2.5 y MossYume v0.2. La LoRA también puede apilarse con LoRA de estilo entrenadas sobre SFT (se muestran tres LoRA en total sin coste adicional en caliente). No se publican detalles específicos sobre número de imágenes de entrenamiento, dataset ni si hubo refuerzo humano; la información disponible sólo indica que es una LoRA de destilación entrenada sobre el modelo SFT.

## Capacidades
- Generación text-to-image con el pipeline de difusión del modelo base (MOSS-Image-SFT).
- Aceleración de inferencia: muestreo en 8 pasos (configuración por defecto) o 10 pasos (detalle extra y letreros densos) con CFG fijado a 1,0.
- Compatibilidad con nodos estándar de ComfyUI (LoraLoaderModelOnly), sin nodos personalizados.
- Compatibilidad con Diffusers/PEFT mediante la variante de pesos split QKV.
- Apilamiento con LoRA de estilo adicionales entrenadas sobre SFT sin penalización de latencia en caliente (hasta tres LoRA en total).
- Se distribuyen flujos de trabajo de ComfyUI (8 pasos vanilla, 10 pasos alto detalle y combinación con LoRA de estilo comunitarias).
- Capacidades multilingües: no disponibles (los prompts se procesan con el encoder de texto del modelo base, cuya lista de idiomas no se detalla).
- Tool calling, agentes, razonamiento multi-paso: no aplicable; es un modelo de generación de imagen, no un modelo de lenguaje.

## Casos de uso
- Generación de imágenes a 1024×1024 en GPUs de 16 GB de clase consumidor: la variante INT8 ConvRot del modelo base junto con esta LoRA permite obtener imágenes en 8 pasos en torno a 1,64 s en caliente (RTX 5080), adecuado para escritorios de creadores con VRAM limitada.
- Iteración creativa rápida en ComfyUI: el flujo de 8 pasos con nodos estándar permite probar prompts y estilos en un bucle interactivo a ~2,8 s por generación en frío, reduciendo el tiempo entre pruebas.
- Producción de lotes de ilustraciones o assets: la configuración CFG-free elimina la doble pasada del CFG, de modo que un mismo presupuesto de cómputo genera aproximadamente 3,5 veces más imágenes que el maestro de 25 pasos (50 NFE).
- Apilamiento con LoRA de estilo para pipelines de creación de contenido: el modelo permite combinar hasta tres LoRA (Turbo + dos estilos) sin aumento de latencia en caliente, útil para flujos donde se cambia de estilo sin recompilar el grafo.
- Puesta en marcha de demos y galerías interactivas: con los flujos de ComfyUI incluidos y sin nodos personalizados, se puede desplegar una API o galería en entornos como el repositorio GitHub del autor o el espejo de ModelScope.
- Investigación sobre destilación y cuantización de DiT: la información incluye comparaciones con DiffSynth y Lodestones DMD con métricas DINOv2 CLS, SigLIP-2, OKLab dE y Lap Ratio, útil para reproducir y calibrar metodologías de destilación.
- Generación de texto en imagen (signage) con la variante de 10 pasos: el flujo de 10 pasos está recomendado para mayor detalle y letreros densos (por ejemplo, MossYume v0.2 sugiere 10 pasos para signos y texto).

## Benchmarks y rendimiento
Los resultados publicados por el autor, comparados con un maestro de 25 pasos INT8 (50 NFE) en una RTX 5080, son los siguientes (N=24):

| Método | Frío / Caliente (1024×1024) | DINOv2 CLS | SigLIP-2 Img | OKLab dL | OKLab dE | Lap Ratio |
|---|---:|---:|---:|---:|---:|---:|
| Maestro 25 pasos INT8 (50 NFE) | 9,99 s / 9,01 s | 1,0000 | 1,0000 | +0,00 | 0,00 | 1,000 |
| Nuestra LoRA 8 pasos vanilla | 2,81 s / 1,64 s (14,83 GiB) | 0,8518 | 0,9710 | +1,20 | 10,90 | 0,726 |
| Nuestra LoRA 10 pasos vanilla | 3,22 s / 2,04 s (14,89 GiB) | 0,8497 | 0,9722 | +1,74 | 11,03 | 0,826 |
| DiffSynth 8 pasos LoRA | 2,80 s / 1,63 s | 0,8460 | 0,9719 | +3,77 | 11,27 | 0,726 |
| Lodestones 8 pasos DMD LoRA | 2,81 s / 1,64 s | 0,8161 | 0,9593 | -0,47 | 12,34 | 0,382 |

La información también reporta comparaciones con checkpoints comunitarios (N=3, prueba de géneros cruzados en RTX 5080), donde la LoRA acelera desde ~10 s (25 pasos) a ~1,7 s (8 pasos) en checkpoints INT8 y desde ~16,5 s a ~2,8-2,9 s en checkpoints FP8. En la RTX 5080, INT8 ConvRot corre aproximadamente 1,65 veces más rápido por paso que FP8. No se publican benchmarks de modelos base como MMLU, HumanEval o GSM8K porque se trata de un modelo de generación de imagen.

## Requisitos de hardware
- VRAM estimada para inferencia: el autor indica ~14,83 GiB con la configuración de 8 pasos en RTX 5080, lo que encaja en GPUs de 16 GB de clase consumidor. El modelo base completo (5B, BF16) se recomienda para GPUs de 24 GB o más; para GPUs de 16 GB se sugiere la variante INT8 ConvRot del modelo base.
- GPU recomendadas por clase: RTX 5080 (usada en las mediciones oficiales), GPUs de 16 GB en general; BF16 con 24 GB o más (A100, H100, RTX 4090, RTX A6000).
- ¿Cabe en GPU de consumidor? Sí, en GPUs de 16 GB como RTX 5080, 4080 Super, 4070 Ti Super o 4090 con la configuración documentada.
- Opciones de despliegue: ComfyUI (nodos estándar, LoraLoaderModelOnly), Diffusers/PEFT con el fichero de pesos split QKV; no se mencionan vLLM, llama.cpp ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: en RTX 5080, 2,81 s en frío / 1,64 s en caliente con 8 pasos vanilla (1024×1024); 3,22 s / 2,04 s con 10 pasos; apilando hasta tres LoRA (Turbo + dos estilos), 1,63 s en caliente y 2,95 s en frío. Frente al maestro de 25 pasos (9,99 s / 9,01 s) representa una reducción de latencia de ~3,5×.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Frío / Caliente (RTX 5080) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| MOSS SFT Turbo v1 (este) | LoRA destilada sobre MOSS-Image-SFT | 8 / 10 | 2,81 s / 1,64 s (8 pasos) | Apache-2.0 | Hugging Face, Civitai, ModelScope |
| DiffSynth 8 pasos LoRA | LoRA aceleradora sobre MOSS-Image | 8 | 2,80 s / 1,63 s | No disponible | No disponible en esta información |
| Lodestones 8 pasos DMD LoRA | LoRA DMD sobre MOSS-Image | 8 | 2,81 s / 1,64 s | No disponible | No disponible en esta información |
| Maestro MOSS-Image-SFT 25 pasos INT8 | Modelo base sin LoRA | 25 | 9,99 s / 9,01 s | Apache-2.0 (repositorio base) | Hugging Face (OpenMOSS-Team) |

Según los custodios de la información del autor, la LoRA de este modelo obtiene mejor DINOv2 CLS (0,8518 frente a 0,8460 y 0,8161), mejor SigLIP-2 (0,9710) y un OKLab dL de +1,20 (más bajo que DiffSynth +3,77 y superior en Oriol a Lodestones -0,47). En Lap Ratio, la versión de 10 pasos alcanza 0,826 frente a 0,726 en el resto de variantes de 8 pasos. No hay datos de licencia ni de disponibilidad de los competidores en la información proporcionada.

## Limitaciones y advertencias
- La LoRA está entrenada para aplicarse sobre MOSS-Image-SFT y checkpoints derivados de SFT. El autor advierte explícitamente de no aplicarla sobre MOSS-Image-Base; el uso incorrecto degrada la calidad o falla la carga.
- CFG fijado a 1,0: el prompt negativo no tiene efecto, y cualquier guía de capa (SkipLayerGuidance) debe desactivarse. Configuraciones con CFG > 1 pueden cambiar el comportamiento respecto a lo documentado.
- El flujo recomendado requiere ModelSamplingAuraFlow con shift 5,0; otros valores de shift pueden alterar la calidad resultante.
- Riesgo de alucinación en el sentido de artefactos generativos: no se publican análisis sobre sesgos visuales, representación demográfica o contenido sensible. Las métricas publicadas miden similitud perceptual, no corrección factual.
- La LoRA acelera la inferencia a costa de una ligera pérdida de fidelidad frente al maestro de 25 pasos (DINOv2 CLS ~0,85 frente a 1,0 y OKLab dE ~10,9-11,0), lo que debe tenerse en cuenta si la aplicación exige máxima fidelidad al prompt.
- La información no detalla el número ni la composición de datos de entrenamiento de la LoRA ni de la model card oficial del base; los datos de calidad proceden de una comparación N=24 en una única GPU (RTX 5080), por lo que conviene reproducirlos en otros entornos antes de fijar expectativas de rendimiento.
- Licencia Apache-2.0 en el repositorio de la LoRA; el uso comercial del modelo base debe verificarse en la licencia del repositorio OpenMOSS-Team/MOSS-Image-SFT, no detallada en la información proporcionada.
- Algunos checkpoints comunitarios (FP8) son considerablemente más lentos (~16,5 s en 25 pasos) que la variante INT8 ConvRot (~10 s); la elección del checkpoint afecta al rendimiento final más allá de la propia LoRA.
- El contenido de la model card y de la información enlazada es de terceros; algunas afirmaciones (compatibilidad y tiempos) proceden del autor y no de evaluación independiente.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- Repositorio GitHub (flujos de trabajo e informe técnico): https://github.com/lepetitprince716-prog/moss-sft-turbo-v1
- Galería interactiva: https://lepetitprince716-prog.github.io/moss-sft-turbo-v1/
- Envío de benchmarks en GPU: https://moss.zzzoficial.com/benchmark-submit
- Civitai (modelo): https://civitai.com/models/3082203
- Civitai (artículo técnico): https://civitai.com/articles/41268
- Vídeo en Bilibili: https://www.bilibili.com/video/BV1BFCCz5ETQ
- Espejo en ModelScope: https://modelscope.cn/models/mypr1nce/moss-sft-turbo-v1
- Colección en Hugging Face (suite MOSS): https://huggingface.co/collections/kefallrain/moss-and-fast-image-gen-suite-6b1e1b23429ea80612c70a82
- LoRA para MOSS-Image-Base: https://huggingface.co/kefallrain/moss-turbo-z3
- Super-resolución comfyui-moss-sr: https://huggingface.co/kefallrain/comfyui-moss-sr
- Modelo base en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
