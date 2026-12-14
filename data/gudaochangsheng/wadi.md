# gudaochangsheng/WaDi

## Resumen

WaDi (Weight Direction-aware Distillation) es una técnica de destilación de difusión para generación visual en pocos pasos, publicada en CVPR 2026 y extendida en versión de journal (arXiv 2612.12549) para vídeo y audio-vídeo. El repositorio `gudaochangsheng/WaDi` agrupa los pesos destilados resultantes de aplicar WaDi sobre cinco modelos base distintos: Stable Diffusion 1.5, Stable Diffusion 2.1, PixArt-XL-2-256x256, Wan2.1-T2V-1.3B y MiniMax-H3. No es un modelo único, sino una colección de checkpoints destilados que permiten generar imágenes o vídeo en uno o pocos pasos de muestreo en lugar de las decenas habituales.

El problema que resuelve es el coste computacional del muestreo iterativo en modelos de difusión. WaDi destila el modelo profesor en un alumno que aproxima la trayectoria de integración con muy pocos pasos, manteniendo la calidad visual. La innovación central es la consideración de la dirección del vector de pesos durante la destilación, en lugar de la mera distancia euclídea entre pesos. Esto permite obtener checkpoints de un solo paso para imagen (SD1.5, SD2.1, PixArt) y de pocos pasos para vídeo (Wan2.1 bidireccional y causal, MiniMax-H3 audio-vídeo).

El repositorio tiene 91,5 GB, licencia MIT y está etiquetado como `text-to-image` en Hugging Face, aunque también cubre `text-to-video` y `text-to-audio-video`. Los pesos se distribuyen en formato safetensors y son compatibles con la librería `diffusers`. Es relevante ahora porque reduce drásticamente la latencia de inferencia en generación visual, lo que habilita despliegues en tiempo real y en hardware consumer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión (UNet para SD1.5/SD2.1; transformer DiT para PixArt, Wan2.1 y MiniMax-H3) |
| Parámetros totales | No disponible (depende del checkpoint: SD1.5 ~860M UNet, SD2.1 ~865M UNet, PixArt-XL-2 ~611M, Wan2.1-T2V-1.3B ~1.3B, MiniMax-H3 no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión; la ventana es la resolución/temporal length, no disponible) |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos se distribuyen en safetensors, presumiblemente fp16/fp32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WaDi es un método de destilación, no una arquitectura nueva. Se aplica sobre cinco arquitecturas base: la UNet de Stable Diffusion 1.5 y 2.1, el transformer DiT de PixArt-XL-2-256x256, el transformer de vídeo Wan2.1-T2V-1.3B (en variantes bidireccional y causal) y el transformer de audio-vídeo MiniMax-H3. La destilación produce checkpoints "rotated" (los ficheros se denominan `rotated_unet-sdv1-5.safetensors`, `rotated_transformer.safetensors`, etc.), lo que sugiere que el método opera rotando o reorientando los pesos del profesor durante el proceso de destilación.

La innovación técnica es la "weight direction-aware distillation": en lugar de minimizar la distancia entre pesos del profesor y del alumno, WaDi considera la dirección del vector de pesos, lo que según los autores preserva mejor la geometría del espacio de parámetros y permite destilar a un solo paso (imagen) o pocos pasos (vídeo). Para vídeo, la versión de journal cubre tanto modelos bidireccionales como causales, y para MiniMax-H3 aborda la generación conjunta de audio y vídeo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplica en difusión, pero no se especifica el esquema de preferencias).

## Capacidades

