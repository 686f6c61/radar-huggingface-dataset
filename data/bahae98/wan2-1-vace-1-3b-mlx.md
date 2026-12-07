# bahae98/Wan2.1-VACE-1.3B-MLX

## Resumen

Wan2.1-VACE-1.3B-MLX es un port a MLX del modelo Wan-AI/Wan2.1-VACE-1.3B, desarrollado por el usuario bahae98 para ejecutar inferencia de video-to-video sobre Apple Silicon. VACE (Video All-in-one Creation Engine) es un modelo de generación y edición de vídeo que permite transferencia de estilo, inpainting, outpainting y generación condicionada por vídeo fuente y máscaras. Este port adapta los pesos originales en fp32 a bf16 (4,01 GB) y proporciona scripts de inferencia optimizados para Macs con memoria unificada.

El modelo emplea una arquitectura de difusión basada en Diffusion Transformer (DiT) con 30 bloques base y 15 bloques adaptadores VACE, junto con un VAE causal 3D y un text encoder umt5-xxl (no incluido en el repositorio). Su relevancia actual radica en que permite ejecutar un modelo de edición de vídeo de 2.153.972.032 parámetros en hardware de consumo Apple, algo poco habitual en esta categoría, mediante carga secuencial de componentes y, opcionalmente, paralelismo tensorial entre dos Macs conectados por Thunderbolt.

El repositorio incluye además un muestreador Turbo/DMD de 4 pasos (frente a los 50 pasos del Euler estándar) y una herramienta para fusionar pesos destilados de lightx2v, lo que reduce drásticamente los tiempos de generación. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo hereda las limitaciones del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con adaptadores VACE, VAE causal 3D y text encoder umt5-xxl |
| Parametros totales | 2.153.972.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión de vídeo, no de texto) |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 4,01 GB) |

## Arquitectura y entrenamiento

El modelo se basa en un Diffusion Transformer con 30 bloques base (dimensión 1536, 12 cabezas de atención, FFN de 8960) y 15 bloques adaptadores VACE insertados en los índices pares (0, 2, ..., 28), con proyecciones before/after. Incorpora un VAE causal 3D de Wan2.1 con z_dim=16 y stride de 4×8×8, y utiliza un text encoder umt5-xxl que no se incluye en el repositorio y debe reutilizarse de cualquier port MLX de Wan2.1. El entrenamiento emplea Flow Matching con un scheduler Euler desplazado (shift=5.0) y 50 pasos por defecto.

Este repositorio concreto es un port de inferencia, no un reentrenamiento: los pesos se convierten de fp32 (formato Hugging Face original) a bf16 para MLX mediante el script `convert_stream.py`. El autor incluye además `merge_distill.py`, que fusiona pesos destilados por pasos de lightx2v (Wan2.1-T2V-1.3B-Distill-Models) en los bloques base de VACE, habilitando un muestreador DMD de 4 pasos. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens ni procesos de RLHF/DPO.

## Capacidades

