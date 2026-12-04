# acvlab/ABot-World-0-5B-LF

## Resumen

ABot-World-0-5B-LF es un modelo generativo de vídeo condicionado por acciones, desarrollado por el laboratorio acvlab (AMAP-CVLab, vinculado a Amap/Alibaba) y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un "world model" interactivo: dado un fotograma de entrada y una secuencia de acciones del usuario, genera de forma continua el siguiente estado visual del entorno, permitiendo explorar mundos sintéticos en tiempo real en lugar de reproducir un vídeo pregrabado.

El modelo es un fine-tuning de Wan-AI/Wan2.2-TI2V-5B, un transformer de difusión text/image-to-video de aproximadamente 5.270 millones de parámetros (5,27B). La variante "LF" (presumiblemente low-latency o low-footprint) está optimizada para inferencia en una única GPU de escritorio: según la model card, alcanza 720p a 16 FPS con 1,2 segundos de latencia y unos 19 GB de VRAM en una NVIDIA RTX 5090, lo que lo sitúa en el terreno de la simulación interactiva accesible en hardware de consumo.

Su relevancia actual radica en la combinación de tres factores poco habituales en modelos de este tamaño: control accionable en tiempo real, generación de secuencias "infinitas" (rollout abierto más allá de un clip fijo) y despliegue en una sola GPU de consumo. Está entrenado sobre el dataset propio ABot-World-Explorer-500h y se distribuye en formato diffusers/safetensors, con soporte declarado de inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión image-to-video (fine-tuning de Wan2.2-TI2V-5B) |
| Parámetros totales | 5.270.329.536 (5,27B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de vídeo; ventana temporal no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Wan2.2-TI2V-5B, un transformer de difusión para generación de vídeo a partir de imagen (y texto), sobre el que acvlab aplica un fine-tuning orientado a modelado de mundo accionable. La model card no detalla la composición interna de bloques, el mecanismo de atención ni el esquema exacto de condicionamiento por acciones; únicamente confirma la base Wan2.2 y el pipeline image-to-video. El tamaño del repositorio (24,8 GB) es coherente con pesos en precisión alta de un modelo de ~5B parámetros más componentes auxiliares (VAE, text encoder).

El entrenamiento se apoya en el dataset propio acvlab/ABot-World-Explorer-500h (500 horas de exploración) y una variante 4D (ABot-World-Explorer-4D) referenciada en los enlaces. No se especifican en la información disponible el número de tokens de vídeo, la composición exacta del dataset ni si se emplearon etapas de RLHF/DPO. La innovación técnica destacada por el autor es la capacidad de rollout interactivo infinito condicionado por acciones a 720p y 16 FPS con 1,2 s de latencia en una RTX 5090, lo que sugiere optimizaciones de inferencia (posible destilación de pasos o decodificación de baja latencia, no confirmadas explícitamente).

## Capacidades

- Generación de vídeo condicionada por imagen (image-to-video) con control por acciones del usuario en tiempo real.
- Rollout de mundo abierto ("infinite world rollout"): generación continua más allá de un clip de duración fija.
- Simulación interactiva: responde a entradas del usuario en lugar de reproducir vídeo pasivo.
- Inferencia en tiempo real a 720p y 16 FPS con 1,2 s de latencia según el autor.
- Soporte de idiomas inglés y chino (condicionamiento textual, presumiblemente).
- Integración con el ecosistema diffusers.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Simulación de entornos para robótica y agentes encarnados: el modelo puede generar observaciones visuales condicionadas por acciones, sirviendo como entorno sintético para entrenar o evaluar políticas de navegación sin coste de simulación física.
- Prototipado de videojuegos y experiencias interactivas: permite explorar mundos generados en tiempo real a 720p/16 FPS en una sola GPU, útil para validar mecánicas antes de producir assets definitivos.
- Generación de datos sintéticos de vídeo: producir secuencias etiquetadas por acción para aumentar datasets de percepción o de aprendizaje por refuerzo.
- Demos y aplicaciones de ocio interactivo: el despliegue en RTX 5090 con 19 GB de VRAM facilita demos locales en estaciones de trabajo o ferias sin infraestructura de servidor.
- Investigación en world models: base de 5B parámetros y licencia Apache 2.0 que permite experimentar con condicionamiento por acciones, planificación y evaluación de consistencia temporal.
- Previsualización cinematográfica y de diseño: exploración interactiva de escenas a partir de un fotograma semilla, con control de cámara o movimiento traducido a acciones.
- Educación y divulgación: entornos simulados navegables en hardware de consumo para demostraciones de IA generativa de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas operativas de inferencia:

| Métrica | Valor declarado |
|---|---|
| Resolución | 720p |
| Cadencia | 16 FPS |
| Latencia | 1,2 s |
| VRAM en inferencia | 19 GB |
| Hardware de referencia | NVIDIA RTX 5090 (una GPU) |

## Requisitos de hardware

- VRAM estimada: ~19 GB en la configuración de referencia (720p, 16 FPS) según el autor; el repo ocupa 24,8 GB en disco.
- GPU recomendadas: NVIDIA RTX 5090 como hardware objetivo declarado; GPUs de数据中心 (A100, H100) previsiblemente compatibles pero sin cifras publicadas.
- GPU de consumo: sí, cabe en RTX 5090 (19 GB); en GPUs de 24 GB como RTX 4090 es plausible pero no confirmado por el autor; en GPUs de 16 GB o menos requeriría cuantización, cuyos formatos no se detallan.
- Opciones de despliegue: diffusers (librería declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI (no aplicables o no documentados para este modelo de difusión).
- Latencia y throughput: 1,2 s de latencia y 16 FPS a 720p en RTX 5090 según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| ABot-World-0-5B-LF | 5,27B | Vídeo interactivo condicionado por acciones | Apache 2.0 | Hugging Face, ModelScope |
| Wan-AI/Wan2.2-TI2V-5B (base) | ~5B | Image/text-to-video | no disponible en la información | Hugging Face |
| Otros world models interactivos | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento comparativo frente a alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al entrenarse sobre un dataset propio de exploración (500 h), puede heredar sesgos de escenarios y entornos de dicho dataset.
- Alucinación visual: como modelo generativo de vídeo, puede producir inconsistencias temporales o geometrías físicamente implausibles en rollouts largos.
- Idiomas: solo se declaran inglés y chino; el condicionamiento en otros idiomas no está garantizado.
- Contexto temporal: no se especifica la ventana máxima de consistencia; el "rollout infinito" puede degradarse con el tiempo.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Wan2.2 y de los datasets empleados.
- Producción: las métricas (16 FPS, 1,2 s) están medidas en una RTX 5090; el rendimiento en otro hardware no está garantizado y no se documentan cuantizaciones para GPUs menores.
- Documentación: la model card está truncada en la información disponible; faltan detalles de entrenamiento, evaluación y limitaciones declaradas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acvlab/ABot-World-0-5B-LF
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Proyecto: https://amap-cvlab.github.io/ABot-World/
- Paper (arXiv 2607.19191): https://arxiv.org/abs/2607.19191
- Paper en Hugging Face: https://huggingface.co/papers/2607.19191
- Código: https://github.com/amap-cvlab/ABot-World
- Space interactivo: https://huggingface.co/spaces/acvlab/abot-world-interactive
- Dataset 500h: https://huggingface.co/datasets/acvlab/ABot-World-Explorer-500h
- Dataset 4D: https://huggingface.co/datasets/acvlab/ABot-World-Explorer-4D
- Studio: https://abot-world.amap.com
- Playground: https://reactor.inc/abot-world
- ModelScope (modelo): https://modelscope.cn/models/amap_cvlab/ABot-World-0-5B-LF
- ModelScope (space): https://modelscope.cn/studios/amap_cvlab/abot-world-0
- ModelScope (dataset 500h): https://modelscope.cn/datasets/amap_cvlab/ABot-World-Explorer-500h
- ModelScope (dataset 4D): https://modelscope.cn/datasets/amap_cvlab/ABot-World-Explorer-4D