- Generación de imagen texto-a-imagen en un solo paso (checkpoints SD1.5, SD2.1, PixArt-XL-2).
- Generación de vídeo texto-a-vídeo en pocos pasos (Wan2.1-T2V-1.3B bidireccional y causal).
- Generación conjunta de audio y vídeo texto-a-audio-vídeo (MiniMax-H3).
- Destilación de pocos pasos: reduce el número de pasos de muestreo respecto al modelo profesor.
- Compatibilidad con `diffusers` y con los pipelines estándar de los modelos base.
- Soporte de los modos bidireccional y causal en vídeo (el causal habilita generación autorregresiva/streaming).
- Idioma: inglés únicamente.
- No se documentan tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Generación de imágenes en producción a baja latencia: usar los checkpoints de un paso (SD1.5, SD2.1, PixArt) para servir imágenes en un solo paso de muestreo, reduciendo el coste por petición frente al modelo base de 20-50 pasos.
- Prototipado rápido de pipelines de difusión: al ser compatibles con `diffusers`, se pueden sustituir los pesos del modelo base por los "rotated" para evaluar la calidad de la destilación sin reescribir el pipeline.
- Generación de vídeo en pocos pasos para previsualización: el checkpoint Wan2.1-T2V-1.3B permite generar clips cortos con menos pasos, útil para storyboards y previsualización creativa.
- Generación de vídeo causal para streaming: la variante causal de Wan2.1 habilita generación autorregresiva, adecuada para aplicaciones interactivas o de baja latencia.
- Generación de audio-vídeo con MiniMax-H3: para producir clips con pista de audio sincronizada en pocos pasos, útil en publicidad y contenido corto.
- Investigación en destilación de difusión: los checkpoints sirven como referencia reproducible para comparar métodos de destilación (few-step, one-step) sobre arquitecturas UNet y DiT.
- Despliegue en hardware consumer: al reducir pasos, los checkpoints de imagen (SD1.5/SD2.1/PixArt) pueden ejecutarse en GPU de consumo con latencias aceptables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, los checkpoints de imagen (UNet SD1.5/SD2.1 ~860M, PixArt ~611M) caben en GPU consumer de 8-12 GB en fp16; Wan2.1-T2V-1.3B requiere más VRAM por el procesamiento temporal; MiniMax-H3 no disponible.
- GPU recomendadas: no disponibles explícitamente. Para imagen, RTX 3060/4060/4090 son suficientes; para vídeo, se recomienda A100/H100 por el coste temporal, aunque no se confirma en la información.
- Cabe en GPU consumer: sí para los checkpoints de imagen; para vídeo, probablemente solo en configuraciones con suficiente VRAM (no confirmado).
- Opciones de despliegue: `diffusers` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión).
- Latencia y throughput: no disponibles. La propuesta del método es reducir pasos de muestreo, lo que implica menor latencia que el profesor, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Pasos de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaDi (SD1.5) | Difusión imagen destilada | ~860M (UNet) | 1 | MIT | Hugging Face, ModelScope |
| WaDi (SD2.1) | Difusión imagen destilada | ~865M (UNet) | 1 | MIT | Hugging Face, ModelScope |
| WaDi (PixArt-XL-2) | Difusión imagen destilada (DiT) | ~611M | 1 | MIT | Hugging Face, ModelScope |
| WaDi (Wan2.1-T2V-1.3B) | Difusión vídeo destilada | ~1.3B | Pocos | MIT | Hugging Face, ModelScope |
| WaDi (MiniMax-H3) | Difusión audio-vídeo destilada | No disponible | Pocos | MIT | Hugging Face, ModelScope |
| Modelos profesor (SD1.5, SD2.1, PixArt, Wan2.1, MiniMax-H3) | Difusión original | Los mismos | 20-50 (típico) | Según modelo base | Hugging Face |

No se dispone de datos de rendimiento comparativo (FID, CLIP score, etc.) en la información proporcionada para cuantificar la pérdida de calidad frente a los profesores.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Al ser destilación a pocos pasos, es esperable cierta pérdida de calidad y diversidad frente al modelo profesor, aunque no se cuantifica en la información disponible.
- Riesgo de alucinación visual (artefactos, incoherencias) inherente a los modelos de difusión, potencialmente amplificado por la reducción de pasos.
- La licencia MIT del repositorio no exime de las licencias de los modelos base; conviene verificar las condiciones de SD1.5, SD2.1, PixArt, Wan2.1 y MiniMax-H3 para uso comercial.
- El repositorio es una colección de checkpoints, no un modelo único; el usuario debe seleccionar el checkpoint adecuado y el pipeline correspondiente.
- No se documentan requisitos de hardware ni cifras de latencia, lo que dificulta la planificación de producción.
- La fecha de creación (2026-03-31) y los arXiv referenciados (2612.12549, 2603.08258) son posteriores a la fecha actual de conocimiento; verificar su existencia y contenido antes de citarlos.
- El tamaño del repo (91,5 GB) implica una descarga considerable; conviene descargar solo el checkpoint necesario.

## Enlaces

- Hugging Face: https://huggingface.co/gudaochangsheng/WaDi
- Paper journal (arXiv 2612.12549): https://arxiv.org/abs/2612.12549
- Paper CVPR 2026 (arXiv 2603.08258): https://arxiv.org/abs/2603.08258
- PDF del paper: https://arxiv.org/pdf/2603.08258
- Código: https://github.com/gudaochangsheng/WaDi
- Project page: https://gudaochangsheng.github.io/WaDi-Page/
- Demo WaDi-H3 (vídeo pocos pasos): https://huggingface.co/spaces/gudaochangsheng/wadi_h3
- Demo WaDi-1.5 (imagen un paso): https://huggingface.co/spaces/gudaochangsheng/WaDi-1.5
- Pesos SD2.1: https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_unet-sdv2-1.safetensors
- Pesos SD1.5: https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_unet-sdv1-5.safetensors
- Pesos PixArt: https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_transformer.safetensors
- Pesos Wan2.1 bidireccional: https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_wan21-t2v-1.3b-it2000.safetensors
- Pesos Wan2.1 causal (profesor 14B): https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_wan21-t2v-1.3b-causal-14Bteacher-it3000.safetensors
- Pesos MiniMax-H3: https://huggingface.co/gudaochangsheng/WaDi/tree/main/MiniMax-H3/FL2VA/transformer
- ModelScope SD2.1: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_unet-sdv2-1.safetensors?status=2
- ModelScope SD1.5: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_unet-sdv1-5.safetensors?status=2
- ModelScope PixArt: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_transformer.safetensors?status=2
- ModelScope Wan2.1 bidireccional: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_wan21-t2v-1.3b-it2000.safetensors?status=2
- ModelScope Wan2.1 causal 1.3B: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_wan21-t2v-1.3b-causal-1.3Bteacher-it2048.safetensors?status=2
- ModelScope Wan2.1 causal 14B: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_wan21-t2v-1.3b-causal-14Bteacher-it3000.safetensors?status=2
- ModelScope MiniMax-H3: https://modelscope.cn/models/gudaochangsheng98/WaDi/tree/master/MiniMax-H3/FL2VA/transformer
