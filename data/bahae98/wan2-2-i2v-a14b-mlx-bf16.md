# bahae98/Wan2.2-I2V-A14B-MLX-bf16

## Resumen

Wan2.2-I2V-A14B-MLX-bf16 es una conversión al framework MLX de Apple del modelo Wan2.2-I2V-14B de Alibaba (Wan-AI), un modelo generativo de vídeo a partir de imagen (image-to-video). Lo publica el usuario bahae98 y su función es permitir ejecutar el modelo original en hardware Apple Silicon mediante MLX, con pesos en bfloat16. Se trata de una arquitectura de difusión basada en transformers (DiT) con dos expertos separados, uno para ruido alto y otro para ruido bajo, que se combinan a lo largo del proceso de muestreo.

El modelo original consta de dos expertos DiT de aproximadamente 14.000 millones de parámetros cada uno, un VAE de Wan 2.2 y un codificador de texto UMT5-XXL. La conversión incluye todos estos componentes como ficheros safetensors independientes, con un tamaño total del repositorio de 69 GB. Es relevante para desarrolladores que quieran generar vídeo desde imagen en Macs con memoria unificada amplia sin depender de CUDA ni de GPUs de NVIDIA.

Al ser un port de pesos, no aporta entrenamiento nuevo: reproduce el comportamiento del modelo Wan-AI original bajo licencia Apache 2.0. La información pública sobre este repositorio concreto es escasa (0 descargas, 0 likes en el momento de la consulta), por lo que varios datos técnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión con transformers (DiT) de doble experto (high-noise / low-noise) + VAE + codificador de texto UMT5-XXL |
| Parametros totales | No disponible con exactitud; dos expertos DiT de ~14B cada uno (el nombre A14B hace referencia a 14B por experto) |
| Parametros activos | No aplica (no es MoE; son dos expertos DiT secuenciales, no mezcla de expertos por token) |
| Longitud de contexto | No disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | Pesos en bfloat16 (bf16); no se documentan otras cuantizaciones en este repo |
| Idiomas soportados | No disponible (el codificador UMT5-XXL es multilingüe, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wan 2.2 para image-to-video, basada en difusión con transformers (DiT). La innovación principal del modelo original es el uso de dos expertos DiT especializados: un experto de ruido alto que opera en las primeras fases del proceso de difusión y un experto de ruido bajo que refina los pasos finales. Cada experto se almacena como un fichero safetensors de 27 GB en bf16. El pipeline se completa con un VAE de 484 MB y un codificador de texto UMT5-XXL de 11 GB, junto con su tokenizador.

Esta conversión no incluye entrenamiento ni ajuste fino: es un port de los pesos originales de Wan-AI/Wan2.2-I2V-14B al formato MLX. Por tanto, los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) corresponden al modelo original y no se detallan en la información disponible de este repositorio. La conversión preserva la precisión bf16 de los pesos.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video), con control de movimiento guiado por prompt de texto.
- Codificación de prompts mediante UMT5-XXL, lo que permite instrucciones textuales descriptivas.
- Generación de vídeo de alta resolución según las capacidades del modelo Wan 2.2 original (resolución concreta no disponible en la información proporcionada).
- Ejecución en hardware Apple Silicon mediante MLX y la librería mlx_video.
- Soporte de paralelismo tensorial entre dos Macs para repartir la carga del modelo de 14B en bf16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio en la información disponible.

## Casos de uso

- Prototipado de vídeo generativo en Mac: un desarrollador con un Mac de 64 GB o más puede generar clips a partir de imágenes sin GPU NVIDIA, usando MLX y mlx_video para integrar la inferencia en scripts locales.
- Previsualización de animaciones para producción audiovisual: a partir de un storyboard de imágenes fijas, el modelo genera movimiento preliminar para validar ideas antes de renderizar en un pipeline de mayor coste.
- Creación de contenido para redes sociales: convertir una imagen promocional en un clip corto con movimiento, acelerando la iteración creativa en equipos pequeños.
- Investigación en generación de vídeo: servir como base para experimentos de difusión con doble experto en entornos Apple, comparando el comportamiento high-noise/low-noise.
- Automatización de demostraciones de producto: generar vídeos de producto a partir de fotografías con prompts descriptivos para catálogos o páginas web.
- Desarrollo y pruebas de pipelines MLX: validar integraciones de modelos de vídeo en MLX antes de desplegar en clústeres de Macs con memoria unificada, aprovechando el paralelismo tensorial entre dos máquinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: se recomienda un Mac con Apple Silicon y al menos 64 GB de memoria unificada para el modelo de 14B en bf16.
- Para el conjunto completo (dos expertos de 27 GB, VAE de 484 MB y codificador de 11 GB) se requiere memoria amplia; el repo ocupa 69 GB en disco.
- Paralelismo tensorial entre dos Macs recomendado para ejecutar el modelo de 14B en bf16 con holgura.
- GPU: no aplica CUDA; el modelo está pensado para GPU integrada de Apple Silicon (M-series). No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Despliegue: MLX y mlx_video. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este port.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-MLX-bf16 (este) | ~14B por experto, dos expertos DiT | No aplica | safetensors bf16 (MLX) | Apache 2.0 | Hugging Face (bahae98) |
| Wan-AI/Wan2.2-I2V-14B | ~14B por experto, dos expertos DiT | No aplica | safetensors (formato original) | Apache 2.0 | Hugging Face (Wan-AI) |
| Otros modelos image-to-video de la familia Wan 2.2 | No disponible | No aplica | No disponible | Apache 2.0 (según familia) | Hugging Face |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos de vídeo de código abierto de otros proveedores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un port de pesos, no un modelo entrenado de nuevo: hereda sesgos y limitaciones del Wan2.2-I2V-14B original, que no se detallan en esta información.
- Riesgo de artefactos y alucinaciones visuales propios de los modelos de difusión de vídeo; la calidad depende en gran medida del prompt y de la imagen de entrada.
- Requiere hardware Apple Silicon con memoria unificada elevada; no es ejecutable en GPUs NVIDIA ni en equipos con poca RAM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada de su funcionamiento.
- No se documentan idiomas soportados ni limitaciones de contexto textual; el comportamiento multilingüe depende del codificador UMT5-XXL original.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original Wan-AI y de los componentes (VAE, UMT5-XXL) antes de producción.
- No se documentan benchmarks ni métricas de calidad para este port concreto.

## Enlaces

- Hugging Face (este port): https://huggingface.co/bahae98/Wan2.2-I2V-A14B-MLX-bf16
- Modelo original: https://huggingface.co/Wan-AI/Wan2.2-I2V-14B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
