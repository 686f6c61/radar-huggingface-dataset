# Gautam6/Video

## Resumen
`Gautam6/Video` es un repositorio derivado de **Wan2.2-TI2V-5B-Diffusers**, el modelo generativo de vídeo de Wan-AI presentado el 28 de julio de 2025 y descrito en el informe técnico arXiv:2503.20314. Se trata de un modelo de difusión de vídeo de 5.000 millones de parámetros que admite generación texto-a-vídeo (T2V), imagen-a-vídeo (I2V) y, con el cargador incluido en este repo, imagen única a partir de texto. El autor del repositorio, Gautam6, añade un cargador adaptativo (`adaptive_video_loader.py`) que selecciona automáticamente el nivel de cuantización según la memoria disponible, evitando descargar pesos duplicados.

La relevancia de este repositorio radica en que hace accesible el modelo Wan2.2-TI2V-5B en equipos de consumo: permite generar vídeo a 720P y 24 fps en una GPU de 12 GB mediante cuantización GGUF Q4_K_M con offload a CPU y tiling del VAE, frente a los 24 GB de VRAM o 30 GB de RAM necesarios para ejecutar los pesos BF16 originales. El repositorio ocupa 46,7 GB e incluye tanto los safetensors originales como los ficheros GGUF.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo con VAE Wan2.2 (ratio de compresión 16x16x4); la familia Wan2.2 emplea arquitectura MoE en los modelos de mayor tamaño, no confirmado para esta variante de 5B |
| Parametros totales | 5.000 millones (5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo generativo de vídeo, no LLM) |
| Tipos de cuantizacion | BF16 (original), GGUF Q8_0, GGUF Q4_K_M; el text encoder UMT5-XXL también en GGUF Q4_K_M |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo base es Wan2.2-TI2V-5B, un modelo de difusión de vídeo que combina un VAE propio de Wan2.2 con una ratio de compresión espaciotemporal de 16x16x4 y un text encoder UMT5-XXL. Según la model card, la familia Wan2.2 introduce una arquitectura Mixture-of-Experts (MoE) en los modelos de difusión de vídeo, separando el proceso de denoising entre expertos especializados por timestep para aumentar la capacidad manteniendo el coste computacional; esta innovación se aplica a los modelos A14B y 14B, mientras que la variante TI2V-5B es un modelo denso de 5B orientado a eficiencia.

El entrenamiento de Wan2.2 amplía los datos respecto a Wan2.1 con un +65,6 % más de imágenes y un +83,2 % más de vídeos, e incorpora datos estéticos etiquetados (iluminación, composición, contraste, tono de color) para permitir un control más preciso del estilo cinematográfico. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Generación texto-a-vídeo (T2V) a 720P y 24 fps.
- Generación imagen-a-vídeo (I2V) a partir de una imagen de entrada.
- Generación de imagen única a partir de texto mediante el modo `image` del cargador adaptativo.
- Generación de movimiento complejo, con mejor generalización en semántica, movimiento y estética respecto a Wan2.1.
- Control de estética cinematográfica (iluminación, composición, contraste, tono de color) mediante etiquetas.
- Soporte multilingüe de prompts en inglés y chino.
- Carga adaptativa de pesos según la memoria disponible (BF16, GGUF Q8_0 o GGUF Q4_K_M).
- Compatible con Diffusers (`WanPipeline`) y ComfyUI.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking, al no ser un modelo de lenguaje.

## Casos de uso
- Generación de vídeo publicitario en GPU de consumo: con una RTX 4090 (24 GB) se puede ejecutar la versión BF16 a 720P y 24 fps; con una GPU de 12 GB se usa GGUF Q4_K_M con offload a CPU y tiling del VAE para obtener clips de menor resolución o duración.
- Prototipado de imagen-a-vídeo para animación: el modo I2V permite animar una imagen fija con un prompt de movimiento (por ejemplo, "camera slowly zooms in"), útil para previsualizar storyboards antes de una producción completa.
- Creación de fondos y clips cortos para redes sociales: el modelo genera vídeo a 24 fps con control estético por etiquetas, adecuado para contenido de formato corto donde prima la velocidad de generación.
- Investigación en generación de vídeo: el repositorio expone los pesos en safetensors y GGUF, lo que facilita la experimentación académica con cuantización y comparación de fidelidad entre niveles (BF16 frente a Q8_0, con un 99,4 % de fidelidad declarada).
- Integración en pipelines de Diffusers: al ser compatible con `WanPipeline`, se puede invocar desde código Python en flujos automatizados de generación de contenido.
- Generación de imágenes fijas desde texto: el modo `image` del cargador permite reutilizar el mismo modelo para text-to-image sin cargar un pipeline adicional.
- Despliegue en entornos con VRAM limitada: la selección automática de tier (8-15 GB, 16-23 GB o más de 24 GB) simplifica el despliegue en máquinas heterogéneas sin duplicar descargas de pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente indica que Wan2.2 alcanza "TOP performance among all open-sourced and closed-sourced models" y que el TI2V-5B es "one of the fastest 720P@24fps models currently available", sin cifras concretas de MMLU, FVD, VBench ni métricas comparables.

