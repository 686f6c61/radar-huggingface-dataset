# miso-mi/Wan2.2-Animate-2-14B

## Resumen

Wan2.2-Animate-2-14B es un modelo de animación de personajes desarrollado por el equipo Wan (Wan-Video / HumanAIGC) y distribuido en este repositorio por el usuario miso-mi. Se trata de un framework end-to-end de generación de vídeo que consume directamente vídeos de conducción (driving videos) mediante un Diffusion Transformer rediseñado, eliminando los extractores de movimiento intermedios que usaban aproximaciones anteriores. El objetivo es generar animaciones de alta fidelidad con fuerte preservación de la identidad del personaje referenciado.

El modelo añade control de punto de vista mediante texto, lo que permite desacoplar la perspectiva de cámara del vídeo de conducción. Existe además una variante eficiente, Wan-Animate-2-Lite, que reduce la latencia de inferencia hasta umbrales de tiempo real para animación en streaming. La versión publicada aquí corresponde al checkpoint de 14B parámetros en formato base y destilado.

Es relevante porque sustituye la cadena clásica de extracción de pose/movimiento por un único modelo generativo que integra la conducción del movimiento, la identidad y la perspectiva de cámara, lo que simplifica el pipeline y reduce errores acumulados. El repositorio ocupa 82,5 GB e incluye pesos en formato nativo de PyTorch para su uso con Diffusers, DiffSynth-Studio y ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) end-to-end para animación de personajes |
| Parametros totales | 14B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; ventana expresada en frames, no en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de ejemplo está en chino; el modelo es multimodal texto-imagen-vídeo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors / nativo PyTorch (compatible con Diffusers, DiffSynth-Studio y ComfyUI) |

## Arquitectura y entrenamiento

Wan-Animate-2 se basa en un Diffusion Transformer que recibe directamente el vídeo de conducción, la imagen de referencia del personaje y un prompt textual, sin pasar por un extractor de movimiento separado. Esta decisión de diseño elimina la dependencia de representaciones intermedias (pose, keypoints o mallas) y permite que el propio transformer aprenda la correspondencia entre movimiento, identidad y apariencia. El control de punto de vista se introduce mediante texto, de modo que la cámara del vídeo de salida puede diferir de la del vídeo de conducción.

La inferencia se ejecuta con `flash_attn` y soporta generación a 720P sobre 8 GPUs A800; también se ha validado la generación a 480P sobre 2 GPUs A800. El repositorio incluye dos configuraciones: el modelo base y una versión destilada (`wan_animate_2_distillation.yaml`) que permite reducir pasos de muestreo (por ejemplo, 10 pasos con `sample_guide_scale` 1.0). No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Animación de personajes a partir de una imagen de referencia y un vídeo de conducción, con preservación de identidad.
- Generación de vídeo de alta fidelidad (hasta 720P en la configuración por defecto).
- Control de punto de vista de cámara mediante prompt textual, desacoplado del vídeo de conducción.
- Integración con Diffusers (`WanAnimate2Pipeline`), DiffSynth-Studio y ComfyUI.
- Variante destilada para inferencia con menos pasos y menor latencia.
- Variante Lite orientada a animación en streaming con latencia cercana al tiempo real.
- Consumo de prompts descriptivos generados externamente por un LLM (el flujo recomendado usa un modelo como Qwen3.7-Plus para producir el caption de apariencia y fondo).

## Casos de uso

