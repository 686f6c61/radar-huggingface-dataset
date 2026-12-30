# A-tavv/acestep-v15-xl-base

## Resumen
ACE-Step 1.5 XL Base es la variante XL (4B) del modelo base de generación de música y audio de ACE-Step 1.5, proyecto co-liderado por ACE Studio y StepFun. Se trata de un decoder Diffusion Transformer (DiT) de gran tamaño pensado como modelo fundacional que da soporte a todas las tareas de la familia: text-to-music, cover, repaint, extract, lego y complete. El problema que resuelve es la generación y edición de música de alta calidad a partir de texto o audio de referencia con una base de datos de entrenamiento legalmente limpia, orientada a producción comercial.

Frente a las variantes de 2B de la misma familia, esta versión XL incrementa la calidad de audio a costa de más VRAM y latencia (50 pasos con CFG). El repo de pesos en bf16 ocupa ~18,8 GB y el total de parámetros metadatos del Hub es de 4.987.310.726, coherente con el ~4B declarado.

La relevancia inmediata está en su licencia MIT, la disponibilidad del tech report (arXiv:2602.00744) y la compatibilidad con toda la gama de LM de ACE-Step (0,6B / 1,7B / 4B), lo que permite combinar un LM de planificación musical con el decoder DiT XL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con encoder; custom_code |
| Parámetros totales | ~4B (4.987.310.726 según metadatos Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (referencia ~18,8 GB); INT8 mencionado para inferencia con offload; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers, custom_code) |

Detalle de arquitectura declarado por el autor:

| Componente | Valor |
|---|---|
| DiT Decoder hidden_size | 2560 |
| DiT Decoder layers | 32 |
| DiT Decoder attention heads | 32 |
| Encoder hidden_size | 2048 |
| Encoder layers | 8 |
| Pasos de inferencia (con CFG) | 50 |

## Arquitectura y entrenamiento
El modelo es un Diffusion Transformer (DiT) que actúa como decoder generativo. La arquitectura combina un encoder de 8 capas con hidden_size 2048 y un DiT decoder de 32 capas, hidden_size 2560 y 32 cabezas de atención. El pipeline genera audio condicionado por texto y/u otra información de condicionamiento (para tareas de cover, repaint, extract, lego y complete). En la variante base se emplea Classifier-Free Guidance (CFG) y 50 pasos de muestreo.

Respecto a los datos de entrenamiento, el autor declara que se entrenó sobre conjuntos "legalmente cumplidores": música con licencia, música de dominio público/royalty-free y datos sintéticos generados mediante conversión MIDI-to-Audio. No se especifican en la información disponible el número de tokens/segundos de audio, la composición exacta del dataset ni si se aplicaron etapas de RLHF/DPO. Tampoco se detallan innovaciones adicionales tipo decodificación especulativa o atención lineal.

## Capacidades
- Generación de música a partir de texto (text-to-music / text-to-audio).
- Tareas de edición musical: cover, repaint, extract, lego y complete.
- Condicionamiento por audio de referencia (para cover y repaint).
- Compatibilidad con los LM de ACE-Step (0,6B / 1,7B / 4B) para planificación musical y comprensión de audio.
- Inferencia con CFG (Classifier-Free Guidance) para mayor fidelidad; 50 pasos de muestreo en la variante base.
- Salida de audio utilizable comercialmente según el autor, al haberse entrenado con datos legales.
- Soporte de cuantización INT8 y offload a CPU para reducir requisitos de VRAM.
- Capacidades multilingües: no disponibles (no se declaran idiomas en el Hub).

## Casos de uso
- Generación de música de fondo para vídeo y publicidad: el modelo produce pistas a partir de prompts de texto, con calidad de audio superior a las variantes 2B; adecuado cuando el presupuesto de VRAM permite cargar el DiT XL.
- Edición musical por repaint: sustituir secciones concretas de una pista manteniendo el resto del contexto, útil en producción musical para iterar estrofas o coros sin regenerar toda la composición.
- Cover / reestilización: generar una versión nueva de una canción a partir de audio de referencia con condicionamiento, aplicable a demos o prototipos.
- Extracción de pistas (extract) y separación parcial: aislar o manipular componentes de una mezcla para procesos de post-producción.
- Edición "lego" y completado (complete): construir piezas a partir de fragmentos condicionantes, útil para completar arreglos o armonizar secciones.
- Prototipado rápido para productores: combinar un LM de planificación (por ejemplo, acestep-5Hz-lm-4B) con el DiT XL para pasar de una idea textual a un borrador musical escuchable.
- Generación comercial de assets musicales: al declarar datos de entrenamiento legales y licencia MIT, es apto para bibliotecas de audio con ánimo comercial y para integración en productos de terceros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada según el autor:
  - ≥12 GB: soportado con CPU offload + cuantización INT8.
  - ≥16 GB: soportado con CPU offload.
  - ≥20 GB: inferencia sin offload.
  - ≥24 GB: calidad completa (XL + LM de 4B).
