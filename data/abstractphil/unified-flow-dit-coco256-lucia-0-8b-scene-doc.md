# AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc

## Resumen

`AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc` es un checkpoint de investigación de generación de imagen a partir de texto (text-to-image) desarrollado por AbstractPhil dentro de la biblioteca geométrica de difusión AbstractEyes / geofractal. Se trata de un modelo `UnifiedFlowDiT` de tipo Diffusion Transformer con flujo rectificado (rectified flow), entrenado sobre imágenes de COCO 2017 a resolución 256×256 y empaquetado con soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True`.

El modelo combina un tronco DiT de 12 capas y dimensión 512 (unos 84,45 millones de parámetros) con un VAE de FLUX.2-klein-4B que comprime la imagen a un latente de 32×32×32 y lo proyecta a 256 tokens de 128 dimensiones. La condicionamiento textual proviene de Qwen3.5-0.8B con un LoRA específico (`qwen3.5-0.8b-think-symbolic-image`) que produce un vector de condición de dimensión 1024.

Su relevancia es fundamentalmente de investigación: explora innovaciones arquitectónicas como RoPE axial 2D con números irracionales áureos, atención híbrida alternando mecanismos chordal y softmax, cross-attention rotatoria tipo FIND y un esquema de optimización con EMA por partes (`pHEMA`). No es un modelo de producción: su licencia es no comercial y sus métricas de calidad (FID 206,168) reflejan un checkpoint experimental de baja fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con rectified flow), 12 capas, d=512, h=8 |
| Parametros totales | 84.451.364 (trunk 84.451.348) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por 256 tokens latentes de imagen; texto vía Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en bf16 con logits de atención en fp32) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 (pesos); Apache 2.0 para los archivos de código `*.py` |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

El tronco es un `UnifiedFlowDiT` de 12 capas con dimensión 512 y 8 cabezas de atención, entrenado con flujo rectificado (rectified flow) en lugar de difusión clásica. Incorpora RoPE axial 2D basado en proporciones irracionales áureas (`GoldenIrrational`) y una atención híbrida que alterna capas chordal y softmax (`Golden_HybridChordal`). La cross-attention con la condición textual usa Unit-Carrier Rotary `FIND` en las capas `[1, 3, 5, 7, 9, 11]`. La imagen se codifica con el VAE de `black-forest-labs/FLUX.2-klein-4B` (`subfolder="vae"`, latente 32×32×32, parches 2×2 que dan 256 tokens de 128 dimensiones). El condicionamiento textual se obtiene con `Qwen/Qwen3.5-0.8B` más el LoRA `AbstractPhil/qwen3.5-0.8b-think-symbolic-image`, con `cond_dim=1024`.

El entrenamiento usa el dataset `detection-datasets/coco` (COCO 2017, imágenes 256×256 RGB) con el optimizador Scoped Matrix AdamW (`wd=0.1` en transporte y readout, `wd=0.0` en normas, sesgos y puertas), EMA por partes `pHEMA (g=8)`, GEMMs en bf16 y logits de atención estrictamente en fp32. La model card menciona además los mecanismos `zero-born-specialist` y `kl-abstention` como parte del diseño del checkpoint. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) a 256×256 píxeles RGB mediante muestreo de flujo rectificado.
- Muestreo con 25 pasos y guía libre de clasificador (`CFG=3.0`, método Midpoint).
- Condicionamiento de escena documentado (`Lucia Scene Doc`) con activación y desactivación de la rama de visión (`VISION_ON` / `SCENE_OFF`) y control de escala.
- Expansión de prompt sin imagen (`SPEC_T2I`, Picture-Free Prompt Expansion), aunque sin métricas publicadas.
- Decodificación a PNG mediante `AutoencoderKLFlux2`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Investigación en arquitecturas de difusión: el checkpoint sirve para reproducir y estudiar el efecto de RoPE áureo, atención híbrida chordal/softmax y cross-attention FIND frente a baselines DiT estándar.
- Ablaciones controladas de condicionamiento: la model card reporta comparativas `VISION_ON` frente a `SCENE_OFF` (con `scale=0.0`), lo que permite medir la contribución de la rama de escena en un pipeline de evaluación reproducible.
- Experimentos de flujo rectificado a baja resolución: útil para validar schedulers, pasos de muestreo y valores de CFG en un entorno de 256×256 con coste computacional reducido.
- Estudio de técnicas de EMA y regularización: el esquema `pHEMA (g=8)` y el AdamW con weight decay diferenciado por tipo de parámetro son objeto de análisis experimental.
- Prototipado de pipelines `AutoModel` con `trust_remote_code`: el script `example_inference.py` sirve como referencia para integrar checkpoints personalizados en transformers.
- Docencia y formación: ejemplo didáctico de un DiT completo con VAE externo y encoder textual acoplado, manejable en una GPU de consumo.

## Benchmarks y rendimiento

Evaluación medida en condicionamiento secundario `Lucia Scene Document`, 25 pasos, Midpoint, `CFG=3.0`:

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Paired Grounding ↑ |
|---|---:|---:|---:|---:|
| `VISION_ON` (Lucia Scene Doc, 0 BBox) | 206.168 | 0.01504 | 21.39 | 0.0692 |
| `SPEC_T2I` (Picture-Free Prompt Expansion) | N/A | N/A | N/A | N/A |
| `SCENE_OFF` (Frozen Base Trunk, scale=0.0) | 232.251 | 0.03041 | 18.771 | 0.0426 |
| Zero-Birth / Toggle-Off Max Err | 0.0 / 0.0 | — | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco tiene 84,45 millones de parámetros (unos 169 MB en bf16), pero hay que sumar el VAE de FLUX.2-klein-4B y el encoder Qwen3.5-0.8B con su LoRA. El tamaño total del repositorio es de 0,3 GB, por lo que la inferencia completa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; RTX 3060/4060 en adelante. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para la decodificación, según el script `example_inference.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| `AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc` | 84,45 M (tronco) | 256×256, 256 tokens latentes | CC BY-NC-SA 4.0 (pesos) | Hugging Face, `custom_code` |
| `AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2` | no disponible | 256×256 | no disponible | Hugging Face (modelo base) |
| `black-forest-labs/FLUX.2-klein-4B` | ~4 B (VAE y referencia) | no disponible | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B` | ~0,8 B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento frente a otros modelos text-to-image de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Calidad de generación baja: FID de 206,168 y CLIP de 21,39 en la condición principal, valores propios de un checkpoint experimental y no de un modelo listo para producción.
- Licencia no comercial: los pesos se distribuyen bajo CC BY-NC-SA 4.0 porque aproximadamente el 69 % de las fotos de COCO 2017 tienen licencias Creative Commons no comerciales. No se permite uso comercial de los pesos.
- Obligación de compartir igual: la cláusula SA exige que las obras derivadas se distribuyan bajo la misma licencia.
- Dependencia de `trust_remote_code=True`: la carga requiere ejecutar código personalizado del autor, lo que implica revisar los archivos `*.py` antes de usar en entornos no confiables.
- Resolución fija de 256×256: no se documenta soporte para resoluciones superiores.
- Idiomas soportados no disponibles: no se especifica qué idiomas maneja el condicionamiento textual.
- Riesgo de alucinación visual y sesgos heredados de COCO 2017: el dataset tiene sesgos conocidos de composición y anotación.
- Sin métricas para `SPEC_T2I`: la expansión de prompt sin imagen no tiene evaluación publicada.
- Modelo de investigación: no se recomienda su uso en producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc
- Librería fuente: https://github.com/AbstractEyes/geofractal
- Modelo base v1.2: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2
- Encoder textual: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
