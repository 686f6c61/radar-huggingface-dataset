# houyuanchen/MT-Forcing

## Resumen

MT-Forcing es un modelo de edición de imágenes multi-turno desarrollado por houyuanchen (investigador individual). Su objetivo es resolver un problema concreto de los editores de imagen generativos: la degradación acumulativa a lo largo de varias ediciones sucesivas. Muchos modelos de edición de imagen pierden detalle fino, introducen artefactos y alteran regiones que el usuario no quería modificar tras unos pocos turnos. MT-Forcing aborda esto entrenando al editor sobre secuencias de sus propias salidas, con un profesor que aplica todas las instrucciones acumuladas a la imagen original en una sola pasada como referencia de calidad visual.

La release aplica el método sobre la arquitectura SenseNova U1.5 8B MoT (Mixture of Transformers), con aproximadamente 17.530 millones de parámetros en el checkpoint safetensors publicado. Se distribuye en formato BF16 (35,07 GB por checkpoint) y se integra tanto en flujos Python mediante `diffusers` como en ComfyUI. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante ahora porque aborda una limitación práctica de los pipelines de edición iterativa que los editores de un solo turno no resuelven: la consistencia entre turnos. La disponibilidad de un checkpoint para ComfyUI y de un modelo auxiliar de expansión de prompts (MT-Forcing-Prompt-Enhancer, basado en Qwen3.5) lo hace desplegable en entornos de producción gráfica sin infraestructura propietaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SenseNova U1.5 8B MoT (Mixture of Transformers), pipeline image-to-image |
| Parámetros totales | 17.532.854.464 (~17,53 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (las instrucciones de edición se procesan en inglés según el prompt enhancer) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); checkpoints separados para Python y ComfyUI |

## Arquitectura y entrenamiento

El modelo se construye sobre SenseNova U1.5 8B MoT, una arquitectura de tipo Mixture of Transformers orientada a generación y edición de imágenes. MT-Forcing no es un modelo base nuevo, sino un método de entrenamiento aplicado a esa arquitectura: el editor se entrena sobre secuencias de sus propias salidas. En cada turno, un profesor aplica todas las instrucciones acumuladas hasta ese momento sobre la imagen original en una única pasada, generando una referencia de calidad visual que el modelo usa como objetivo. Adicionalmente, el modelo aprende de secuencias de edición de referencia para preservar los cambios anteriores.

El resultado es un editor que mantiene la coherencia entre turnos: conserva las ediciones previas, evita la deriva de artefactos y respeta las regiones fuera del cambio solicitado. El checkpoint recomendado es la versión v0.1 (SGF paso 1000), con una versión anterior v0.0 también publicada. El repositorio incluye además MT-Forcing-Prompt-Enhancer, un modelo basado en Qwen3.5 que expande instrucciones cortas en prompts de edición detallados en inglés, describiendo qué cambiar y qué preservar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Edición de imágenes multi-turno: aplica secuencias de instrucciones sucesivas sobre una misma imagen manteniendo coherencia entre turnos.
- Preservación de ediciones previas: conserva los cambios de turnos anteriores y evita que se pierdan o alteren.
- Respeto de regiones no editadas: mantiene intactas las zonas fuera del cambio solicitado.
- Edición guiada por instrucciones en lenguaje natural (recomendado en inglés mediante el prompt enhancer).
- Expansión de prompts: MT-Forcing-Prompt-Enhancer convierte instrucciones cortas en descripciones detalladas de edición, incluyendo órbita de cámara, encuadre, superficies visibles y oclusiones.
- Integración en ComfyUI mediante checkpoint específico en `ComfyUI/models/checkpoints/`.
- Inferencia en Python con `diffusers` y GPU NVIDIA CUDA (Python 3.11.13).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso textual, visión general, audio ni modo thinking.

## Casos de uso