- Pesos en bf16: ~18,8 GB (tamaño del repo Hub: 20,0 GB).
- GPU recomendadas: no se listan modelos concretos en la información; por capacidad, encajan GPUs de 24 GB o más (p. ej. RTX 3090/4090, A10G) para calidad completa, y tarjetas de 16-20 GB con offload.
- ¿Cabe en consumer GPU? Sí, con matices: 24 GB en adelante sin offload; 12-16 GB con offload/INT8.
- Opciones de despliegue: vía el repositorio oficial ACE-Step-1.5 con interfaz Gradio (`python acestep --config-path acestep-v15-xl-base`); soporte nativo en transformers (custom_code). No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no disponibles).
- Latencia y throughput: no disponibles; el autor indica 50 pasos de inferencia con CFG para esta variante base.

## Comparativa con modelos similares

| Modelo | Params DiT | CFG | Pasos | Calidad | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| acestep-v15-xl-base | ~4B | Sí | 50 | Alta | Todas (extract, lego, complete) | MIT | Hub + ModelScope |
| acestep-v15-xl-sft | ~4B | Sí | 50 | Muy alta | Estándar | MIT | Hub + ModelScope |
| acestep-v15-xl-turbo | ~4B | No | 8 | Muy alta | Estándar | MIT | Hub + ModelScope |
| acestep-v15-base (2B) | ~2B | Sí | 50 | — | Estándar | MIT | Hub |
| acestep-v15-turbo (2B) | ~2B | No | 8 | — | Estándar | MIT | Hub |

Respecto a modelos comparables de otros proyectos de generación musical open source (p. ej. MusicGen, Stable Audio Open), no se dispone de datos comparativos en la información proporcionada: no disponible.

## Limitaciones y advertencias
- La información de entrenamiento detallada (tokens, composición del dataset, RLHF/DPO) no está publicada; solo se declara que se usaron datos legales, royalty-free y sintéticos.
- No se declaran idiomas soportados ni ventana de contexto, por lo que el comportamiento multilingüe no está garantizado.
- La inferencia con CFG y 50 pasos implica mayor latencia que las variantes turbo (8 pasos sin CFG); para despliegues de baja latencia conviene evaluar turbo.
- El repositorio se publicó el 30-12-2026 con 0 descargas y 0 likes en el Hub: muy poca validación comunitaria todavía; conviene verificar los pesos en el repo oficial antes de usarlo en producción.
- La licencia MIT permite uso comercial, pero el autor condiciona esa afirmación a la procedencia "legal" del entrenamiento; se recomienda revisar el tech report antes de publicar obras derivadas.
- Riesgo de alucinación musical (generar contenido incoherente o fuera del prompt) no cuantificado en la información disponible.
- Los requisitos de VRAM son declarativos del autor; no hay mediciones independientes ni de throughput/latencia.
- Es un modelo de custom_code dentro de transformers; la portabilidad a otros runners puede requerir trabajo extra.

## Enlaces
- Hugging Face: https://huggingface.co/A-tavv/acestep-v15-xl-base
- Repo oficial: https://github.com/ace-step/ACE-Step-1.5
- Proyecto: https://ace-step.github.io/ace-step-v1.5.github.io/
- Colección Hugging Face ACE-Step 1.5: https://huggingface.co/collections/ACE-Step/ace-step-15
- ModelScope: https://modelscope.cn/models/ACE-Step/acestep-v15-xl-base
- Space demo: https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5
- Discord: https://discord.gg/PeWDxrkdj7
- Tech report (arXiv): https://arxiv.org/abs/2602.00744