## Requisitos de hardware
- VRAM estimada para inferencia según el cargador adaptativo del repositorio:
  - 24 GB de VRAM o 30 GB de RAM: pesos BF16 originales (calidad 100 %).
  - 16-23 GB de VRAM o RAM: GGUF Q8_0 (transformer de 5,03 GB y text encoder UMT5-XXL Q4_K_M de 3,40 GB, 99,4 % de fidelidad).
  - 8-15 GB de VRAM o RAM (referencia de 12 GB): GGUF Q4_K_M (transformer de 3,20 GB y text encoder de 3,40 GB) con offload a CPU y tiling del VAE.
- GPU recomendadas: RTX 4090 (24 GB) para BF16 a 720P y 24 fps; GPUs de 12 GB para Q4_K_M; A100 y H100 no se mencionan explícitamente, pero por capacidad de VRAM soportarían el tier BF16.
- Cabe en GPU de consumo: sí, la model card indica explícitamente que funciona en una RTX 4090 y el cargador adaptativo cubre GPUs de 12 GB.
- Opciones de despliegue: Diffusers (`WanPipeline`), ComfyUI, script propio `adaptive_video_loader.py` con modos `t2v`, `i2v` e `image`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput estimados: no disponible, salvo la afirmación cualitativa de ser uno de los modelos 720P@24fps más rápidos.

## Comparativa con modelos similares
| Modelo | Parametros | Resolucion / fps | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gautam6/Video (Wan2.2-TI2V-5B) | 5B | 720P @ 24 fps | Apache 2.0 | Hugging Face, Diffusers, ComfyUI |
| Wan2.2-A14B | 14B (MoE) | no disponible en la informacion | Apache 2.0 (familia Wan2.2) | Hugging Face, Diffusers, ComfyUI |
| Wan2.2-14B | 14B | no disponible en la informacion | Apache 2.0 (familia Wan2.2) | Hugging Face, Diffusers, ComfyUI |
| Wan2.1 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | GitHub Wan-Video/Wan2.1 |

Los modelos A14B y 14B de la familia Wan2.2 están orientados a mayor capacidad mediante MoE y multi-GPU, mientras que el TI2V-5B prioriza eficiencia y ejecución en una sola GPU de consumo. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias
- El repositorio es una extensión de terceros (Gautam6) sobre Wan2.2-TI2V-5B; la calidad y el mantenimiento del cargador adaptativo no están avalados por Wan-AI.
- Los datos de benchmarks y de rendimiento cuantitativo no están publicados en la información disponible, por lo que las afirmaciones de "TOP performance" y "99,4 % de fidelidad" proceden del autor y no están verificadas de forma independiente.
- La cuantización Q4_K_M introduce pérdida de calidad frente a BF16; la model card no cuantifica esa pérdida.
- El modelo solo soporta prompts en inglés y chino; no hay soporte declarado para castellano.
- Riesgo de sesgos y alucinaciones visuales propio de los modelos de difusión: la información disponible no detalla sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye pesos derivados de Wan2.2 y conviene verificar las condiciones de la licencia del modelo base antes de producción.
- El repositorio ocupa 46,7 GB, lo que exige espacio en disco considerable aunque el cargador evite descargar pesos duplicados en tiempo de ejecución.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de 5B procede de la model card del modelo base.
- No se especifican límites de duración del vídeo generado ni requisitos de VRAM para resoluciones superiores a 720P.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Gautam6/Video
- Modelo base Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Repositorio GitHub de Wan2.2: https://github.com/Wan-Video/Wan2.2
- Repositorio GitHub de Wan2.1: https://github.com/Wan-Video/Wan2.1
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog de Wan: https://wan.video/welcome
- Sitio web de Wan: https://wan.video
- Organización en ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord de la comunidad: https://discord.gg/AKNgpMK4Yj