- Generación de vídeo a partir de vídeo fuente (video-to-video) con condicionamiento por prompt de texto.
- Transferencia de estilo sobre vídeo existente (por ejemplo, conversión a estilo anime).
- Inpainting de vídeo: relleno de regiones enmascaradas dentro de una secuencia.
- Outpainting de vídeo: extensión del encuadre más allá de los límites originales.
- Generación condicionada por vídeo fuente y máscaras simultáneamente.
- Muestreo rápido mediante Turbo/DMD de 4 pasos, frente a los 50 pasos del Euler estándar.
- Inferencia en una sola Mac con carga secuencial de componentes (T5, DiT, VAE) para ajustarse a 32 GB de RAM.
- Inferencia distribuida en dos Macs mediante paralelismo tensorial sobre Thunderbolt con el backend ring de `mlx-tp`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Transferencia de estilo en producción audiovisual: aplicar un estilo visual coherente (por ejemplo, anime) a secuencias de vídeo existentes usando el pipeline video-to-video con prompt de texto, aprovechando que el modelo mantiene la estructura temporal del vídeo fuente.
- Restauración y limpieza de metraje: eliminar objetos no deseados o logos de una secuencia mediante inpainting con máscaras, adecuado porque VACE acepta condicionamiento conjunto de vídeo y máscara.
- Reencuadre y adaptación de formato: convertir vídeo horizontal a vertical (u otros formatos) mediante outpainting, generando el contenido faltante de forma coherente con la escena original.
- Prototipado rápido en estaciones de trabajo Apple: investigadores que trabajan en Macs pueden iterar sobre prompts y máscaras sin depender de GPUs NVIDIA, usando el modo de 4 pasos DMD para ciclos de prueba cortos.
- Previsualización de efectos visuales: generar borradores de planos con estilos alternativos antes de un render final en un pipeline de mayor calidad, gracias a la carga secuencial que permite ejecutarlo en 32 GB de RAM.
- Procesamiento por lotes distribuido en pequeñas instalaciones: dos Macs conectadas por Thunderbolt pueden repartir la carga con paralelismo tensorial para aumentar el throughput en tareas de edición de vídeo por lotes.
- Educación y demostraciones: ejecutar un modelo de edición de vídeo de código abierto en hardware de consumo para talleres y cursos, sin necesidad de infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 32 GB o más recomendados para inferencia en una sola Mac con carga secuencial de componentes.
- Pesos en bf16: 4,01 GB para el DiT con adaptadores VACE; el text encoder umt5-xxl debe obtenerse aparte y suma memoria adicional.
- GPU/SoC: Apple Silicon M1, M2, M3 o M4 (memoria unificada); no se documenta soporte para GPUs NVIDIA o AMD en este repositorio.
- Configuración multi-equipo: dos Macs con conexión Thunderbolt y el paquete `mlx-tp` (backend ring) para paralelismo tensorial.
- Cabe en GPU de consumo: sí, en Macs de gama alta con 32 GB o más de memoria unificada; no se documenta para GPUs consumer discretas.
- Opciones de despliegue: scripts `generate.py` (una Mac) y `vace_tp.py` (dos Macs); requiere Python 3.11+, `mlx`, `mlx-video`, `numpy` y `Pillow`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el muestreador DMD de 4 pasos reduce el número de pasos frente a los 50 del Euler estándar, pero no se publican tiempos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-VACE-1.3B-MLX (este) | 2.153.972.032 | no disponible | Video-to-video, inpainting, outpainting | Apache 2.0 | Hugging Face, MLX (Apple Silicon) |
| Wan-AI/Wan2.1-VACE-1.3B (base) | 1.300 millones (según nombre) | no disponible | Video-to-video, inpainting, outpainting | Apache 2.0 | Hugging Face, pesos fp32 |
| lightx2v/Wan2.1-T2V-1.3B-Distill-Models | 1.300 millones (según nombre) | no disponible | Text-to-video destilado | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La diferencia principal entre el port MLX y el modelo base es el formato de pesos (bf16 frente a fp32) y el ecosistema de ejecución (MLX/Apple Silicon frente a PyTorch/CUDA).

## Limitaciones y advertencias

- Es un port de inferencia, no un modelo reentrenado: hereda todos los sesgos y limitaciones del Wan2.1-VACE-1.3B original, que no se detallan en la información disponible.
- Riesgo de alucinación visual: como modelo generativo de difusión, puede producir contenido incoherente con el vídeo fuente, especialmente en regiones enmascaradas o en outpainting extenso.
- El text encoder umt5-xxl no está incluido en el repositorio; es necesario obtenerlo de otro port MLX de Wan2.1, lo que añade complejidad de despliegue.
- Requiere hardware Apple Silicon con 32 GB o más de memoria unificada; no es ejecutable en GPUs NVIDIA/AMD ni en Macs con menos memoria según la recomendación del autor.
- La configuración de dos Macs depende de Thunderbolt y del paquete `mlx-tp`, lo que limita su portabilidad a entornos con ese hardware.
- No se documentan idiomas soportados ni evaluación multilingüe del prompt de texto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos destilados de lightx2v antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación ni de estabilidad en producción.
- No se publican benchmarks ni tiempos de inferencia, lo que impide estimar con rigor el rendimiento real en distintos equipos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bahae98/Wan2.1-VACE-1.3B-MLX
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B
- Pesos destilados lightx2v: https://huggingface.co/lightx2v/Wan2.1-T2V-1.3B-Distill-Models
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