- Producción de vídeo para redes sociales: animar un personaje estático (avatar, mascota, ilustración) siguiendo el movimiento de un vídeo de referencia, manteniendo la identidad visual entre planos.
- Previsualización de animación en estudios: generar animáticas rápidas a partir de capturas de movimiento o vídeos de actores antes de pasar a producción final, reduciendo el coste de iteración.
- Creación de contenido con avatares: animar un avatar corporativo o un personaje de marca con movimientos realistas para vídeos explicativos o demos de producto.
- Doblaje y localización de vídeo: reanimar un personaje con el movimiento de un actor y cambiar la perspectiva de cámara mediante prompt para adaptar el encuadre a distintos formatos (vertical, cuadrado, panorámico).
- Animación en streaming interactiva: usar la variante Lite para aplicaciones en tiempo real como VTubing, filtros animados o experiencias interactivas donde la latencia debe mantenerse baja.
- Prototipado de videojuegos: generar animaciones de personajes no jugadores a partir de una referencia 2D y clips de movimiento, sin pipeline de rigging manual.
- Investigación en generación de vídeo condicionada: servir como base para experimentos de control de cámara, preservación de identidad y destilación de modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Configuración de referencia: 8 GPUs A800 para generación a 720P.
- Configuración mínima validada: 2 GPUs A800 para generación a 480P.
- VRAM estimada por GPU: no disponible de forma explícita; el tamaño del repo (82,5 GB) incluye varios checkpoints (base y destilado), por lo que el peso por checkpoint es inferior a esa cifra.
- GPUs consumer: no se documenta soporte validado en RTX 4090 u otras GPUs de consumo; el despliegue está pensado para GPUs de datacenter con paralelismo multi-GPU.
- Opciones de despliegue: scripts nativos del repositorio (`wan_animate_2_demo.py`), Diffusers (`WanAnimate2Pipeline`), DiffSynth-Studio y ComfyUI.
- Dependencias: PyTorch 2.7.0 con CUDA 12.6, torchvision 0.22.0, torchaudio 2.7.0 y `flash_attn`.
- Latencia y throughput: la variante Lite se describe como capaz de alcanzar umbrales de tiempo real para streaming; no se proporcionan cifras concretas de latencia o FPS.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Control de cámara | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-Animate-2-14B | 14B | DiT end-to-end con vídeo de conducción | Sí, por texto | apache-2.0 | Hugging Face, ModelScope |
| Wan-Animate (versión previa) | no disponible | Animación con extractor de movimiento intermedio | no disponible | no disponible | no disponible |
| Wan2.2 (modelo base de vídeo) | no disponible | Generación de vídeo texto-a-vídeo | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio está alojado bajo el usuario `miso-mi` y no bajo la organización oficial `Wan-AI`; conviene verificar la procedencia e integridad de los pesos antes de usarlos en producción.
- No se han publicado métricas de benchmarks ni evaluaciones cuantitativas de calidad, identidad o fidelidad de movimiento.
- El flujo recomendado depende de un LLM externo para generar el caption del prompt; la calidad del resultado puede degradarse con descripciones pobres o inconsistentes.
- El prompt de ejemplo está en chino y el soporte multilingüe no está documentado; no se garantiza un comportamiento equivalente en castellano.
- Requiere hardware de datacenter multi-GPU (A800) para las configuraciones validadas; no hay evidencia de funcionamiento en GPUs de consumo.
- Riesgo de artefactos en movimientos complejos, oclusiones o cambios bruscos de cámara, habitual en modelos generativos de vídeo.
- Aunque la licencia es apache-2.0, el uso comercial de animación de personas reales puede estar sujeto a derechos de imagen y a la legislación aplicable; el modelo no incorpora salvaguardas documentadas contra suplantación de identidad.
- No se documentan sesgos demográficos ni evaluaciones de robustez.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/miso-mi/Wan2.2-Animate-2-14B
- Hugging Face (repositorio oficial): https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B
- ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-Animate-2-14B
- Paper (arXiv): https://arxiv.org/pdf/2608.06009
- Página del proyecto: https://humanaigc.github.io/wan-animate-2
- Repositorio GitHub: https://github.com/Wan-Video/Wan-Animate-2
- Demo en ModelScope: https://www.modelscope.cn/studios/Wan-AI/Wan2.2-Animate
- Integración Diffusers (PR): https://github.com/huggingface/diffusers/pull/14412
- Flash Attention: https://github.com/Dao-AILab/flash-attention