- Edición iterativa de producto para catálogo: un equipo de marketing parte de una foto de producto y aplica cambios sucesivos (color, texturas, detalles) en una sola sesión; el modelo mantiene el resto de la imagen inalterado, lo que evita rehacer el trabajo desde cero en cada iteración.
- Refinamiento de conceptos de diseño: un diseñador explora variaciones progresivas sobre un boceto o render, acumulando instrucciones; la preservación de ediciones previas permite construir sobre decisiones ya validadas sin perderlas.
- Postproducción fotográfica por pasos: ajustes encadenados (eliminar objeto, cambiar iluminación, añadir elemento) donde el modelo respeta las regiones no tocadas, reduciendo el retoque manual posterior.
- Generación de variaciones de cámara: el prompt enhancer soporta instrucciones de órbita de cámara con dirección y ángulo, útil para crear vistas alternativas de una escena manteniendo la identidad de los objetos.
- Automatización en pipelines de contenido: integración en ComfyUI para flujos por lotes donde cada imagen recibe una secuencia de ediciones definida por un JSON de peticiones, con salida por turno en directorios separados.
- Prototipado rápido en estudios pequeños: al ser Apache 2.0 y ejecutable en una GPU NVIDIA con CUDA, un estudio puede desplegar el editor en su propia infraestructura sin costes de licencia.
- Asistentes de edición conversacionales: combinado con el prompt enhancer, un front-end puede recibir instrucciones breves del usuario, expandirlas y aplicarlas de forma acumulativa sobre la imagen en curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 35,07 GB, por lo que se requiere al menos una GPU con 40 GB o más para cargarlo en BF16 sin cuantización adicional. No se documentan cuantizaciones alternativas que reduzcan este requisito.
- GPU recomendadas: NVIDIA A100 (40/80 GB) o H100 para BF16; no se confirma compatibilidad con GPUs de consumo.
- ¿Cabe en GPU de consumo? No con el checkpoint BF16 publicado; no se ofrecen versiones GGUF ni cuantizadas en la información disponible.
- Opciones de despliegue: inferencia Python con `diffusers` (Python 3.11.13, CUDA) y ComfyUI mediante el checkpoint específico. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje, no aplicables directamente a este editor de imagen).
- Latencia y throughput: no disponibles.
- El prompt enhancer (basado en Qwen3.5) se ejecuta por separado con `transformers` en `cuda:0` en BF16.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de edición de imagen multi-turno que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Deriva tras muchos turnos: aunque el método está diseñado para reducirla, el propio autor reconoce que los editores de imagen tienden a acumular artefactos y perder detalle fino; no se documenta un límite máximo de turnos soportados.
- Dependencia del prompt enhancer: para instrucciones cortas se recomienda expandirlas con MT-Forcing-Prompt-Enhancer, que genera prompts en inglés; instrucciones en otros idiomas pueden degradar la calidad.
- Idiomas: no se documentan idiomas soportados; el flujo recomendado trabaja en inglés.
- Requisito de hardware elevado: el checkpoint BF16 de 35,07 GB exige GPUs profesionales; no hay versiones cuantizadas publicadas.
- Dependencia de la arquitectura base: requiere los directorios de arquitectura U1.5 y tokenizer extendido, además del checkpoint, para la inferencia en Python.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las licencias de la arquitectura base SenseNova U1.5 y del modelo Qwen3.5 subyacente al prompt enhancer.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede introducir elementos no solicitados o alterar identidades; la evaluación cualitativa por turno es recomendable en producción.
- Sesgos: no se documentan sesgos conocidos en la información disponible; cabe esperar los sesgos presentes en los datos de entrenamiento de la arquitectura base, no detallados.

## Enlaces

- Hugging Face: https://huggingface.co/houyuanchen/MT-Forcing
- Pesos (árbol del repo): https://huggingface.co/houyuanchen/MT-Forcing/tree/main
- Paper: https://arxiv.org/abs/2610.25404
- GitHub: https://github.com/houyuanchen111/MT-Forcing
- Galería del proyecto: https://houyuanchen111.github.io/mt-forcing.github.io/
- Demo (MT Forcing Studio): https://huggingface.co/spaces/houyuanchen/MT-Forcing
- Guía de configuración del checkpoint: https://github.com/houyuanchen111/MT-Forcing/blob/main/docs/INFERENCE.md
- Checkpoint BF16 v0.1: https://huggingface.co/houyuanchen/MT-Forcing/resolve/main/SenseNova-U1.5-8B-MoT-MT-Forcing-BF16-v0.1.safetensors?download=true
- Checkpoint BF16 v0.1 para ComfyUI: https://huggingface.co/houyuanchen/MT-Forcing/resolve/main/SenseNova-U1.5-8B-MoT-MT-Forcing-BF16-v0.1-ComfyUI.safetensors?download=true
- Checkpoint BF16 v0.0: https://huggingface.co/houyuanchen/MT-Forcing/resolve/main/SenseNova-U1.5-8B-MoT-MT-Forcing-BF16-v0.0.safetensors?download=true
- Prompt enhancer: https://huggingface.co/houyuanchen/MT-Forcing/tree/main/MT-Forcing-Prompt-Enhancer
