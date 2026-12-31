# butterfly-ai-labs/Dreamlet-Emojer

## Resumen

Dreamlet Emojer es un modelo de difusión texto-a-imagen desarrollado por Butterfly AI Labs, especializado en la generación de emojis sobre fondo blanco sólido. Se trata de un Diffusion Transformer (DiT) de 53,7 millones de parámetros entrenado desde cero con formulación de Rectified Flow (flow matching) sobre 50.000 pares sintéticos de emoji y descripción generados programáticamente por el propio autor.

El modelo emplea T5-small como codificador de texto, el VAE `sd-vae-ft-mse` de Stable Diffusion 1.5 para decodificar latentes de 32×32×4 a imágenes de 256×256 píxeles, e incluye un componente adicional denominado Smart Prompt (PromptExpander, 5,23 millones de parámetros) que expande automáticamente prompts cortos de 1 a 9 palabras al formato de caption de 8 ranuras usado durante el entrenamiento en aproximadamente 15 ms.

Su relevancia radica en que demuestra que un modelo muy pequeño (53,7 M de parámetros, 0,35 GB de VRAM en inferencia) puede producir resultados consistentes en un dominio estrecho y controlado, con tiempos de generación de ~1,07 s en una GPU de portátil (RTX 3050 de 6 GB). Es un caso de estudio útil para quienes diseñan pipelines de generación de activos gráficos pequeños con requisitos de hardware mínimos y licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (CustomDiT) con Rectified Flow; codificador de texto T5-small; VAE sd-vae-ft-mse |
| Parametros totales | 53.690.896 en el transformer principal; 5,23 M adicionales en PromptExpander |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (T5-small); PromptExpander con max_len de 88 |
| Tipos de cuantizacion | Pesos en bfloat16 (safetensors); no se documentan cuantizaciones GGUF o int8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone es un `CustomDiT` de ~53,7 M de parámetros con `in_channels=4`, latente de 32×32, `patch_size=2` (256 tokens de 16×16), dimensión 512, 12 capas, 8 cabezas de atención, MLP SwiGLU con `mlp_ratio=8/3` (oculta de 1408) y RoPE 2D en cuatro cuartos. La formulación es de Rectified Flow, integrando `t` de 0.0 a 1.0 con `x = x + v * dt` mediante solvers Euler o Heun. La condicionación textual emplea T5-small (`google-t5/t5-small`) con salida de 64×512, usando `UNCOND_EMB` derivado de cadena vacía (no de ceros) y máscara de contexto en la cross-attention. La decodificación latente usa el VAE `stabilityai/sd-vae-ft-mse`, con factor de escala aplicado y reescalado de [-1, 1] a [0, 1].

El entrenamiento se realizó desde cero sobre 50.000 pares sintéticos emoji–caption generados programáticamente, con fondo `#FFFFFF` sólido. El vocabulario de captions contiene 344 palabras únicas (349 tokens con especiales). El proceso cubre 60.000 pasos, con un checkpoint EMA en el paso 60.000. El componente Smart Prompt (`PromptExpander`) es un transformer causal a nivel de palabra de 5,23 M de parámetros: `vocab_size=349`, `dim=256`, 6 capas, 8 cabezas, `d_ff=768`, `max_len=88` y embeddings atados. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de imágenes texto-a-imagen en formato emoji a 256×256 píxeles sobre fondo blanco sólido.
- Expansión automática de prompts (Smart Prompt): convierte 1 a 9 palabras en el formato nativo de 8 ranuras (textura, color, forma, estilo, boca/expresión, ojos, accesorios, iluminación) en ~15 ms.
- Control de generación mediante número de pasos (15 rápido, 25 calidad, 40 ultra), guidance scale, sampler (Euler/Heun) y semilla.
- Aplicación opcional de fondo blanco sólido automático (`auto_white_bg`).
- Integración con `diffusers` mediante `DiffusionPipeline` con `custom_pipeline` y `trust_remote_code`.
- Interfaz Gradio en modo oscuro y CLI (`inference.py`).
- Capacidades multilingües: limitadas al inglés; los prompts en otros idiomas no están soportados por el entrenamiento.
- No dispone de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Generación de packs de emojis para chatbots y plataformas de mensajería: el modelo produce consistentemente iconos 256×256 sobre fondo blanco, ideales para recortar y convertir a sprites o set de stickers en pipelines automatizados.
- Creación de activos gráficos para interfaces de usuario: con Smart Prompt, un equipo de producto puede introducir 3-5 palabras descriptivas y obtener variantes con estilo consistente (expresión, accesorios, iluminación) sin ajustar prompts complejos.
- Generación masiva de iconos temáticos en campañas de marketing: la ventana de generación de ~1 s por imagen en una RTX 3050 permite producir cientos de variantes por minuto en local para revisión posterior.
- Prototipado rápido en investigación sobre flow matching y DiT pequeños: la arquitectura es compacta, entrenada desde cero, con hiperparámetros documentados, lo que permite reproducir y estudiar el efecto de cambios en patch size, solver o condicionación sin grandes presupuestos de cómputo.
- Despliegue en entornos con recursos limitados: 0,35 GB de VRAM y formato bfloat16 permiten ejecutar el pipeline incluso en CPU o GPUs de gama baja, útil para demos educativas o prototipos offline.
- Generación de datasets sintéticos etiquetados: al emplear captions en formato estructurado de 8 ranuras, el modelo puede usarse para ampliar conjuntos de emojis con descripciones coherentes, útiles como datos de entrenamiento para modelos de captioning o clasificación.
- Aplicaciones de accesibilidad o personalización: permite generar emojis a medida para usuarios que necesiten representaciones específicas (por ejemplo, un animal concreto con un accesorio determinado) a partir de descripciones breves en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de velocidad y consumo de recursos: en una RTX 3050 de 6 GB para portátil, en bfloat16 puro, el pipeline completo tarda ~1,07 s (T5: 0,00 s con caché, DiT: 0,85 s, VAE: 0,19 s, guardado: 0,03 s) y consume ~0,35 GB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,35 GB en bfloat16 (medido en RTX 3050 6 GB).
- GPU recomendadas: cualquier GPU con soporte bfloat16 o float32; el autor reporta ejecución estable en RTX 3050 de portátil. Modelos como RTX 4090, A100 o H100 no aportan beneficio significativo dado el tamaño reducido.
- Compatibilidad con GPU de consumo: sí, ampliamente; cabe en cualquier GPU moderna y también puede ejecutarse en CPU (el CLI auto-descarga pesos y ejecuta en GPU o CPU).
- Opciones de despliegue: `diffusers` (con `custom_pipeline` y `trust_remote_code`), CLI incluida (`inference.py`), interfaz Gradio (`app_gradio.py`) y script `run.bat` para Windows. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput estimados: ~1,07 s por imagen a 25 pasos en RTX 3050 6 GB; ~0,85 s corresponde al DiT. El PromptExpander añade ~10-15 ms. No se reportan cifras de throughput por lotes.

## Comparativa con modelos similares

No se dispone de una comparativa publicada en la información proporcionada. Como referencias cualitativas del ecosistema:

| Modelo | Parametros | Contexto (texto) | Resolucion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Dreamlet Emojer | 53,7 M (+5,23 M Smart Prompt) | 64 tokens (T5-small) | 256×256 | Apache 2.0 | Dominio específico emoji sobre fondo blanco |
| SD 1.5 | ~860 M (U-Net) | 77 tokens (CLIP) | 512×512 | CreativeML OpenRAIL-M | Propósito general texto-a-imagen |
| SDXL-Turbo | ~2,6 B | 77 tokens (CLIP + OpenCLIP) | 512-1024 | Stability AI Community | Propósito general, baja latencia |
| PixArt-α | ~600 M (DiT) | 120 tokens (T5) | 512-1024 | OpenRAIL++ | DiT texto-a-imagen general |

La comparación con SD 1.5 o SDXL-Turbo no es directa: Dreamlet Emojer está entrenado exclusivamente para emojis sobre fondo blanco y no compite en generación de escenas generales. Su ventaja es el tamaño y la latencia; sus limitaciones son la resolución fija y el dominio cerrado.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento sobre 50.000 pares sintéticos generados programáticamente hereda la distribución del generador de captions, lo que puede sesgar estilos, colores y expresiones hacia lo presente en dicho conjunto.
- Riesgo de alucinación visual: al ser un dominio estrecho, los prompts fuera de la distribución (por ejemplo, escenas complejas, texto dentro de la imagen o sujetos no representados en los datos) pueden producir resultados incoherentes o fallidos.
- Limitaciones de contexto e idioma: solo inglés; T5-small con 64 tokens restringe la longitud efectiva de los prompts. El vocabulario del Smart Prompt es de 349 tokens, por lo que palabras fuera del vocabulario no se expandirán correctamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución; sin embargo, el pipeline depende de T5-small (Apache 2.0) y del VAE `sd-vae-ft-mse` (CreativeML OpenRAIL-M con cláusulas de uso aceptable), cuyas condiciones deben respetarse al redistribuir el pipeline completo.
- Caveats para producción: la resolución está fijada a 256×256; no hay soporte nativo para lotes, negative prompts ni ControlNet. La integración con `diffusers` requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio. No se documentan versiones cuantizadas para despliegues muy restringidos en memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/butterfly-ai-labs/Dreamlet-Emojer
- T5-small: https://huggingface.co/google-t5/t5-small
- VAE sd-vae-ft-mse: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Banner: https://huggingface.co/butterfly-ai-labs/Dreamlet-Emojer/resolve/main/banner.png
- Repositorio de código o paper: no disponible en la informacion proporcionada.
